# srinath-j/Qwen3-1.7B-Wordle-SFT-GRPO-v2

## Resumen

Qwen3-1.7B-Wordle-SFT-GRPO-v2 es un ajuste fino del modelo Qwen3 de 1,7 mil millones de parametros, publicado por el usuario srinath-j en Hugging Face. Se trata de un experimento de post-entrenamiento en dos fases: primero un ajuste supervisado (SFT) y despues un entrenamiento con GRPO (Group Relative Policy Optimization) sobre el modelo base srinath-j/Qwen3-1.7B-Wordle-SFT-GRPO. El objetivo declarado por los metadatos y el espacio asociado (openenv-wordle-static) es especializar el modelo en la resolucion del juego de palabras Wordle mediante razonamiento interactivo.

El modelo es relevante como caso practico de aplicacion de tecnicas de aprendizaje por refuerzo (GRPO, popularizada por DeepSeekMath) a un modelo pequeno de la familia Qwen3, con todas las herramientas del ecosistema TRL de Hugging Face. Su tamano reducido (1,72 mil millones de parametros) permite ejecutarlo en GPU de consumo, lo que lo convierte en un ejemplo accesible para investigar el efecto de RL sobre tareas de razonamiento estructurado y juego de adivinanza de palabras.

Al estar publicado como experimento personal con pocas descargas (131) y sin metricas de evaluacion en la model card, debe considerarse una ficha de caracter exploratorio y de investigacion, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) |
| Parametros totales | 1.720.574.976 (~1,72 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (hereda la de Qwen3-1.7B, no especificada en la card) |
| Tipos de cuantizacion | No disponible (solo se ofrecen pesoss en safetensors; no hay GGUF ni cuantizaciones publicadas en la informacion disponible) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible (la card indica "licence: license" sin identificar la licencia concreta) |
| Formato de pesos | safetensors (repo de 37,9 GB) |
| Libreria | transformers |
| Etiquetas | text-generation-inference, endpoints_compatible, conversational |
| Modelo base | srinath-j/Qwen3-1.7B-Wordle-SFT-GRPO |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-1.7B, un transformer decoder-only con atencion causal estandar de la familia Qwen3 de Alibaba. Sobre esa base, el autor ha aplicado un pipeline de post-entrenamiento en dos etapas: un SFT (supervised fine-tuning) sobre el modelo base y, a continuacion, un refinamiento con GRPO, una variante de aprendizaje por refuerzo sin modelo critico que evalua grupos de respuestas generadas y estima ventajas relativas dentro de cada grupo. La combinacion "SFT-GRPO" aparece explicitamente en el nombre del modelo y en las etiquetas (grpo, trl).

No se publican en la model card detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO adicionales. La informacion disponible indica que el entrenamiento se realizo con TRL 1.16.0, Transformers 5.27.1, PyTorch 2.11.0, Datasets 5.2.0 y Tokenizers 0.23.3, y que el experimento esta vinculado a un espacio de Trackio (openenv-wordle-static) para el registro del entrenamiento. La referencia tecnica citada para GRPO es el articulo DeepSeekMath (arXiv:2402.03300).

## Capacidades

- Generacion de texto conversacional: la model card incluye un ejemplo de uso con `pipeline("text-generation")` y formato de mensajes de chat.
- Razonamiento interactivo orientado a Wordle: el nombre, el espacio asociado y las etiquetas indican que el ajuste persigue mejorar la resolucion del juego de adivinanza de palabras con restricciones de retroalimentacion.
- Formato de chat: etiquetas "conversational" y ejemplo con lista de diccionarios `{"role": "user", "content": ...}`.
- Compatible con text-generation-inference y endpoints de Hugging Face (`endpoints_compatible`).
- Entrenado con tecnicas de RL (GRPO) que suelen favorecer razonamiento paso a paso y cadenas de pensamiento; no obstante, no hay confirmacion explicita en la informacion proporcionada sobre el uso de modo "thinking" ni etiquetas think.
- Capacidades multilingues: no disponibles (idiomas no especificados).
- Soporte de tool calling, vision, audio o agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre GRPO en modelos pequenos: sirve como referencia reproducible para estudiar como el aprendizaje por refuerzo con recompensas de tarea mejora el razonamiento en modelos de 1,7 B, usando TRL y el espacio de Trackio como registro.
- Prototipado de juegos de palabras o puzzles de texto: integracion en un bucle de interaccion tipo Wordle donde el modelo propone palabras y recibe retroalimentacion de aciertos y posiciones; el ajuste especifico en la tarea es el motivo por el que se eligiria este modelo frente al Qwen3 base.
- Generacion de datos sinteticos de partidas de Wordle: uso del modelo para producir trazas de razonamiento paso a paso que puedan emplearse como datos de entrenamiento para modelos mas grandes o para sistemas de evaluacion.
- Evaluacion de tecnicas de RL aplicadas a tareas con reglas estrictas: comparar trayectorias de respuestas antes y despues de GRPO en un entorno controlado, un caso clasico de investigacion en "open environment" (como sugiere el espacio openenv).
- Demostraciones educativas de post-entrenamiento: ejemplo practico de un pipeline completo (SFT + GRPO) con comandos de transformers y TRL, adecuado para talleres o cursos sobre fine-tuning.
- Inferencia en entornos con recursos limitados: al ocupar ~1,72 B de parametros, puede ejecutarse en GPUs de consumo para experimentos de generacion conversacional sin infraestructura de datacenter.
- (Opcional) Despliegue experimental via text-generation-inference o endpoints de Hugging Face para pruebas rapidas de chat.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas especificas de Wordle (como tasa de exito o numero medio de intentos).

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: ~3,4 GB solo de pesos mas overhead de activaciones y caché KV; en la practica, 4-6 GB en GPU de consumo.
- Cuantizaciones disponibles: no publicadas en la informacion; si se generaran mediante llama.cpp o bitsandbytes podrian reducirse a ~1-2 GB en 4 bits, pero no es un artefacto oficial del repo.
- GPU recomendadas: RTX 3060/4060 (8-12 GB), RTX 4090, A100, H100 para despliegues con TGI o vLLM.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas en FP16 y en 4 GB o mas con cuantizacion.
- Opciones de despliegue: `transformers` con `pipeline("text-generation")` (ejemplo oficial), text-generation-inference (etiqueta TGI), endpoints de Hugging Face; vLLM, llama.cpp y Ollama son compatibles teoricamente con el formato pero no se documentan en la informacion disponible.
- Latencia y throughput: no disponibles (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| srinath-j/Qwen3-1.7B-Wordle-SFT-GRPO-v2 | 1,72 B | no disponible | no disponible | Hugging Face, 131 descargas |
| srinath-j/Qwen3-1.7B-Wordle-SFT-GRPO (base del ajuste) | ~1,7 B | no disponible | no disponible | Hugging Face |
| Qwen3-1.7B (modelo original de Alibaba) | 1,7 B | no disponible en esta ficha | Licencia de Qwen3 (no verificada aqui) | Hugging Face, ampliamente descargado |
| DeepSeekMath 7B (referencia de GRPO) | 7 B | no disponible | no disponible | Hugging Face |

Notas: la comparativa se limita a nombres y familias porque no se dispone de datos de benchmarks ni de contexto para ninguno en la informacion proporcionada. El modelo de este ficha esta especializado en Wordle, mientras que Qwen3-1.7B es de proposito general; la eleccion dependera de si se busca el comportamiento especifico de tarea o la polivalencia.

## Limitaciones y advertencias

- Licencia no identificada: la card indica "licence: license" sin especificar terminos; no puede asumirse uso comercial sin verificar con el autor.
- Modelo de investigacion con muy pocas descargas (131) y sin evaluaciones publicadas: no hay evidencia objetiva de su calidad ni de su robustez fuera de la tarea de Wordle.
- Especializacion potencial: el ajuste en Wordle puede degradar capacidades generales del Qwen3 base (olvido catastrofico), aunque no hay datos que lo confirmen.
- Riesgo de alucinacion y de respuestas incoherentes en tareas ajenas al dominio de entrenamiento, especialmente en un modelo de 1,7 B con RL.
- Idiomas no especificados: no hay garantia de buen rendimiento en castellano ni en otros idiomas distintos del ingles (probable idioma de los datos de Wordle).
- Contexto no documentado: no se indica la longitud maxima soportada en esta ficha; hereda la de Qwen3-1.7B, que el lector debe consultar en la ficha original.
- Repo de 37,9 GB para un modelo de 1,72 B: el tamano sugiere la presencia de multiples checkpoints o artefactos de entrenamiento; conviene revisar los archivos antes de descargar para no consumir almacenamiento innecesario.
- Sin soporte documentado de tool calling, agentes o multimodalidad; no asumir estas capacidades.
- Uso en produccion: no recomendado sin evaluacion propia y sin aclarar la licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/srinath-j/Qwen3-1.7B-Wordle-SFT-GRPO-v2
- Modelo base del ajuste: https://huggingface.co/srinath-j/Qwen3-1.7B-Wordle-SFT-GRPO
- Espacio de Trackio asociado: https://huggingface.co/spaces/srinath-j/openenv-wordle-static-c76f82
- Paper de GRPO (DeepSeekMath): https://huggingface.co/papers/2402.03300 (arXiv:2402.03300)
- Repositorio TRL: https://github.com/huggingface/trl
