# PerfectWin/geocarto-model

## Resumen

RiX 2.3 (*Raster Intelligence eXtraction*, de ArkheOx) es un modelo de segmentación de imágenes especializado en cartografía geológica escaneada. Su tarea es convertir un mapa geológico raster georreferenciado en un GeoPackage listo para abrir en QGIS o ArcGIS, con tres capas: polígonos de unidades geológicas (con código, nombre, edad y litología), líneas de fallas y la tabla de leyenda con estilos de QGIS ya aplicados.

El modelo se distribuye en el repositorio `PerfectWin/geocarto-model` de Hugging Face (2,8 GB, pesos en PyTorch) y se usa a través de la herramienta de línea de comandos del proyecto RiX en GitHub, que descarga los pesos automáticamente. La segmentación se apoya en un separador de capas que aísla la plancha de color del mapa topográfico de fondo, una cabeza relacional que compara colores en CIE-Lab entre píxeles vecinos y una cabeza dedicada a fallas que explora franjas largas y estrechas para mantener las trazas continuas. Los nombres de unidad se extraen únicamente del texto impreso en el mapa y de su leyenda.

Es relevante porque la vectorización de mapas geológicos escaneados es un cuello de botella habitual en flujos GIS: el modelo reporta, sobre mapas reales nunca vistos en entrenamiento (USGS *Geologic Map of North America*, 78 teselas), un 94,1 % de unidades grandes encontradas, un 97,6 % de área correcta y un F1 de fallas de 0,75. El entrenamiento usó 54 572 teselas de 512 × 512 px de seis continentes (17 450 reales y 37 122 sintéticas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de segmentación con separador de capas, cabeza relacional de color (contraste de Weber en CIE-Lab), cabeza de unidades y cabeza dedicada de fallas; arquitectura base no detallada |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de imagen; entrada por teselas de 512 × 512 px) |
| Tipos de cuantizacion | no disponible (se distribuye un checkpoint `best_fp16.pt` en fp16) |
| Idiomas soportados | no disponible (los nombres de unidad se leen del texto impreso en el mapa y la leyenda) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | PyTorch (`.pt`, checkpoint `v2.3d/best_fp16.pt` en fp16) |

## Arquitectura y entrenamiento

El pipeline de RiX 2.3 encadena varias etapas. Primero, un *layer separator* recupera la plancha de color como si no hubiera tinta impresa encima y clasifica el tipo de tinta de cada píxel; la red de segmentación lee la imagen junto con esas capas, lo que ayuda a distinguir una carretera de un contacto geológico. Después, una cabeza relacional compara el color de cada píxel con el de sus vecinos mediante contraste de Weber en CIE-Lab y comprueba si hay una línea de tinta entre ellos. Una cabeza específica de fallas analiza franjas largas y estrechas, con la forma típica de una falla, y está entrenada para mantener las trazas continuas. La extracción de nombres combina OCR del texto del mapa y de la leyenda con propagación de color desde las muestras de la leyenda.

El entrenamiento se realizó sobre `rix-dataset-v4` (no público todavía): 54 572 teselas de 512 × 512 px, de las cuales 17 450 proceden de mapas escaneados reales y 37 122 de un generador de mapas sintéticos, con partición por área geográfica. Los datos cubren seis continentes; el conjunto de test cubre cinco (ninguna región sudamericana se reservó para test). No se indica en la información disponible si hubo RLHF, DPO u otras etapas de ajuste por preferencias.

## Capacidades

- Segmentación de instancias de unidades geológicas en mapas escaneados, con polígonos por unidad y atributos de código, nombre, edad y litología.
- Detección y trazado de fallas como capa de líneas, con F1 por píxel de 0,75 en mapas USGS reales y 0,68 en hojas BRGM 1:50 000.
- Separación de capas de tinta: aísla la plancha de color del mapa topográfico de fondo (curvas de nivel, carreteras, núcleos de población, topónimos) y clasifica el tipo de tinta por píxel.
- Discriminación de colores mediante contraste de Weber en CIE-Lab entre píxeles vecinos, con verificación de líneas de tinta intermedias.
- Lectura de leyendas impresas: detección de cajas de muestra (swatch), lectura de códigos geológicos y medición de colores, con un comparador de muestras entrenado.
- Extracción de nombres únicamente a partir del texto impreso en el mapa y de su leyenda, sin generación de nombres por conocimiento previo.
- Propagación de color para asignar nombres a polígonos no etiquetados directamente.
- Exportación a GeoPackage con tabla de leyenda y estilos de QGIS ya aplicados, legible por QGIS y ArcGIS.
- No dispone de tool calling, razonamiento multi-paso, capacidades de agente, visión general ni audio.

