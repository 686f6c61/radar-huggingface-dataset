# tinyopsec/FluffyTail4b-GGUF

## Resumen

FluffyTail4b GGUF es la distribucion en formato GGUF del modelo MarkProMaster229/FluffyTail4b, un ajuste fino por merge de LoRA sobre Qwen3-4B-Instruct-2507. Lo publica el usuario tinyopsec en Hugging Face y su proposito es ofrecer versiones cuantizadas listas para ejecutar en llama.cpp, LM Studio y Ollama, sin necesidad de disponer de GPU de gran capacidad. El modelo esta orientado a conversacion en ruso con un tono calido y emocional, segun describe el propio autor.

La relevancia practica de esta publicacion es la disponibilidad de siete niveles de cuantizacion (de 16 bits a 2 bits) para un modelo de 4.022.468.096 parametros y una ventana de contexto declarada de 262.144 tokens, lo que permite desplegarlo desde un portatil con 8 GB de RAM hasta servidores con GPU, manteniendo la licencia Apache 2.0 del modelo original.

El repositorio ocupa 11,8 GB y no registra descargas en el momento de la consulta, por lo que debe considerarse una publicacion reciente y poco validada por la comunidad. No se han publicado resultados de benchmarks propios en la informacion disponible, y el autor remite a la model card del modelo base ajustado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3-4B-Instruct-2507, segun la model card) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (segun la model card) |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, Q2_K |
| Idiomas soportados | Ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

Tamano de cada cuantizacion, segun la model card:

| Fichero | Bits | Tamano aproximado | Uso recomendado |
|---|---|---|---|
| model_f16.gguf | 16 | 8,05 GB | Referencia en precision completa |
| model_q8_0.gguf | 8 | 4,28 GB | Casi sin perdida |
| model_q6_k.gguf | 6 | 3,31 GB | Alta calidad |
| model_q5_k_m.gguf | 5 | 2,89 GB | Alta calidad, compacto |
| model_q4_k_m.gguf | 4 | 2,50 GB | Equilibrado, recomendado |
| model_q3_k_m.gguf | 3 | 2,08 GB | Huella reducida |
| model_q2_k.gguf | 2 | 1,67 GB | Tamano minimo |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura del Qwen3-4B-Instruct-2507, es decir, un transformer denso de aproximadamente 4.000 millones de parametros. Mientras 4B-Instruct-2507 es la base, FluffyTail4b es un merge de LoRA entrenado sobre esa base. Los detalles del dataset de ajuste, el numero de tokens de entrenamiento, la composicion de los datos y la existencia o no de fases de RLHF o DPO no estan disponibles en la informacion proporcionada.

El cambio respecto al modelo base es de comportamiento: la model card describe un asistente en ruso de caracter calido, emocional y con personalidad fluffy. La cuantizacion GGUF no altera la arquitectura, solo reduce la precision numerica de los pesos para permitir la inferencia en CPU y GPU de consumo. La model card indica un contexto de 262.144 tokens, aunque el ejemplo de llama-cpp-python emplea n_ctx=8192, lo que sugiere que en la practica se recomienda un contexto mucho menor por consumo de memoria.

## Capacidades

- Generacion de texto conversacional multi-turno en ruso.
- Estilo de respuesta calido, emocional y con personalidad definida, segun la model card.
- Hereda las capacidades del modelo base Qwen3-4B-Instruct-2507 (razonamiento, codigo, matematicas), aunque no se documentan evaluaciones tras el ajuste.
- Soporte de chat con plantilla de mensajes (system, user, assistant) a traves de llama-cpp-python y llama-cli.
- Temperatura recomendada de 0,6; temperaturas mas bajas producen respuestas mas consistentes y mas altas, mayor variedad.
- Compatibilidad con endpoints de Hugging Face segun los tags del repositorio.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido con etiquetas think.

## Casos de uso

