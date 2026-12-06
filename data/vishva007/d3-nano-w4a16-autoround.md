# Vishva007/d3-nano-W4A16-AutoRound

## Resumen

d3-nano-W4A16-AutoRound es una version cuantizada a 4 bits (pesos) y 16 bits (activaciones) del modelo `vllm-sr/d3-nano`, el modelo fundacional multimodal de decision de 2B parametros de Decision 3.0 (vLLM Semantic Router). Lo publica el usuario Vishva007 en Hugging Face, aunque la model card hace referencia a OpenTensorLab como repositorio original, y la cuantizacion se ha realizado con Intel AutoRound. El modelo no genera texto token a token: evalua entradas (texto, JSON, imagenes y clips de video) contra preguntas de decision (tipo Choice, Yes/No y Score) y devuelve probabilidades directas en un unico forward pass.

La relevancia de esta version concreta reside en la reduccion de huella de memoria: el backbone de lenguaje pasa de BF16 a W4A16 con un grupo de cuantizacion de 32, lo que reduce el peso aproximadamente 3-3,5 veces respecto al modelo original. El encoder de vision se mantiene explicitamente sin cuantizar (en FP16/BF16) para preservar la fidelidad en tareas de grounding visual y de video.

El modelo base es de tipo `qwen3_5` segun los tags de Hugging Face, con 1.061.364.544 parametros totales reales (segun safetensors) y un repositorio de 2,5 GB. Esta pensado para despliegue en entornos de enrutamiento semantico y clasificacion zero-shot, incluyendo aceleradores de borde y GPUs de estacion de trabajo con poca VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (tag `qwen3_5`), con backbone de lenguaje y encoder de vision; incluye atencion lineal (soporte opcional de flash-linear-attention) |
| Parametros totales | 1.061.364.544 |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible como spec oficial; la calibracion de cuantizacion uso `seqlen` de 4096 |
| Tipos de cuantizacion | W4A16 (4 bits pesos, 16 bits activaciones), grupo 32, simetrica, AutoRound; encoder de vision sin cuantizar (FP16/BF16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo es una version cuantizada del `vllm-sr/d3-nano`, descrito como modelo fundacional multimodal de decision de 2B parametros. La arquitectura combina un backbone de lenguaje (etiquetado `qwen3_5`) con un encoder de vision que procesa imagenes y clips de video. La innovacion principal del modelo base es su modo de inferencia: en lugar de generar tokens, evalua un estado (`state`) contra un conjunto de preguntas de decision tipadas (`choice`, `noul` —equivalente a Yes/No— y `score`) y devuelve probabilidades en un solo forward pass a traves de la API `system_one`. Esto lo convierte en un modelo de clasificacion y enrutamiento, no en un generador de texto.

El proceso de cuantizacion se realizo con Intel AutoRound en configuracion de produccion: W4A16, group size 32, simetrica, 1200 iteraciones, 512 muestras de calibracion, batch size 4, seqlen 4096 y `enable_torch_compile=True` para acelerar la calibracion. La decision tecnica destacable es `quant_nontext_module=False`, que mantiene el encoder de vision en FP16/BF16 para evitar deriva visual. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Evaluacion de decisiones zero-shot con tres tipos de pregunta: eleccion multiple (`choice`), si/no (`noul`) y puntuacion ordinal (`score`).
- Salida de probabilidades directas en un unico forward pass, sin generacion autoregresiva de tokens.
- Procesamiento multimodal: acepta texto, JSON, imagenes (rutas, URLs, PIL o base64) y clips de video.
- Grounding visual y de video preservado gracias al encoder de vision sin cuantizar.
- Enrutamiento semantico de peticiones (caso de uso central de vLLM Semantic Router).
- Clasificacion zero-shot de texto e imagen.
- No soporta tool calling ni function calling segun la informacion disponible (no es un modelo generativo).
- No se documentan capacidades de agente multi-paso ni modo thinking.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el texto del ticket y una pregunta `choice` con criterios (devoluciones, facturacion, tecnico) y devuelve la probabilidad de cada equipo, permitiendo derivar la peticion sin un LLM generativo.
- Clasificacion de urgencia: con una pregunta `score` de criterios ordinales (rutina, pronto, hoy), se obtiene una distribucion de probabilidad que alimenta un sistema de priorizacion de colas.
- Verificacion documental multimodal: se adjunta una imagen de recibo y se pregunta `noul` si el recibo lista un producto concreto, aprovechando el encoder de vision sin cuantizar.
- Moderacion y filtrado previo: evaluar si un contenido cumple una politica antes de pasarlo a un modelo mayor, reduciendo coste y latencia en el pipeline.
- Enrutamiento de modelos en produccion: como componente del vLLM Semantic Router para decidir que modelo o endpoint atiende cada peticion segun su contenido.
- Analisis de video corto: evaluar clips contra preguntas booleanas o de eleccion para tareas de inspeccion o etiquetado automatico.
- Despliegue en borde: al reducir el backbone aproximadamente 3-3,5 veces respecto a BF16, es viable en aceleradores de baja memoria y GPUs de estacion de trabajo.

## Benchmarks y rendimiento

La model card afirma cero degradacion en benchmarks de QA visual (CV-Bench, Perception Test) respecto al modelo base gracias al encoder de vision sin cuantizar, pero no se publican cifras numericas concretas en la informacion disponible.

No se han publicado resultados de benchmarks numericos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 2,5 GB; en W4A16 el backbone de lenguaje ocupa aproximadamente 3-3,5 veces menos que en BF16, mas el encoder de vision en FP16/BF16. En la practica, cabe en GPUs consumer con 6-8 GB de VRAM.
- GPUs recomendadas: RTX 3060/4060 y superiores para inferencia local; A100/H100 para despliegues de alto throughput; aceleradores de borde de baja memoria.
- Cabe en GPU consumer: si, previsiblemente en tarjetas con 6 GB o mas, aunque no se especifica un minimo oficial.
- Opciones de despliegue: transformers (version 5.17.0 segun la model card) con `trust_remote_code=True` y `device_map="auto"`; se menciona compatibilidad con endpoints y con vLLM Semantic Router; no se documenta soporte de llama.cpp, Ollama, TGI ni vLLM estandar.
- Latencia y throughput: no disponibles. La ventaja declarada es la reduccion de huella de memoria, no cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| d3-nano-W4A16-AutoRound | 1,06B | no disponible | W4A16 (AutoRound) | apache-2.0 | Version cuantizada, vision sin cuantizar |
| vllm-sr/d3-nano (base) | ~2B (declarado) | no disponible | BF16 | no disponible | Modelo original sin cuantizar |
| Alternativas de clasificacion zero-shot | no disponible | no disponible | no disponible | no disponible | No se dispone de comparables verificables en la informacion |

No se dispone de datos de rendimiento comparado con modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no genera texto: solo devuelve probabilidades de decision; no sirve para tareas generativas.
- La cuantizacion W4A16 puede introducir perdida de precision en el backbone de lenguaje, aunque la model card afirma que la vision no se degrada.
- No se documentan sesgos conocidos ni evaluaciones de robustez.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero si puede producir calibraciones erroneas en las probabilidades ante entradas fuera de distribucion.
- Idiomas soportados no disponibles: no se garantiza un comportamiento correcto fuera del ingles.
- La licencia apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base `vllm-sr/d3-nano`, que no se detalla.
- Requiere `trust_remote_code=True` y una version concreta de transformers (5.17.0), lo que puede complicar la integracion en entornos con versiones fijadas.
- La model card incluye enlaces de afiliado a RunPod; no afectan al modelo pero conviene tratarlos con cautela.
- El modelo tiene muy poca adopcion (101 descargas, 1 like) y fue creado en 2026, por lo que carece de validacion comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/Vishva007/d3-nano-W4A16-AutoRound
- Modelo base: https://huggingface.co/vllm-sr/d3-nano
- Intel AutoRound: https://github.com/intel/auto-round
- RunPod (enlace de afiliado de la model card): https://runpod.io?ref=iabrlp7z
