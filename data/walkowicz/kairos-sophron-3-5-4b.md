# Walkowicz/kairos-sophron-3.5-4b

## Resumen
Kairos Sophron 3.5 · 4B es un modelo especializado en ingenieria de software, con foco en edicion de codigo, clean code y verificacion, publicado por el usuario Walkowicz en Hugging Face. Se distribuye en formato GGUF y se ha fine-tuneado a partir del modelo base nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16, un modelo de arquitectura de tipo looped nGPT con aproximadamente 3.975 millones de parametros de pesos completos.

El modelo se ha entrenado mediante un pipeline de tres etapas sin destilacion: SFT de doble modo (r=32, tbptl=2), DPO de alto contraste y GRPO con RLVR y siete verificadores de ejecucion. Esta orientado a tareas de revision y correccion de codigo, razonamiento multi-paso y verificacion, con soporte bilingue ingles y portugues (PT-BR), y declara capacidades de escalado de profundidad recurrente con k = 1, 2 y 4, cache KV con last_loop y abstencion epistemica calibrada.

Es relevante porque combina un modelo de 4B con tecnicas de refuerzo ejecutivamente verificado y cuantizacion imatrix binacional, lo que permite ejecutarlo en hardware modesto, incluyendo Apple Silicon mediante una edicion MLX especifica, y con una licencia OpenMDW 1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de tipo looped nGPT (Dory), con profundidad recurrente escalable (k = 1, 2, 4) |
| Parametros totales | 3.975.229.440 (~4B) |
| Parametros activos | No aplica: no es un modelo MoE |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con imatrix binacional; se cita tambien el formato MLX en el repositorio hermano; la model card no detalla niveles concretos (Q4_K_M, Q8_0, etc.) |
| Idiomas soportados | Ingles (en) y portugues (pt, variante PT-BR) |
| Licencia | OpenMDW 1.1 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (repositorio principal), con edicion MLX paralela; tambien etiqueta PT en los metadatos |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura Dory1.0 de NVIDIA, descrita como looped nGPT: un transformer que reutiliza bloques y permite escalar la profundidad de computo de forma recurrente sin aumentar el numero de parametros. El fine-tuning introduce escalado de profundidad recurrente con valores k = 1, 2, 4, cache KV con last_loop y abstencion epistemica calibrada. La referencia asociada a la arquitectura remite al paper arXiv:2312.12450.

El entrenamiento se realizo con un pipeline de tres etapas sin destilacion: primero SFT de doble modo con rango LoRA r=32 y tbptl=2; después DPO de alto contraste; y finalmente GRPO con RLVR y siete verificadores de ejecucion. No se han publicado detalles sobre el numero de tokens, la composicion del dataset ni el uso de RLHF convencional en la informacion disponible. Los pesos GGUF se publican con cuantizacion imatrix binacional y proteccion Archeion.

## Capacidades
- Generacion de texto tecnico en ingles y portugues (PT-BR).
- Edicion de codigo y tareas de clean code.
- Verificacion de codigo y comprobaciones guiadas por ejecucion.
- Razonamiento multi-paso y resolucion de tareas de programacion.
- Capacidad de abstencion epistemica calibrada, orientada a evitar respuestas inventadas cuando el modelo no dispone de informacion.
- Escalado de profundidad recurrente con k = 1, 2 y 4 para ajustar el coste de computo.
- Soporte de conversacion multi-turno (etiqueta "conversational").
- Compatibilidad con llama.cpp y Ollama, y con endpoints compatibles del Hub.
- No se declaran capacidades de vision, audio ni tool calling en la informacion disponible.

