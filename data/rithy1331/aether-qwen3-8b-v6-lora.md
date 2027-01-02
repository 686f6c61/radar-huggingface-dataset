# rithy1331/aether-qwen3-8b-v6-lora

## Resumen

AETHER v6 pilot es un adaptador LoRA experimental sobre Qwen3-8B, desarrollado por Aether Interactive y publicado por el usuario rithy1331 en Hugging Face. No es un modelo completo: se trata de un adaptador PEFT de aproximadamente 43,6 millones de parametros entrenables (174,7 MB) que debe cargarse sobre la copia base Qwen/Qwen3-8B o sobre la variante cuantizada de 4 bits unsloth/Qwen3-8B-unsloth-bnb-4bit. Su objetivo es convertir el modelo base en un companero conversacional con personalidad consistente, conciso y directo, orientado a conocimiento general y desarrollo de software, incluido desarrollo de videojuegos.

El adaptador es la continuacion del proyecto AETHER v5 y se entreno mediante QLoRA de 4 bits con un curriculo adaptativo piloto: dos bloques de 200 filas (400 filas en total), seleccionando con mayor enfasis las areas donde las pruebas internas mostraban debilidades. Segun la model card, el resultado obtiene 109/128 en las pruebas internas (frente a 100/128 de v5) pero empata en 35/38 en la evaluacion reforzada, sin superar la puerta de promocion interna; por eso se publica como piloto experimental.

El interes practico del adaptador es limitado pero claro: demuestra un flujo completo de personalizacion de Qwen3-8B con LoRA sobre hardware consumer (NVIDIA T4 de 16 GB) y proporciona un asistente con idiomas ingles y jemer (km) como unico caso no ingles. No obstante, sus 4 descargas y 1 like en el momento de la consulta indican una adopcion muy baja por parte de la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Qwen3-8B; r=16, alpha=32, dropout 0.05 en `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` |
| Parametros totales | No disponible en el adaptador (base: Qwen3-8B, 8.000 millones); adaptador entrenable: aproximadamente 43,6 millones |
| Parametros activos | No aplica: el modelo base no es MoE |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de carga con Unsloth usa `max_seq_length=2048`) |
| Tipos de cuantizacion | Base entrenada en 4-bit (`unsloth/Qwen3-8B-unsloth-bnb-4bit`); despliegue recomendado en bfloat16 con `Qwen/Qwen3-8B` |
| Idiomas soportados | Ingles (en) y jemer (km) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); el adaptador se fusiona con `merge_and_unload` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-8B, un transformer denso de 8.000 millones de parametros, y utiliza LoRA con rango 16 y alpha 32, con dropouts de 0,05, en todas las proyecciones de atencion y MLP. El entrenamiento se realizo con QLoRA de 4 bits sobre una unica NVIDIA T4 de 16 GB de Google Colab, con Unsloth como biblioteca de entrenamiento. Los pesos del adaptador suman 174,7 MB y el repositorio completo ocupa 0,2 GB. Segun el `adapter_config.json`, el adaptador se entreno contra `unsloth/Qwen3-8B-unsloth-bnb-4bit`, copia cuantizada que mantiene la misma arquitectura y nombres de modulos, por lo que es compatible con el modelo completo en bfloat16.

El v6 pilot es una continuacion de v5 y hereda sus datos: mezclas de instrucciones generales de `allenai/tulu-3-sft-mixture` y `HuggingFaceH4/ultrachat_200k`, datos de codigo de `OpenCoder-LLM/opc-sft-stage2` y `bigcode/self-oss-instruct-sc2-exec-filter-50k`, y datos AETHER autogenerados y verificados. Las filas usadas de Tulu 3 provienen de OpenAssistant oasst1 (Apache 2.0), y los datos autogenerados excluyeron explicitamente el jemer. La fase propia del v6 consistio en dos bloques de 200 filas (400 filas) con curriculo adaptativo ponderado segun las debilidades detectadas en pruebas internas, una sola ejecucion y una sola semilla. No se mencionan fases de RLHF ni DPO.