- Asistente conversacional en ruso para aplicaciones de chat: el modelo esta ajustado para conversacion en ruso con tono calido, y su cuantizacion Q4_K_M de 2,50 GB permite ejecutarlo en portatiles con 8 GB de RAM usando llama.cpp u Ollama.
- Prototipado rapido de personajes conversacionales: la personalidad definida en el ajuste permite generar respuestas con estilo consistente sin ingenieria de prompts extensa, configurando un system prompt en ruso.
- Despliegue local en escritorio mediante LM Studio: la model card documenta el uso directo cargando un fichero .gguf con temperatura 0,6, lo que simplifica la puesta en marcha para usuarios no tecnicos.
- Integracion en backend Python con llama-cpp-python: el ejemplo de create_chat_completion con n_ctx=8192 permite incorporar el modelo a servicios internos sin dependencia de APIs externas.
- Empaquetado en Ollama con Modelfile: el ejemplo del autor (`ollama create fluffytail4b -f Modelfile`) facilita distribuir el modelo en entornos de desarrollo con un comando.
- Experimentacion con cuantizaciones en investigacion: disponer de siete niveles (de F16 a Q2_K) permite medir la degradacion de calidad frente al tamano para un modelo transformer de 4B.
- Inferencia en CPU con memoria limitada: las versiones Q3_K_M (2,08 GB) y Q2_K (1,67 GB) permiten ejecutar el modelo en maquinas sin GPU para tareas de baja exigencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM o RAM estimada para inferencia, segun la cuantizacion: unos 1,67 GB para Q2_K, 2,08 GB para Q3_K_M, 2,50 GB para Q4_K_M, 2,89 GB para Q5_K_M, 3,31 GB para Q6_K, 4,28 GB para Q8_0 y 8,05 GB para F16, a los que hay que sumar la memoria de la clave-valor segun el contexto usado (por encima de los tamanos de fichero indicados).
- Cabe en GPU de consumo: con Q4_K_M (2,50 GB) entra con holgura en RTX 3060 12 GB, RTX 4060 8 GB y RTX 4090 24 GB; incluso F16 (8,05 GB) cabe en tarjetas de 12 GB o mas.
- GPU recomendadas: no disponible; la informacion proporcionada no especifica modelos de GPU objetivo, pero por tamano del modelo el despliegue tipico es en GPU de consumo o CPU.
- Opciones de despliegue documentadas: llama.cpp (llama-cli), llama-cpp-python, LM Studio y Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada. La comparacion directa mas obvia es con su propio linaje:

| Modelo | Parametros | Contexto | Licencia | Formato | Observaciones |
|---|---|---|---|---|---|
| tinyopsec/FluffyTail4b-GGUF | 4.022.468.096 | 262.144 tokens | Apache 2.0 | GGUF (7 cuantizaciones) | Ajuste conversacional en ruso |
| MarkProMaster229/FluffyTail4b | no disponible (mismo base de 4B) | no disponible | Apache 2.0 (segun model card citada) | Safetensors presumiblemente, no confirmado | Modelo ajustado original |
| Qwen/Qwen3-4B-Instruct-2507 | 4B, cifra exacta no disponible | no disponible en la informacion | no disponible en la informacion | no disponible | Modelo base del linaje |

No disponible: comparativa con modelos externos de la misma categoria y conclusiones de rendimiento relativo.

## Limitaciones y advertencias

- Idioma: el repositorio declara exclusivamente ruso (ru); el rendimiento en castellano u otros idiomas no esta documentado y previsiblemente sera inferior.
- Sesgos: al ser un ajuste con personalidad definida, puede producir respuestas sesgadas hacia el tono emocional y fluffy, poco adecuado para entornos profesionales o de atencion al cliente formal.
- Riesgo de alucinacion: no hay evaluaciones publicadas que cuantifiquen la tasa de alucinacion tras el ajuste; al tratarse de un modelo de 4B se espera una fiabilidad inferior a la de modelos mayores.
- Contexto: la model card declara 262.144 tokens, pero el ejemplo usa n_ctx=8192; usar contextos muy largos incrementara notablemente la memoria de la clave-valor y puede exceder el hardware disponible.
- Licencia: Apache 2.0 permite uso comercial segun los terminos de dicha licencia, pero debe verificarse la licencia efectiva del modelo base Qwen3-4B-Instruct-2507, que no se detalla en la informacion proporcionada.
- Advertencia de produccion: el repositorio tiene 0 descargas y 1 like en el momento de la consulta; no hay evidencia comunitaria de estabilidad o calidad de las cuantizaciones.
- No se documentan capacidades de tool calling ni de agentes; si la aplicacion las necesita, debe validarse empiricamente antes de asumir compatibilidad con Qwen3.
- Las cuantizaciones de 2 y 3 bits (Q2_K, Q3_K_M) implican perdida de calidad no medida en este modelo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/tinyopsec/FluffyTail4b-GGUF
- Modelo ajustado base: https://huggingface.co/MarkProMaster229/FluffyTail4b
- Modelo original Qwen3-4B-Instruct-2507: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
