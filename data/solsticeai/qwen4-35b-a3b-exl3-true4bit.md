# SolsticeAI/Qwen4-35B-A3B-EXL3-True4bit

## Resumen

Qwen4-35B-A3B-EXL3-True4bit es una cuantización EXL3 de 4 bits del modelo Qwen4-35B-A3B, desarrollado por el equipo Qwen y cuantizado por SolsticeAI. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parámetros nominales y aproximadamente 3.000 millones de parámetros activos por token, orientado a tareas multimodales de imagen a texto y conversación. Esta versión emplea la librería exllamav3 (v1.7.0) y comprime tanto las capas como la tabla de n-gramas del modelo a 4 bits, logrando un tamaño en disco de 31,2 GB frente a los 41,4 GB de la variante con tabla de 8 bits.

La particularidad de esta build es que sustituye la tabla de n-gramas de 8 bits (K8) por una de 4 bits (K4), reduciendo el peso del repositorio en 10,24 GB con un coste mínimo de calidad medido en WikiText-2: la perplejidad pasa de 7,5126 a 7,5103 (idéntica dentro del error) y la divergencia KL frente a BF16 sube de 0,0399 a 0,0423. El resultado es un modelo de 4,38 bits por peso efectivos que cabe en GPUs de consumo alto y mantiene la licencia Apache 2.0 del modelo original.

