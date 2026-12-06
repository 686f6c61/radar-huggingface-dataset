# scottlowry/ThinkingCap-Qwen3.8-27B-oQ5e-fp16-mtp

## Resumen

ThinkingCap-Qwen3.8-27B-oQ5e-fp16-mtp es una cuantizacion mixta del modelo bottlecapai/ThinkingCap-Qwen3.8-27B, publicada por el usuario scottlowry. El checkpoint conserva la arquitectura del modelo base (identificada en los tags como qwen3_5) y aplica cuantizacion de precision mixta mediante la herramienta oQ de oMLX v0.7.4.dev1, con un promedio efectivo de 6,154 bits por peso sobre el checkpoint completo. El resultado ocupa 21,4 GB en disco (19,9 GiB de pesos) frente a los aproximadamente 55 GB que requeriria el modelo en FP16, lo que lo hace viable en equipos Apple Silicon con memoria unificada de 32 GB o mas.

El modelo base es un transformer de 27.781 millones de parametros con capacidad de vision (0,461B de pesos dedicados) y una cabeza MTP (multi-token prediction) de 0,425B, orientado a tareas de razonamiento con modo thinking. La cuantizacion preserva en FP32 y FP16 los componentes mas sensibles (0,516B de pesos en total) y aplica 8 bits a 1,282B de pesos, 6 bits a 1,544B y 5 bits al 88% restante, una distribucion pensada para minimizar la perdida de calidad en capas criticas.

La relevancia de esta ficha es practica: permite ejecutar un modelo de 27B con vision y decodificacion especulativa via MTP en hardware de consumo Apple, usando la libreria MLX. Es una publicacion de la comunidad, sin model card propia mas alla de los datos de cuantizacion, por lo que muchas especificaciones del modelo base no estan confirmadas en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tag qwen3_5) con cabeza MTP y torre de vision |
| Parametros totales | 27.781.427.952 (27,781B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 5-bit grupo 64 (24,440B), affine 6-bit grupo 64 (1,544B), affine 8-bit grupo 64 (1,282B), FP16 (0,055B), FP32 (0,461B); promedio 6,154 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria mlx) |
| Tamano del repositorio | 21,4 GB (19,904 GiB de pesos) |
| Desglose por componente | Lenguaje 26,896B / 17,848 GiB; vision 0,461B / 1,716 GiB; cabeza MTP 0,425B / 0,340 GiB |
| Modelo base | bottlecapai/ThinkingCap-Qwen3.8-27B |
| Herramienta de cuantizacion | oQ (oMLX v0.7.4.dev1) |
| Fecha de publicacion | 2026-10-07 (re-cuantizado 2026-11-11) |

## Arquitectura y entrenamiento

La informacion disponible no detalla el entrenamiento del modelo base. Por los tags y el nombre se deduce una arquitectura transformer de la familia Qwen3.5 con tres componentes diferenciados: el modelo de lenguaje (26,896B de parametros), una torre de vision (0,461B) que habilita entrada multimodal, y una cabeza MTP (multi-token prediction, 0,425B) que permite decodificacion especulativa para acelerar la generacion. El sufijo "ThinkingCap" del modelo base sugiere un ajuste orientado a razonamiento explicito, aunque no se confirma en la informacion proporcionada.

El proceso de cuantizacion es el elemento tecnico mejor documentado. oQ aplica precision mixta por tensor: el 87,971% de los pesos logicos se almacena en 5 bits con grupo de 64, el 5,558% en 6 bits, el 4,614% en 8 bits, y se mantienen 0,055B en FP16 y 0,461B en FP32. Esta ultima fraccion en FP32 coincide en tamano con la torre de vision, lo que sugiere que el proceso preserva la vision en alta precision. No se dispone de datos sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento: el modelo base esta orientado a tareas de razonamiento, presumiblemente con modo thinking (etiquetas think), aunque no se detalla en la informacion disponible.
- Vision: incorpora torre de vision de 0,461B de parametros, por lo que acepta entrada de imagenes ademas de texto.
- Decodificacion especulativa: la cabeza MTP de 0,425B permite prediccion multi-token para acelerar la inferencia.
- Codigo y matematicas: no confirmado explicitamente en la informacion disponible, pero esperable en la familia Qwen3.5.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Ejecucion en Apple Silicon: soporte nativo via MLX.

## Casos de uso

