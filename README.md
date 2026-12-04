# Dashboard-PML · Histórico
Proyecto estático independiente del tablero operativo de la Ley 32416. Estilo basado en la fuente del repositorio vigente: tipografía de sistema Apple, vino #8f1733, azul #173a56 y verde #15835e; mapa distrital con la misma fuente geométrica de `territorio.js` y `mapa.js` originales. Los gráficos ejecutivos no requieren CDN; el mapa navegable usa Leaflet y teselas externas. No modifica el repositorio operativo.

## Versión 3 · Navegación y diseño
`index.html` → `gestion.html` → gestión actual (enlace externo directo a territorio de Ley 32416) o `cartera.html` → `inicio.html?paquete=...` → módulos históricos. El paquete y filtros viajan en la URL y se conservan al cambiar de módulo sin recargar el documento. Lista de puentes retirada. Cartera está fuera del menú; se accede con Cambiar cartera desde la cabecera. El marco común tiene franja guinda de 52 px, sidebar de 220 px, ventana redondeada y los iconos equivalentes del original.

## Recursos originales
`iniciar.bat` intenta copiar automáticamente foto, logo y SVG desde `C:\GitHub\Dashboard-PML-LEY-32416` o desde el repositorio hermano. Si no están allí, `preparar_recursos.bat` descarga los recursos originales y la cartografía distrital (requiere internet). La portada también tiene referencia a los archivos publicados y un fondo de respaldo. Para que el repositorio histórico sea independiente de la publicación de Ley 32416, ejecutar la preparación y subir los recursos locales antes de publicar. No se han podido verificar las descargas en el entorno de desarrollo. En versión 4 se validó sintaxis de los módulos y generación de HTML de flujo y mapa con Node; no se pudo completar la prueba de navegación en Chromium debido a restricciones del entorno.

## Inicio local
Descomprimir, abrir `iniciar.bat` en Windows (requiere Python) o ejecutar `python -m http.server 8765` dentro de esta carpeta y abrir http://localhost:8765. No abrir el HTML con doble clic, porque usa módulos ES y fetch.

## Publicación
Crear el repositorio nuevo `Dashboard-PML` en GMS-2026, subir el contenido de esta carpeta y activar Pages desde main / raíz. En el repositorio operativo, agregar únicamente un enlace a la URL del histórico cuando esté publicada. La URL hacia la Ley 32416 está propuesta según la estructura estándar de GitHub Pages; verificarla antes de publicar. No se ha creado ni modificado ningún repositorio remoto.

## Actualización de datos
`python -m pip install openpyxl` (una vez). Ejecutar `python tools/actualizar.py "ruta.xlsx" --corte AAAA-MM-DD` o arrastrar Excel sobre `actualizar.bat`. Se conserva el nombre `data/historico_pml.json`; el Excel debe contener la hoja BASE TOTAL con los mismos encabezados. Fecha de corte opcional, no se inventa. El archivo incluido fue generado a partir del Excel adjunto.

## Cartografía (versión 4)
- Cartográfico: SVG vectorial con polígonos independientes por departamento, provincia y distrito (Peru-maps, UBIGEO INEI). No requiere clave API.
- Detallado: OpenStreetMap estándar con Leaflet, sin clave. Satelital: Esri World Imagery. Si las teselas o Leaflet fallan se conservan los polígonos vectoriales.
- Ejecutar `preparar_recursos.bat` con conexión a internet para descargar las tres capas `data/*_simplificado.geojson` antes de publicar; no se incluyeron en el ZIP original y no pudieron descargarse en este entorno. La fuente declara límites referenciales para uso estadístico, no legal. Si no se dispone de las capas, se muestra explícitamente un respaldo regional simplificado, no distrital. Los mapas base externos requieren internet.
- El mapa y ranking responden al indicador, desagregación, filtros y ámbito. No hay coordenadas puntuales de puentes. UBIGEO puede corresponder al pliego; validar ubicación física.

## Reglas
- Paquetes inferidos por normas anuales, no por la etiqueta agregada. P01: Ley 31728 en 2023 con continuidad DS 2022; P02 y P07: Ley 32103 Anexos III y X en 2024; P03: Ley 32185 Anexo 08 en 2025; P05: DS 2022 sin continuidad 2023; P06: PIM sin norma registrada; P08: Ley 32513 sin norma anterior. CUI 2579897 queda por validar (etiqueta P03, no norma 2025). La etiqueta y criterio quedan disponibles en ficha.
- Un CUI puede aparecer en varias normas por año. La matriz agrupa combinaciones de normas por CUI y año; cada CUI aparece una sola vez por año. El flujo sigue CUI únicos entre los años con registros de normas, usa franjas por paquete y resume combinaciones menores, desagregadas en la matriz. Fin de trayectoria = última norma observada; no acredita cierre físico ni fecha de cierre. No prueba transferencias monetarias.
- DS 2026 incluidos en PIM. Ley 32732 y contad son idénticas en fuente; se informa una sola vez, no se adiciona al PIM sin validar si corresponde. PIA 2027 independiente.
- No confundir PIM anual con transferencias nuevas ni sumar PIM de años como inversión total. Se muestra cobertura de datos y valores nulos. Estado situacional es transversal, no histórico por año. Longitud EETT no es longitud física ejecutada. Número de puentes en CUI culminados/cerrados es una aproximación al resultado, no inventario individual de puentes culminados. Convenio registrado no equivale a vigente. Déficit no equivale al saldo PIM.
- No hay combinación ni deduplicación de CUI con Ley 32416.

