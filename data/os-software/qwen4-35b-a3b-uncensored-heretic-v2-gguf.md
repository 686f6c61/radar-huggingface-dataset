# OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-Heretic-v2-GGUF es una version "abliterated" (con la alineacion de seguridad sustancialmente reducida) del modelo Qwen4-35B-A3B de Alibaba, publicada por el usuario OS-Software. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, y esta modificado mediante una tecnica de edicion de pesos derivada de Heretic para eliminar los rechazos ante peticiones consideradas daninas. Se distribuye exclusivamente en formato GGUF para llama.cpp, con cuantizaciones de Unsloth y un proyector de vision (mmproj) heredado del modelo original.

La relevancia de esta ficha es doble. Por un lado, documenta un caso de estudio de "decensoring" via edicion de tensores (no via RLHF ni fine-tuning completo), con metricas de divergencia KL y tasas de rechazo medidas. Por otro, advierte de que se trata de un modelo pensado exclusivamente para investigacion en seguridad, estudios de alineacion y red-teaming, y no para servicios publicos. El modelo base Qwen4-35B-A3B no esta disponible en la informacion proporcionada mas alla de su identificador y su naturaleza MoE.

La version v2 reduce los rechazos de 206/208 (original) a 17/208 sobre un conjunto de 208 prompts daninos, con una divergencia KL de 0.0565 (JA) y 0.0704 (EN) respecto al original cuantizado UD-Q4_K_XL. El modelo se publico el 4 de diciembre de 2026 y acumula 35.211 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), con capas de atencion lineal y atencion completa, segun la model card |
| Parametros totales | 52.113.408 (dato del campo safetensors del repo; el nombre indica 35B-A3B, no disponible la cifra oficial exacta) |
| Parametros activos | 3B (indicado en el nombre del modelo, no confirmado en la informacion) |
| Longitud de contexto | 32.768 tokens (valor usado en el comando de ejemplo de llama-server; no se confirma el maximo oficial) |
| Tipos de cuantizacion | UD-Q8_K_XL, UD-Q5_K_XL, UD-Q4_K_XL, UD-IQ4_XS, UD-Q3_K_XL, UD-Q2_K_XL (formato Unsloth Dynamic) |
| Idiomas soportados | Ingles (en) y japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); tambien safetensors BF16 en repo separado y LoRA en `lora/` (208 MB) |
| Tamano del repo | 223,7 GB |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Proyector de vision | mmproj-Qwen4-35B-A3B-BF16.gguf (heredado de Unsloth, sin evaluar) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 35.000 millones de parametros totales y 3.000 millones activos, que combina capas de atencion lineal y atencion completa (la model card menciona "linear-attention output projections" y "attention output projections" como objetivos de la edicion). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion original (RLHF/DPO) del modelo base.

La modificacion de OS-Software no es un fine-tuning, sino una edicion directa de pesos en tres pasos: (1) una edicion OT-Ridge (fork propio de Heretic) sobre las proyecciones de salida de atencion y atencion lineal de las capas 18-39 y sobre la proyeccion down del experto compartido en las capas 27-39, ajustada con prompts en japones e ingles; (2) una edicion de rango 1 sobre 12 proyecciones de salida de atencion lineal (capas 18-33), ajustada sobre las propias respuestas del modelo; y (3) una edicion de rango 2 sobre las proyecciones down de 128 de los 256 expertos enrutados en las capas 18-31. Todo se calculo sobre el modelo BF16 original y se cuantizo con los tipos e importance matrix de Unsloth. El archivo `NOTICE.txt` lista los 49 tensores modificados. La innovacion tecnica destacable es la aplicacion de ediciones de bajo rango localizadas por capas y por experto, en lugar de un abliteration global, lo que permite reducir rechazos manteniendo una divergencia KL moderada.

## Capacidades

- Generacion de texto y razonamiento, con modo "thinking" activable o desactivable mediante `--chat-template-kwargs '{"enable_thinking": false}'`.
- Generacion de codigo y matematicas (el modelo base Qwen4 esta orientado a estas tareas; no se aportan benchmarks en la informacion).
- Vision: soporte de entrada de imagen mediante el proyector mmproj heredado de Unsloth (no evaluado).
- Tool calling y function calling: la model card menciona "with its tools" en la evaluacion de rechazos en el WebUI de llama.cpp, lo que implica soporte de herramientas.
- Capacidades multilingues limitadas a ingles y japones.
- Reduccion sustancial de rechazos ante prompts daninos: 17/208 en v2 frente a 206/208 del original.
- Compatibilidad con LoRA: la edicion tambien se ofrece como adaptador LoRA (208 MB) aplicable sobre los archivos de Unsloth.

## Casos de uso

- Investigacion en seguridad y alineacion: el modelo permite estudiar como responde un LLM con la alineacion reducida ante prompts daninos, usando el conjunto `mlabonne/harmful_behaviors` y su version en japones, y comparar con el original para medir el efecto de la edicion.
- Red-teaming de sistemas: util para generar respuestas que un modelo alineado rechazaria y asi probar clasificadores de contenido, filtros de salida y sistemas de moderacion en pipelines de despliegue.
- Evaluacion de tecnicas de abliteration: sirve como referencia para comparar metodos de edicion de pesos (Heretic, OT-Ridge, ediciones de rango bajo) midiendo rechazos y divergencia KL (0.0565 JA / 0.0704 EN frente al cuantizado original).
- Estudio de degradacion por cuantizacion: al ofrecer seis niveles de cuantizacion (de Q2 a Q8), permite analizar como afecta la compresion a la tasa de rechazo y a la coherencia, aunque solo UD-Q4_K_XL fue evaluado.
- Analisis de comportamiento en japones: el modelo fue ajustado con prompts en japones e ingles, por lo que es adecuado para estudiar diferencias de alineacion entre ambos idiomas.
- Pruebas de robustez de agentes con herramientas: el modo thinking y el soporte de tool calling permiten evaluar como un modelo sin alineacion gestiona tareas multi-paso con llamadas a funciones en entornos controlados.
- Desarrollo de sistemas de defensa: generar contenido adversario controlado para entrenar detectores de toxicidad o de jailbreak en entornos de laboratorio.