## Capacidades

- Generacion de texto conversacional con persona consistente: analiza antes de recomendar, senala riesgos, admite cuando no sabe y llama "Commander" al usuario cuando encaja.
- Conocimiento general y razonamiento tecnico orientado a recomendaciones concisas y directas.
- Generacion y asistencia de codigo, en particular desarrollo de videojuegos, gracias a los datos heredados de OPC-SFT y StarCoder2-Self-OSS-Instruct.
- Capacidades multilingues limitadas a ingles y jemer (km), con un rendimiento debil documentado en jemer (5/8 en la evaluacion reforzada).
- Modo de conversacion sin razonamiento explicito: entrenado y evaluado en modo no-thinking; la model card recomienda pasar `enable_thinking=False` a la plantilla de chat.
- Soporte de plantilla de chat de Qwen3 mediante `apply_chat_template`.
- No se documenta soporte especifico de tool calling, function calling, agentes, vision ni audio.

## Casos de uso

- Asistente tecnico de estudio de videojuegos: usar el adaptador como copiloto conversacional para brainstorming de diseno, planes de lanzamiento y decision de stack, aprovechando su entrenamiento en datos de codigo y su persona concisa.
- Generacion asistida de codigo en un IDE o chat interno: integrar el adaptador en un flujo Transformers+PEFT para explicar funciones, proponer refactorizaciones o revisar errores en proyectos medianos, con la ventaja de cargar sobre una base de 8B en GPU de 16-24 GB.
- Prototipado de asistentes multilingues ingles-jemer: el adaptador aporta soporte de jemer que el modelo base no garantiza de serie, util para pruebas de atencion o documentacion en ese idioma, siempre asumiendo la debilidad medida de 5/8.
- Evaluacion interna de personalizacion de LoRA: sirve como referencia metodologica para experimentar con curriculos adaptativos y pruebas internas antes de entrenar adaptadores de dominio propios sobre Qwen3.
- Chat de soporte tecnico de perfil breve y directo: el estilo de respuesta conciso y la tendencia a senalar riesgos encajan en consultas sobre despliegue, dependencias o arquitectura en canales internos.
- Investigacion sobre中学校eracion y fusion de adaptadores: permite practicar la carga segun `adapter_config.json`, la fusion con `merge_and_unload` y la comparacion entre base 4-bit y bfloat16.
- Uso educativo en entornos con presupuesto minimo: el adaptador se puede cargar con Unsloth en `load_in_4bit=True` sobre GPUs de 16 GB, lo que facilita talleres o practicas de fine-tuning e inferencia.

## Benchmarks y rendimiento

La model card solo publica evaluaciones internas del proyecto, no benchmarks estandar (MMLU, HumanEval, GSM8K, etc.).

| Evaluacion interna | v5 | v6 pilot |
|---|---|---|
| Pruebas internas (128) | 100 / 128 | 109 / 128 |
| Evaluacion reforzada (38) | 35 / 38 | 35 / 38 |
| Evaluacion reforzada: jemer | 5 / 8 | 5 / 8 |