Es relevante para desarrolladores que necesitan desplegar un MoE multimodal de gran tamaño en hardware limitado sin renunciar a la licencia permisiva ni al soporte de servidores compatibles con OpenAI como TabbyAPI. No obstante, la model card solo aporta métricas de perplejidad y divergencia; no hay benchmarks de código, razonamiento o visión publicados para esta cuantización concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), multimodal imagen-texto |
| Parametros totales | 56,82 B (según recuento del modelo fuente citado en la model card); 10,27 B reportados en safetensors del repo |
| Parametros activos | Aproximadamente 3 B (según denominación A3B del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3 4,0 bpw con tabla de n-gramas K4 (4 bits); variante K8 disponible por separado |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (EXL3), compatible con exllamav3 y TabbyAPI |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con aproximadamente 35.000 millones de parámetros nominales y unos 3.000 millones activos por token, diseñado para entrada multimodal de imagen y texto. La model card de esta cuantización no detalla la composición del dataset de entrenamiento, el número de tokens vistos, ni si hubo fases de RLHF o DPO; esa información correspondería a la model card del modelo original de Qwen, que no se incluye en la información proporcionada.

La innovación técnica de esta build es la cuantización EXL3 realizada con exllamav3 v1.7.0 mediante `convert.py -b 4.0 -hq`, que produce capas a 4,52 bits por peso y una tabla de n-gramas a 4,13 bits por entrada (4 bits más escalas). La tabla K4 se generó con la misma ruta que usa `convert.py -ngb 4`, mediante un wrapper (`ngram_table_convertpath.py`) que corrige la suposición de filas de 160 anchos del script original, ya que Qwen4 usa filas de 128. El formato almacena un único ancho de bits por tabla, por lo que no es posible mezclar anchos de bigramas y trigramas. La build K8 de referencia reproduce exactamente la perplejidad publicada del repositorio de 4,0 bpw, y la tabla K8 reconstruida es byte a byte idéntica a la publicada (sha256 `6250caaf...`).

## Capacidades

- Generación de texto conversacional multi-turno, con soporte de plantilla de chat propia del modelo Qwen4.
- Procesamiento de imagen a texto (pipeline image-text-to-text): descripción, respuesta a preguntas visuales y conversación sobre imágenes.
- Razonamiento de varios pasos y modo de pensamiento (etiquetas think) heredado del modelo base, aunque no verificado en esta cuantización.
- Generación de código y matemáticas, presumiblemente a partir de las capacidades del modelo base, sin benchmarks publicados para esta build.
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling y function calling: no confirmado explícitamente en la model card; dependerá de las capacidades del modelo base.
- Compatibilidad con servidores OpenAI-compatible mediante TabbyAPI y con el script `examples/chat.py` de exllamav3.

## Casos de uso

- Asistente conversacional multimodal en local: el modelo puede gestionar diálogos multi-turno con imágenes adjuntas, adecuado para prototipos de atención al cliente o asistencia técnica donde se envían capturas de pantalla o fotos de producto.
- Análisis de documentos escaneados: extracción de información de facturas, formularios o recibos a partir de imágenes, aprovechando el pipeline image-text-to-text y el tamaño contenido de la cuantización para despliegue en una sola GPU.
- Generación de código asistida en entornos con requisitos de privacidad: al ejecutarse en local con exllamav3, permite autocompletado y explicación de código sin enviar datos a servicios externos.
- Servidor de inferencia compatible con OpenAI: desplegado con TabbyAPI, puede servir como backend para herramientas que ya consumen la API de OpenAI, facilitando la migración sin cambiar el código cliente.
- Investigación en cuantización: la build incluye scripts de reproducción, logs de perplejidad y comprobaciones de integridad (checksums), lo que la hace útil para estudiar el impacto de la tabla de n-gramas en la calidad del modelo.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir el equilibrio entre tamaño en disco y calidad (K4 frente a K8) en modelos MoE multimodales, con métricas reproducibles de PPL y KLD.
- Despliegue en estaciones de trabajo con GPU de consumo: con 31,2 GB de pesos, puede cargarse en GPUs de 48 GB o en configuraciones multi-GPU de 24 GB, habilitando asistentes multimodales en entornos sin clúster.

## Benchmarks y rendimiento

| Metrica | EXL3 4.0 bpw + K4 (este repo) | EXL3 4.0 bpw + K8 |
|---|---|---|
| Tamano del repo | 31,19 GB | 41,43 GB |
| WikiText-2 PPL | 7,5103 ± 0,05275 | 7,5126 ± 0,05282 |
| KLD vs BF16 | 0,0423 | 0,0399 |
| Top-1 vs BF16 | 0,9174 | 0,9195 |
| Bits por peso (global) | 4,38 | 5,82 |

No se han publicado resultados de benchmarks de código, razonamiento, matemáticas o visión en la información disponible. La propia model card advierte que las cifras son solo de WikiText-2 (`eval/ppl.py`; `eval/model_diff.py` con sus valores por defecto, 100 filas × 2048 tokens) y que la calidad en código y razonamiento no se ha evaluado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 31,2 GB solo para los pesos, más overhead de contexto y caché KV; se recomienda al menos 32-34 GB de VRAM efectiva para contextos cortos.
- GPU recomendadas: A100 40 GB, H100 80 GB, RTX A6000 48 GB, L40S 48 GB; en GPUs de 24 GB (RTX 4090, RTX 3090) no cabe en una sola unidad y requeriría reparto multi-GPU o reducción adicional de contexto.
- Cabe en GPU de consumo: solo en modelos con 48 GB o más (RTX 6000 Ada, A6000); no en RTX 4090 de 24 GB de forma holgada.
- Opciones de despliegue: exllamav3 (script `examples/chat.py` con `-mode qwen4`), TabbyAPI como servidor OpenAI-compatible. No es compatible con llama.cpp, Ollama ni vLLM, ya que el formato EXL3 es específico de exllamav3.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-True4bit (este) | 35 B nominales / ~3 B activos | No disponible | EXL3 safetensors | Apache 2.0 | 31,2 GB, PPL WikiText-2 7,5103 |
| Qwen4-35B-A3B-EXL3-4.0bpw | 35 B nominales / ~3 B activos | No disponible | EXL3 safetensors | Apache 2.0 | 41,4 GB, PPL 7,5126, tabla K8 |
| Qwen4-35B-A3B (BF16 original) | 35 B nominales / ~3 B activos | No disponible | Safetensors BF16 | Apache 2.0 | Referencia de calidad, sin cuantizar |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada, por lo que la comparación se limita a las variantes de cuantización del mismo modelo base.

## Limitaciones y advertencias

- La evaluación de calidad se limita a WikiText-2 (perplejidad y divergencia KL); no hay benchmarks de código, razonamiento, matemáticas ni visión, por lo que el rendimiento real en tareas complejas es incierto.
- La tabla de n-gramas K4 introduce un incremento de KLD frente a BF16 de 0,0423 frente a 0,0399 de la variante K8; la degradación es pequeña pero medible y podría acumularse en tareas sensibles.
- El formato EXL3 solo es compatible con exllamav3 y TabbyAPI; no funciona con llama.cpp, Ollama, vLLM ni TGI, lo que limita las opciones de despliegue.
- Los archivos de tokenizer y processor requieren `trust_remote_code`, lo que implica ejecutar código del repositorio y debe evaluarse en entornos de producción.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgos de alucinación específicos de esta cuantización; habría que consultar la model card del modelo base Qwen4-35B-A3B.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base y de las dependencias (exllamav3) antes de desplegar en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso ni validación independiente.
- El recuento de parámetros reportado en safetensors (10,27 B) difiere del recuento del modelo fuente citado en la model card (56,82 B), probablemente por la compresión de la tabla de n-gramas y el formato EXL3; conviene tenerlo en cuenta al planificar el hardware.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-EXL3-True4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 4.0 bpw con tabla K8: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-EXL3-4.0bpw
- Repositorio con todas las anchuras EXL3 y tablas: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-EXL3
- Tablas de n-gramas: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-EXL3/tree/main/ngram-tables
- exllamav3 (GitHub): https://github.com/turboderp-org/exllamav3
- X de SolsticeAI: https://x.com/TheSolsticeAI
- Discord de SolsticeAI: https://discord.gg/rhE9zdKyE4
- GitHub de Solstice-Labs: https://github.com/Solstice-Labs
- Sitio web de SolsticeAI: https://solsticeai.ml
