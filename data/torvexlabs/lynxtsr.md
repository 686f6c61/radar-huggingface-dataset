# Torvexlabs/lynxtsr

## Resumen

LynxTSR es un modelo de reconocimiento de estructura de tablas (TSR, *table structure recognition*) desarrollado por Torvexlabs y publicado en Hugging Face con licencia Apache 2.0. Su tarea es leer de una imagen de tabla su estructura —filas, columnas y celdas combinadas— en una sola pasada, con un modelo de 11,88 millones de parámetros. Combinado con LynxOCR (un segundo modelo del mismo autor, de 36 MB en FP32), permite convertir la imagen de una tabla en HTML, Markdown, JSON, CSV o Excel con el texto de cada celda.

El modelo se distribuye en formato ONNX y está pensado para ejecutarse en local: CPU o GPU de un portátil, o incluso en una pestaña de navegador, sin subir documentos a ningún servidor. El autor indica que fue entrenado en un único portátil con una RTX 3070 Ti de 8 GB durante unas 27 horas. Su relevancia actual radica en que ofrece un rendimiento de estado del arte en TEDS-S (94,05 de media en cuatro benchmarks públicos, 90,39 en el peor) con un coste computacional muy bajo (21,7 ms por tabla en GPU de portátil y 111 ms en CPU) y una licencia permisiva para uso comercial.

