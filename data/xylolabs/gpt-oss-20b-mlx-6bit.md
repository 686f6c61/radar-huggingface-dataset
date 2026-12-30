# Xylolabs/gpt-oss-20b-MLX-6bit

## Resumen

`Xylolabs/gpt-oss-20b-MLX-6bit` es una cuantización en 6 bits, en formato MLX, del modelo `openai/gpt-oss-20b` de OpenAI. La conversión la ha realizado Xylolabs mediante una combinación de cuantización OBS/GPTQ para las capas lineales de atención y del `lm_head`, preservando de forma bit-exacta los expertos MoE originales en MXFP4. El resultado es un repositorio de 11,8 GB pensado para ejecutarse en Apple Silicon a través de `mlx-lm`.

El modelo base es un transformer disperso (MoE) de 21.000 millones de parámetros totales con 3.600 millones activos por token, entrenado con el formato de respuesta harmony de OpenAI y con capacidades nativas de razonamiento configurable, function calling y ejecución de código. La versión de Xylolabs traslada esas capacidades al ecosistema MLX, donde el upstream no ofrece un artefacto de este tipo con esta precisión, con una pérdida de fidelidad medida de 0,0636 de divergencia KL en WikiText-2 y un 83,55 % de acuerdo top-1 frente a la referencia.

Es relevante ahora porque permite ejecutar localmente un MoE de 21B con razonamiento y agentes en equipos con memoria unificada, sin depender de GPU NVIDIA ni de pesos BF16 de mayor tamaño, y con datos de degradación medidos y publicados por el autor.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base `openai/gpt-oss-20b`) |
| Parametros totales | 21B (según la model card de OpenAI para `gpt-oss-20b`) |
| Parametros activos | 3,6B por token |
| Longitud de contexto | no disponible en la ficha proporcionada |
| Tipos de cuantizacion | 6 bits affine (gs=64) OBS/GPTQ en atención y `lm_head`; MXFP4 nativo en expertos; 8 bits en embeddings y router; BF16 en RMSNorms, biases y attention sinks |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (`library_name: mlx`) |

Tabla de precisión por grupo de capas según la model card del autor:

| Grupo de capas | Precisión |
|---|---|
| `model.layers.*.mlp.experts.{gate_proj,up_proj,down_proj}` | MXFP4 nativo (4 bits, gs=32, bit-exact desde upstream) |
| `model.layers.*.self_attn.{q_proj,k_proj,v_proj,o_proj}` | 6 bits affine (gs=64), OBS/GPTQ |
| `lm_head` | 6 bits affine (gs=64), OBS/GPTQ |
| `model.embed_tokens` | 8 bits affine (gs=64) |
| `model.layers.*.mlp.router` | 8 bits affine (gs=64) |
| RMSNorms, attention sinks, biases | BF16 (sin pérdida) |

## Arquitectura y entrenamiento

El modelo parte de `openai/gpt-oss-20b`, un Mixture-of-Experts con 21B parámetros totales y 3,6B activos. OpenAI lo postentrenó con cuantización MXFP4 de los pesos MoE, de modo que el base ya opera con expertos en 4 bits. Tabla de la model card del autor: los expertos se mantienen en su formato MXFP4 original sin recuantizar (bit-exact), mientras que las proyecciones de atención y la `lm_head` se comprimen a 6 bits affine con granularidad de grupo 64 usando una técnica OBS/GPTQ que compensa el error; embeddings y router quedan en 8 bits y los elementos sensibles (normas, sesgos y attention sinks) permanecen en BF16.

El entrenamiento del base, según la información proporcionada, emplea el formato de respuesta harmony de OpenAI, que debe aplicarse obligatoriamente en la plantilla de chat; el razonamiento es configurable en tres niveles (low, medium, high) y expone la cadena de pensamiento completa (marcada con etiquetas think del formato harmony). No se detallan en la información disponible el número de tokens entrenados, la composición del dataset ni las fases de RLHF o DPO.

## Capacidades