## Versión 4 - ajustes de cartera y continuidad
- Se ocultan P06 (3 CUI sin norma) y REV (1 CUI por validar) exclusivamente de la selección de carteras; permanecen en la base, vista general, filtros y descargas. El cumplimiento físico es culminados más cerrados dividido entre CUI de la cartera.
- DS 175/229: 821 CUI, 796 con Ley 31728 en 2023, 25 sin nueva norma. De esos 25, 24 culminados/cerrados al corte y uno pendiente (2529576); tres tienen PIM posterior sin nueva norma. El Sankey y matriz distinguen resultados actuales de última norma observada; no atribuyen culminación al año de la última norma.
- Ventanas auxiliares: resumen de selección, KPIs físicos y financieros, títulos y detalle nominal exportable.

## Ajustes v5
- Cartera: tipografía del porcentaje 13 px, fondo verde suave y barra de avance verde institucional #15835e.
- Inicio: guinda, verde y tonos complementarios; sin amarillo en los gráficos ejecutivos.
- Continuidad: carril unificado de los paquetes 01 y 05, entrada explícita por año, conexiones de salida y detalle de origen/destino y dispositivos. Los 25 CUI que no pasan a Ley 31728 se separan en 24 culminados/cerrados al corte y 1 por culminar sin norma posterior. No se afirma que los 24 culminaron en 2022, ya que los estados son del corte.
- Mapa: navegación Departamento → Provincia → Distrito, zoom, desplazamiento, comparación de pendientes y cumplimiento y escala adaptada al indicador. Si faltan límites provinciales o distritales, no se muestra un mapa regional con etiquetas incorrectas; se mantiene la comparación territorial.
- Ejecutar preparar_recursos.bat antes de iniciar. Las capas cartográficas se descargan en data/ con fuentes alternativas y se reutilizan localmente. Las teselas externas necesitan conexión. No se incluyeron GeoJSON en el ZIP debido a la falta de acceso de red del entorno de construcción.
- Cartografía referencial: https://github.com/Rodasluis/Peru-maps y https://github.com/axelrogg/peru-maps-geojson.

### v6 - visualización y continuidad
- Paleta analítica azul pizarra, lavanda, azul acero y neutros, independiente de semaforización. Anillo con centro despejado.
- Sankey: un nodo por dispositivo, no por combinación. Los CUI únicos de cada nodo y conexión se cuentan una sola vez dentro de esa selección; pueden pertenecer a distintos dispositivos. Cada CUI aporta peso total 1 por tramo, repartido entre sus dispositivos de origen y destino. Los anchos mínimos de las líneas pequeñas son visuales, no montos ni conteos aditivos. El año 2026 termina en el dispositivo, sin nodo artificial. No se incluyen modificaciones presupuestarias ni registros sin dispositivo identificado. Los resultados físicos corresponden al corte de la fuente, no al año de salida de la norma.
- Anexo X: 12 CUI sin dispositivo de transferencia registrado; la fuente histórica registra PIM y devengado en 2026 sin atribución normativa a ese anexo, por lo que no se supone ejecución cero en toda la historia.
- Mapa: título e indicadores dinámicos, escalas por cuantiles en conteos y montos y tramos fijos para porcentajes. Matriz de calor territorial navegable sin recursos externos. Si no se pueden cargar los límites de provincia o distrito, se muestra dicha matriz, identificada explícitamente como no geográfica. La cartografía requiere GeoJSON y conexión para capas base externas. Ejecutar preparar_recursos.bat.

## Versión 7
- Universo analítico: 1,779 CUI de 1,794 en la fuente. Se excluyen por código de paquete 07 (12 del Anexo X sin dispositivo de transferencia registrado) y 06 (3 modificaciones presupuestarias), sin borrar datos; disponibles en Descargas y exportación completa. El CUI 2579897 se conserva como pendiente de clasificación de origen, con Ley 32513 registrada en 2026.
- Las barras, segmentos, anillos, leyendas, indicadores y miniplanos de cartera admiten interacción (detalle o filtro territorial). El detalle de una barra o anillo financiero utiliza el ejercicio de la selección gráfica.
- El Sankey empieza en el año del dispositivo real, sin nodo de ingreso. Las líneas toman el color del dispositivo de origen, los dispositivos descendientes mantienen la familia de color de su cartera de origen y los nodos con varios orígenes muestran bandas de entrada. Las ramas terminales no equivalen a una fecha de culminación física.
- Mapa con fondo blanco, límites neutros, base detallada desaturada, escalas de mayor contraste, valores dentro de polígonos legibles y matriz navegable mientras se cargan los GeoJSON. Los recursos externos siguen requiriendo conectividad.
- Verificación: sintaxis de módulos y generación de HTML con los datos completos; navegación visual no verificada por bloqueo del navegador del entorno.


### V9
- Cartera agrupada por el primer dispositivo legal registrado; 01 y 05 de la fuente se presentan juntos como DS 175/229-2022. La clasificación fuente permanece disponible para trazabilidad.
- Los filtros de gráficos se aplican desde el detalle, se mantienen al navegar entre módulos y se restablecen mediante el control de selección o Restablecer filtros. Los detalles anidados permiten volver a la selección anterior o a la original.
- Las trayectorias muestran los dispositivos de todos los ejercicios de cada grupo exacto de CUI; no se infiere orden dentro de un mismo año.