## Casos de uso
- Revision de codigo automatizada: el modelo esta orientado a clean code y verificacion, por lo que puede emplearse en pipelines de revision de pull requests para detectar problemas de estilo y correccion.
- Edicion de codigo asistida en editor o IDE: su tamano de 4B y su distribucion en GGUF permiten ejecutarlo localmente con llama.cpp u Ollama para autocompletar y corregir fragmentos de codigo.
- Verificacion de cambios en CI/CD: las capacidades de verificacion y su entrenamiento con verificadores de ejecucion lo hacen adecuado para comprobar parches o sugerencias antes de fusionar cambios.
- Asistencia tecnica bilingue EN/PT-BR: equipos con documentacion o soporte en portugues de Brasil e ingles pueden usar un unico modelo para consultas de programacion en ambos idiomas.
- Ejecucion en portatiles Apple Silicon: la edicion MLX especifica permite desplegar el modelo en Mac con memoria unificada sin GPU dedicada.
- Prototipado de agentes de programacion en local: sus capacidades de razonamiento multi-paso y conversacion permiten construir asistentes de codigo en entornos sin conexion o con requisitos de privacidad.
- Evaluacion de tecnicas de RLVR: investigadores pueden replicar o comparar el pipeline SFT + DPO + GRPO con verificadores de ejecucion sobre un modelo base de 4B.

## Benchmarks y rendimiento
Los datos publicados en la model card son parciales y se refieren a suites propias y de evaluacion concreta. No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

| Benchmark | Resultado | Notas |
|---|---|---|
| Clean-Code Gate (suite_v1) | 26/40 (65,0%) | Con k=4: 26/40 semantico |
| Clean-Code Gate, held-out | 16/20 (80,0%) | Subconjunto reservado de 20 casos |
| AA-Omniscience (Full 300) | 70,8% | Precisión 4,0%; abstencion 68,0% (frente a 0% en la version 3.0) |
| IFBench Strict (Full 300) | 28,7% (86/300) | Etiqueta "Official" |

No hay tabla comparativa frente a modelos similares en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita. Como referencia por tamano, un modelo de ~4B en GGUF suele requerir entre 3 y 5 GB en cuantizaciones de 4 bits y entre 8 y 9 GB en 8 bits, pero la model card no publica cifras concretas.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: previsiblemente si en cuantizaciones GGUF de 4 a 8 bits, aunque no se especifican modelos concretos.
- Opciones de despliegue: llama.cpp, Ollama, endpoints compatibles del Hub y MLX en Apple Silicon (repositorio hermano).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se dispone de datos de comparacion con alternativas concretas en la informacion proporcionada. Como referencia estructural, el propio modelo base nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16 comparte arquitectura y tamano, pero no se ha publicado una comparativa de rendimiento frente a el.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kairos Sophron 3.5 · 4B | ~4B | No disponible | OpenMDW 1.1 | Hugging Face (GGUF y MLX) |
| nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16 | ~4B | No disponible | No disponible en la informacion | Hugging Face (BF16) |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Cobertura linguistica limitada a ingles y portugues (PT-BR); no se declara soporte de castellano.
- Riesgo de alucinacion: aunque incorpora abstencion epistemica calibrada, la precision medida en AA-Omniscience es muy baja (4,0%), por lo que no debe usarse como fuente factual.
- IFBench Strict se situa en 28,7%, lo que indica que el seguimiento estricto de instrucciones es limitado.
- La longitud de contexto no esta publicada, lo que dificulta planificar casos de uso con ventanas largas.
- El resultado Clean-Code Gate (65,0%) procede de una suite propia; conviene validarlo con pruebas internas.
- Licencia OpenMDW 1.1: antes de usarlo comercialmente hay que revisar sus condiciones, ya que el Hub la etiqueta como "other".
- Es un fine-tune de un modelo base de 4B; puede heredar sesgos y limitaciones del modelo Dory original.
- La cuantizacion GGUF con imatrix reduce el tamano, pero puede introducir perdida de precision en tareas de codigo sensibles.
- No se declaran capacidades de tool calling ni de vision, lo que limita su integracion directa en agentes con herramientas externas.
- Los datos de latencia y throughput no estan disponibles para planificacion de produccion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Walkowicz/kairos-sophron-3.5-4b
- Edicion MLX: https://huggingface.co/Walkowicz/kairos-sophron-3.5-4b-mlx
- Benchmark completo: https://huggingface.co/Walkowicz/kairos-sophron-3.5-4b/blob/main/BENCHMARK.md
- Dataset card: https://huggingface.co/Walkowicz/kairos-sophron-3.5-4b/blob/main/DATASET_CARD.md
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Paper de arquitectura citado: https://arxiv.org/abs/2312.12450
