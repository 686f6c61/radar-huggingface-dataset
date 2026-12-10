# valtteri-hashlist/halo-gemma-4-26b-causal-sdpg-rtl

## Resumen

Halo-RTL `gemma-4-26B-A4B` es un adaptador PEFT (LoRA) sobre el modelo base `google/gemma-4-26B-A4B-it`, desarrollado por `valtteri-hashlist` para la competición White Circle Halo (pista `ft-gemma`). El modelo está post-entrenado para diseño y depuración de circuitos RTL en Verilog-2001 mediante interacción multi-turno con un entorno de herramientas (`halo_rtl`) que expone funciones de escritura de RTL, linting, simulación, síntesis y envío final. El problema que aborda es el ajuste fino de un modelo instructivo generalista hacia tareas de ingeniería de hardware verificables, usando aprendizaje por refuerzo con recompensas verificables (RLVR) sobre un entorno causal.

La innovación técnica principal es el uso de "Turn-Causal Zero-Only Env-SDPG" (una variante de GRPO con control ambiental de 1 bit), comparado contra un control de GRPO ambiental de 1 bit con datos, hardware e hiperparámetros idénticos. El checkpoint liberado es el Step 40 de la variante v4. El adaptador se distribuye como safetensors PEFT de 0,2 GB, lo que implica que requiere el modelo base completo para su uso.

La relevancia es acotada y experimental: los resultados publicados no alcanzan significación estadística (alpha 0,05) frente al modelo base en el conjunto de evaluación estándar, y el autor lo documenta explícitamente. Es un artefacto de investigación sobre RL para código RTL más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Gemma 4 26B A4B); adaptador PEFT/LoRA sobre el base |
| Parametros totales | 26B (modelo base); adaptador de 0,2 GB en safetensors |
| Parametros activos | 4B (modelo base MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite las cuantizaciones habituales de Gemma, no confirmadas en la informacion) |
| Idiomas soportados | no disponible |
| Licencia | gemma (Gemma Terms of Use); código Halo y dataset clean-room bajo Apache-2.0 |
| Formato de pesos | safetensors (PEFT); requiere el modelo base `google/gemma-4-26B-A4B-it` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-4-26B-A4B-it`, un transformer MoE con 26B parámetros totales y 4B activos. El post-entrenamiento usa Halo (`whitecircle/halo`) como framework de RL y un entorno `halo_rtl` que expone cinco herramientas: `write_rtl`, `run_lint`, `run_sim`, `run_synth` y `submit_rtl`. El objetivo es que el modelo aprenda a iterar en múltiples turnos sobre código Verilog-2001 corrigiendo errores detectados por las herramientas del entorno.

Los datos de entrenamiento son `train_clean_v3_324.jsonl`: 324 tareas clean-room con licencia Apache-2.0 distribuidas en 13 familias disjuntas del dataset `valtteri-hashlist/halo-rtl-cleanroom`. Se auditó la fuga de datos con `dedup_audit.py` frente a `eval.jsonl` y `ood_family.jsonl`, con un máximo de n-gramas de 5 en prompt de 0,1657 y de 6 en RTL de 0,1009. La variante liberada es "Turn-Causal Zero-Only Env-SDPG v4", Step 40, comparada contra un control de GRPO ambiental de 1 bit con idénticos datos, hardware e hiperparámetros. La evaluación se ejecutó con `--reasoning-effort medium --max-tokens 16384` y `max_turns: 12`.

## Capacidades

- Generación de código Verilog-2001 para diseño RTL.
- Depuración iterativa de RTL mediante múltiples turnos con el entorno (hasta 12 turnos configurados).
- Uso de herramientas del entorno: escritura de RTL, linting, simulación, síntesis y envío final.
- Razonamiento multi-paso orientado a corrección de errores de compilación, simulación y síntesis.
- Capacidades heredadas del modelo base Gemma 4 26B A4B (generales, no evaluadas en detalle en esta ficha).
- Soporte de tool calling a través del entorno `halo_rtl` (no se documenta tool calling genérico fuera de ese entorno).
- Capacidades multilingües: no disponible.

## Casos de uso

- Generación asistida de módulos RTL: el modelo escribe Verilog-2001 a partir de una especificación y valida el resultado con `run_lint` y `run_sim` en el mismo bucle, lo que permite entregar código sintácticamente correcto y simulado.
- Reparación de diseños con errores de simulación: dado un RTL que falla en testbench, el modelo itera sobre los mensajes de `run_sim` para localizar y corregir el fallo, aprovechando los 12 turnos disponibles.
- Reparación de errores de síntesis: el uso de `run_synth` permite detectar constructs no sintetizables y reescribirlos, útil en flujos FPGA/ASIC tempranos.
- Prototipado rápido de bloques de datapath: familias como `dsp_pipe`, `protocol_fsm` y `skid_pipe` aparecen en el conjunto de evaluación, lo que sugiere aplicabilidad a bloques de procesamiento de señal y máquinas de estados.
- Evaluación comparativa de métodos de RL: sirve como referencia reproducible para investigar RLVR sobre entornos causales, con scripts de reproducción incluidos.
- Investigación sobre entornos de herramientas para código: el par entorno+adaptador es reutilizable para estudiar cómo afecta el diseño del entorno al aprendizaje de modelos de código.

## Benchmarks y rendimiento

Evaluación a 3 semillas (101, 202, 303), `--reasoning-effort medium --max-tokens 16384`, `max_turns: 12`. Unidad: tarea, pass@1 medio sobre semillas.

| Modelo | `fixed_eval` (60) pass@1 / pass@3 | `ood_family` `dsp_pipe` (36) pass@1 / pass@3 | `fresh_ood_s9999` (18) pass@1 / pass@3 | Tok/episodio medio (`fixed_eval`) | General (40 items) |
|---|---:|---:|---:|---:|---:|
| Base (`google/gemma-4-26B-A4B-it`) | 75,6% / 86,7% | 44,4% / 77,8% | 74,1% / 94,4% | 46.373,7 | 95,0% |
| 1-bit GRPO (Step 40, control) | 77,8% / 88,3% | 50,0% / 83,3% | 74,1% / 88,9% | 42.276,6 | 95,0% |
| Turn-Causal Env-SDPG v4 (Step 40, liberado) | 78,3% / 88,3% | 54,6% / 94,4% | 75,9% / 88,9% | 42.176,4 | 92,5% |

Comparaciones pareadas (pass@1 medio sobre semillas):

| Comparacion | Conjunto | Delta | IC95 | Tareas W/T/L | p |
|---|---|---:|---|---:|---:|
| v4 Step 40 vs base | standard (114 tareas) | +4,97 | [-0,58, +10,53] | 34/56/24 | 0,0543 |
| v4 Step 40 vs 1-bit Step 40 | standard (114 tareas) | +2,05 | [-3,22, +7,31] | 27/65/22 | 0,2573 |
| v4 Step 40 vs base | fresh `set_g` (120 tareas) | +2,22 | [-3,61, +8,06] | 35/56/29 | 0,2546 |
| v4 Step 40 vs 1-bit Step 40 | fresh `set_g` (120 tareas) | +0,56 | [-5,28, +6,39] | 38/46/36 | 0,4609 |

Conjunto `set_g` (120 tareas fuera de rango, 360 episodios por brazo): base 48,6%, 1-bit Step 40 50,3%, v4 Step 40 50,8%. Un juez ciego de trayectorias (Nebius `openai/gpt-oss-120b`) sobre los 360 pares de `G1` tampoco encontró separación (165 W / 153 L / 42 T, test de signos bilateral p = 0,54).

## Requisitos de hardware

- El adaptador pesa 0,2 GB en safetensors; requiere cargar el modelo base `google/gemma-4-26B-A4B-it` (26B totales, 4B activos).
- VRAM estimada para el modelo base en BF16: aproximadamente 52 GB solo de pesos, más caché KV y overhead; en cuantización de 8 bits, en torno a 26-28 GB; en 4 bits, en torno a 14-16 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas para BF16: A100 80 GB, H100 80 GB, o múltiples GPU de 24 GB con tensor parallelism. Para cuantización de 4 bits, una RTX 4090 de 24 GB o una RTX 3090 pueden ser suficientes para el base, aunque no se documenta compatibilidad explícita con el adaptador.
- Despliegue: el script de reproducción usa un backend compatible con la API OpenAI (`--backend openai --base-url http://127.0.0.1:8000/v1`), lo que encaja con vLLM o TGI expuestos como servidor compatible. No se documentan instrucciones para llama.cpp u Ollama.
- Latencia y throughput: no disponible. El consumo medio de tokens por episodio en `fixed_eval` es de 42.176 tokens para el modelo liberado, lo que da una idea de la carga por tarea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 `fixed_eval` (60) | Pass@1 `dsp_pipe` (36) | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| Halo-RTL gemma-4-26B-A4B (este) | 26B totales / 4B activos (adaptador 0,2 GB) | no disponible | 78,3% | 54,6% | gemma | Hugging Face (PEFT) |
| Gemma-4-26B-A4B-it (base) | 26B totales / 4B activos | no disponible | 75,6% | 44,4% | gemma | Hugging Face |
| 1-bit GRPO Step 40 (control interno) | 26B totales / 4B activos | no disponible | 77,8% | 50,0% | gemma | No liberado publicamente |

