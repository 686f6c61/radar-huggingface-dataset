# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-sft-r6

## Resumen

El modelo `sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-sft-r6` es un ajuste fino (SFT) publicado en Hugging Face por el usuario sanggusti, derivado de un modelo base de la familia Qwen 3.5 con aproximadamente 2.000 millones de parametros (1.881.825.088 segun los pesos en safetensors). El identificador sugiere un entrenamiento orientado a tareas de razonamiento matematico en indonesio (gsm8k-id) con una variante de idioma "medium" y la iteracion r6, aunque la model card no documenta estos detalles de forma explicita.

Se trata de un modelo de generacion de texto con arquitectura transformer (tag `qwen3_5_text`), entrenado mediante SFT con la libreria TRL. El repositorio ocupa 3,9 GB y los pesos estan en formato safetensors, lo que facilita su carga con transformers y su despliegue en entornos estandar.

La relevancia de esta ficha es limitada por la escasez de informacion: la model card es la plantilla autogenerada de Hugging Face y no aporta datos sobre datos de entrenamiento, hiperparametros, licencia ni evaluacion. Se recomienda tratarlo como un checkpoint experimental de investigacion mas que como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen 3.5, tag `qwen3_5_text`) |
| Parametros totales | 1.881.825.088 (~1,88 B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; al ser safetensors admite conversion a GGUF/AWQ/GPTQ mediante herramientas externas |
| Idiomas soportados | no disponible (el identificador sugiere indonesio) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Pipeline | text-generation |
| Tamano del repositorio | 3,9 GB |
| Metodo de entrenamiento | SFT con TRL |

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformer decoder-only de la familia Qwen 3.5, segun el tag `qwen3_5_text` del repositorio. El modelo tiene 1.881.825.088 parametros, lo que lo situa en la gama de ~2B, adecuada para inferencia en GPU de consumo. No se dispone de informacion sobre el numero de capas, dimensiones ocultas, mecanismo de atencion ni si incorpora innovaciones como atencion lineal o decodificacion especulativa.

El entrenamiento se realizo mediante supervised fine-tuning (SFT) usando la libreria TRL, segun los tags del repositorio. El identificador `gsm8k-id` apunta a un dataset de problemas matematicos GSM8K traducido al indonesio, y el sufijo `s01c_language_medium` sugiere una configuracion experimental concreta (posiblemente un estudio de ablacion sobre idioma y dificultad). La model card no documenta el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO posterior. No se han publicado hiperparametros ni detalles del procedimiento.

## Capacidades

- Generacion de texto conversacional en formato chat (tag `conversational`).
- Razonamiento matematico basico, presumiblemente orientado a problemas tipo GSM8K en indonesio, aunque no hay evaluacion que lo confirme.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita.
- Capacidades multilingues: no documentadas; el identificador sugiere foco en indonesio.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.
- Compatibilidad con endpoints (`endpoints_compatible`), lo que permite desplegarlo en Inference Endpoints de Hugging Face.

## Casos de uso

- Investigacion sobre ajuste fino en dominios de bajos recursos: util como checkpoint de referencia para estudiar como el SFT sobre GSM8K traducido afecta al razonamiento matematico en indonesio.
- Experimentos de destilacion o comparacion de tecnicas de SFT: al ser un modelo pequeno (1,88 B), permite iterar rapidamente en ablaciones con TRL.
- Prototipado de asistentes educativos en indonesio: el modelo puede generar explicaciones paso a paso de problemas aritmeticos, aunque requiere validacion humana por el riesgo de alucinacion.
- Base para fine-tuning posterior: su tamano permite reentrenarlo en una unica GPU de consumo (por ejemplo, RTX 4090 con cuantizacion o bf16 con cuidado de memoria).
- Evaluacion de sesgos y calidad en modelos multilingues pequenos: sirve como caso de estudio de como se comporta un modelo de ~2B entrenado con datos traducidos.
- Despliegue en entornos con recursos limitados: al ocupar 3,9 GB en safetensors, puede servirse en CPU o GPU modesta mediante llama.cpp u Ollama tras conversion a GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 3,8 GB solo para pesos, mas overhead de activaciones y KV cache (estimacion orientativa de 5-6 GB para contextos moderados).
- VRAM estimada en cuantizacion 8 bits: ~2 GB; en 4 bits: ~1,2 GB (estimaciones a partir del numero de parametros, no verificadas).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para bf16 (RTX 3060 12 GB, RTX 4060 Ti, RTX 4090); A100/H100 no son necesarias pero acelerarian el throughput.
- Cabe en GPU de consumo: si, en la mayoria de GPU modernas con 8 GB o mas en bf16, y en GPU con 4 GB si se cuantiza a 4 bits.
- Opciones de despliegue: transformers (nativo), vLLM (si la arquitectura Qwen 3.5 esta soportada), llama.cpp/Ollama (previa conversion a GGUF), TGI (previa verificacion de compatibilidad), Hugging Face Inference Endpoints (tag `endpoints_compatible`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sanggusti/gsm8k-id-...-qwen35-2b-sft-r6 | 1,88 B | no disponible | no disponible | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,54 B | 32.768 tokens | Apache 2.0 | Hugging Face |
| Qwen2.5-3B-Instruct | 3,09 B | 32.768 tokens | Qwen Research License | Hugging Face |
| SmolLM2-1.7B-Instruct | 1,71 B | 8.192 tokens | Apache 2.0 | Hugging Face |

La comparativa es orientativa: no hay datos de rendimiento del modelo evaluado, por lo que solo se comparan parametros y disponibilidad. Los modelos Qwen y SmolLM2 son alternativas consolidadas con documentacion completa y licencias claras.

## Limitaciones y advertencias

- La model card es la plantilla autogenerada de Hugging Face; no hay informacion sobre sesgos, datos de entrenamiento ni evaluacion.
- Riesgo elevado de alucinacion en tareas fuera del dominio de entrenamiento (matematicas en indonesio), por la falta de documentacion y el tamano reducido.
- Licencia no disponible: no se puede garantizar el uso comercial sin consultar al autor.
- Idiomas soportados no documentados; el rendimiento en castellano o ingles es incierto.
- Longitud de contexto desconocida; no apto para tareas que requieran ventanas largas sin verificacion previa.
- Sin resultados de benchmarks: no hay evidencia publica de calidad.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; sin validacion por parte de la comunidad.
- Fecha de creacion futura (2026-12-09) en los metadatos, lo que puede indicar un error de registro o un repositorio de prueba.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-sft-r6
- Paper de referencia citado en la model card (Lacoste et al., 2019, sobre impacto ambiental): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental ML: https://mlco2.github.io/impact#compute
- Libreria TRL: https://github.com/huggingface/trl
- Libreria transformers: https://github.com/huggingface/transformers
