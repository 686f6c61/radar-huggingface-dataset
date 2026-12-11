# Netra-Lab/Netra-OCR

## Resumen

Netra-OCR es un reconocedor de lineas de texto especializado en jemer (khmer) e ingles, desarrollado por Netra-Lab. Con solo 19 millones de parametros, resuelve el problema de la digitalizacion de documentos jemer (escaneos, fotografias de movil y PDF) convirtiendolos en documentos editables. Frente a soluciones genericas como Tesseract o modelos de vision-lenguaje de 3B parametros, Netra-OCR reduce el error de caracteres a menos del 1 % en su benchmark principal, lo que lo situa como una alternativa ligera y precisa para un idioma con escasa cobertura en herramientas OCR convencionales.

El modelo se distribuye en formato ONNX y funciona en CPU, lo que elimina la dependencia de GPU para inferencia. Emplea una arquitectura hibrida poco habitual en OCR: una CNN con modulos Squeeze-and-Excitation, un encoder Transformer por fragmentos de linea, una LSTM bidireccional que une los fragmentos y un decoder Transformer que genera el texto por clusters de caracteres jemer. Se entreno desde cero sobre 1,3 millones de imagenes de linea sinteticas.

Es relevante ahora porque cubre un hueco practico: el jemer apenas esta soportado por los OCR comerciales y por los grandes modelos multimodales, y este modelo ofrece un rendimiento muy superior con una huella de 0,7 GB y ejecucion local sin fuga de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN con Squeeze-and-Excitation + encoder Transformer (2 capas) + BiLSTM (1 capa) + decoder Transformer (2 capas) |
| Parametros totales | 19M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa lineas en fragmentos de 48 x 100 px con solapamiento de 16 px) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX; el autor no documenta variantes cuantizadas) |
| Idiomas soportados | jemer (km), ingles (en) |
| Licencia | mixta (other; ver seccion de licencia y atribucion del modelo) |
| Formato de pesos | ONNX |
| Vocabulario | 2.101 tokens (clusters de caracteres jemer) |
| Dimension de token | 384 |
| Entrada | imagenes de linea de texto a 48 px de alto |
| Tamano del repo | 0,7 GB |
| Ejecucion | CPU (sin GPU requerida) |

## Arquitectura y entrenamiento

La entrada se normaliza a 48 px de alto y se divide en fragmentos de 48 x 100 px con 16 px de solapamiento, de modo que las lineas largas no se comprimen. Cada fragmento pasa por una CNN de cinco bloques estilo VGG con modulos Squeeze-and-Excitation (aplicados solo sobre la altura en los bloques 3 a 5), un modulo de patch embedding y un encoder Transformer de 2 capas que produce tokens de 384 dimensiones. Los tokens de todos los fragmentos se concatenan y una LSTM bidireccional de una capa transporta contexto entre las costuras de los fragmentos. El decoder es un Transformer de 2 capas sobre un vocabulario de 2.101 tokens.

El modelo se entreno desde cero sobre 1,3 millones de imagenes de linea sinteticas, procedentes de los datasets khmer-document-synthetic-low-res, khmer-scene-text-synthetic-contrast, KhmerSynthetic1M y khmer-hanuman-100k. La tokenizacion por clusters de caracteres jemer (consonante con sus subindices y vocales) acorta las secuencias jemer aproximadamente un 43 %. Incorpora decodificacion paralela por bloques (blockwise parallel decoding, Stern et al., 2018): una cabeza propuesta pequena adivina los siguientes 4 tokens y el decoder los verifica en una pasada paralela, conservando solo los aciertos. En PyTorch esto reduce el tiempo por linea de 17,60 ms a 11,35 ms (aceleracion de 1,55x) sin cambiar la salida respecto a la decodificacion voraz. No se documenta RLHF ni DPO.

## Capacidades