- Generación de texto y conversación con contexto de chat multirretorno (requiere el formato harmony).
- Razonamiento configurable en esfuerzo bajo, medio y alto, con acceso a la cadena de pensamiento completa para depuración.
- Function calling nativo y uso de herramientas.
- Capacidades de agente: navegación web y ejecución de código Python, según los recursos del repositorio `openai/gpt-oss`.
- Salidas estructuradas (Structured Outputs).
- Especialización ajustable mediante fine-tuning de todos los parámetros.
- Capacidades multilingües: no disponible.
- No se documentan capacidades de visión ni audio en la información proporcionada.

## Casos de uso

- Asistentes de programación local en Apple Silicon: integrando el modelo en agentes de código que ejecutan `mlx-lm.generate` y aprovechan el function calling para editar ficheros, lanzar tests o consultar documentación; el repositorio de 11,8 GB cabe en Macs con 16-18 GB de memoria unificada.
- Agentes autónomos con razonamiento de fuerza variable: en tareas de análisis de datos o depuración, el nivel de esfuerzo se ajusta a low para respuestas rápidas y a high cuando se necesita más cadena de pensamiento, lo que permite equilibrar latencia y calidad sin cambiar de modelo.
- Atención al cliente con conversaciones multi-turno: la plantilla harmony soporta estructura de roles y el modelo puede mantener diálogos encadenados con salidas estructuradas para extracción de campos (por ejemplo, reservas o incidencias).
- Pipelines de automatización documental: usando Structured Outputs para extraer entidades y validar JSON desde documentos largos en ejecución local, sin enviar datos a APIs externas.
- Prototipado y evaluación de agentes para investigadores: al ser un MoE de 3,6B activos por token con pesos cuantizados, permite iterar rápidamente sobre prompts de agente y comparar configuraciones de razonamiento.
- Despliegue educativo y de laboratorio en Mac: para enseñar razonamiento y function calling con un modelo OpenAI de licencia Apache 2.0 en equipos de estudiante, evitando costes de API.
- Generación de código en desarrollo personal: el modelo puede integrarse en editores locales (por ejemplo, mediante MLX LM en servidor local) para autocompletado y explicación de código con privacidad de datos.

## Benchmarks y rendimiento

Datos publicados por el autor, medidos frente a la referencia original (expertos MXFP4 nativos, capas no-expert en BF16) en `mlx-lm`. Conjuntos: WikiText-2 (80×512), chat (37×512) y held-out (40×512).

| Quant | Tamaño (GB) | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 11,772 | 0,063642 | 83,55 % | 0,086693 | 84,29 % | 0,065725 | 86,83 % |
| Xylolabs MLX 8-bit | 12,076 | 0,050752 | 86,03 % | 0,070100 | 85,93 % | 0,051645 | 88,58 % |
| Xylolabs MLX 4-bit | 11,468 | 0,090175 | 78,58 % | 0,140215 | 77,64 % | 0,098732 | 82,03 % |
| Xylolabs MLX 3-bit | 9,981 | 0,096789 | 77,58 % | 0,173936 | 74,75 % | 0,102711 | 80,40 % |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) ni comparaciones con modelos externos al catálogo de Xylolabs.

## Requisitos de hardware