## Casos de uso

- Digitalización de cartografía histórica: convertir hojas geológicas escaneadas (por ejemplo, series 1:50 000 del BRGM o mapas USGS) en GeoPackage con polígonos y fallas, reduciendo el trabajo manual de trazado en QGIS.
- Actualización de bases de datos geológicas regionales: integrar las capas generadas en un SIG corporativo para revisar y corregir atributos de código, edad y litología antes de su publicación.
- Análisis de riesgo geológico: extraer la red de fallas de una hoja escaneada para alimentar estudios de sismicidad o de planificación territorial, aprovechando el F1 de 0,75 en mapas USGS reales.
- Cartografía de recursos mineros: vectorizar mapas de unidades litológicas de distritos mineros para cruzar polígonos con datos de sondeos o de geoquímica.
- Docencia e investigación en geología estructural: generar capas editables a partir de mapas de ejercicios o de publicaciones antiguas para su uso en prácticas y análisis cuantitativos.
- Control de calidad de digitalizaciones existentes: comparar los polígonos predichos con una vectorización oficial y detectar discrepancias de área o de trazado de fallas.
- Procesamiento por lotes en pipelines GIS: la herramienta CLI `scripts/vectorize.py` admite entrada de mapa georreferenciado (`my_map.tif`) más leyenda (CSV o imagen) y salida directa a `.gpkg`, lo que facilita su automatización.

## Benchmarks y rendimiento

Resultados de segmentación medidos con la herramienta completa y su configuración por defecto, sobre mapas nunca vistos en entrenamiento y de regiones separadas de las de entrenamiento:

| Test | Unidades grandes encontradas | Unidades pequenas encontradas | Area correcta | F1 de fallas |
|---|---|---|---|---|
| Escaneos reales, USGS *Geologic Map of North America* (78 teselas) | 94,1 % | 77,7 % | 97,6 % | 0,75 |
| Escaneos reales, hojas BRGM 1:50 000, Francia (80 teselas) | 83,3 % | 37,7 % | 91,8 % | 0,68 |
| Escaneos sintéticos, 5 continentes (60 teselas) | 90,4 % | 76,6 % | 92,8 % | 0,95 |

Criterios: una unidad se considera encontrada cuando un polígono predicho coincide con IoU ≥ 0,5; «pequeña» significa menos de 1000 px. Área correcta: proporción del mapa que cae en una unidad encontrada. F1 de fallas: por píxel, con tolerancia de 2 px (1 = perfecto).

Resultados de extracción de nombres (región reservada de 6144 × 6144 px del USGS *Geologic Map of North America*, polígonos y nombres ambos predichos). El autor advierte que estas tablas se midieron con una red de segmentación anterior y no se han vuelto a medir con la actual:

| Configuracion | Area con nombre | Nombres correctos | Area correctamente nombrada |
|---|---|---|---|
| Solo texto | 65,9 % | 94,1 % | 62,0 % |
| + propagación de color (RiX) | 74,7 % | 93,7 % | 69,9 % |

En ese experimento la leyenda era idealizada: los colores de la leyenda se midieron en el propio escaneo (color mediano de los polígonos de cada unidad en otras hojas de la misma serie).

Escenario realista, con leyenda impresa (hoja de explicación del USGS) leída automáticamente, polígonos predichos y 4 zonas reservadas de la hoja sur (los modelos de nombres y el comparador de muestras se entrenaron solo con la hoja norte):

