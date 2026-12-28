# wtzhang/lumina-geo-cities

## Resumen

Lumina cities (offline place names) es un dataset de geocodificación inversa offline publicado por el usuario wtzhang en Hugging Face. No es un modelo de lenguaje: es un fichero TSV derivado de GeoNames que LuminaViewer utiliza para nombrar el lugar de una foto a partir de sus coordenadas GPS directamente en el ordenador del usuario, sin depender de ningún servicio en línea.

El paquete contiene 172.557 lugares (poblaciones de 1.000 habitantes o más), 246 países, 3.872 regiones administrativas y 392 zonas horarias, en un único fichero UTF-8 de 11.435.452 bytes. Resulta relevante para aplicaciones de gestión de fotos o mapas que necesitan resolver nombres de lugar sin conexión, con latencia mínima y sin coste de API, distribuidas bajo licencia CC BY 4.0.

No incluye pesos, arquitectura neuronal ni pipeline de inferencia; las filas de especificaciones y benchmarks se rellenan con "no disponible" cuando el dato no existe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (dataset tabular, no es un modelo neuronal) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (los nombres incluyen variantes en alfabeto latino y CJK segun la model card) |
| Licencia | CC BY 4.0 |
| Formato de pesos | TSV UTF-8 (`lumina_cities.tsv`), 11.435.452 bytes, SHA-256 `19d1ef6e593507eb4fd5a5a4acac01319f79fd7680863bf1e8c903131dc7cde7` |

## Arquitectura y entrenamiento

No aplica en el sentido habitual: no hay red neuronal ni entrenamiento. El fichero se genera con un script incluido en el repositorio (`make_cities.py`) que procesa tres exportaciones de GeoNames descargadas el 2026-12-27 desde `https://download.geonames.org/export/dump/`: `cities1000.zip`, `admin1CodesASCII.txt` y `countryInfo.txt`. El script se invoca con `python make_cities.py <carpeta con los tres ficheros de GeoNames> lumina_cities.tsv` y requiere el paquete `tzdata` en Windows.

El contenido se ha recortado a id, nombre, posición con 4 decimales, población, país y región, añadiendo zona horaria y algunos nombres alternativos (latinos y CJK); se excluyeron lugares abandonados, destruidos e históricos, y se incorporaron los nombres de regiones, países y zonas horarias utilizados. El formato es de un registro por línea separado por tabuladores con prefijos por tipo: `C` para país (código, nombre), `R` para región (`CC.admin1`, nombre), `Z` para zona horaria (índice, id, desplazamientos UTC de enero y julio en minutos) y `P` para lugar (id de GeoNames, nombre, latitud, longitud, población, código de país, código admin1, índice de zona horaria y otros nombres unidos por `|`). Las líneas que empiezan por `#` son comentarios.

## Capacidades

- Resolución de nombre de lugar a partir de coordenadas GPS, en local.
- Cobertura de 172.557 lugares con población igual o superior a 1.000 habitantes.
- Datos administrativos asociados: 246 países y 3.872 regiones (código `CC.admin1`).
- Información de zona horaria: 392 zonas con desfases UTC de enero y julio en minutos.
- Nombres alternativos por lugar, en alfabeto latino y CJK, separados por `|`.
- Metadatos por lugar: población, latitud y longitud con 4 decimales.
- Uso sin conexión y sin servicios externos, integrable en aplicaciones de escritorio.
- No ofrece generación de texto, razonamiento, visión, tool calling ni capacidades de agente por tratarse de un dataset.

## Casos de uso