- Inferencia local en Mac con memoria unificada: con 19,9 GiB de pesos, el modelo cabe en equipos Apple Silicon de 32 GB o mas, permitiendo ejecutar un modelo de 27B con vision sin GPU dedicada. Adecuado para desarrollo y prototipado en estacion de trabajo.
- Asistente de razonamiento con imagenes: la torre de vision permite analizar capturas, diagramas o documentos escaneados junto a preguntas de texto, util para tareas de analisis tecnico en local.
- Procesamiento por lotes en local con MTP: la cabeza de prediccion multi-token acelera la generacion en MLX, lo que reduce el tiempo en tareas de resumen o clasificacion de volumen medio sin depender de la nube.
- Prototipado de agentes con contexto largo: si el modelo base soporta ventanas amplias (no confirmado), puede usarse para desarrollo de pipelines agenticos en local antes de migrar a infraestructura mayor.
- Evaluacion de calidad de cuantizacion: util para investigadores que comparan el rendimiento del modelo base frente a esta version mixta de 6,154 bits/peso en tareas de razonamiento y vision.
- Entornos con requisitos de privacidad: al ejecutarse integramente en local, permite procesar datos sensibles (imagenes medicas, documentos internos) sin salida a servicios externos.
- Fine-tuning ligero o adaptadores: el checkpoint cuantizado no es ideal para entrenamiento, pero sirve como referencia de inferencia para validar adaptadores entrenados sobre el modelo base antes de cuantizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM / memoria unificada: aproximadamente 20 GiB para los pesos; con overhead de contexto y cache KV, se recomienda un minimo de 24-32 GB de memoria. Para ventanas de contexto largas, 48 GB o mas.
- GPU recomendadas: Apple Silicon (M2 Pro/Max/Ultra, M3 Pro/Max/Ultra, M4 Pro/Max) con 32 GB o mas de memoria unificada. El formato MLX no es directamente compatible con CUDA; para GPUs NVIDIA habria que reconvertir los pesos.
- Cabe en GPU de consumo: si, en Mac con memoria unificada suficiente; no en GPUs consumer de 24 GB o menos en su formato actual sin reconversion.
- Opciones de despliegue: MLX (libreria nativa del checkpoint), mlx-lm para servidor local; llama.cpp y Ollama requeririan conversion a GGUF; vLLM y TGI no soportan este formato directamente.
- Latencia y throughput: no disponible. La cabeza MTP deberia mejorar el throughput frente a decodificacion autoregresiva estandar, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| ThinkingCap-Qwen3.8-27B-oQ5e-fp16-mtp | 27,781B | no disponible | Si | no disponible | safetensors MLX | Cuantizacion mixta 6,154 bits/peso, 21,4 GB |
| bottlecapai/ThinkingCap-Qwen3.8-27B (base) | 27,781B | no disponible | Si | no disponible | safetensors | Modelo sin cuantizar, aproximadamente 55 GB en FP16 |
| Qwen3.5 27B (familia de referencia) | ~27B | no disponible | no disponible | no disponible | safetensors | Referencia arquitectonica; no confirmado |

La comparativa con alternativas de la misma categoria no puede completarse con datos verificados en la informacion disponible.

## Limitaciones y advertencias

- Publicacion de la comunidad: no es un checkpoint oficial de bottlecapai ni de Qwen; la calidad depende del proceso de cuantizacion de oQ y de la validacion del autor.
- Licencia no declarada: no se especifica licencia, lo que impide confirmar el uso comercial. Es imprescindible verificar la licencia del modelo base antes de cualquier despliegue en produccion.
- Perdida por cuantizacion: aunque la precision mixta preserva capas criticas, el 88% de los pesos esta en 5 bits, lo que puede degradar tareas de razonamiento complejo o generacion de codigo frente al modelo base.
- Idiomas no declarados: no se confirma el soporte multilingue; asumir comportamiento limitado fuera del ingles y chino sin validacion previa.
- Contexto no confirmado: no se indica la longitud de contexto; no planificar aplicaciones de contexto largo sin medir el consumo real de memoria.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; el modo thinking no elimina errores factuales.
- Sesgos: no documentados en la informacion disponible; se heredan los del dataset de entrenamiento del modelo base.
- Re-cuantizacion reciente: el aviso del 2026-11-11 indica que versiones anteriores deben descargarse de nuevo; verificar el hash al integrar en pipelines.
- Ecosistema restringido: el formato MLX limita el despliegue a Apple Silicon; no es portable directamente a CUDA sin conversion.

## Enlaces

- Hugging Face: https://huggingface.co/scottlowry/ThinkingCap-Qwen3.8-27B-oQ5e-fp16-mtp
- Modelo base: https://huggingface.co/bottlecapai/ThinkingCap-Qwen3.8-27B
- Herramienta oQ (oMLX): https://github.com/jundot/omlx