- Reconocimiento de texto impreso en jemer e ingles a nivel de linea.
- Reconstruccion de diseno de documento: el paquete incluye deteccion de bloques, columnas, alineacion, tamanos de fuente, imagenes y sellos.
- Exportacion a Word, HTML, Markdown, JSON y texto plano desde la aplicacion incluida.
- Decodificacion con busqueda por haces (beam search de anchura 3) y decodificacion paralela por bloques.
- Ejecucion en CPU y en local, sin envio de datos a servidores externos.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni modo de pensamiento.
- No dispone de vision general mas alla del texto: no describe imagenes ni responde preguntas visuales.
- Multilingue limitado a jemer e ingles.

## Casos de uso

- Digitalizacion de documentos legales: el modelo alcanza un 5,31 % de CER en fotografias de movil de documentos legales, frente al 41,78 % de Tesseract 5, lo que permite convertir expedientes jemer en texto editable conservando estructura y sellos.
- Digitalizacion de prensa y publicaciones: la aplicacion reconstruye columnas, alineacion y tamanos de fuente, util para archivar diarios jemer en formatos Word o HTML.
- Procesamiento de PDF escaneados en lote: al ejecutarse en CPU y en ONNX, se puede desplegar en servidores sin GPU para pipelines de conversion masiva sin coste de acelerador.
- Extraccion de datos para investigacion linguistica: el reconocimiento por clusters de caracteres jemer facilita la creacion de corpus anotados y estudios de frecuencia de subindices y vocales.
- Digitalizacion in situ con privacidad: al correr en local via Docker, organizaciones que manejan documentos personales pueden procesarlos sin que salgan de su infraestructura.
- Digitalizacion de documentos historicos y manuscritos impresos: el dataset de entrenamiento incluye el corpus Hanuman, lo que ayuda en textos jemer de dominio cultural.
- Integracion en aplicaciones de gestion documental: la salida JSON estructurada permite indexar contenido jemer en sistemas de busqueda o gestores documentales.

## Benchmarks y rendimiento

Tasa de error de caracteres (CER, %) en lineas de texto individuales; menor es mejor. Netra-OCR usa busqueda por haces de anchura 3.

| Modelo | Parametros | KHOB | Documentos legales | Palabras impresas |
|---|---:|---:|---:|---:|
| Tesseract 5 (khm) | no disponible | 5,12 | 41,78 | 20,14 |
| Surya OCR | no disponible | 14,52 | 51,16 | 28,45 |
| Qwen2.5-VL-3B (LoRA en jemer) | 3B | 89,21 | 84,63 | 98,62 |
| DeepSeek-OCR (LoRA en jemer) | 3B | 33,23 | 44,22 | 69,79 |
| Netra-OCR | 19M | 0,96 | 5,31 | 2,95 |

Rendimiento de decodificacion en PyTorch sobre KHOB (325 lineas):

| Decoder | CER | ms por linea | Tokens por paso | Aceleracion |
|---|---:|---:|---:|---:|
| Autorregresivo | 1,17 | 17,60 | 1 | 1,00x |
| Por bloques, 4 propuestos | 1,17 | 11,35 | 2,7 | 1,55x |

Los modelos ONNX del repo cachean las claves y valores del decoder, por lo que ambas decodificaciones corren a velocidad similar en ese formato. El benchmark completo, con tasa de error de palabra y coincidencia exacta, esta en docs/RESULTS.md del repositorio.

## Requisitos de hardware

