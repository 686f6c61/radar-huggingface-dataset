# p2kalita/adaption_new_rows_1000_jsonl

## Resumen

`p2kalita/adaption_new_rows_1000_jsonl` es un adaptador LoRA (PEFT) entrenado sobre el modelo base `Qwen/Qwen3.5-4B`, un transformer denso de 4.000 millones de parametros con arquitectura Qwen 3.5. El adaptador fue generado mediante SFT (supervised fine-tuning) con la plataforma AutoScientist de Adaption Labs, a partir de un dataset de 3.103 filas adaptadas con formato de chat y dominios muy concentrados: personal-growth (77%), religion (23%) e history (0%).

El modelo resuelve un caso de ajuste fino muy especializado: adaptar un LLM generalista de 4B a un dominio concreto de contenido de crecimiento personal y religion, mediante un adaptador de bajo rango (LoRA r=16, alpha=32) que se puede fusionar con los pesos base para inferencia. Su relevancia es limitada fuera de ese nicho: no es un modelo fundacional ni un checkpoint completo, sino un artefacto de adaptacion reproducible con hiperparametros documentados, util para quienes necesiten replicar un pipeline de SFT con LoRA sobre Qwen 3.5-4B o evaluar el efecto de un dominio de entrenamiento tan sesgado.

