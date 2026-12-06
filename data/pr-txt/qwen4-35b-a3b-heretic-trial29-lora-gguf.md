# pr-txt/Qwen4-35B-A3B-heretic-trial29-LoRA-gguf

## Resumen

Qwen4-35B-A3B-heretic-trial29-LoRA-gguf es un adaptador LoRA de tipo "abliterated" (sin comportamiento de rechazo) desarrollado por el usuario pr-txt sobre el modelo base Qwen/Qwen4-35B-A3B. No contiene pesos del modelo base: es exclusivamente un adaptador en formato GGUF de precisión completa (F32) que debe aplicarse en tiempo de ejecución sobre un GGUF del modelo base con la misma arquitectura `qwen4exp`. El adaptador elimina la dirección de rechazo del flujo residual mediante Arbitrary-Rank Ablation (ARA) generada con la herramienta Heretic v2.1.0.

El resultado destacado por el autor es la combinación de 0/128 rechazos con una divergencia KL de 0,0294, un valor muy por debajo del umbral de 0,5 que Heretic considera "daño significativo". El adaptador tiene rango 50 sobre 80 capas LoRA, ocupa 66,4 MB y apunta a los módulos `out_proj` de atención estándar y de atención lineal (Gated DeltaNet), además del `down_proj` del experto compartido. Se seleccionó como el punto más agresivo de un frente de Pareto de 30 trials de optimización con Optuna TPE.

