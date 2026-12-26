# SYEDSHAAZ/Synapse-2-35B

## Resumen

Synapse-2-35B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por el usuario SYEDSHAAZ y publicado en Hugging Face el 21 de diciembre de 2026. Deriva del modelo base `Qwen/Qwen4-35B-A3B` mediante un adaptador, y se presenta como un modelo híbrido de atención lineal y memoria constante: las 40 capas mantienen un estado activo preasignado de 46,37 MB por secuencia y un crecimiento de caché KV de 0,00 MB por token, lo que elimina el aumento de memoria asociado a contextos largos.

El modelo combina 35 000 millones de parámetros totales con aproximadamente 3000 millones activos por token, lo que permite inferencias de bajo coste computacional. Su propuesta principal es ofrecer razonamiento directo sin tokens de borrador de tipo think (0 tokens think), con velocidades declaradas de más de 550 tokens por segundo en modo batched. El autor afirma que el modelo supera a alternativas de memoria constante y atención lineal híbrida como Nemotron-3-Nano, Kimi-Linear, Falcon-H1 o RWKV-7 en benchmarks de razonamiento, matemáticas y código.

Es relevante ahora porque aborda una de las limitaciones prácticas más importantes en despliegues de contexto largo: el coste de memoria del cache KV. Al mantener memoria plana en todas las capas sin sacrificar rendimiento en tareas de razonamiento, resulta interesante para despliegues de producción con presupuestos de VRAM ajustados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) híbrida con memoria constante O(1) y atención lineal (Synapse2ForCausalLM) |
| Parametros totales | 35B |
| Parametros activos | Aproximadamente 3B |
| Longitud de contexto | No disponible en la informacion proporcionada (la model card menciona escenarios de 256K tokens, pero no se especifica un maximo oficial) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (etiqueta `en` en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

Synapse-2-35B es una arquitectura híbrida de mezcla de expertos con atención lineal y estado recurrente de memoria constante. Segun la model card, las 40 capas del modelo operan en regimen O(1): las capas de atención completa se convierten en un estado activo fijo de 26,25 MB por secuencia y un estado sináptico de pesos rápidos, con un buffer preasignado total de 46,37 MB por secuencia y 0,00 MB por token de crecimiento en la caché KV. Esta configuracion elimina el escalado de memoria incluso a 256 000 tokens.

El modelo se construye sobre `Qwen/Qwen4-35B-A3B` como modelo base, con relación de adaptador (`base_model_relation: adapter`). No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni sobre técnicas de alineación como RLHF o DPO. La model card indica que todos los resultados de los nueve benchmarks completos proceden de los mismos pesos y configuracion, y que las 15 117 trazas de salida del modelo están publicadas en `eval_traces/` para verificación manual.

## Capacidades

- Generación de texto y razonamiento en una sola pasada, sin tokens de borrador de tipo think.
- Razonamiento matemático (GSM8K, MATH-500, AIME 2026, HMMT Feb 2026).
- Generación y evaluación de código (HumanEval).
- Conocimiento general y razonamiento científico (MMLU-Pro, GPQA Diamond).
- Seguimiento de instrucciones (IFEval, IFBench).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la etiqueta del modelo.
- Capacidad especial: memoria constante en todas las capas, sin crecimiento de caché KV por token, con estado fijo de 46,37 MB por secuencia.
- Compatible con la API de endpoints de Hugging Face (`endpoints_compatible`).

## Casos de uso

- Atención al cliente con conversaciones largas: el modelo puede mantener conversaciones multi-turno de hasta cientos de miles de tokens con un consumo de memoria constante de 46,37 MB por secuencia, ya que la caché KV no crece con la longitud del contexto.
- Despliegue en hardware con VRAM limitada: al activar solo unos 3B de parámetros por token y mantener estado constante, el modelo es adecuado para entornos donde los modelos híbridos tradicionales acumulan entre 1,3 y 5,1 GB de caché KV.
- Razonamiento matemático directo en producción: con un 96,21% en GSM8K y un 93,60% en MATH-500 sin tokens de borrador, puede integrarse en pipelines de resolución de problemas con latencia predecible.
- Generación de código asistida: con un 92,07% en HumanEval, puede servir como backend de autocompletado o generación de funciones dentro de herramientas de desarrollo.
- Procesamiento de documentos extensos: la ausencia de crecimiento de caché KV por token permite procesar contextos muy largos sin penalización de memoria.
- Inferencia de alta concurrencia: la model card declara más de 550 tokens por segundo en modo batched, lo que es adecuado para servicios con múltiples peticiones simultáneas.
- Evaluación de instrucciones y rúbricas: con un 83,55% en IFEval y un 29,00% en IFBench, puede utilizarse en tareas de verificación de cumplimiento de instrucciones.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor |
|---|---|---|
| GSM8K | pass@1 (0 tokens think) | 96,21% |
| MATH-500 | pass@1 (0 tokens think) | 93,60% |
| HumanEval | pass@1 (0 tokens think) | 92,07% |
| IFEval | Prompt-Level Loose | 83,55% (80,78% Strict) |
| MMLU-Pro | pass@1 (0 tokens think) | 80,12% |
| GPQA Diamond | pass@1 (0 tokens think) | 70,71% |
| AIME 2026 | pass@1 (0 tokens think) | 50,00% |
| HMMT Feb 2026 | pass@1 (0 tokens think) | 33,33% |
| IFBench | Prompt-Level Loose | 29,00% |

Los resultados son los declarados por el autor en el model-index. Según la model card, en MMLU-Pro supera a `gpt-oss-20b` (73,6%) y a Mistral Small 4 (78,0%); en MATH-500 supera a DeepSeek-V3.2 (685B-A37B, modo no thinking) con un 85,0%; y en HumanEval supera a Google Gemma 4 (31B Dense) con un 76,8%. No se disponen de resultados de benchmarks adicionales verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 35B parámetros totales y aproximadamente 3B activos, la cuantización en 4 bits requiere en torno a 18 GB de memoria para los pesos, aunque este dato no aparece en la información proporcionada.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: compatible con la librería `transformers` y con endpoints de Hugging Face. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información proporcionada.
- Latencia y throughput: la model card declara más de 550 tokens por segundo en modo batched. No se especifican latencias individuales.

## Comparativa con modelos similares

| Modelo | Parametros | Arquitectura | Contexto | Licencia | Memoria | Disponibilidad |
|---|---|---|---|---|---|---|
| Synapse-2-35B | 35B totales / ~3B activos | MoE híbrida, O(1) en 40 capas | No disponible | Apache 2.0 | 46,37 MB/seq, 0 MB/token | Hugging Face |
| NVIDIA Nemotron-3-Nano (30B-A3B) | 30B totales / ~3B activos | Híbrida lineal | No disponible | No disponible | Caché KV en capas de atención global | No disponible |
| Moonshot Kimi-Linear (48B-A3B) | 48B totales / ~3B activos | Híbrida lineal | No disponible | No disponible | Caché KV en capas de atención global | No disponible |
| TII Falcon-H1 (34B) | 34B | Híbrida lineal | No disponible | No disponible | Caché KV en capas de atención global | No disponible |
| RWKV-7 | No disponible | Recurrente O(1) | No disponible | No disponible | Plana | No disponible |

Según la model card, Synapse-2-35B supera a Nemotron-3-Nano, Kimi-Linear, Falcon-H1 y RWKV-7 en MMLU-Pro, MATH-500, HumanEval, GSM8K y GPQA Diamond (modo no thinking). No se dispone de datos comparativos independientes.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no disponible en la información proporcionada. El uso de razonamiento directo sin tokens de borrador de tipo think puede reducir la capacidad de autocorrección en tareas complejas.
- Limitaciones de contexto o idioma: el modelo está etiquetado únicamente para inglés; no se ha confirmado soporte para otros idiomas. La longitud máxima de contexto oficial no se especifica en la información disponible.
- Restricciones de licencia: la licencia Apache 2.0 permite uso comercial, modificación y redistribución con atribución.
- Caveats para producción: los 15 117 resultados de benchmarks proceden del propio autor y están declarados como no verificados (`verified: false` en el model-index). El modelo es un adaptador sobre `Qwen/Qwen4-35B-A3B`, por lo que su comportamiento depende de las condiciones del modelo base. El repositorio tiene un tamaño de 2,9 GB, lo que sugiere pesos cuantizados o en formato reducido; no se especifica qué cuantización contiene. Las capacidades de tool calling y agentes no están confirmadas en la documentación disponible.

## Enlaces

- Hugging Face: https://huggingface.co/SYEDSHAAZ/Synapse-2-35B
- Modelo base: Qwen/Qwen4-35B-A3B (referenciado en la model card, URL no proporcionada)
- Trazas de evaluación: `eval_traces/` dentro del repositorio del modelo
- Imagen comparativa de benchmarks: `./synapse2_hero_benchmarks.png` en el repositorio
