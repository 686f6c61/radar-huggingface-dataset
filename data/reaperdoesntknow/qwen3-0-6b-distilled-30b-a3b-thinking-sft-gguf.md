# reaperdoesntknow/Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT-GGUF

## Resumen

Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT-GGUF es la version cuantizada en formato GGUF del modelo reaperdoesntknow/Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT, un modelo de generacion de texto de 751 millones de parametros desarrollado por reaperdoesntrun / Convergent Intelligence LLC (Research Division). Se trata de un proceso de destilacion de conocimiento en dos etapas sobre la base Qwen/Qwen3-0.6B: primero destilando trazas de razonamiento del teacher Qwen/Qwen3-30B-A3B-Thinking-2507 en 6.122 muestras STEM de chain-of-thought, y despues aplicando SFT legal con el dataset Alignment-Lab-AI/Lawyer-Instruct.

El objetivo es ofrecer capacidades de razonamiento matematico, fisico y juridico en un tamano que quepa en dispositivos de borde, moviles e incluso smartwatches, con una compresion de 50x en parametros respecto al teacher (y aproximadamente 75x adicional con la cuantizacion Q4_K_M). El repositorio incluye cuatro cuantizaciones (F16, Q8_0, Q5_K_M y Q4_K_M) entre 400 MB y 1,3 GB, compatibles con llama.cpp, Ollama y LM Studio.

Su relevancia actual radica en la combinacion de destilacion de modelos MoE Thinking de gran escala hacia un modelo denso de 0.6B y la distribucion en GGUF para inferencia local sin GPU de gama alta. La licencia Apache 2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen/Qwen3-0.6B) |
| Parametros totales | 751.632.384 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (los ejemplos de la model card usan n_ctx=1024) |
| Tipos de cuantizacion | F16, Q8_0, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base sin cuantizar) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura transformer densa de Qwen3-0.6B y se ha entrenado en dos etapas. La Stage 1 (Thinking Teacher Distillation) destila conocimiento desde Qwen/Qwen3-30B-A3B-Thinking-2507, un modelo MoE de 30B con 3B activos, sobre 6.122 muestras de chain-of-thought STEM. El autor describe el uso de proof-weighted cross-entropy con pesos que bajan de 2,5x a 1,5x en tokens de derivacion, combinada con divergencia KL a temperatura 2.0, para transferir la estructura de deliberacion del teacher Thinking al estudiante.

La Stage 2 (Legal SFT) aplica fine-tuning supervisado sobre Alignment-Lab-AI/Lawyer-Instruct con una tasa de aprendizaje conservadora de 5e-6, con la intencion explicita de anadir razonamiento juridico sin degradar el backbone STEM. El autor menciona ademas un marco matematico propio denominado Discrepancy Calculus y Topological Knowledge Distillation, con un operador de discrepancia y una descomposicion BV que, segun afirma, quedan fijados en los pesos y se preservan tras la cuantizacion.

La ficha no indica si se empleo RLHF, DPO ni el numero total de tokens vistos durante el entrenamiento. El proceso de cuantizacion es el estandar de llama.cpp para los formatos F16, Q8_0, Q5_K_M y Q4_K_M.

## Capacidades

- Generacion de texto en ingles con modo conversacional (pipeline text-generation, tag conversational).
- Razonamiento encadenado (chain-of-thought) sobre problemas STEM, orientado por los prompts de derivacion del modelo.
- Razonamiento matematico y fisico gracias a la destilacion sobre muestras STEM.
- Razonamiento juridico general tras la Stage 2 legal SFT, limitado a conceptos generales segun el propio autor.
- Formato instructivo mediante los esquemas "### Instruction:" / "### Response:" y esquema de derivacion para problemas STEM.
- Ejecucion local en llama.cpp, Ollama, LM Studio y runtimes compatibles con GGUF.
- No se documenta soporte de tool calling / function calling.
- No se documenta soporte multilingue mas alla del ingles.
- No se documenta soporte de vision, audio ni agentes multi-paso.

## Casos de uso