El adaptador pesa 0,1 GB, se distribuye en formato safetensors con pesos FP32 (sin cuantizar), y su licencia es "other" (no especificada en la model card), lo que introduce incertidumbre para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen 3.5) con adaptador LoRA PEFT |
| Parametros totales | 4B (modelo base); adaptador LoRA con r=16, alpha=32 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en el adaptador (pesos FP32); el base admite cuantizacion estandar de Qwen 3.5-4B |
| Idiomas soportados | Ingles (segun tag `language: en`) |
| Licencia | other (no especificada) |
| Formato de pesos | safetensors (adaptador LoRA PEFT); pesos FP32 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3.5-4B`, un transformer denso de 4B parametros. El ajuste se realizo con LoRA de rango 16 y alpha 32, dropout 0, sobre los modulos `k_proj`, `up_proj`, `o_proj`, `q_proj`, `down_proj`, `v_proj` y `gate_proj` (es decir, todas las proyecciones lineales de atencion y MLP). El entrenamiento uso precision mixta BF16 con pesos maestros FP32, y el adaptador se guardo directamente desde esos pesos maestros en FP32 sin cuantizacion.

Los hiperparametros documentados son: 4 epocas, batch_size "max", learning rate 1e-5, scheduler coseno con 0,5 ciclos, warmup ratio 0,06, weight decay 0,01, max_grad_norm 1, min_lr_ratio 0,1, `train_on_inputs: false` (solo se calcula la perdida sobre las respuestas), 5 evaluaciones intermedias y formato de datos "chat". El dataset de entrenamiento tiene 3.103 filas adaptadas con distribucion personal-growth 77%, religion 23% e history 0%. No se documenta el numero total de tokens de entrenamiento ni la composicion del dataset original `new_rows_1000.jsonl`. No se menciona RLHF, DPO ni innovaciones tecnicas adicionales mas alla del propio pipeline de AutoScientist.

## Capacidades

- Generacion de texto en ingles con el modelo base Qwen 3.5-4B, especializada por el adaptador en contenido de crecimiento personal y religion.
- Razonamiento y conversacion multi-turno en formato chat (el entrenamiento uso `data_format: chat`).
- Capacidades heredadas del base Qwen 3.5-4B (codigo, matematicas, tool calling, agentes) potencialmente preservadas, aunque no verificadas en la model card.
- Capacidades multilingues limitadas: el tag de idioma solo declara ingles.
- No se documentan capacidades especiales propias del adaptador (thinking mode, vision, audio) mas alla de las del modelo base.
- No se documenta soporte explicito de function calling ni de agentes en el adaptador.

## Casos de uso

- Ajuste fino de dominio para asistentes de crecimiento personal: el adaptador esta entrenado con un 77% de datos de personal-growth, por lo que puede usarse para generar respuestas conversacionales en ese ambito tras fusionar el LoRA con el base.
- Asistente conversacional de tematica religiosa: el 23% del dataset cubre religion, lo que permite respuestas especializadas en ese dominio en ingles.
- Replicacion de pipelines de SFT con LoRA: los hiperparametros completos y el config de AutoScientist permiten reproducir el entrenamiento sobre Qwen 3.5-4B para experimentos academicos o de investigacion.
- Evaluacion de sesgo por dominio: al tener una distribucion de entrenamiento tan concentrada, sirve como caso de estudio para medir deriva de comportamiento respecto al base.
- Prototipado rapido de adaptadores en entornos con recursos limitados: al pesar 0,1 GB y fusionarse con el base, se puede desplegar en una GPU consumer tras cuantizar el modelo fusionado.
- Fine-tuning iterativo sobre nuevos lotes de datos: el nombre del artefacto (`new_rows_1000_jsonl`) sugiere un flujo de adaptacion incremental que puede reutilizarse como plantilla para nuevos dominios.
- Generacion de contenido de historia: aunque el dominio history figura con 0% en el dataset, el base Qwen 3.5-4B conserva capacidades generales que podrian aprovecharse, sin garantia de especializacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card menciona evaluaciones en un conjunto de test held-out in-distribution y en un test especifico de dominio, con graficas de "training metrics" y "win rates", pero no se proporcionan valores numericos ni comparaciones con modelos de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA en si ocupa ~0,1 GB; el modelo base Qwen 3.5-4B en BF16 requiere aproximadamente 8-9 GB de VRAM, y en cuantizacion 4-bit (GGUF o AWQ) puede bajar a ~3-4 GB.
- GPU recomendadas: A100 40GB o H100 para entrenamiento o inferencia en BF16 con contexto largo; RTX 4090 (24 GB) para inferencia comoda en BF16; RTX 3090/4080 (16-24 GB) tambien viables.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en cuantizacion 4-bit, y en 16-24 GB en BF16.
- Opciones de despliegue: transformers + peft (fusionando con `merge_and_unload()`), vLLM y TGI tras fusionar el adaptador, llama.cpp/Ollama tras convertir el modelo fusionado a GGUF. El adaptador PEFT por si solo no es compatible con llama.cpp sin fusion previa.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| p2kalita/adaption_new_rows_1000_jsonl | 4B (base) + LoRA r=16 | No disponible | other | Hugging Face (0 descargas) | Adaptador especializado en personal-growth/religion |
| Qwen/Qwen3.5-4B | 4B | No disponible | No disponible en la ficha | Hugging Face | Modelo base generalista |
| Adaptadores LoRA genericos sobre Qwen 3.5-4B | 4B (base) + LoRA | No disponible | Variable | Hugging Face | Sin dataset ni hiperparametros publicos comparables |

No se dispone de datos de rendimiento comparativo entre este adaptador y alternativas, por lo que la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgo de dominio severo: el 77% de los datos de entrenamiento son de personal-growth y el 23% de religion, con 0% de history; el adaptador puede degradar el rendimiento del base en otras tareas.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad ni de tasas de alucinacion; el ajuste sobre un dominio tan estrecho puede aumentar el riesgo en temas fuera de distribucion.
- Limitacion idiomatica: el tag de idioma solo declara ingles; no hay garantia de calidad en castellano ni en otros idiomas.
- Licencia "other" sin texto especificado: no se conocen las restricciones exactas para uso comercial, redistribucion o modificacion; es imprescindible contactar con el autor antes de usarlo en produccion.
- Sin datos de contexto: no se documenta la longitud de contexto soportada, lo que impide planificar cargas de trabajo con ventanas largas.
- Artefacto experimental: 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado y sin benchmarks numericos; no debe considerarse listo para produccion sin evaluacion propia.
- Dependencia del modelo base: cualquier uso requiere descargar `Qwen/Qwen3.5-4B` y fusionar el adaptador; el adaptador no es autonomo.
- El dataset original `new_rows_1000.jsonl` no se publica ni se describe en detalle, lo que limita la auditabilidad del entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/p2kalita/adaption_new_rows_1000_jsonl
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Plataforma Adaption: https://adaptionlabs.ai
- Libreria PEFT: https://huggingface.co/docs/peft
