# scottlowry/Ornith-1.5-9B-oQ4e-mtp

## Resumen

Ornith-1.5-9B-oQ4e-mtp es una cuantizacion mixta del modelo base ornith-ai/Ornith-1.5-9B, publicada por el usuario scottlowry. No se trata de un modelo entrenado desde cero, sino de una version comprimida del checkpoint original, generada con la herramienta oQ de oMLX (version v0.7.4.dev1) y empaquetada en formato MLX para su ejecucion en hardware Apple Silicon. El checkpoint resultante ocupa 6,5 GB y contiene 9.653.104.368 parametros logicos distribuidos en el modelo de lenguaje, un modulo de vision y una cabeza MTP (multi-token prediction).

La relevancia de esta publicacion es practica: permite ejecutar un modelo de casi 10.000 millones de parametros con vision y decodificacion especulativa en equipos con memoria unificada de gama alta, manteniendo una media efectiva de 5,390 bits por peso. La cuantizacion no es uniforme: la mayor parte de los pesos (66,15%) se almacena en 4 bits, un 27,02% en 5 bits y un 5,08% permanece en BF16, lo que sugiere una asignacion selectiva de precision segun la sensibilidad de cada tensor.

La arquitectura declarada en las etiquetas es qwen3_5, lo que indica una familia transformer derivada de Qwen 3.5, aunque la model card no detalla la configuracion interna. El modelo base incorpora vision, lo que amplia su aplicabilidad a tareas multimodales. La informacion disponible es limitada: no hay datos de entrenamiento, benchmarks, licencia ni idiomas declarados, por lo que esta ficha se limita a lo verificable en los metadatos y la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiqueta qwen3_5), con modulo de vision y cabeza MTP |
| Parametros totales | 9.653.104.368 (9,653B) |
| Parametros activos | no disponible (no se declara que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 4/5/6/8 bits con grupo 64 y BF16; media efectiva 5,390 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria mlx) |
| Tamano del repo | 6,5 GB (6,057 GiB de pesos) |
| Modelo base | ornith-ai/Ornith-1.5-9B |
| Desglose de pesos | LM 8,954B; vision 0,456B; cabeza MTP 0,243B |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura transformer etiquetada como qwen3_5, lo que lo situa en la estirpe de Qwen 3.5. La model card no especifica numero de capas, dimension oculta, atencion (completa o hibrida), ni composicion del dataset de entrenamiento. Tampoco hay informacion sobre si se aplicaron tecnicas de alineacion como RLHF o DPO.

La innovacion destacable de este checkpoint es la cabeza MTP (multi-token prediction), que ocupa 0,243B parametros y 0,176 GiB de almacenamiento. Esta cabeza permite predecir varios tokens por paso, una tecnica asociada a decodificacion especulativa que puede aumentar el throughput de generacion. Ademas, el modulo de vision (0,456B) confirma que el modelo base es multimodal. La cuantizacion mixta de oQ asigna 4 bits al grueso de los pesos, 5 bits a una fraccion relevante y conserva en BF16 los tensores mas sensibles, un esquema habitual para preservar calidad en capas criticas.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Ornith-1.5-9B.
- Procesamiento de imagenes: el checkpoint incluye un modulo de vision de 0,456B parametros.
- Decodificacion multi-token mediante la cabeza MTP, orientada a acelerar la inferencia.
- Ejecucion nativa en MLX, optimizada para Apple Silicon.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac con memoria unificada: el checkpoint de 6,5 GB cabe en equipos con 16 GB o mas de RAM unificada, permitiendo ejecutar un modelo de 9,6B con vision sin GPU dedicada.
- Asistentes multimodales de escritorio: el modulo de vision permite describir imagenes, extraer texto de capturas o responder preguntas sobre documentos escaneados en flujos locales.
- Generacion de texto acelerada: la cabeza MTP habilita decodificacion especulativa, util en aplicaciones interactivas donde la latencia por token es critica.
- Prototipado de agentes en entornos Apple: al ejecutarse con MLX, se integra en pipelines de desarrollo para macOS sin depender de servicios en la nube.
- Procesamiento por lotes en estaciones de trabajo: el reducido peso del checkpoint permite cargar varias instancias o mantener el modelo residente en memoria junto a otras herramientas.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para medir la perdida de calidad de oQ frente al modelo base en BF16, dado el desglose detallado de bits por componente.
- Investigacion sobre decodificacion especulativa: la separacion explicita de la cabeza MTP facilita experimentos sobre multi-token prediction en hardware consumer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM unificada estimada: aproximadamente 6,5 GB solo para los pesos; con overhead de ejecucion (KV cache, buffers), se recomienda un minimo de 12-16 GB de memoria unificada.
- Hardware objetivo: Apple Silicon (M1 Pro/Max, M2 Pro/Max/Ultra, M3 Pro/Max/Ultra, M4 Pro/Max) por el formato MLX.
- GPU dedicadas: no aplicable de forma nativa; el formato MLX no esta pensado para CUDA.
- Cabe en consumer: si, en Mac con 16 GB o mas de memoria unificada.
- Opciones de despliegue: MLX y oMLX; no se declara compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la presencia de la cabeza MTP sugiere mejoras en velocidad de generacion, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Formato | Licencia |
|---|---|---|---|---|---|
| Ornith-1.5-9B-oQ4e-mtp | 9,653B | no disponible | Si | MLX safetensors | no disponible |
| ornith-ai/Ornith-1.5-9B (base) | 9,653B | no disponible | Si | safetensors | no disponible |
| Alternativas de ~9B en MLX | no disponible | no disponible | no disponible | MLX | no disponible |

No se dispone de datos de rendimiento ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia no esta declarada, por lo que no se puede confirmar el uso comercial; es imprescindible verificar la licencia del modelo base ornith-ai/Ornith-1.5-9B antes de desplegarlo.
- La cuantizacion a 4-5 bits puede introducir degradacion en tareas sensibles a precision, como matematicas o generacion de codigo; no hay benchmarks que cuantifiquen esa perdida.
- El checkpoint esta atado a MLX: no es portable a CUDA ni a frameworks de servidor convencionales sin reconversion.
- No se declaran idiomas soportados; el rendimiento en castellano es incierto.
- No hay informacion sobre sesgos, alineacion ni riesgo de alucinacion del modelo base.
- La model card advierte de que la version actual se recuantizo el 2026-11-11; copias anteriores pueden diferir.
- El autor es un tercero, no el desarrollador original; la trazabilidad y el soporte son limitados.

## Enlaces

- Hugging Face: https://huggingface.co/scottlowry/Ornith-1.5-9B-oQ4e-mtp
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Herramienta oQ / oMLX: https://github.com/jundot/omlx