El repositorio ocupa 0,1 GB e incluye tanto los pesos de LynxTSR (48 MB) como los de LynxOCR (36 MB) en su build FP32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ONNX de reconocimiento de estructura de tablas; no se detalla la topologia interna) |
| Parametros totales | 11,88 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: entrada de imagen, no texto) |
| Tipos de cuantizacion | no disponible (se menciona build FP32; no se listan otras) |
| Idiomas soportados | no disponibles (el reconocimiento de texto depende de LynxOCR; la estructura es independiente del idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo: se describe únicamente como un modelo ONNX de 11,88 millones de parámetros que realiza reconocimiento de estructura de tablas en una sola pasada. El pipeline se compone de dos piezas: LynxTSR (estructura: filas, columnas y celdas combinadas) y LynxOCR (lectura del texto de cada celda). Adicionalmente existe un modo `TableReader` que usa solo LynxTSR, pensado para PDFs que ya traen su capa de texto: se le pasan las palabras con sus cajas en píxeles y el modelo asigna cada una a su celda.

En cuanto al entrenamiento, la información disponible indica que se entrenó en un único portátil con una GPU RTX 3070 Ti de 8 GB durante aproximadamente 27 horas, y que la exportación y las mediciones de latencia se hicieron en la misma máquina. No se especifican el número de tokens, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO (no aplicables en un modelo de visión de este tipo). Tampoco se detallan innovaciones técnicas concretas más allá del diseño de una sola pasada para la detección de estructura.

## Capacidades

- Reconocimiento de estructura de tablas: detección de filas, columnas y celdas combinadas (*rowspan* y *colspan*) a partir de una imagen de tabla.
- Integración con OCR para extracción completa: con LynxOCR lee el texto de cada celda y produce la tabla completa.
- Múltiples formatos de salida: Markdown, HTML (conserva los spans), JSON (celdas con spans, cajas y texto, además de las líneas leídas con sus puntuaciones), CSV, pandas DataFrame y Excel (conserva celdas combinadas).
- Modo solo estructura (`TableReader`): asigna palabras procedentes de la capa de texto de un PDF o de cualquier OCR a las celdas detectadas.
- Procesamiento local: ejecución en CPU, GPU o navegador, sin envío de datos a servidores.
- Interfaz de línea de comandos para procesar imágenes individuales o carpetas completas (`lynxtsr table.png --format markdown`, `lynxtsr scans/ --format json --out answers/`, etc.).
- Integración con Docling mediante un plugin que sustituye el paso de tablas del pipeline.
- Verificación de integridad de pesos mediante SHA-256 en la primera descarga, con opción de trabajo offline mediante la variable `LYNXTSR_WEIGHTS`.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling ni capacidades de agente: es un modelo especializado de visión para tablas.

## Casos de uso

- Digitalización de tablas en PDFs con capa de texto: usando `TableReader` sobre documentos que ya contienen las palabras con sus coordenadas, el modelo reconstruye la estructura (filas, columnas, celdas combinadas) y asigna cada palabra a su celda, evitando una pasada de OCR innecesaria.
- Extracción de tablas de escaneos y fotos de documentos: con `WholeTableReader` (LynxTSR + LynxOCR) se convierte una foto de una tabla —incluidas tablas en páginas en otros idiomas, como el ejemplo en urdu de la model card— en HTML, Markdown o Excel conservando las celdas combinadas.
- Integración en pipelines de extracción documental con Docling: el plugin de LynxTSR sustituye el paso de tablas de Docling y, según el autor, eleva la puntuación a 97,07 TEDS-S en las 330 tablas de OmniDocBench de Docling, frente a 91,68 de Docling con TableFormer.
- Procesamiento por lotes de carpetas de escaneos: la CLI permite recorrer un directorio completo y volcar los resultados en JSON o XLSX (`lynxtsr scans/ --format xlsx --out sheets/`), útil para digitalizar archivos de facturas, informes o registros.
- Extracción de tablas a pandas para análisis de datos: `to_dataframe(header=n)` permite obtener directamente un DataFrame con las filas de cabecera indicadas, facilitando el análisis posterior en cuadernos de Python sin pasos intermedios de parseo.
- Despliegue en entornos con requisitos de privacidad o sin conexión: al ejecutarse en local (CPU, GPU o navegador) y permitir el modo offline con `LYNXTSR_WEIGHTS`, es adecuado para documentos confidenciales que no pueden salir de la máquina.
- Uso en aplicaciones web ligeras: el modelo puede ejecutarse en una pestaña del navegador (hay una demo en Hugging Face Spaces), lo que permite ofrecer conversión de tablas a Markdown o Excel del lado del cliente sin backend.

## Benchmarks y rendimiento

Los datos publicados en la model card son los siguientes:

| Metrica | LynxTSR | Referencia |
|---|---|---|
| TEDS-S medio (4 benchmarks publicos) | 94,05 | — |
| TEDS-S peor caso (4 benchmarks publicos) | 90,39 | 76,49 a 85,01 en el peor caso de los otros 7 modelos abiertos evaluados |
| TEDS-S en OmniDocBench (330 tablas, con Docling) | 97,07 | 91,68 (Docling + TableFormer) |
| TEDS / TEDS-S en OmniDocBench (665 tablas, con LynxOCR) | 91,71 / 95,19 | — |
| Latencia por tabla (GPU de portatil) | 21,7 ms | — |
| Latencia por tabla (CPU) | 111 ms | — |
| Latencia por tabla con LynxOCR (GPU de portatil) | 44 ms | — |

El autor indica que LynxTSR es el más rápido de los ocho modelos evaluados. No se han publicado en la información disponible resultados de benchmarks generales como MMLU, HumanEval o GSM8K, que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el tamaño de los pesos es de 48 MB (LynxTSR) y 36 MB (LynxOCR) en FP32, por lo que el modelo cabe holgadamente en cualquier GPU con unos pocos cientos de MB libres.
- GPU recomendadas: el autor midió 21,7 ms por tabla en una GPU de portátil y entrenó el modelo en una RTX 3070 Ti de 8 GB. No se listan GPU de datacenter (A100, H100) porque el modelo no las necesita.
- Cabe en GPU de consumo: sí, en cualquier GPU NVIDIA moderna; también en CPU, con 111 ms por tabla.
- Opciones de despliegue: ONNX Runtime (paquetes `lynxtsr[cpu]` y `lynxtsr[gpu]`, este último instala CUDA y cuDNN de NVIDIA, 1,6 GB), CLI `lynxtsr`, plugin de Docling y ejecución en navegador (demo en Hugging Face Spaces). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 21,7 ms por tabla en GPU de portátil y 111 ms en CPU para la estructura; 44 ms por tabla en GPU de portátil con LynxOCR para la tabla completa.
- Requisito de driver: con `[gpu]`, el driver NVIDIA debe soportar la versión de CUDA de `onnxruntime-gpu` que instale pip (CUDA 13 en Python 3.11 o superior, CUDA 12 en Python 3.10).

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | TEDS-S (peor caso, 4 benchmarks) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LynxTSR | 11,88 M | TSR en una pasada, ONNX, local | 90,39 | Apache 2.0 | Hugging Face, PyPI, demo en navegador |
| TableFormer (via Docling) | no disponible | TSR integrado en Docling | 91,68 (OmniDocBench, 330 tablas con Docling) | no disponible en la informacion | integrado en Docling |
| Otros 7 modelos abiertos evaluados por el autor | no disponible | TSR | 76,49 a 85,01 | no disponible | no disponible |

La comparativa se limita a los datos que el autor publica: frente a TableFormer en el pipeline de Docling, LynxTSR obtiene 97,07 TEDS-S frente a 91,68; frente a los otros siete modelos abiertos que el autor evaluó, el peor caso de LynxTSR (90,39) supera el peor caso de todos ellos (76,49 a 85,01). No se dispone de nombres, parámetros ni licencias de esos siete modelos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible. Al depender de LynxOCR para el texto, los errores de reconocimiento de caracteres de ese modelo se trasladan al resultado.
- Riesgo de alucinación: no aplica en el sentido habitual de generación de texto; el riesgo principal es la detección incorrecta de estructura (filas, columnas o spans mal inferidos) o la lectura errónea de caracteres por parte del OCR.
- Limitaciones de formato: Markdown, CSV y DataFrame no soportan celdas combinadas; el texto de una celda combinada se escribe en cada posición que cubre. Solo HTML, JSON y Excel conservan los spans.
- Limitaciones de entrada: el modelo espera una tabla en posición vertical (*upright*); no se documenta manejo de tablas rotadas o inclinadas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de licencia; no se documentan restricciones adicionales.
- Caveats para producción: el modelo se entrenó en un único portátil (27 horas, RTX 3070 Ti), lo que puede limitar la diversidad de dominios cubiertos frente a modelos entrenados a mayor escala; no se publican detalles del dataset de entrenamiento ni de su composición. En Excel, el texto de las celdas se escribe siempre como texto, nunca como fórmula. La primera ejecución descarga los pesos desde Hugging Face y los verifica por SHA-256; para entornos sin red debe configurarse `LYNXTSR_WEIGHTS`.
- Repositorio con 0 descargas y 2 likes en el momento de la consulta: proyecto muy reciente (creado el 8 de diciembre de 2026), sin validación independiente más allá de los benchmarks del propio autor.

## Enlaces

- Hugging Face: https://huggingface.co/Torvexlabs/lynxtsr
- GitHub: https://github.com/torvexlabs/lynxtsr
- PyPI: https://pypi.org/project/lynxtsr/
- Demo en navegador: https://torvexlabs-lynxtsr.static.hf.space/
- Cuaderno de reproducción (Colab): https://colab.research.google.com/github/torvexlabs/lynxtsr/blob/main/reproduce/reproduce.ipynb
- DOI (Zenodo): https://doi.org/10.5281/zenodo.24990994
- Licencia: https://github.com/torvexlabs/lynxtsr/blob/main/LICENSE
- Fuentes de los ejemplos: https://github.com/torvexlabs/lynxtsr/blob/main/examples/NOTICE.md