| Configuracion | Texto + leyenda | + propagación de color | Nombres correctos |
|---|---|---|---|
| Leyenda real, solo firmas de color | 17,2 % | 23,6 % | 90,1 % |
| Leyenda real + comparador de muestras aprendido | 31,8 % | 37,5 % | 87,6 % |

Media de 4 zonas de 2048 × 2048 px; por zona, el área correctamente nombrada oscila entre el 11,6 % y el 69,0 %. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de benchmarks de PNL: el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El checkpoint es `best_fp16.pt` dentro de un repositorio de 2,8 GB, lo que da una cota superior del peso en memoria de los pesos, pero no se documenta el consumo total en inferencia.
- GPU recomendadas: no disponible. No se especifica hardware de referencia ni requisitos de CUDA en la información disponible.
- Cabe en GPU de consumo: no disponible; no se indica.
- Opciones de despliegue: herramienta de línea de comandos del proyecto RiX (`scripts/vectorize.py`), con dependencias instalables por `pip install -r requirements.txt`; los pesos se descargan automáticamente. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este modelo de segmentación.
- Latencia y throughput: no disponibles. Las métricas publicadas son de calidad de segmentación por teselas de 512 × 512 px, no de tiempo de ejecución.

## Comparativa con modelos similares

No se han encontrado en la información proporcionada modelos comparables de vectorización de mapas geológicos escaneados con los que establecer una tabla de comparación.

| Modelo | Parametros | Contexto / entrada | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RiX 2.3 (`PerfectWin/geocarto-model`) | no disponible | teselas de 512 × 512 px | 94,1 % unidades grandes, 97,6 % área correcta, F1 fallas 0,75 (USGS real) | cc-by-sa-4.0 | Hugging Face y GitHub |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La asignación de nombres es el punto débil: en el escenario realista con leyenda impresa, el área correctamente nombrada es del 31,8 %–37,5 %, con un rango por zona del 11,6 % al 69,0 %. Distinguir cientos de muestras de leyenda parecidas sigue siendo la principal limitación; se recomienda validación rápida por parte del usuario, ya que la primera sugerencia suele ser correcta.
- Las tablas de la sección de nombres se midieron con una red de segmentación anterior y no se han recalculado con la red actual.
- El experimento con leyenda idealizada usa colores medidos en el propio escaneo, por lo que sobreestima el rendimiento en un caso real.
- El rendimiento en hojas BRGM 1:50 000 es notablemente inferior al de USGS: 83,3 % de unidades grandes y 37,7 % de unidades pequeñas frente a 94,1 % y 77,7 %; el F1 de fallas baja a 0,68.
- El conjunto de test cubre cinco continentes y no incluye ninguna región sudamericana reservada, por lo que el comportamiento en esa zona no está medido.
- Todas las medidas son por teselas y requieren un mapa georreferenciado (`my_map.tif`) más una leyenda en CSV o imagen; no se documenta el comportamiento sin georreferenciación.
- Los nombres proceden solo del texto impreso en el mapa y su leyenda: si el texto es ilegible o la leyenda está ausente, no hay nombres.
- No hay información sobre sesgos, tasas de alucinación (en el sentido de generación de texto) ni sobre evaluación en idiomas distintos de los de los mapas de entrenamiento.
- La licencia cc-by-sa-4.0 permite uso comercial, pero obliga a atribución y a compartir las obras derivadas bajo la misma licencia; conviene revisarlo antes de integrar las capas generadas en productos propietarios.
- El conjunto de datos `rix-dataset-v4` no es público, lo que limita la reproducibilidad del entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/PerfectWin/geocarto-model
- Repositorio del modelo referenciado en la model card: https://huggingface.co/arkheox/rix-model
- Código, instalación y documentación (GitHub): https://github.com/Arkheox/rix
- Generador de mapas sintéticos: https://github.com/Arkheox/rix#synthetic-map-generator-near-real-scanned-maps
- Inicio rápido: https://github.com/Arkheox/rix#quick-start
- Figuras del modelo (banner, resultados, capas, método, mundo): https://huggingface.co/arkheox/rix-model/resolve/main/figures/
- Paper: no disponible
- Demo: no disponible
