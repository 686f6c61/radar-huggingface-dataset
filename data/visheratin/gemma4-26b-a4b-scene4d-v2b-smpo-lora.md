# visheratin/gemma4-26b-a4b-scene4d-v2b-smpo-lora

## Resumen

El modelo `gemma4-26b-a4b-scene4d-v2b-smpo-lora` es un adaptador LoRA de la segunda etapa (Stage 2) de un pipeline de ajuste fino sobre `google/gemma-4-26B-A4B-it`, desarrollado por el usuario visheratin en el marco de la competicion White Circle Halo (pista `ft-gemma`). El adaptador se entrena sobre el checkpoint fusionado de la etapa 1 (`visheratin/gemma4-26b-a4b-scene4d-v2b`) y aplica la tecnica SMPO (Smooth Margin Preference Optimization) implementada en White Circle Halo 1.3.0. Su proposito es mejorar la generacion de descripciones y reconstrucciones de escenas 4D (Scene4D) a partir de entradas imagen-texto.

El modelo hereda la arquitectura de Gemma 4 26B-A4B, un transformer con mezcla de expertos (MoE) de 26 mil millones de parametros totales y aproximadamente 4 mil millones de parametros activos por token, con capacidad nativa de procesamiento de imagen y texto. El adaptador LoRA congela la torre de vision y ajusta unicamente las proyecciones de atencion y las capas MLP del modelo de lenguaje, con rango 32 y alpha 64.

