# nexus-syntegra/Muse-Glimmer-1.5-30B-DoomQuant-INT4-W4A16

## Resumen

Muse Glimmer 1.5 30B DoomQuant INT4-W4A16 es una version cuantizada a 4 bits en formato W4A16 (pesos INT4, activaciones en FP16) del modelo multimodal Muse Glimmer 1.5 30B, desarrollado originalmente por meta-models y cuantizado por nexus-syntegra dentro de su familia de compresiones DoomQuant. El modelo resuelve el problema de servir un modelo de 29.776 millones de parametros con capacidades de imagen y texto en hardware NVIDIA de consumo o semipro (RTX 30 series en adelante), reduciendo el peso en disco de 59,55 GB a 20,20 GB, un 66 % menos.

La cuantizacion emplea el formato `compressed-tensors` y esta pensada exclusivamente para vLLM, biblioteca en la que se carga sin conversion previa. Segun la model card, al comparar la siguiente palabra generada frente al modelo original, la version W4A16 coincide en el 93,9 % de los casos (es decir, cambia 6,1 de cada 100 palabras), con una metrica de deriva de 39,7 frente al 0 del original. Existe una variante alternativa, NVFP4A16, algo mayor (21,44 GB) pero con menos deriva (24,8).

La relevancia actual del modelo radica en que mantiene la ventana de contexto de 1.048.576 tokens del original pese a la compresion, y conserva intacta la parte del modelo que procesa imagenes, lo que lo hace adecuado para despliegues de image-text-to-text de largo contexto sobre GPU asequibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base se etiqueta como `muse_glimmer`, sin detalle de arquitectura interna) |
| Parametros totales | 29 776 626 688 |
| Parametros activos | no disponible |
| Longitud de contexto | 1 048 576 tokens |
| Tipos de cuantizacion | INT4 W4A16 (pesos de 4 bits con activaciones de 16 bits), media de 4,70 bits por parametro |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors con `compressed-tensors`, para vLLM (kernel `mixed_precision: humming`) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Muse Glimmer 1.5 30B en la informacion proporcionada: la model card solo indica el tag `muse_glimmer`, la naturaleza image-text-to-text y el numero exacto de parametros (29 776 626 688). Tampoco se detallan los datos de entrenamiento, el volumen de tokens, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

La innovacion destacable de esta version reside en el proceso de cuantizacion de DoomQuant, que segun el autor prioriza la calidad sobre el tamano y se adapta al modelo y al runtime concretos (vLLM). El resultado mantiene un promedio de 4,70 bits por parametro con pesos INT4 y activaciones en 16 bits, y se valido sobre 266 799 tokens de texto que no participaron en el proceso de compresion. El autor afirma que esta version queda mas cerca del original que tres versiones estandar de igual o menor tamano, si bien no se aportan los identificadores de esas versiones comparadas.

## Capacidades

- Generacion de texto conversacional (pipeline `image-text-to-text`).
- Procesamiento de imagenes: el componente visual del modelo se incluye sin cambios en el repositorio, aunque el autor solo lo ha probado con texto.
- Ventana de contexto de 1 048 576 tokens, apta para documentos muy extensos.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo pensamiento, audio): no disponibles.

## Casos de uso

- Analisis de documentos extensos: con 1 048 576 tokens de contexto, el modelo puede ingerir informes, libros o expedientes completos en una sola peticion sin troceado, algo especialmente util en entornos legales o de auditoria donde la coherencia entre secciones es critica.
- Procesamiento de imagenes y texto combinados: al conservar el componente visual, permite resumir o describir imagenes acompanadas de texto largo en pipelines de documentacion tecnica o accesibilidad.
- Servicio conversacional a escala en vLLM: al pesar 20,20 GB puede servirse en GPUs RTX 30 series o superiores con batching continuo de vLLM, lo que reduce coste por peticion frente al original de 59,55 GB.
- Asistente de escritura y resumen sobre corpus propios: su coincidencia del 93,9 % con el original en la siguiente palabra lo hace util para tareas de generacion donde no se requiere salida identica al modelo completo.
- Prototipado local de aplicaciones multimodal: desarrolladores con una sola GPU de consumo pueden probar flujos image-text-to-text sin alquilar hardware de datacenter.
- Evaluacion de cuantizaciones en investigacion: la metrica de deriva publicada (39,7 en W4A16 frente a 24,8 en NVFP4A16) sirve como referencia para estudiar el compromiso entre tamano y fidelidad en cuantizacion de modelos de ~30B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta metricas internas de fidelidad frente al original:

| Metrica | W4A16 | NVFP4A16 | Original |
|---|---|---|---|
| Descarga | 20,20 GB | 21,44 GB | 59,55 GB |
| Coincidencia con la siguiente palabra del original | 93,9 % | 95,3 % | 100 % |
| Palabras cambiadas de cada 100 | 6,1 | 4,7 | 0 |
| Deriva (menor es mejor) | 39,7 | 24,8 | 0 |
| Bits medios por parametro | 4,70 | no disponible | 16 |
| Contexto (tokens) | 1 048 576 | 1 048 576 | 1 048 576 |

La medicion se realizo sobre 266 799 tokens de texto no visto durante la cuantizacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no se indica en la informacion proporcionada; el repositorio ocupa 20,2 GB, por lo que al menos ese peso debe alojarse en memoria, mas las activaciones en FP16 y la cache KV.
- GPU recomendadas: el autor indica que funciona en NVIDIA RTX 30 series y posteriores; la variante NVFP4A16 esta indicada para RTX 50 series y B200.
- Cabe en GPU de consumo: si, en RTX 30 series o superiores segun el autor.
- Opciones de despliegue: unicamente vLLM, con una build concreta (0.36.0rc1.dev475+g83481a0be), instalada con el extra-index indicado en la model card. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B DoomQuant INT4-W4A16 (este) | 29,78 B | 1 048 576 | 20,20 GB | apache-2.0 | Hugging Face |
| Muse Glimmer 1.5 30B DoomQuant NVFP4A16 | 29,78 B | 1 048 576 | 21,44 GB | apache-2.0 | Hugging Face |
| Muse Glimmer 1.5 30B original | 29,78 B | 1 048 576 | 59,55 GB | apache-2.0 | Hugging Face |
| Tres versiones cuantizadas estandar | no disponible | no disponible | no disponible | no disponible | mencionadas sin identificar por el autor |

No se han identificado en la informacion proporcionada otros modelos de la misma categoria y tamano con los que comparar.

## Limitaciones y advertencias

- No se ha validado la parte visual con imagenes: el autor solo probo la inferencia con texto, por lo que el comportamiento image-text-to-text es una incognita.
- Requiere una version de vLLM posterior a la ultima publicada (0.36.0) instalada desde un indice de wheels concreto, y el parametro `--kernel-config '{"linear_backend_per_quant": {"mixed_precision": "humming"}}'`; no funciona con versiones estandar.
- Sin resultados de benchmarks publicos por lo que se desconoce el rendimiento en razonamiento, codigo o matematicas.
- Idiomas soportados no declarados; no hay evidencia de calidad multilingue concreta.
- La fidelidad del 93,9 % en la siguiente palabra implica que aproximadamente 6 de cada 100 elecciones lexicas difieren del original, lo que puede acumular errores en generaciones largas.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada; al ser una cuantizacion no puede descartarse un incremento frente al original.
- Sesgos: no disponibles.
- Licencia apache-2.0, permisiva para uso comercial con atribucion, pero sujeta a las condiciones del modelo base meta-models/Muse-Glimmer-1.5-30B, que no se detallan aqui.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, lo que indica nula validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/nexus-syntegra/Muse-Glimmer-1.5-30B-DoomQuant-INT4-W4A16
- Variante NVFP4A16: https://huggingface.co/nexus-syntegra/Muse-Glimmer-1.5-30B-DoomQuant-NVFP4A16
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Indice de wheels de vLLM usado en la instalacion: https://wheels.vllm.ai/83481a0be75d53661dd3400079590c0e904c41dc