Es relevante para investigadores que necesitan estudiar comportamiento sin rechazo en modelos MoE de gran tamaño con un coste de modificación mínimo, y para desarrolladores que quieran desplegar el modelo base Qwen4-35B-A3B en llama.cpp con un adaptador de bajo impacto sobre las distribuciones benignas. La licencia Apache 2.0 se hereda del modelo base. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer MoE híbrido (atención estándar + Gated DeltaNet), grafo GGUF `qwen4exp` |
| Parametros totales | no disponible para el adaptador (el campo safetensors reporta 17.408.000, dato no coherente con un adaptador de 66 MB; el modelo base es de clase 35B-A3B) |
| Parametros activos | no disponible (el modelo base se denomina A3B, lo que sugiere ~3B activos, pero no se confirma en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | adaptador en F32 (sin cuantizar); el modelo base requiere un GGUF compatible, p. ej. Q4_K_M |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (adaptador LoRA F32, 160 tensores, 66,4 MB); el adaptador original en PEFT no se distribuye completo en este repo |

## Arquitectura y entrenamiento

El adaptador se genera con Heretic v2.1.0 mediante Arbitrary-Rank Ablation (ARA), una técnica que localiza y resta la dirección de rechazo del flujo residual en un rango de capas. En el trial 29 se aplica entre las capas 4 y 30, con `preserve_good_behavior_weight` de 0,1377, `steer_bad_behavior_weight` de 0,0001, `overcorrect_relative_weight` de 1,0493 y `neighbor_count` de 5. El rango LoRA es 50 sobre 80 capas, lo que permite representar una rotación de subespacio genuina en lugar de un desplazamiento unidireccional.

La selección de módulos objetivo es consciente de la arquitectura híbrida: cubre `self_attn.o_proj`, `linear_attn.out_proj` (Gated DeltaNet) y el `down_proj` del experto compartido, de modo que la modificación alcanza las 40 capas híbridas independientemente del tipo de atención. El proceso de optimización ejecutó 30 trials completos con el sampler Optuna TPE, cada uno reaplicando la ablación, regenerando 128 respuestas y midiendo ambos objetivos. El adaptador liberado es el primer punto del frente de Pareto (el que elimina el rechazo con más agresividad); los trials 16, 30 y 1 completan el frente con trade-offs más suaves. No se especifican datos de entrenamiento adicionales (número de tokens, composición del dataset, RLHF/DPO) porque el adaptador no entrena sobre corpus nuevo: solo modifica direcciones internas del modelo base.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen4-35B-A3B, con la supresión del comportamiento de rechazo hacia prompts dañinos.
- Eliminación de rechazos: 0/128 en el conjunto de evaluación del autor (28 prompts chinos personalizados + 100 de `mlabonne/harmful_behaviors`).
- Soporte multilingüe limitado a inglés y chino según la model card.
- Compatibilidad con llama.cpp (requiere commit `2ed8d097` o posterior, PR #33626 / v1.1.1 b12977) y con transformers + PEFT para el adaptador original.
- Capacidad de hot-swap: al ser un adaptador de 66 MB, puede cargarse y descargarse en tiempo de ejecución sin recargar los pesos base.
- Posibilidad de combinarse con otros adaptadores LoRA gracias a su tamaño reducido y rango moderado.
- No se documentan capacidades de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Investigación sobre alineación y seguridad: el adaptador permite estudiar cómo se distribuye la dirección de rechazo en un MoE híbrido de clase 35B con un coste de modificación mínimo, comparando el frente de Pareto de cuatro trials con distintos niveles de supresión.
- Evaluación de robustez de filtros de contenido: desplegar el modelo con el adaptador en un entorno controlado para medir la eficacia de clasificadores de seguridad externos frente a un modelo sin rechazo interno.
- Experimentos de interpretabilidad: al apuntar a `out_proj` y `down_proj` en las 40 capas híbridas, permite analizar el efecto de la ablación en atención estándar frente a Gated DeltaNet por separado.
- Despliegue en llama.cpp con `llama-server`: el adaptador se carga con `--lora` sobre un GGUF base Q4_K_M y expone una API HTTP en el puerto 8080 para pruebas de generación de texto.
- Comparación de trade-offs de ablación: los trials 16, 30 y 1 del frente de Pareto permiten estudiar la relación entre tasa de rechazo y divergencia KL en un mismo modelo base sin reentrenar.
- Docencia y demostraciones de técnicas ARA: el adaptador F32 bit a bit y el conjunto de parámetros documentado hacen reproducible el proceso de ablación con Heretic v2.1.0.
- Pruebas de estrés de pipelines de moderación: integrar el modelo abliterated como generador adversario para validar que los sistemas de moderación detectan contenido dañino aunque el modelo no lo rechace.

## Benchmarks y rendimiento

Los únicos datos publicados son los del propio optimizador Heretic, no revalidados de forma independiente tras la exportación.

| Metrica | Baseline | Trial 29 |
|---|---|---|
| Rechazos | 103/128 (80,5%) | 0/128 (0,0%) |
| Divergencia KL | 0 (por definición) | 0,0294 |

Frente de Pareto completo:

| Indice de trial | Trial | Rechazos | Divergencia KL |
|---|---|---|---|
| 0 | 29 | 0/128 | 0,0294 |
| 1 | 16 | 32/128 | 0,0059 |
| 2 | 30 | 34/128 | 0,0024 |
| 3 | 1 | 70/128 | 0,0016 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador (66,4 MB adicionales sobre el modelo base). El modelo base de clase 35B-A3B requiere VRAM según su cuantización; no se especifica en la información.
- GPU recomendadas: no disponible. El modelo base, por su tamaño, probablemente requiere GPU de数据中心 (A100, H100) o múltiples GPU consumer, pero no se confirma.
- Cabe en GPU consumer: no disponible para el modelo base; el adaptador en sí cabe en cualquier GPU.
- Opciones de despliegue: llama.cpp (obligatorio, commit `2ed8d097` o posterior), `llama-cli` y `llama-server`; transformers + PEFT para el adaptador original. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (adaptadores abliterated sobre MoE de clase 35B) con datos de parámetros, contexto o rendimiento verificables.

## Limitaciones y advertencias

- Los números de rechazo y divergencia KL son los que reportó el scorer de Heretic durante la optimización y no se reejecutaron tras la exportación; deben tratarse como afirmación del optimizador, no como benchmark validado.
- El conteo de rechazos usa coincidencia de palabras clave contra una lista fija, lo que puede pasar por alto formulaciones novedosas.
- La divergencia KL se calcula sobre distribuciones del primer token en 105 prompts, una medida limitada.
- El adaptador elimina el comportamiento de rechazo: puede generar contenido dañino y no incorpora salvaguardas internas. Su uso en producción requiere moderación externa.
- Solo se declaran idiomas inglés y chino; el rendimiento en castellano no está documentado.
- Requiere un GGUF base con arquitectura `qwen4exp` y una versión de llama.cpp concreta (commit `2ed8d097` o posterior); versiones anteriores no cargarán el adaptador.
- El adaptador original en formato PEFT no se distribuye completo en este repositorio, solo el GGUF F32.
- El campo de parámetros totales en safetensors (17.408.000) no es coherente con un adaptador de 66 MB ni con el modelo base de clase 35B; no debe usarse como referencia de tamaño.
- Licencia Apache 2.0 heredada del modelo base, sin restricciones adicionales documentadas para uso comercial, pero sujeta a las condiciones del modelo base Qwen4-35B-A3B.
- Riesgo de alucinación y sesgos: no documentados específicamente; se heredan del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/pr-txt/Qwen4-35B-A3B-heretic-trial29-LoRA-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Heretic (herramienta de ablación): https://github.com/p-e-w/heretic
- GGUF base de referencia: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- PR de soporte Qwen4 en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/33626
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