La relevancia de esta ficha radica en que documenta un flujo de trabajo completo de ajuste fino en dos etapas (SFT seguido de optimizacion de preferencias con margen suave) sobre un modelo multimodal de gran tamano, con resultados medidos en un benchmark propio (`eval_v2`) y en tareas generales (GSM8K, AI2D, MMLU). El adaptador esta pensado para fusionarse con el checkpoint base antes de su despliegue en vLLM o Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), multimodal imagen-texto (Gemma 4 26B-A4B) |
| Parametros totales | 26 mil millones (modelo base) |
| Parametros activos | aproximadamente 4 mil millones (MoE) |
| Longitud de contexto | no disponible (el entrenamiento usa `max_length=14336`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Gemma 4 26B-A4B, un transformer MoE multimodal con atencion mixta y expertos agrupados nativos, tal como indica la model card al referirse al formato de LoRA de Halo. El adaptador LoRA tiene rango 32, alpha 64 y dropout 0.0, y aplica sobre las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`, manteniendo congelada la torre de vision. El repositorio ocupa 2.0 GB.

El entrenamiento de esta segunda etapa usa SMPO (Smooth Margin Preference Optimization) con `loss_type=smooth_lower_bound`, `beta=1.0`, `target_margin=0.4`, `initial_margin=0.2`, `chosen_sft_ratio=0.75` y `lower_clip_percentile=0.02`. El dataset combina 816 pares de alto margen extraidos de 6400 rollouts de la etapa 1 (`visheratin/halo-scene4d-smpo-v2b`) con fragmentos de imagen de `visheratin/halo-scene4d-sft`. El schedule es de 2 epocas con cosine y `lr=2e-5`, batch efectivo de 16, `max_length=14336` y semilla 42; el entrenamiento completo tarda aproximadamente 39 minutos en una H200. El adaptador debe fusionarse con `halo run merge-peft-adapters` antes de servir en vLLM, segun la model card.

## Capacidades

- Generacion de texto e imagen-texto (pipeline `image-text-to-text`): el modelo recibe imagenes y texto y produce descripciones o reconstrucciones de escenas 4D.
- Razonamiento multimodal orientado a Scene4D: la metrica `coverage_4d` mide la cobertura de elementos de escena en la salida.
- Capacidades generales de razonamiento y matematicas heredadas del modelo base (GSM8K 0.975, MMLU 0.855 en la evaluacion reportada).
- Comprension de diagramas e imagenes cientificas (AI2D 0.960).
- Conversacional multi-turno (tag `conversational`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el tag de idioma.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de descripciones de escenas 4D: el adaptador produce descripciones estructuradas de escenas a partir de imagenes, mejorando la cobertura de elementos (`coverage_4d` de 0.4316 a 0.4692) respecto a la etapa SFT, lo que lo hace adecuado para pipelines de anotacion automatica de escenas.
- Reconstruccion asistida de escenas para produccion audiovisual: dado un fotograma o conjunto de imagenes, el modelo genera una descripcion textual que puede alimentar herramientas de modelado 3D/4D en estudios de animacion o videojuegos.
- Anotacion de datasets multimodales: el modelo puede etiquetar imagenes con descripciones detalladas de escena, reduciendo el coste de anotacion manual en proyectos de vision por computador.
- Prototipado rapido en estudios interactivos: la model card enlaza un estudio interactivo en Lovable y un Space de Hugging Face, lo que permite probar el modelo en flujos de creacion de escenas sin infraestructura propia.
- Evaluacion comparativa de tecnicas de alineacion: el adaptador sirve como referencia reproducible para comparar SMPO frente a SFT en tareas multimodales, gracias a los datasets y configuraciones publicados.
- Investigacion en optimizacion de preferencias multimodal: los hiperparametros de SMPO y los pares de preferencia publicados permiten reproducir y extender el experimento en entornos academicos.
- Asistencia en tareas generales de razonamiento y matematicas: aunque el foco es Scene4D, el modelo conserva un rendimiento alto en GSM8K (0.975) y MMLU (0.855), por lo que puede usarse como modelo generalista en ingles dentro de pipelines que ya integren Gemma 4.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre `eval_v2` (328 items, 16k tokens maximos) y evaluacion general (500 items):

| Benchmark | Base | SFT v2b | SMPO v2b (media 3 semillas) |
|---|---|---|---|
| Overall eval_v2 | 0.2477 ± 0.0013 | 0.6045 | 0.6092 ± 0.0086 |
| coverage_4d | no disponible | 0.4316 | 0.4692 ± 0.0301 |
| General (500 items) | no disponible | 0.926 | 0.924 |
| GSM8K | no disponible | no disponible | 0.975 |
| AI2D | no disponible | no disponible | 0.960 |
| MMLU | no disponible | no disponible | 0.855 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El modelo base tiene 26 mil millones de parametros totales; en precision bf16 requeriria del orden de 52 GB solo para pesos, sin contar cache KV, aunque este dato no se confirma en la model card.
- GPU recomendadas: el entrenamiento se realizo en 1× H200; para inferencia del checkpoint fusionado se recomienda hardware de clase H100/H200 o A100 de 80 GB.
- Cabe en GPU de consumo: no disponible; con 26B de parametros totales, una cuantizacion agresiva podria permitir su ejecucion en GPUs de 24 GB, pero no se aportan datos de cuantizacion.
- Opciones de despliegue: vLLM o Transformers sobre el checkpoint fusionado `visheratin/gemma4-26b-a4b-scene4d-v2b-smpo`; el adaptador debe fusionarse previamente con `halo run merge-peft-adapters`. Soporte de llama.cpp, Ollama o TGI: no disponible en la informacion proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| gemma4-26b-a4b-scene4d-v2b-smpo-lora (este) | 26B totales / ~4B activos | no disponible | apache-2.0 | Hugging Face (adaptador LoRA) | Ajuste SMPO para Scene4D |
| visheratin/gemma4-26b-a4b-scene4d-v2b (etapa 1 SFT) | 26B totales / ~4B activos | no disponible | apache-2.0 | Hugging Face | Checkpoint SFT previo; overall 0.6045 en eval_v2 |
| google/gemma-4-26B-A4B-it (base) | 26B totales / ~4B activos | no disponible | licencia Gemma 4 | Hugging Face | Modelo base instruct; overall 0.2477 en eval_v2 |

## Limitaciones y advertencias

- El adaptador esta entrenado exclusivamente en ingles; no se garantiza un rendimiento adecuado en otros idiomas.
- El ajuste esta especializado en Scene4D; el rendimiento en tareas generales puede degradarse ligeramente respecto al modelo base (general 0.926 en SFT frente a 0.924 en SMPO).
- Riesgo de alucinacion: no se documenta en la model card, pero es esperable en modelos generativos multimodales; conviene validar las salidas en produccion.
- La licencia apache-2.0 del adaptador remite a la licencia de Gemma 4 de Google, que puede imponer restricciones adicionales al uso comercial del modelo base; es necesario revisar dicha licencia antes de desplegar.
- El adaptador no es directamente servible en vLLM: requiere fusion con el checkpoint base mediante `halo run merge-peft-adapters`.
- Los resultados de `coverage_4d` presentan una desviacion estandar alta (±0.0301) entre semillas, lo que indica variabilidad en la metrica principal.
- No se han publicado datos sobre sesgos, cuantizacion ni latencia, lo que limita la evaluacion para entornos de produccion con requisitos estrictos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/visheratin/gemma4-26b-a4b-scene4d-v2b-smpo-lora
- Checkpoint fusionado final: https://huggingface.co/visheratin/gemma4-26b-a4b-scene4d-v2b-smpo
- Checkpoint SFT etapa 1: https://huggingface.co/visheratin/gemma4-26b-a4b-scene4d-v2b
- Dataset SMPO: https://huggingface.co/datasets/visheratin/halo-scene4d-smpo-v2b
- Dataset SFT: https://huggingface.co/datasets/visheratin/halo-scene4d-sft
- Estudio interactivo (Lovable): https://scene-take-story-studio.lovable.app/
- Space espejo en Hugging Face: https://huggingface.co/spaces/visheratin/scene4d-studio
- White Circle Halo (repositorio): https://github.com/whitecircle/halo
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