- Inferencia en CPU: el modelo esta disenado para ejecutarse sin GPU; 19M parametros y un repo de 0,7 GB permiten desplegarlo en cualquier maquina moderna.
- VRAM estimada: no aplica en su modo principal (CPU); en GPU el consumo seria minimo, aunque el autor no publica cifras.
- GPU recomendadas: no disponibles; no son necesarias.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU.
- Opciones de despliegue: ONNX Runtime (formato nativo del repo), imagen Docker ghcr.io/netra-ai-lab/netra-ocr con editor web, paquete PyPI netra-ocr.
- Latencia: 11,35 ms por linea con decodificacion por bloques en PyTorch sobre KHOB; el autor no publica throughput agregado ni cifras para el backend ONNX.
- vLLM, llama.cpp, Ollama y TGI no son aplicables: no es un modelo de lenguaje generativo.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | CER en KHOB | Licencia | Ejecucion |
|---|---|---:|---:|---|---|
| Netra-OCR | 19M | jemer, ingles | 0,96 | mixta (other) | CPU / ONNX |
| Tesseract 5 (khm) | no disponible | jemer | 5,12 | Apache 2.0 | CPU |
| Surya OCR | no disponible | multilingue | 14,52 | GPL-3.0 / comercial segun uso | GPU recomendada |
| DeepSeek-OCR (LoRA) | 3B | multilingue, sin jemer documentado | 33,23 | no disponible en la informacion | GPU |
| Qwen2.5-VL-3B (LoRA) | 3B | multilingue, sin jemer documentado | 89,21 | no disponible en la informacion | GPU |

Netra-OCR obtiene el menor error en los tres conjuntos con dos ordenes de magnitud menos parametros que los modelos de vision-lenguaje. Los baselines se normalizaron de la misma forma y los dos modelos de vision-lenguaje recibieron un ajuste LoRA corto sobre 6.000 lineas del autor. El conjunto de Documentos legales no es publico por contener datos de personas reales.

## Limitaciones y advertencias

- Las fotografias dificiles y las palabras cortas aisladas reducen la precision: 5,31 % y 2,95 % de CER frente al 0,96 % en KHOB.
- El ingles puede presentar pequenos errores de reconocimiento.
- El alcance es el reconocimiento de lineas y la reconstruccion de diseno; no es un modelo de lenguaje ni responde preguntas sobre el contenido.
- Solo cubre jemer e ingles; no hay soporte documentado para otros idiomas.
- El entrenamiento es exclusivamente sintetico (1,3M de lineas), lo que puede introducir un dominio gap con documentos reales no representados en los generadores.
- Licencia mixta: es necesario revisar la seccion de licencia y atribucion del modelo antes de un uso comercial, ya que los datasets subyacentes pueden tener condiciones propias.
- El conjunto de evaluacion de documentos legales no es publico, por lo que su resultado no es reproducible de forma directa.
- Riesgo de alucinacion bajo en comparacion con modelos generativos, pero posible sustitucion de caracteres en clusters jemer complejos.
- Para produccion conviene validar con muestras del dominio real y monitorizar el CER por tipo de documento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Netra-Lab/Netra-OCR
- Repositorio GitHub: https://github.com/netra-ai-lab/Netra-OCR
- Imagen Docker: https://github.com/netra-ai-lab/Netra-OCR/pkgs/container/netra-ocr
- Paquete PyPI: https://pypi.org/project/netra-ocr/
- Benchmark completo: https://github.com/netra-ai-lab/Netra-OCR/blob/master/docs/RESULTS.md
- Dataset KHOB: https://huggingface.co/datasets/Netra-Lab/khob-eval
- Dataset de palabras impresas: https://huggingface.co/datasets/Netra-Lab/khmer-printed-words
- Dataset khmer-document-synthetic-low-res: https://huggingface.co/datasets/Netra-Lab/khmer-document-synthetic-low-res
- Dataset khmer-scene-text-synthetic-contrast: https://huggingface.co/datasets/Netra-Lab/khmer-scene-text-synthetic-contrast
- Dataset KhmerSynthetic1M: https://huggingface.co/datasets/SoyVitou/KhmerSynthetic1M
- Dataset khmer-hanuman-100k: https://huggingface.co/datasets/seanghay/khmer-hanuman-100k
- Paper de decodificacion paralela por bloques: https://arxiv.org/abs/1811.03115
