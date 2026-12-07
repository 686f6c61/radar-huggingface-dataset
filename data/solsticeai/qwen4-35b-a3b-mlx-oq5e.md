# SolsticeAI/Qwen4-35B-A3B-MLX-oQ5e

## Resumen

Qwen4-35B-A3B-MLX-oQ5e es una cuantizacion de precision mixta en formato MLX del modelo multimodal Qwen4-35B-A3B, desarrollado originalmente por el equipo Qwen y cuantizado por SolsticeAI. Se trata de un modelo de arquitectura MoE (mixture of experts) con capacidades de vision y texto, disenado para tareas de image-text-to-text, es decir, generacion de texto condicionada por imagenes y prompts textuales. La cuantizacion oQ5e aplica una asignacion de bits por capa basada en sensibilidad medida, con un peso efectivo de aproximadamente 5 bits, lo que reduce el tamano de los pesos a 41,86 GB frente a los ~113 GB que ocuparian los pesos en BF16.

El interes de esta ficha radica en que se trata de una cuantizacion orientada al ecosistema Apple Silicon (MLX), aunque el proceso de construccion se realizo en Linux con GPUs NVIDIA mediante un port del kernel de refinamiento a CUDA. El modelo base declara 56.823.261.843 parametros totales en safetensors, lo que sugiere que la denominacion "35B-A3B" hace referencia a parametros activos (unos 3B) sobre un total mayor, coherente con una arquitectura MoE. La licencia Apache-2.0 facilita su uso comercial.

La relevancia actual es doble: por un lado, permite ejecutar un modelo multimodal de gran tamano en hardware de consumo Apple con un peso manejable; por otro, mantiene la cabeza MTP (multi-token prediction) del modelo base, lo que habilita decodificacion especulativa y mejora el throughput en inferencia. No obstante, no se han publicado resultados de benchmarks de calidad de generacion para esta cuantizacion concreta, por lo que su evaluacion practica queda pendiente de validacion por parte del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe), con cabeza MTP preservada |
| Parametros totales | 56.823.261.843 |
| Parametros activos | no disponible (la denominacion A3B sugiere ~3B activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ5e (precision mixta oQ, ~5 bits, imatrix-weighted) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 9 shards, 3260 tensores |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) con capacidades multimodales, procesando entradas de imagen y texto para generar texto (pipeline image-text-to-text). La cuantizacion aqui presentada no modifica la topologia del modelo, sino que reduce la precision de los pesos mediante el esquema oQ de oMLX. Este esquema asigna bits por capa segun la sensibilidad medida, aplica redondeo ponderado por imatrix, reajuste de escalas por minimos cuadrados ponderados y refinamiento de codigo mediante informacion Hessiana. La tabla de n-gramas se cuantiza con su propia politica (minimo 4 bits) y la cabeza MTP se conserva intacta (`preserve_mtp`).

El proceso de construccion se realizo sobre pesos BF16 reales con calibracion en streaming (128 muestras x 512 tokens, adaptativo hasta 1024), usando oMLX main en el commit `4fb81c92`, que incluye las correcciones para Qwen4 posteriores a la version v0.8.5. El kernel de refinamiento, originalmente solo disponible como kernel Metal de Apple, se porto 1:1 a `mx.fast.cuda_kernel` y se verifico byte a byte contra una implementacion de referencia antes de construir los pesos. El informe de imatrix esta disponible en el repositorio. No se detalla la composicion del dataset de entrenamiento original ni si hubo RLHF/DPO, por lo que esos datos no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto y respuesta a prompts multimodales (image-text-to-text).
- Procesamiento de vision: el modelo acepta imagenes junto con texto, segun el pipeline declarado y la libreria mlx-vlm.
- Razonamiento multi-step y decodificacion especulativa gracias a la cabeza MTP preservada.
- Soporte multilingue limitado a ingles y chino (en, zh) segun la model card.
- Compatibilidad con tool calling / function calling: no confirmado en la informacion disponible.
- Capacidades de agente: no confirmadas explicitamente; la preservacion de MTP sugiere soporte para generacion acelerada, no necesariamente para agentes.
- Capacidades de audio: no disponibles.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente multimodal en local para Apple Silicon: el modelo puede cargarse en LM Studio o mediante `mlx_vlm.load()` y responder a consultas sobre imagenes (por ejemplo, descripcion de capturas o extraccion de datos de graficos) sin depender de la nube, gracias al formato MLX y al peso de 41,86 GB.
- Analisis de documentos escaneados: al combinar vision y texto, puede extraer informacion de facturas o formularios en ingles o chino, integrándose en un pipeline de digitalizacion con contexto conversacional.
- Prototipado de aplicaciones image-text-to-text: desarrolladores que necesiten validar un producto multimodal pueden usar esta cuantizacion para iterar rapidamente en un Mac con memoria unificada suficiente, sin necesidad de GPUs dedicadas.
- Generacion de codigo asistida con contexto visual: el modelo puede recibir capturas de pantalla de errores o diagramas y generar fragmentos de codigo o explicaciones, aprovechando la cabeza MTP para reducir latencia.
- Investigacion en cuantizacion: el repositorio incluye scripts de reproduccion, logs y el informe de imatrix, lo que lo convierte en un caso de estudio para comparar el esquema oQ5e frente a otras precisiones (oQ4e, GGUF) en tareas multimodales.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse localmente y bajo licencia Apache-2.0, puede integrarse en flujos donde los datos no pueden salir del dispositivo, como analisis de imagenes medicas o industriales en ingles o chino.
- Evaluacion comparativa de cuantizaciones: util para medir el impacto de la precision mixta en la calidad de respuesta frente al modelo base BF16, usando el smoke test incluido (France → Paris, Fibonacci) como verificacion minima.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no hay resultados de benchmarks de calidad de generacion para esta cuantizacion; solo se reporta una comprobacion de completitud (CHECK_OK) y un smoke test cualitativo (France → Paris; fragmento de Fibonacci correcto).