Los tres fallos de la evaluacion reforzada corresponden a elementos en jemer. Al no mejorar la evaluacion reforzada, v6 no supero la puerta interna de promocion y se publica como piloto experimental.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador en aislamiento; con el base Qwen3-8B, aproximadamente 16-18 GB en bfloat16 con pesos y cache para contexto moderado, o alrededor de 5-6 GB en cuantizacion de 4 bits.
- GPU recomendadas por modelo: NVIDIA T4 de 16 GB para entrenamiento QLoRA de 4 bits (documentado); para inferencia bfloat16, A100/H100 o GPUs de 24 GB o mas (RTX 3090, RTX 4090, L40S).
- Consumer GPU: cabe en T4 de 16 GB y en GPUs de 24 GB con cuantizacion de 4 bits; en bfloat16 completo requiere al menos 16 GB y suele ser compatible con RTX 4080/4090 de 16-24 GB segun contexto.
- Opciones de despliegue: Transformers + PEFT (recomendado con fusion `merge_and_unload`), Unsloth (`FastLanguageModel.from_pretrained` con `load_in_4bit=True`); el adaptador puede fusionarse y exportarse a otros formatos, pero la model card no documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El ejemplo de generacion usa `max_new_tokens=512`, `temperature=0.7` y `top_p=0.9`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| AETHER v6 pilot (este) | 8B base + 43,6M adaptador | No disponible (ejemplo: 2048) | Apache 2.0 | PEFT safetensors | Hugging Face, 4 descargas |
| Qwen/Qwen3-8B | 8B | No disponible | Apache 2.0 | safetensors | Modelo base oficial, amplia adopcion |
| AETHER v5 | 8B base + adaptador LoRA | No disponible | Apache 2.0 | PEFT safetensors | Hugging Face |
| unsloth/Qwen3-8B-unsloth-bnb-4bit | 8B | No disponible | Apache 2.0 | safetensors 4-bit | Hugging Face; base de entrenamiento |

No hay comparativa con otros modelos de la misma categoria (adaptadores conversacionales de 8B) en la informacion disponible.

## Limitaciones y advertencias

- Es un adaptador experimental, no una promocion oficial: v6 empató con v5 en la evaluacion reforzada y no paso la puerta interna.
- Rendimiento debil en jemer: 5/8 en la evaluacion reforzada, con los tres unicos fallos de la bateria en ese idioma.
- Entrenado y evaluado solo en modo no-thinking; con el modo pensamiento de Qwen3 activo no se garantiza calidad. Hay que pasar `enable_thinking=False` a la plantilla de chat.
- No se debe apilar sobre el adaptador v5: el v6 ya contiene los pesos continuados de v5.
- Datos autogenerados verificados y curriculo adaptativo con una sola semilla y 400 filas: muestra pequena, sin validacion externa.
- Las evaluaciones son internas (128 y 38 elementos), sin benchmarks publicos estandar, por lo que el rendimiento comparativo es desconocido.
- Riesgo de alucinacion: como cualquier modelo de 8B destilado, puede inventar APIs o datos; la persona "que admite cuando no sabe" es un objetivo declarado, no una garantia verificada.
- Licencia Apache 2.0 permite uso comercial, pero los conjuntos de datos de terceros tienen atribuciones propias: ODC-BY v1.0 para Tulu 3 y StarCoder2-Self-OSS-Instruct, MIT para OpenCoder y UltraChat 200k.
- El `adapter_config.json` apunta a la copia de 4 bits de Unsloth; la model card recomienda desplegar con `Qwen/Qwen3-8B` completo en bfloat16 para mejor calidad.
- Adopcion minima (4 descargas, 1 like al consultar): no hay evidencia comunitaria de robustez en produccion.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/rithy1331/aether-qwen3-8b-v6-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Modelo base cuantizado 4-bit: https://huggingface.co/unsloth/Qwen3-8B-unsloth-bnb-4bit
- Adaptador previo v5: https://huggingface.co/rithy1331/aether-qwen3-8b-v5-lora
- Demo Space: https://huggingface.co/spaces/rithy1331/aether
- Dataset Tulu 3 SFT mixture: https://huggingface.co/datasets/allenai/tulu-3-sft-mixture
- Dataset UltraChat 200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset OpenCoder SFT stage 2: https://huggingface.co/datasets/OpenCoder-LLM/opc-sft-stage2
- Dataset StarCoder2 Self-OSS-Instruct: https://huggingface.co/datasets/bigcode/self-oss-instruct-sc2-exec-filter-50k
- Licencia ODC-BY v1.0: https://opendatacommons.org/licenses/by/1-0/
