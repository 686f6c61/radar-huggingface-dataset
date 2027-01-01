# SLT-AI/SLT-MICRO-VLM-GGUF

## Resumen

SLT-MICRO-VLM-GGUF es la version cuantizada en formato GGUF del modelo SLT-MICRO-VLM de SLT-AI, un modelo de lenguaje y vision (VLM) de arquitectura tipo LLaVA entrenado integramente desde cero. El modelo base cuenta con unos 18,36 millones de parametros de pesos completos segun los metadatos del Hub (la model card menciona 22,26 millones), lo que lo situa en la categoria de modelos ultraligeros capaces de ejecutarse en CPU.

El repositorio proporciona los pesos del modelo de lenguaje en GGUF junto con el proyector de vision (`mmproj`) necesario para el procesamiento multimodal en `llama.cpp`. Su proposito es ofrecer capacidades de descripcion de imagenes y conversacion multimodal en entornos con recursos muy limitados, sin necesidad de GPU.

Es relevante por su enfoque "from-scratch" (entrenamiento completo sin partir de un modelo preentrenado) en un formato estandar LLaVA, lo que lo convierte en un caso de estudio para quienes investigan VLM de bajo coste computacional y despliegue en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM tipo LLaVA (proyector de vision + modelo de lenguaje transformer) |
| Parametros totales | ~18,36 M (metadatos del Hub); la model card indica 22,26 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (se menciona Q8_0 para el LLM y F16 para el mmproj) |
| Idiomas soportados | ingles, ruso |
| Licencia | no disponible |
| Formato de pesos | GGUF + mmproj (GGUF) |

## Arquitectura y entrenamiento

El modelo sigue el formato estandar LLaVA, que combina un codificador de vision con un proyector multimodal y un modelo de lenguaje. Segun la model card, esta entrenado al 100 % desde cero ("from-scratch"), sin partir de un checkpoint preentrenado, y cuenta con 22,26 millones de parametros en el modelo base (frente a los 18,36 M indicados en los metadatos de pesos del Hub).

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas adicionales. La model card indica que la version v1 produce leyendas en ingles y presenta un sesgo fuerte hacia Flickr30k (por ejemplo, patrones del tipo "A man in a [color] shirt..."). Se recomienda consultar la model card del modelo base para los detalles completos de evaluacion.

## Capacidades

- Descripcion de imagenes y generacion de leyendas (en ingles, con sesgo hacia el estilo de Flickr30k).
- Conversacion multimodal: la etiqueta "conversational" y el pipeline de tipo vision-language indican soporte de dialogos con imagenes.
- Procesamiento multimodal integrado via `mmproj` y `llama-mtmd-cli`.
- Multilingue limitado a ingles y ruso (segun las etiquetas del modelo).
- No se ha documentado soporte de tool calling, function calling, agentes, razonamiento multi-paso, codigo, matematicas o audio en la informacion disponible.
- Inferencia rapida en CPU: ~10,7 tok/s en PyTorch CPU sin cuantizar, y mas rapida aun en GGUF segun la model card.

## Casos de uso

- Generacion de leyendas de imagenes en CPU: el modelo puede describir fotos y generar texto en ingles en equipos sin GPU usando `llama-mtmd-cli`, gracias a su tamano de decenas de millones de parametros.
- Prototipado de pipelines multimodales ligeros: util para validar integraciones de vision-lenguaje con `llama.cpp` antes de escalar a modelos mayores.
- Investigacion y docencia sobre VLM from-scratch: por su entrenamiento integro desde cero y su formato LLaVA estandar, sirve como referencia didactica y experimental de bajo coste.
- Procesamiento en dispositivos con recursos muy limitados: con un modelo de ~18-22 M de parametros, cabe en entornos embebidos y de CPU.
- Clasificacion o etiquetado asistido de imagenes simples: generar descripciones breves que se usen como entrada a otros sistemas.
- Benchmarking y estudio de sesgos: el sesgo documentado hacia Flickr30k lo convierte en un caso practico para analizar comportamiento y sesgos en VLM pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de rendimiento documentada es la velocidad de inferencia en CPU (~10,7 tok/s en PyTorch CPU sin cuantizar).

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo es lo bastante pequeno para ejecutarse en CPU; el requisito de VRAM no esta documentado.
- GPU recomendadas: no disponible; no requiere GPU necesariamente.
- Cabe en GPU consumer: si, con cualquier GPU modesta, dado el reducido numero de parametros.
- Opciones de despliegue: `llama.cpp` mediante `llama-mtmd-cli` con el GGUF del LLM y el `mmproj`; etiqueta `endpoints_compatible`.
- Latencia y throughput estimados: ~10,7 tok/s en CPU con PyTorch sin cuantizar; mas rapido en GGUF segun la model card.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. La comparativa se limita a la posicion del modelo como VLM minimalista from-scratch entrenado para CPU.

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| SLT-MICRO-VLM-GGUF | ~18,36 M / 22,26 M | no disponible | no disponible | disponible |
| Otros VLM comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgo fuerte hacia Flickr30k: la version v1 tiende a producir leyendas con patrones repetitivos del tipo "A man in a [color] shirt...".
- Las leyendas de salida estan en ingles, no en castellano; el soporte de idiomas se limita a ingles y ruso.
- Riesgo de alucinacion: no se ha evaluado su comportamiento en este aspecto en la informacion disponible.
- Licencia no especificada en el Hub: advertencia para uso comercial, ya que no se puede verificar la permisividad de la licencia.
- Longitud de contexto desconocida, lo que limita la planificacion de tareas de dialogo o texto extenso.
- Capacidades de razonamiento, codigo y matematicas no documentadas.
- Al estar entrenado desde cero con un volumen de parametros muy reducido, su calidad general sera inferior a la de VLM comerciales o de mayor tamano; validar antes de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/SLT-AI/SLT-MICRO-VLM-GGUF
- Modelo base: https://huggingface.co/SLT-AI/SLT-MICRO-VLM