## Requisitos de hardware

- VRAM/memoria estimada: los pesos ocupan 41,86 GB, por lo que se necesita al menos esa cantidad de memoria unificada o VRAM, mas overhead de activaciones y contexto (tipicamente 2-6 GB adicionales segun longitud de contexto).
- GPU recomendadas: Apple Silicon con memoria unificada de 64 GB o superior (M2 Max, M2 Ultra, M3 Max, M4 Max/Ultra). El formato MLX esta pensado para estos chips.
- GPU NVIDIA: aunque la cuantizacion se construyo en NVIDIA, el runtime de inferencia MLX esta orientado a Apple; para NVIDIA se recomienda usar la version GGUF del mismo autor.
- Cabe en GPU de consumo: en Apple Silicon de 64 GB o mas, si; en GPUs NVIDIA consumer (RTX 4090 con 24 GB) no cabe en MLX; seria necesario recurrir a la variante GGUF con cuantizacion inferior.
- Opciones de despliegue: oMLX, mlx-vlm, LM Studio (carga directa desde el repo), y herramientas compatibles con MLX. Para llama.cpp/Ollama se debe usar el repo GGUF del mismo autor.
- Latencia y throughput: no disponibles. La preservacion de MTP sugiere mejora en decodificacion especulativa, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MLX-oQ5e (este) | 56,8B | no disponible | MLX safetensors (~5 bits) | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B (base) | 56,8B | no disponible | safetensors BF16 | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-GGUF (SolsticeAI) | 56,8B | no disponible | GGUF | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-MLX (multi-quant) | 56,8B | no disponible | MLX (varias precisiones) | Apache-2.0 | Hugging Face |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de datos de benchmarks ni de especificaciones de contexto para contrastar con alternativas de otros fabricantes. No disponible para modelos comparables de terceros.

## Limitaciones y advertencias

- Idiomas: solo ingles y chino declarados; el rendimiento en castellano no esta garantizado y probablemente sea inferior.
- Sin benchmarks de calidad: no hay evidencia publicada de que la cuantizacion oQ5e preserve la calidad del modelo base en tareas complejas; el smoke test es minimo.
- Riesgo de alucinacion: inherente a los modelos generativos; no se ha evaluado especificamente en esta cuantizacion.
- Sesgos: no documentados en la informacion proporcionada; se heredan los del modelo base Qwen4.
- Dependencia de `trust_remote_code`: el tokenizer requiere ejecutar codigo del repositorio, lo que implica un riesgo de seguridad si no se audita.
- Runtime restringido: requiere soporte de oMLX para Qwen4; no funciona en llama.cpp ni en la mayoria de frameworks genericos sin conversion.
- Contexto: la longitud de contexto no esta especificada, lo que impide planificar despliegues con ventanas largas.
- Uso comercial: permitido por Apache-2.0, pero conviene revisar las condiciones del modelo base y las dependencias de oMLX.
- Construccion en NVIDIA con port a CUDA: aunque se verifico byte a byte, es un proceso no estandar que podria introducir diferencias sutiles frente a una construccion nativa en Metal.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-MLX-oQ5e
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repo multi-quant MLX: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-MLX
- Repo GGUF: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-GGUF
- oMLX (GitHub): https://github.com/jundot/omlx
- X: https://x.com/TheSolsticeAI
- Discord: https://discord.gg/rhE9zdKyE4
- GitHub Solstice-Labs: https://github.com/Solstice-Labs
- Sitio web: https://solsticeai.ml
