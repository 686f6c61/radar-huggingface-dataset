# yuu1ch13/Musasabi-27B

## Resumen

Musasabi-27B es un ajuste fino (post-entrenamiento) orientado a programacion y agentes de codigo, desarrollado por yuu1ch13 sobre el modelo base Qwen/Qwen3.8-27B. Se distribuye bajo licencia Apache-2.0 y esta pensado como el modelo de referencia para el proyecto MomongaCode, un entorno de agentes de codigo del mismo autor. El modelo conserva la arquitectura del base (etiquetada como qwen3_5 en los tags de Hugging Face) con 27.781.427.952 parametros totales, es decir, aproximadamente 27,8 mil millones.

El problema que aborda es el de mejorar el rendimiento en tareas de codigo agente y razonamiento sobre ejecucion de codigo respecto al modelo base, mediante un pipeline de dos etapas: un SFT con QLoRA seguido de un GRPO tambien con QLoRA. El resultado se ha fusionado en pesos BF16 completos y tambien se ofrece en formato GGUF cuantizado Q4_K_M para su uso en Ollama y llama.cpp con un objetivo de 32 GB de RAM.

Su relevancia actual radica en que combina un modelo base de ~28B con un entrenamiento ligero pero muy focalizado (3.422 muestras de SFT y 59 actualizaciones efectivas de GRPO), y publica comparativas frente al base y frente a otros modelos de la misma familia en benchmarks de codigo como HumanEval+, MBPP+, CRUXEval y BigCodeBench-Hard. Es un modelo de nicho, con pocas descargas (47) y likes (2) en el momento de la consulta, lo que conviene tener en cuenta al evaluar su madurez.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, segun tags; base Qwen/Qwen3.8-27B) |
| Parametros totales | 27.781.427.952 (~27,8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos completos); GGUF Q4_K_M y UD-Q4_K_M en el repo GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16, 18 shards); GGUF en repo separado; adaptadores LoRA/QLoRA en subcarpetas |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer denso de aproximadamente 27,8B parametros. Sobre esa base se aplico un pipeline de post-entrenamiento en dos etapas con QLoRA: una primera etapa de SFT (supervised fine-tuning) y una segunda etapa de GRPO (Group Relative Policy Optimization) descrita como "contrast-only". Los adaptadores de ambas etapas se conservan en el repositorio (`sft/` y `grpo/`), asi como instantaneas de la version v4 (`v4/sft/`, `v4/grpo/`), y los pesos finales se obtuvieron fusionando la etapa `v4/grpo` en el modelo base.

El volumen de entrenamiento es modesto y esta documentado con precision: 3.422 muestras de SFT decontaminadas y 251 muestras de validacion, con 59 actualizaciones efectivas de GRPO. El autor indica que el GRPO se fusiono "limpiamente" en el base. No se detalla la composicion del dataset, el numero de tokens de entrenamiento ni si hubo otras tecnicas como decodificacion especulativa o atencion lineal; esa informacion no esta disponible en la model card.

## Capacidades

- Generacion de texto y codigo, con enfasis en tareas de programacion (el modelo se presenta como "coding and coding-agent post-training release").
- Razonamiento sobre ejecucion de codigo, evidenciado por los resultados en CRUXEval-I y CRUXEval-O (prediccion de entrada y salida de funciones).
- Capacidad de agente de codigo, orientada al proyecto MomongaCode.
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades multimodales: los tags incluyen `image-text-to-text`, lo que sugiere soporte de entrada imagen-texto heredado del base, aunque la model card no lo detalla.
- Capacidades multilingues: no disponibles.
- Modo thinking: no se menciona en la informacion disponible.

## Casos de uso

- Asistente de programacion en IDE: el modelo puede completar y generar funciones en tareas tipo HumanEval+ y MBPP+, donde obtiene 92,7% y 76,7% respectivamente en Q4_K_M, lo que lo hace adecuado para autocompletado y generacion de codigo en editores.
- Agente de codigo autonomo en el ecosistema MomongaCode: al ser el modelo de referencia del proyecto, encaja en flujos de agente multi-paso que editan, ejecutan y verifican codigo.
- Prediccion de entrada/salida de funciones para testing automatizado: sus resultados en CRUXEval-I (90,9%) y CRUXEval-O (90,1%) lo hacen util para generar casos de prueba y validar el comportamiento de funciones.
- Razonamiento sobre trazas de ejecucion: util en herramientas de depuracion que infieren el resultado de un fragmento de codigo antes de ejecutarlo.
- Despliegue local en estaciones de trabajo: la version GGUF Q4_K_M esta pensada para equipos con 32 GB de RAM, lo que permite uso offline en portatiles o workstations sin GPU de datacenter.
- Integracion en pipelines de CI/CD como revisor de parches: puede evaluar diffs y proponer correcciones en un paso de revision automatizada, aunque su rendimiento en BigCodeBench-Hard (20,9%) limita su uso en tareas de alta complejidad.
- Prototipado de agentes con Ollama o llama.cpp: el formato GGUF listo para ejecutar reduce la friccion para experimentar con agentes de codigo en local.