- Tutoria STEM en dispositivos sin GPU dedicada: el modelo se ejecuta en Q4_K_M (400 MB) sobre portatiles o moviles, ofreciendo derivaciones paso a paso para problemas de matematicas y fisica.
- Asistencia juridica basica en paises anglofonos: explicacion de conceptos generales (por ejemplo, "promissory estoppel", diferencia entre felony y misdemeanor) a traves de los prompts de formato Instruction/Response del modelo.
- Inferencia en IoT y smartwatches: la cuantizacion Q4_K_M y Q5_K_M permiten desplegar el modelo en hardware de borde con menos de 1 GB de memoria, cada vez que la aplicacion no requiera conexion a la nube.
- Prototipado de cadenas de razonamiento: uso como componente de bajo coste en pipelines de evaluacion de chain-of-thought o en investigacion sobre destilacion.
- Aplicaciones de privacidad local: procesamiento de consultas sensibles (problemas legales o academicos) en local sin enviar datos a un servicio externo.
- Demos interactivas en LM Studio: carga directa de los GGUF para experimentar con el modelo en escritorio sin escribir codigo, util en demostraciones y formacion.
- Benchmarking de cuantizacion: comparacion de las cuatro variantes (F16, Q8_0, Q5_K_M, Q4_K_M) para medir el impacto de la precision en tareas de razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no reporta puntuaciones en MMLU, HumanEval, GSM8K ni en ninguna otra evaluacion estandar.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3 GB en F16, 700 MB en Q8_0, 500 MB en Q5_K_M y 400 MB en Q4_K_M; la memoria total necesaria incluye el contexto KV cache (no cuantificado en los ejemplos, donde se usa n_ctx=1024).
- GPU recomendadas: no se especifica ninguna; por tamano cabe en cualquier GPU consumer, incluidas RTX 3060, RTX 4090, RTX 5090 y GPUs integradas/mmales con suficiente memoria unificada.
- Si cabe en consumer GPU: si, en todas las cuantizaciones; tambien en CPU, telefonos y wearables segun la orientacion "edge/mobile/smartwatch" del autor.
- Opciones de despliegue: llama.cpp (CLI y enlace Python llama-cpp-python), Ollama mediante Modelfile, LM Studio y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles en la documentacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| reaperdoesntknow/Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT-GGUF | 751.632.384 | no disponible | Apache 2.0 | Cuantizado GGUF del modelo base; 4 precisiones |
| reaperdoesntknow/Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT | 751.632.384 | no disponible | Apache 2.0 | Modelo base en precision completa |
| reaperdoesntknow/Qwen3-0.6B-STEM-Proof-Distilled-Thinking | no disponible | no disponible | no disponible en la informacion | Solo Stage 1: backbone STEM sin SFT legal |
| reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT-GGUF | no disponible | no disponible | no disponible en la informacion | Variante 1.7B GGUF del mismo autor |
| Qwen/Qwen3-30B-A3B-Thinking-2507 | 30B (3B activos) | no disponible | no disponible en la informacion | Teacher original, modelo MoE de mayor escala |

## Limitaciones y advertencias

- Capacidad limitada por el tamano: el propio autor advierte que 0.6B es una restriccion dura de capacidad; las pruebas multi-paso por encima de aproximadamente 8 pasos se degradan.
- Riesgo de alucinacion: el modelo comete errores que modelos mayores evitan; conviene verificar toda salida critica.
- Razonamiento juridico superficial: cubre conceptos generales, pero carece de matices y no sustituye a un abogado con licencia.
- Uso exclusivamente en ingles: el modelo esta entrenado solo con ingles segun los metadatos del Hub.
- Prompts especificos: para obtener resultados utiles hay que respetar el formato Instruction/Response o el formato de derivacion STEM del modelo; no se garantiza buen rendimiento en otros formatos de chat.
- Longitud de contexto: no se documenta; los ejemplos usan 1024 tokens, por lo que la ventana real puede ser mas pequena que la del Qwen3-0.6B original.
- Encaje en la licencia Apache 2.0: permite uso comercial sin restricciones remotas, pero el modelo hereda los sesgos de los datos de entrenamiento del teacher y de los datasets de destilacion y SFT, no evaluados en la documentacion.
- Solapamiento de arquitectura: el modelo es una destilacion no oficial de Qwen y no cuenta con respaldo de Alibaba; conviene validar la calidad real frente al Qwen3-0.6B original antes de produccion.
- No se documentan evaluaciones de seguridad o de alineacion (ni RLHF/DPO).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT-GGUF
- Modelo base (sin cuantizar): https://huggingface.co/reaperdoesntknow/Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT
- Variante Stage 1: https://huggingface.co/reaperdoesntknow/Qwen3-0.6B-STEM-Proof-Distilled-Thinking
- Variante 1.7B GGUF: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT-GGUF
- Base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Teacher Qwen3-30B-A3B-Thinking-2507: https://huggingface.co/Qwen/Qwen3-30B-A3B-Thinking-2507
- Dataset SFT legal: https://huggingface.co/datasets/Alignment-Lab-AI/Lawyer-Instruct
- llama.cpp: https://github.com/ggerganov/llama.cpp
- LM Studio: https://lmstudio.ai/
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Sitio del desarrollador: https://convergentintel.com