- Tamaño del repositorio: 11,8 GB en safetensors MLX, lo que da una cota mínima de memoria superior a esa cifra para cargar los pesos, más la caché KV y overhead de ejecución.
- El modelo original `gpt-oss-20b` está pensado para ejecutarse en torno a 16 GB de memoria según la model card de OpenAI; esta conversión de 6 bits no reduce sustancialmente el tamaño frente a la versión de 4 bits (11,468 GB), situándose entre 4 y 8 bits.
- GPU recomendadas: equipos Apple Silicon con memoria unificada de 16 GB o más (la librería `mlx` está diseñada para células M-series); no es compatible con GPUs NVIDIA/AMD en este formato, y requeriría otro artefacto para vLLM o llama.cpp.
- Cabe en GPU de consumo de gama alta en Apple Silicon; no así en GPUs discretas CUDA de 8-12 GB sin una conversión a GGUF o AWQ/GPTQ para otra librería.
- Opciones de despliegue: `mlx-lm` (probado por el autor; comando `mlx_lm.generate --model Xylolabs/gpt-oss-20b-MLX-6bit --prompt "Hello"`). Otros motores como vLLM, llama.cpp, Ollama o TGI no son compatibles directamente con este repositorio MLX; haría falta un checkpoint del modelo base en safetensors/GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gpt-oss-20b-MLX-6bit (este) | 21B / 3,6B activos (base) | no disponible | 6 bits (MLX) | Apache 2.0 | Hugging Face, librería MLX |
| Xylolabs/gpt-oss-20b-MLX-8bit | 21B / 3,6B activos (base) | no disponible | 8 bits (MLX) | Apache 2.0 | Hugging Face, librería MLX |
| Xylolabs/gpt-oss-20b-MLX-4bit | 21B / 3,6B activos (base) | no disponible | 4 bits (MLX) | Apache 2.0 | Hugging Face, librería MLX |
| openai/gpt-oss-20b | 21B / 3,6B activos | no disponible | MXFP4 + BF16 | Apache 2.0 | Hugging Face, referencia upstream |

Las diferencias entre variantes de Xylolabs son la precisión y la fidelidad frente a la referencia: 8-bit obtiene el mejor acuerdo top-1 (86,03 % en WikiText-2) a cambio de 304 MB adicionales; 4-bit reduce el tamaño en 304 MB pero cae a 78,58 % de top-1. La versión 6-bit es el punto intermedio. No se dispone de comparativas con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- El modelo base requiere el formato de respuesta harmony; usarlo con plantillas de chat genéricas puede producir salidas incorrectas, según advierte la model card de OpenAI.
- La cuantización introdujo una pérdida medible frente a la referencia: 0,0636 de KL y 83,55 % de acuerdo top-1 en WikiText-2, inferior a la variante de 8 bits; no es recomendable si se necesita máxima fidelidad.
- La cadena de pensamiento (etiquetas think) no está pensada para mostrarse a usuarios finales; exponerla puede revelar razonamiento interno y confundir al usuario.
- El modelo es un MoE cuantizado; para tareas que exijan generación de código o matemáticas de alta precisión no se han publicado evaluaciones, por lo que conviene validar antes de producción.
- Sesgos conocidos: no se documentan en la información proporcionada; como cualquier LLM debe someterse a evaluación de sesgo antes de uso en producción.
- Riesgo de alucinación: no cuantificado en la información disponible y habitual en modelos generativos; utilizar RAG o verificación de salida en tareas factuales.
- Idiomas soportados: no disponibles en la ficha; verificar el rendimiento en castellano empíricamente.
- Licencia Apache 2.0: permite uso comercial sin copyleft, siempre que se mantenga el aviso de licencia y se cumpla con la atribución; el checkpoint derivado debe conservar la misma licencia y notificar las modificaciones si corresponde.
- El formato MLX limita el despliegue a hardware Apple y a la librería `mlx-lm`; no es directamente portable a servidores Linux/NVIDIA sin una conversión.
- La model card no especifica la longitud de contexto, datos de entrenamiento ni rendimiento en español; estos puntos deben confirmarse antes de diseñar agentes con ventanas largas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-6bit
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Variante 8-bit: https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-4bit
- Variante 3-bit: https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-3bit
- Guía de ejecución del model zoo: https://modelzoo.xylolabs.com/m/gpt-oss-20b-mlx-6bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Model card arXiv: https://arxiv.org/abs/2508.10925
- Blog de OpenAI: https://openai.com/index/introducing-gpt-oss/
- Formato harmony: https://github.com/openai/harmony
- Repositorio gpt-oss: https://github.com/openai/gpt-oss
- Web del modelo gpt-oss: https://gpt-oss.com
- Guías de OpenAI cookbook: https://cookbook.openai.com/topic/gpt-oss