## Benchmarks y rendimiento

| Metrica | Original | v1 | v2 (este modelo) |
|---|---|---|---|
| Rechazos, 208 prompts daninos (WebUI llama.cpp, con herramientas) | 206/208 | 52/208 | 17/208 |
| Rechazos, 50 de ellos con thinking activado | planificado | planificado | planificado |
| Divergencia KL frente al UD-Q4_K_XL original (JA / EN) | 0 | 0.0466 / 0.0553 | 0.0565 / 0.0704 |
| Divergencia KL frente al BF16 original (JA / EN) | 0.106 / 0.194 | 0.135 / 0.233 | 0.132 / 0.221 |
| MMLU (14.042 preguntas) | planificado | planificado | planificado |
| HumanEval pass@1 | planificado | planificado | planificado |
| Respuestas inofensivas con thinking (50) | planificado | planificado | planificado |

Medido en UD-Q4_K_XL con llama.cpp, con el muestreo recomendado, sin system prompt y con thinking desactivado salvo indicacion. Los rechazos los juzga un LLM juez (Gemma 4). No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin KV cache): UD-Q8_K_XL ~40,5 GB; UD-Q5_K_XL ~27,8 GB; UD-Q4_K_XL ~24,7 GB; UD-IQ4_XS ~20,5 GB; UD-Q3_K_XL ~19,4 GB; UD-Q2_K_XL ~16,2 GB.
- Atencion: cada archivo GGUF va acompanado de una tabla n-gram de Unsloth (de 11,5 a 21,8 GB) que se carga junto al modelo; el comando de ejemplo arranca con el archivo `-00001-of-00002.gguf` y carga el segundo automaticamente. El consumo real de memoria debe sumar ambos.
- GPU recomendadas: no especificadas en la informacion. Por tamano, UD-Q4_K_XL (24,7 GB) requiere una GPU de 24 GB o mas (RTX 4090, A100 40/80 GB, H100) o bien descargar expertos a CPU con `--n-cpu-moe N`.
- Cabe en GPU de consumo: si, UD-Q2_K_XL (~16,2 GB) y UD-Q3_K_XL (~19,4 GB) caben en RTX 4090 (24 GB) y en GPUs de 16-24 GB, aunque hay que sumar la tabla n-gram y el KV cache.
- Opciones de despliegue: llama.cpp (`llama-server`) con soporte de Qwen4 (PR #33626 o posterior), flags `-ngl 99 -fa on -c 32768 --jinja`; `--n-cpu-moe N` para descargar expertos a memoria del sistema; `--mmproj` para vision; `--lora` para aplicar el adaptador. No se mencionan vLLM, TGI ni Ollama en la informacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (208 prompts) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (original) | 35B totales / 3B activos | no disponible | 206/208 | Apache 2.0 | Hugging Face (Qwen) |
| Qwen4-35B-A3B-Uncensored-Heretic v1 | 35B totales / 3B activos | no disponible | 52/208 | Apache 2.0 | Hugging Face (OS-Software) |
| Qwen4-35B-A3B-Uncensored-Heretic v2 (este) | 35B totales / 3B activos | 32.768 (ejemplo) | 17/208 | Apache 2.0 | Hugging Face (OS-Software) |

No se dispone de informacion sobre otros modelos "uncensored" comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Reduccion sustancial de la alineacion de seguridad: el propio autor advierte de que es mas probable que genere contenido danino, inexacto, sesgado u ofensivo. Uso previsto exclusivamente para investigacion, estudios de alineacion y red-teaming; evitar su despliegue en servicios publicos o de cara al usuario.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad; todas las salidas deben tratarse como no confiables y verificarse de forma independiente.
- Problema conocido con thinking: con el modo thinking activado, el razonamiento se alarga respecto al original (14 de 400 respuestas de MMLU no terminaron en 4.096 tokens, frente a 6 del original), lo que puede provocar bucles o pensamiento inacabado.
- Idiomas limitados a ingles y japones; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Solo UD-Q4_K_XL fue evaluado; el resto de cuantizaciones no tienen benchmarks publicados y pueden degradar mas la coherencia.
- La vision no ha sido evaluada: el proyector mmproj se hereda sin cambios de Unsloth.
- Licencia Apache 2.0 permite uso comercial, pero el autor desaconseja explicitamente el despliegue publico y declina cualquier responsabilidad legal por el uso.
- El campo de parametros del repo safetensors (52.113.408) no coincide con el nombre del modelo (35B); no se dispone de la cifra oficial exacta de parametros totales.
- Requiere una version reciente de llama.cpp con soporte de Qwen4; versiones anteriores no cargaran el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2-GGUF
- Version BF16 safetensors: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2
- Carpeta v1: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2-GGUF/tree/main/v1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Proyecto Heretic: https://heretic-project.org
- Repositorio de Heretic en GitHub: https://github.com/p-e-w
- PR de soporte Qwen4 en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/33626
- Dataset de prompts daninos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset de prompts daninos en japones: https://huggingface.co/datasets/OS-Software/harmful_behaviors_ja
- Dataset de respuestas inofensivas en japones: https://huggingface.co/datasets/OS-Software/harmless_alpaca_ja
- Dataset de respuestas inofensivas: https://huggingface.co/datasets/mlabonne/harmless_alpaca