## Benchmarks y rendimiento

Resultados publicados por el autor en cuantizacion Q4_K_M / UD-Q4_K_M:

| Modelo | Momonga Holdout | Fmt Acc | HumanEval+ | MBPP+ | CRUXEval-I | CRUXEval-O | BigCodeBench-Hard |
|---|---:|---:|---:|---:|---:|---:|---:|
| Musasabi-27B | 66,7% (8/12) | 100,0% | 92,7% (152/164) | 76,7% (290/378) | 90,9% (727/800) | 90,1% (721/800) | 20,9% (31/148) |
| DaisyRose-27B | 33,3% (4/12) | 75,0% | 87,2% (143/164) | 78,6% (297/378) | 66,9% (535/800) | 81,9% (655/800) | 19,6% (29/148) |
| Qwen3.8-27B (base) | 50,0% (6/12) | 91,7% | 87,8% (144/164) | 77,5% (293/378) | 70,2% (562/800) | 83,5% (668/800) | 18,9% (28/148) |
| Qwen4-35B-A3B (ref. 35,2 GB) | 83,3% (10/12) | 100,0% | 89,0% (146/164) | 77,5% (293/378) | 89,4% (715/800) | 90,8% (726/148) | 23,0% (34/148) |

Nota: la fila de Qwen4-35B-A3B en CRUXEval-O figura como 726/148 en la fuente, lo que parece un error tipografico; se reproduce tal cual. No se han publicado resultados de benchmarks adicionales (MMLU, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 55-56 GB solo para pesos (27,8B x 2 bytes), mas overhead de KV cache; requiere multiples GPU o una GPU de 80 GB.
- VRAM estimada en Q4_K_M: aproximadamente 16-17 GB para pesos, ajustable en GPUs de 24 GB (RTX 3090, RTX 4090) con contexto moderado.
- El autor indica un objetivo de 32 GB de RAM para la version GGUF en Ollama/llama.cpp, lo que permite ejecucion en CPU.
- GPU recomendadas: A100 80 GB o H100 para BF16; RTX 4090/3090 para Q4_K_M; consumer GPU de 16 GB en adelante con cuantizaciones mas agresivas (no publicadas en el momento de la consulta).
- Opciones de despliegue: transformers (BF16), llama.cpp y Ollama (GGUF), vLLM y TGI no confirmados para este modelo concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval+ | CRUXEval-I | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Musasabi-27B | ~27,8B | no disponible | 92,7% | 90,9% | Apache-2.0 | HF (safetensors + GGUF) |
| Qwen3.8-27B (base) | ~27,8B | no disponible | 87,8% | 70,2% | Apache-2.0 | HF |
| DaisyRose-27B | no disponible | no disponible | 87,2% | 66,9% | no disponible | HF |
| Qwen4-35B-A3B | 35B totales (A3B, MoE) | no disponible | 89,0% | 89,4% | no disponible | HF |

Musasabi-27B supera al base y a DaisyRose-27B en HumanEval+, CRUXEval-I, CRUXEval-O y en el holdout propio, aunque queda por debajo de Qwen4-35B-A3B en el holdout y en BigCodeBench-Hard. En MBPP+ DaisyRose-27B obtiene ligeramente mejor resultado (78,6% frente a 76,7%).

## Limitaciones y advertencias

- Modelo de nicho con muy poca traccion: 47 descargas y 2 likes en el momento de la consulta, lo que limita la validacion independiente.
- El benchmark "Momonga Holdout" es propio del autor (12 muestras), por lo que su valor como referencia externa es limitado.
- Rendimiento bajo en BigCodeBench-Hard (20,9%), lo que indica dificultades en tareas de codigo de alta complejidad.
- Riesgo de alucinacion en generacion de codigo y en prediccion de salidas de ejecucion, inherente a los modelos de lenguaje; conviene validar con tests.
- Sesgos conocidos: no documentados en la informacion disponible.
- Idiomas soportados: no disponibles; el entrenamiento parece centrado en codigo en ingles.
- Contexto maximo: no disponible, lo que impide planificar su uso en repositorios grandes.
- La licencia Apache-2.0 permite uso comercial, pero se hereda del modelo base; conviene verificar las condiciones del base Qwen/Qwen3.8-27B.
- El pipeline de entrenamiento es ligero (3.422 muestras SFT, 59 actualizaciones GRPO); puede sobrerreajustar a las tareas del holdout propio y generalizar peor en dominios no vistos.
- No se confirma soporte de tool calling nativo ni modo thinking, capacidades relevantes para agentes en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yuu1ch13/Musasabi-27B
- Pesos GGUF: https://huggingface.co/yuu1ch13/Musasabi-27B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Proyecto MomongaCode: https://github.com/yuuichieguchi/MomongaCode
