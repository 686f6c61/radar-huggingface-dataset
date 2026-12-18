# ziyan98/E2K-cd82-Qwen3.8-27B-clean73-gamenull-e90-p20-lora

## Resumen

E2K cd82 es un adaptador LoRA de tipo PEFT (`r=128`, `alpha=256`) entrenado sobre el modelo base Qwen/Qwen3.8-27B por el autor ziyan98. Forma parte de una línea de trabajo denominada "experience-to-knowledge" (E2K), orientada a internalizar conocimiento verificado en los pesos del modelo sin degradar sus capacidades de razonamiento previas. El adaptador se entrena sobre 20 pasadas (`p20`) de 73 enunciados de conocimiento verificados de nivel 0, depurados de enunciados filtrados desde código fuente y de nivel superior.

La innovación técnica principal es el uso de proyecciones LoRA en el espacio nulo (null-space): cada proyección de entrada del adaptador se proyecta en el complemento ortogonal del subespacio de energía top 90 % estimado a partir de las propias respuestas del modelo base sin lista de juego y de 100 soluciones de MATH. El objetivo es escribir conocimiento nuevo minimizando la interferencia con el razonamiento base y el juego sin lista. El adaptador se aplica sobre todas las proyecciones lineales del modelo (incluidas las de Gated DeltaNet y las proyecciones de atención y MLP).

El repositorio ocupa 3,7 GB, se distribuye en formato safetensors con sumas de verificación en `SHA256SUMS` y se publica bajo licencia Apache 2.0. El autor referencia un modelo fusionado compañero (`ziyan98/E2K-cd82-Qwen3.8-27B-clean73-gamenull-e90-p20`) que actúa como checkpoint de partida para RL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer híbrido Qwen3.8 con Gated DeltaNet y atención; rango r=128, alpha=256 |
| Parametros totales | no disponible (adaptador LoRA; el modelo base Qwen/Qwen3.8-27B no detalla cifra exacta en la información) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantización depende del modelo base) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT); checksums en `SHA256SUMS` |
| Libreria | peft |
| Modelo base | Qwen/Qwen3.8-27B |
| Tamano del repo | 3,7 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre todas las proyecciones lineales del modelo base: proyecciones de Gated DeltaNet (`in_proj_a`, `in_proj_b`, `in_proj_qkv`, `in_proj_z`, `out_proj`), proyecciones de atención (`q_proj`, `k_proj`, `v_proj`, `o_proj`) y proyecciones MLP (`gate_proj`, `up_proj`, `down_proj`). El entrenamiento se realiza sobre 20 pasadas (`p20`) de 73 enunciados de conocimiento verificados de nivel 0, tras eliminar enunciados filtrados desde código fuente y de nivel superior.

La técnica central es la proyección en espacio nulo: cada proyección de entrada del LoRA se proyecta en el complemento ortogonal del subespacio de energía top 90 % (`energy=0.90`, con un tope del 35 % de rango por capa) estimado a partir de 72 fragmentos de respuestas de juego sin lista del modelo base y de 100 soluciones de MATH. Según las métricas reportadas tras la fusión directa, `max_null_leak` es `6.49e-6`, `kept_share` es `1.0`, el NLL de MATH en modo think sobre datos reservados pasa de `0.3078` a `0.3081` (`+0.0003`), el daño de NLL en juego sin lista es `+0.0041`, el `plain_gap_closed` es `5.97 %` y el recuento de fugas en 40 actos en vivo (`start22`) es `0 / 22`. No se detalla si hubo RLHF o DPO en el entrenamiento del adaptador.

## Capacidades

