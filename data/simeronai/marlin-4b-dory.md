# SimeronAI/Marlin-4B-Dory

## Resumen

Marlin-4B-Dory es un modelo de lenguaje de 4.116.202.816 parametros desarrollado por Simeron Technologies (Konstantinos Sarantinos y Gregory Sarantinos) mediante autodestilacion pura sobre el modelo base NVIDIA Nemotron-Labs-Dory2.0-4B-BF16. Se trata de un modelo de arquitectura "looped" (recurrente en profundidad, `Dory2ForCausalLM`) de 52 capas que conserva exactamente la arquitectura del modelo original sin anadir parametros nuevos, y que ha sido entrenado con el metodo Marlin KV-memory (arXiv:2612.39723) sin datos de profesor externo: todas las trazas de entrenamiento provienen de rollouts del propio Dory 2.0-4B destilados en su modo recurrente rapido `K=2`.

Su relevancia practica reside en la mejora sustancial sobre el modelo base en modo rapido `K=2`: MATH-500 pasa del 21,4% al 70,0% (+48,6 puntos porcentuales), HumanEval del 81,7% al 88,4% y la media de seis examenes del 51,8% al 61,1%. Ademas, el modo "drop-in" `k=1` iguala o supera al modo forzado `B=256` en los seis examenes principales con un 12% menos de tokens, y reduce la longitud visible de respuesta en GPQA de 495,3 a 5,0 tokens por pregunta. El modelo esta orientado a generacion de texto en ingles y se distribuye bajo licencia OpenMDW-1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Dory2ForCausalLM` (transformer con bucle recurrente en profundidad), 52 capas |
| Parametros totales | 4.116.202.816 (4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (`en`) |
| Licencia | OpenMDW-1.1 (`license: other`, `license_name: openmdw-1.1`) |
| Formato de pesos | safetensors (libreria `transformers`; tamano del repo 8,3 GB) |

Datos arquitectonicos adicionales: hidden size de 3.072, 24 cabezas de atencion Q y 8 cabezas KV, vocabulario de 131.072 tokens.

## Arquitectura y entrenamiento

Marlin-4B-Dory mantiene la arquitectura exacta del modelo base `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16`: 52 capas con bucle recurrente en profundidad, hidden size de 3.072, 24 cabezas de atencion Q y 8 KV, vocabulario de 131.072 y contexto de 262.144 tokens. El modelo no anade parametros arquitectonicos respecto al base. El entrenamiento se realizo con el metodo Marlin KV-memory descrito en arXiv:2612.39723, basado en autodestilacion pura: todas las trazas de entrenamiento proceden de los propios rollouts de NVIDIA Dory 2.0-4B destilados en su modo recurrente rapido `K=2`, sin datos de un profesor externo. Esto aisla la ganancia atribuible al metodo Marlin frente a la del modelo base.

El modelo incorpora las etiquetas de "silent-reasoning" (razonamiento silencioso) y "self-distillation" en su configuracion. El modo `K=2` es el modo recurrente rapido evaluado de forma comparativa; el modo `k=1` es un modo "drop-in" que iguala o supera al modo forzado `B=256` en los seis examenes principales con un 12% menos de tokens. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto en ingles con soporte conversacional.
- Razonamiento matematico avanzado: MATH-500 al 70,0% en modo `K=2`, GSM8K al 87,2% en evaluacion extendida (`k=8`, `K=2`).
- Generacion de codigo: HumanEval al 88,4%, MBPP al 73,5-73,9%, LiveCodeBench v6 al 25,7%.
- Razonamiento cientifico: GPQA Diamond al 37,9-39,4%.
- Instrucciones: IFEval con 71,2% en prompt strict.
- Razonamiento silencioso ("silent-reasoning"): respuestas visibles muy cortas (5,0 tokens por pregunta en GPQA frente a 495,3 del base) gracias a las etiquetas think internas.
- Modo recurrente rapido `K=2` y modo "drop-in" `k=1`.
- Capacidades multilingues limitadas al ingles.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Vision y audio: no disponibles.

## Casos de uso

- Razonamiento matematico en produccion: el modelo resuelve problemas de MATH-500 con un 70,0% de acierto en modo `K=2`, lo que lo hace adecuado para tutoria automatica de matematicas o verificacion de ejercicios donde el modelo base fallaba (21,4%).
- Generacion de codigo asistida: con HumanEval al 88,4% y MBPP al 73,9%, puede integrarse en asistentes de programacion o pipelines de revision de codigo donde se requiera alta tasa de correccion en funciones cortas.
- Razonamiento cientifico con respuestas concisas: la longitud visible de respuesta de 5,0 tokens por pregunta en GPQA permite desplegar el modelo en escenarios de alta concurrencia donde se necesita una respuesta breve y precisa sin cadenas de razonamiento visibles largas.
- Evaluacion y benchmarking de modelos recurrentes: al conservar la arquitectura exacta del base y solo cambiar los pesos, sirve como referencia controlada para medir el efecto del metodo Marlin KV-memory en modelos looped.
- Sistemas de preguntas y respuestas con contexto largo: la ventana de 262.144 tokens permite procesar documentos extensos, informes tecnicos o bases de codigo completas en una sola pasada.
- Clasificacion y resolucion de problemas de nivel universitario: los resultados en MMLU-Redux (78,2%), MMLU-Pro (60,3%) y CRUXEval (35,5%) lo hacen util para tareas de evaluacion academica automatizada.
- Despliegue en entornos con presupuesto de tokens ajustado: el modo `k=1` ofrece la misma precision que `B=256` con un 12% menos de tokens, reduciendo coste de inferencia en servicios de generacion de texto.

## Benchmarks y rendimiento

Evaluacion zero-shot greedy en modo `K=2` sobre GPQA Diamond (N=198), MATH-500 (N=500), HumanEval (N=164), MBPP (N=257), IFEval (N=541), LiveCodeBench v6 (N=175) y HMMT 25 (N=30). Los logs estan en `.eval_results/`.

| Benchmark | Metrica | Marlin-4B-Dory | Dory 2.0-4B (NT K=2) | Dory 2.0-4B (B=256 K=2) | Drop-In `k=1` |
|---|---|---|---|---|---|
| GPQA Diamond | Pass@1 | 37,9 | 34,8 | 38,4 | 39,4 |
| MATH-500 | Pass@1 | 70,0 | 21,4 | 46,8 | 68,2 |
| HMMT 25 | Pass@1 | 10,0 | 0,0 | 0,0 | N/A |
| HumanEval | Pass@1 | 88,4 | 81,7 | 60,4 | 88,4 |
| MBPP | Pass@1 | 73,5 | 72,8 | 66,1 | 73,9 |
| IFEval | Prompt Strict | 71,2 | 74,5 | 57,3 | 70,8 |
| LiveCodeBench v6 | Pass@1 | 25,7 | 25,7 | 21,7 | 25,1 |
| Media 6 examenes (excl. HMMT) | Mean (%) | 61,1 | 51,8 | 48,4 | 61,0 |
| Tokens totales medios (`K=2`) | Tokens / Q | 442,4 | 256,2 | 503,5 | 444,2 |
| Longitud visible GPQA | Vis Tok / Q | 5,0 | 495,3 | 13,3 | 5,0 |

Evaluacion extendida (`k=8`, `K=2`): MMLU-Redux 78,2; MMLU-Pro 60,3; GSM8K 87,2; CRUXEval 35,5.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 4.116.202.816 parametros en BF16 el peso completo ocupa aproximadamente 8,2 GB, por lo que se requiere al menos ese espacio mas la memoria de activaciones y KV cache.
- GPU recomendadas: no disponible. La evaluacion del modelo base se realizo en H100 PCIe y la evaluacion v2 de Marlin en H200 NVL.
- Cabe en GPU de consumo: no disponible de forma explicita; con 8,3 GB de repo en safetensors seria viable en GPUs consumer de 16 GB o superiores si se cuantiza, pero no hay datos publicados.
- Opciones de despliegue: `transformers` (libreria declarada). Otras opciones como vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput estimados: no disponible. Se conoce el consumo de tokens por pregunta (442,4 en `K=2`, 444,2 en `k=1`) pero no la latencia en segundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 | HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Marlin-4B-Dory | 4,1B | 262.144 | 70,0 | 88,4 | OpenMDW-1.1 | Hugging Face |
| NVIDIA Dory 2.0-4B (base) | 4,1B | 262.144 | 21,4 | 81,7 | no disponible | Hugging Face |
| NVIDIA Dory 2.0-4B (B=256 K=2) | 4,1B | 262.144 | 46,8 | 60,4 | no disponible | Hugging Face |

La comparativa se limita al modelo base y sus modos de inferencia, ya que no se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de factualidad o alucinacion; el modelo es un derivado autodestilado del base y hereda sus limitaciones.
- Limitaciones de contexto o idioma: solo soporta ingles (`en`); no se declara soporte multilingue.
- Restricciones de licencia: OpenMDW-1.1 (`license: other`); las condiciones concretas de uso comercial deben consultarse en https://openmdw.ai/license/1-1/. Al ser un finetune del modelo base de NVIDIA, pueden aplicarse restricciones adicionales del modelo original.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes en el Hub en el momento de la ficha, lo que indica ausencia de validacion por parte de la comunidad. La evaluacion se realizo en modo zero-shot greedy y no se han publicado resultados con sampling ni en tareas de tool calling o agentes. El modelo requiere `transformers` y la arquitectura `Dory2ForCausalLM`, por lo que la compatibilidad con otros motores de inferencia no esta garantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SimeronAI/Marlin-4B-Dory
- Paper (arXiv:2612.39723): https://arxiv.org/abs/2612.39723
- Pagina del paper en Hugging Face: https://huggingface.co/papers/2612.39723
- Repositorio GitHub: https://github.com/simeronAI/marlin
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