No se dispone de comparación con otros modelos de código RTL de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Diferencias no significativas: ninguna comparación frente al base o al control alcanza alpha 0,05. El autor lo declara explícitamente; el delta de +4,97 en `fixed_eval` tiene p = 0,0543 y un intervalo de confianza que cruza cero.
- El modelo base ya resuelve el 65,5% del eval estándar y solo el 14,9% de las tareas tienen 0/3 passes, lo que limita el margen de mejora por RL.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no evaluado específicamente; el bucle con herramientas mitiga errores sintácticos pero no garantiza corrección funcional.
- Idiomas soportados: no disponible; la evaluación se centra en tareas RTL y no en capacidades lingüísticas.
- Restricciones de licencia: el adaptador se distribuye bajo Gemma Terms of Use, no Apache-2.0. El uso comercial está sujeto a dichos términos. El código Halo y el dataset clean-room son Apache-2.0.
- El adaptador no es autónomo: requiere el modelo base completo, lo que implica los requisitos de hardware del base (26B).
- El conjunto de entrenamiento es pequeño (324 tareas en 13 familias) y la evaluación fuera de distribución muestra mejoras menores; la generalización a otras familias RTL no está garantizada.
- El checkpoint se eligió tras observar los resultados de evaluación ("picked over Step 20 after seeing both on the standard eval"), lo que introduce un sesgo de selección reconocido por el autor.
- No hay datos publicados de latencia, throughput ni comportamiento en cuantización para este adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/valtteri-hashlist/halo-gemma-4-26b-causal-sdpg-rtl
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/valtteri-hashlist/halo-rtl-cleanroom
- Writeup de la competición: https://huggingface.co/spaces/valtteri-hashlist/halo-competition-writeup
- Framework Halo: `whitecircle/halo` (referenciado en la model card; no se proporciona URL directa)
- Repositorio del entorno `halo_rtl`: `competition/halo_rtl` (referenciado en la model card; no se proporciona URL directa)