- Aplicación de conocimiento internalizado en el modelo base Qwen3.8-27B mediante adaptador LoRA.
- Razonamiento matemático preservado (NLL de MATH en modo think prácticamente sin cambios).
- Juego y resolución de tareas ARC-AGI-3, según las etiquetas del repositorio.
- Capacidad de "knowledge internalization" con interferencia mínima sobre el comportamiento base.
- Compatibilidad con el pipeline de `transformers` + `peft` para carga directa del adaptador.
- Capacidades de tool calling, agentes, visión o audio: no disponibles en la información proporcionada (dependen del modelo base y no se documentan aquí).
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación en internalización de conocimiento: el adaptador sirve como punto de partida para experimentos que buscan inyectar hechos verificados en los pesos sin reentrenar el modelo completo ni degradar el razonamiento.
- Evaluación de técnicas de espacio nulo: útil para reproducir y auditar la métrica `max_null_leak` y el `plain_gap_closed` en un modelo de 27B, comparando con adaptadores LoRA convencionales.
- Experimentos ARC-AGI-3: el etiquetado del repositorio apunta a tareas de juego y razonamiento visual-estructural; el adaptador puede usarse como checkpoint base para RL posterior.
- Punto de partida para RL: el autor indica que el modelo fusionado compañero es el checkpoint activo de partida para RL, por lo que este LoRA encaja en pipelines de ajuste por refuerzo sobre Qwen3.8-27B.
- Reproducción de benchmarks de razonamiento matemático: permite medir el impacto del adaptador sobre NLL de MATH en modo think con datos reservados.
- Auditoría de seguridad y fugas: las métricas de `max_null_leak` y de daño en juego sin lista permiten validar que el adaptador no introduce comportamientos indeseados antes de desplegarlo en un modelo fusionado.
- Integración en entornos PEFT estándar: puede cargarse con `PeftModel.from_pretrained` sobre el modelo base para pruebas locales sin necesidad de fusionar pesos.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la información disponible son métricas internas del adaptador tras la fusión directa, no benchmarks estándar (MMLU, HumanEval, GSM8K):

| Metrica | Valor |
|---|---|
| `max_null_leak` | 6.49e-6 |
| `kept_share` (direct fold) | 1.0 |
| Held-out MATH think NLL (raw 0.3078) | 0.3081 (+0.0003) |
| No-list gameplay NLL damage | +0.0041 |
| `plain_gap_closed` | 5.97 % |
| Live 40-act runaway count (`start22`) | 0 / 22 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base Qwen/Qwen3.8-27B (27B parámetros) y de la cuantización elegida. El adaptador LoRA en sí ocupa 3,7 GB en disco en safetensors.
- GPU recomendadas: no disponibles en la información; para un modelo base de 27B se requiere típicamente VRAM alta (A100/H100 de 80 GB o configuraciones multi-GPU), pero el autor no lo especifica.
- Cabe en GPU de consumo: no disponible; con cuantización agresiva un 27B puede caber en GPUs de 24 GB, pero no se documenta en la ficha.
- Opciones de despliegue: `transformers` + `peft` (carga directa del adaptador). Otras opciones como vLLM, llama.cpp, Ollama o TGI no se mencionan en la información.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de comparativas publicadas en la información proporcionada. Como referencia estructural, el adaptador se aplica sobre Qwen/Qwen3.8-27B y el autor referencia un modelo fusionado compañero (`ziyan98/E2K-cd82-Qwen3.8-27B-clean73-gamenull-e90-p20`), pero no se ofrecen datos de otros adaptadores LoRA comparables ni de modelos alternativos.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| E2K cd82 LoRA (este) | r=128, alpha=256 sobre 27B | no disponible | Métricas internas (ver tabla) | apache-2.0 | Hugging Face |
| Qwen/Qwen3.8-27B | 27B (base) | no disponible | no disponible | no disponible | Hugging Face |
| ziyan98/E2K-cd82-...-p20 (fusionado) | 27B | no disponible | no disponible | apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; dependen del modelo base Qwen3.8-27B.
- Riesgo de alucinación: no se documenta; el adaptador inyecta conocimiento verificado, pero no se ofrecen garantías sobre alucinación en producción.
- Limitaciones de contexto o idioma: no disponibles; la ficha del adaptador no especifica ventana de contexto ni idiomas soportados.
- Restricciones de licencia: apache-2.0 en el adaptador; el uso comercial está permitido por la licencia del adaptador, pero debe verificarse la licencia del modelo base Qwen/Qwen3.8-27B, no incluida en la información.
- Caveat de producción: el repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día (2026-12-18), lo que indica que no ha sido validado por la comunidad.
- El adaptador requiere cargar el modelo base Qwen/Qwen3.8-27B; no es un modelo autónomo.
- Las métricas reportadas son internas del autor y no han sido verificadas de forma independiente.
- El uso de espacio nulo con tope del 35 % de rango por capa puede limitar la capacidad de escritura de conocimiento en capas concretas; no se detalla el impacto por capa.
- No se documenta el pipeline de inferencia (`pipeline: no disponible`), lo que puede complicar la integración automática en algunas plataformas.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/ziyan98/E2K-cd82-Qwen3.8-27B-clean73-gamenull-e90-p20-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Modelo fusionado compañero: https://huggingface.co/ziyan98/E2K-cd82-Qwen3.8-27B-clean73-gamenull-e90-p20
- Paper, blog, repositorio de código o demos: no disponibles en la información proporcionada.