- Etiquetado offline de fotos en aplicaciones de escritorio: como hace LuminaViewer, buscar la coordenada GPS de la imagen en el TSV y mostrar país, región, lugar y zona horaria sin enviar datos a terceros.
- Búsqueda por nombre de lugar en el catálogo del visor: filtrar registros `P` por nombre o nombre alternativo para localizar un lugar y centrar el mapa en sus coordenadas.
- Organización automática de bibliotecas fotográficas por país o región: usar los campos de código de país y `admin1` para agrupar álbumes y crear carpetas sin conexión.
- Normalización de zona horaria en aplicaciones de viaje o registro de eventos: consultar los desfases UTC de enero y julio de la zona asociada a cada lugar para convertir marcas de tiempo.
- Enriquecimiento de bases de datos internas con coordenadas y población: cruzar registros propios que solo tienen nombre de ciudad con la tabla de Lugares para obtener latitud, longitud y población aproximada.
- Obtención de nombres de refuerzo multilingües: usar el campo de nombres alternativos (latino y CJK) para mostrar topónimos en la interfaz del usuario según el idioma activo.
- Despliegue en entornos aislados sin red (embarcados, instalaciones industriales o aplicaciones con requisitos de privacidad): el único artefacto es un fichero de 11,4 MB que se puede incluir en el instalador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Uso de CPU exclusivamente: no requiere GPU ni VRAM; el fichero completo ocupa 11.435.452 bytes y cabe en memoria de cualquier ordenador.
- GPU recomendadas: no aplica.
- Compatibilidad con GPU de consumo: no aplica (no es un modelo neuronal).
- Opciones de despliegue: lectura directa del TSV desde la propia aplicación; el script `make_cities.py` se ejecuta con Python 3 y `tzdata` en Windows. No procede vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma oficial; por el formato, cada lectura de zona horaria y país es una consulta de índice y la de lugar requiere filtrar 172.557 registros por coordenada o nombre, sin cuantificaciones publicadas.

## Comparativa con modelos similares

| Alternativa | Tipo | Cobertura | Licencia | Disponibilidad |
|---|---|---|---|---|
| Lumina cities (este dataset) | Fichero TSV offline | 172.557 lugares, 246 países, 3.872 regiones, 392 zonas horarias | CC BY 4.0 | Hugging Face (wtzhang/lumina-geo-cities) |
| GeoNames `cities1000` | Fichero tabular completo | Todos los lugares de 1.000+ habitantes con campos adicionales (elevación, código postal, distintos nombres) | CC BY 4.0 | download.geonames.org |
| Nominatim (OpenStreetMap) | Servicio de geocodificación inversa | Datos OSM | ODbL | Autoalojado o servicio público |
| Base de datos de zonas horarias IANA (`tzdata`) | Datos de zonas horarias | Reglas de zona horaria | Dominio público / licencia permisiva | Paquetes de sistema |

No se dispone de datos de rendimiento ni de consumo de memoria comparativos en la información proporcionada.

## Limitaciones y advertencias

- Solo cubre lugares con población de 1.000 habitantes o más según `cities1000`; poblaciones menores y áreas rurales no aparecen.
- Excluye lugares abandonados, destruidos e históricos, por lo que no sirve para topónimos históricos.
- Precisión de coordenadas limitada a 4 decimales (unos 11 metros en el ecuador).
- El conjunto de nombres alternativos es parcial ("alguno de sus otros nombres"), de modo que no todos los topónimos están disponibles en todos los idiomas.
- No se especifica obligación de compartir derivados, pero la licencia CC BY 4.0 exige atribución a GeoNames: cualquier redistribución debe acreditar la fuente y la licencia.
- El modelo card no documenta idiomas soportados ni un esquema de versiones más allá de la versión 2 del fichero; conviene fijar la fecha de importación (2026-12-27) para reproducibilidad.
- Sin mantenimiento publicado: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta y no consta un plan de actualización.
- Al ser un artefacto de texto plano no existen sesgos de modelo generativo, pero sí posibles omisiones o inexactitudes propias de la fuente GeoNames (fronteras, población, denominaciones).

## Enlaces

- Hugging Face: https://huggingface.co/wtzhang/lumina-geo-cities
- GeoNames: https://www.geonames.org
- Volcado de datos de GeoNames: https://download.geonames.org/export/dump/
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
