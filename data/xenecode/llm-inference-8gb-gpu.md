# xenecode/llm-inference-8gb-gpu

## Resumen

`xenecode/llm-inference-8gb-gpu` es un conjunto de cuantizaciones GGUF de 2 bits del modelo MoE `thinkingmachines/Inkling-2-Mini`, publicadas por Eyuphan Durmus (xenecode) con el objetivo de que un modelo de 26.070.385.152 parámetros totales pueda ejecutarse en una GPU de 8 GB de VRAM, en concreto una RTX 4060. La aportación principal no es el modelo base, sino la reasignación de precisión por tipo de tensor: las matrices de atención se guardan en 4 o 6 bits, los tensores de bucle (`loop_*`) se mantienen en 16 bits y el espacio liberado se destina a una caché de expertos en VRAM que acelera la generación.

El repositorio incluye tres ficheros GGUF, un parche para llama.cpp con kernels de CPU más rápidos, kernels F16 para el controlador de bucle y una técnica de *tail-skip* en el enrutado MoE que descarta expertos de baja ponderación. Con esta configuración se reportan 63,5 tokens/s de generación en una RTX 4060 con 1536 MiB de caché de expertos y 47,1-47,5 tokens/s con 44-45K tokens de contexto, frente a los 20,4 tokens/s del fichero original de Unsloth con ajustes por defecto.

Es relevante ahora porque demuestra que un MoE de ~26B parámetros totales puede servir en hardware de consumo mediante cuantización selectiva por tipo de tensor y gestión explícita de la jerarquía de memoria (VRAM, RAM fijada y CPU), sin recurrir a GPUs de datacenter. La licencia es Apache 2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) basada en transformer, con tensores de bucle (`loop_*_ctrl_*`, `loop_*`) y atención con desplazamiento relativo (`attn_rel`) |
| Parametros totales | 26.070.385.152 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 49.152 tokens (configuración recomendada con `--ctx-size 49152`); se reportan mediciones a 43-45K tokens |
| Tipos de cuantizacion | GGUF: `UD-IQ2_XXS` (Unsloth) y `GSQ-RCO-Q2_K_XL`; atención en `Q4_K` o `Q6_K`, tensores de bucle en `F16`, resto según el fichero base; KV cache en `q4_0` |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

Ficheros publicados:

| Fichero | Tamano | Base | Velocidad de escritura | Perplejidad |
|---|---|---|---|---|
| `Inkling-2-Mini-UD-IQ2_XXS-q4att-loopf16.gguf` | 7,65 GiB (8,21 GB) | Unsloth `UD-IQ2_XXS` | 63,5 tokens/s (caché 1536 MiB); 47,1-47,5 tokens/s a 44-45K | 8,0370 |
| `Inkling-2-Mini-GSQ-RCO-Q2_K_XL-q4att-loopf16.gguf` | 9,00 GiB (9,67 GB) | `ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-Q2_K_XL` | 57,6-58,9 tokens/s (caché 512-768 MiB); 45,7 tokens/s a 43,4K | 7,8549 |
| `Inkling-2-Mini-UD-IQ2_XXS-q6att-loopf16.gguf` | 7,77 GiB (8,34 GB) | Unsloth `UD-IQ2_XXS` | no medido en `b13075` | 7,8825 (medido en `b12588`) |

## Arquitectura y entrenamiento

El modelo base es `thinkingmachines/Inkling-2-Mini`, un Mixture of Experts con 26.070.385.152 parámetros totales según los metadatos del Hub. La model card de esta cuantización no detalla el número de capas, el número de expertos por capa, el número de expertos activos por token, la dimensión del modelo ni el número de tokens de entrenamiento. Tampoco se indica si hubo RLHF, DPO u otra fase de alineamiento. Todos esos datos deben considerarse no disponibles en la información proporcionada.

Lo que sí se documenta es la estructura de tensores que el autor manipula: existen 144 tensores `loop_*_ctrl_*` (originalmente en `F32`), 24 tensores `attn_rel` (originalmente en `BF16`) y 41 tensores de atención almacenados por encima de `Q4_K`. El modelo emplea por tanto mecanismos de bucle recurrente sobre capas, además de atención con sesgo relativo. En el enrutado MoE, las capas 6-17 se ejecutan tres veces por token, mientras que las capas 0-5 y 18-23 se ejecutan una vez; ese patrón es el que guía la colocación de expertos entre GPU y CPU.

Las modificaciones del autor son de cuantización, no de entrenamiento: en `GSQ-RCO-Q2_K_XL-q4att-loopf16` los 144 tensores de control de bucle pasan de `F32` a `F16`, los 24 `attn_rel` de `BF16` a `Q4_K` y los 41 tensores de atención por encima de `Q4_K` bajan a `Q4_K`, ahorrando 118,7 MiB respecto al fichero de ISTA-DASLab. En `UD-IQ2_XXS-q4att-loopf16` la atención pasa a `Q4_K` y el bucle a `F16`, ahorrando ~264 MB frente al original de Unsloth. La variante `q6att` usa `Q6_K` en atención y ahorra ~140 MB con perplejidad prácticamente idéntica (7,8825 frente a 7,8846).

## Capacidades

- Generación de texto conversacional: el tag `conversational` y el uso de `--jinja` indican soporte de plantilla de chat.
- Razonamiento con presupuesto de tokens: la model card menciona `--reasoning-budget 2048` para que el modelo deje de razonar tras 2048 tokens, lo que implica un modo de razonamiento con etiquetas think.
- Enrutado MoE con expertos parcialmente en CPU: capacidad operativa, no del modelo en sí, pero determina su viabilidad en 8 GB.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere que el GGUF puede servirse mediante API compatible con OpenAI a través de `llama-server`.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible; la model card solo alude a "coding agents" como escenario de uso del presupuesto de razonamiento.
- Capacidades multilingües: no disponibles (el campo de idiomas del Hub está vacío).
- Visión, audio u otras modalidades: no disponibles.

## Casos de uso

- Asistente conversacional local en equipos de consumo: con 7,65 GiB de pesos y una caché de expertos de 1300-1536 MiB, el modelo cabe en una RTX 4060 de 8 GB y sostiene 60-63 tokens/s en prompts cortos, suficiente para chat interactivo sin depender de la nube.
- Agentes de programación con contexto largo: la ventana de 49.152 tokens y los 45,7-47,5 tokens/s medidos a 43-45K permiten mantener conversaciones de agente con historial extenso; se recomienda añadir `--reasoning-budget 2048` para acotar el coste del modo de razonamiento.
- Procesamiento de documentos largos en local: la velocidad de lectura de prompt de 700-747 tokens/s permite ingerir documentos de decenas de miles de tokens en menos de un minuto antes de generar la respuesta.
- Despliegue en estaciones de trabajo con GPU modesta: el reparto explícito de expertos entre VRAM, RAM fijada (`CUDA_Host`) y CPU mediante `-ot "blk\.([0-5]|1[8-9]|2[0-3])\.ffn_.*_exps\.=CPU"` sirve para entornos donde no hay acceso a A100/H100.
- Servidor de inferencia compatible con API: `llama-server --jinja` expone el modelo como endpoint HTTP, integrable en aplicaciones existentes que consuman una API de chat.
- Evaluación comparativa de cuantizaciones: los tres ficheros permiten medir el compromiso calidad/velocidad en el mismo hardware; la diferencia de perplejidad entre `UD-IQ2_XXS` (8,0370) y `GSQ-RCO-Q2_K_XL` (7,8549) es de 0,18 puntos, con una pérdida de 4,6-5,9 tokens/s.
- Investigación sobre cuantización selectiva por tipo de tensor: el repositorio documenta qué tensores degradan más la perplejidad al cuantizarse, útil para quien diseñe esquemas de cuantización propios.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Los únicos datos cuantitativos son de perplejidad y velocidad:

| Metrica | `UD-IQ2_XXS-q4att-loopf16` | `GSQ-RCO-Q2_K_XL-q4att-loopf16` | `UD-IQ2_XXS-q6att-loopf16` |
|---|---|---|---|
| Perplejidad (16 chunks de 512 tokens) | 8,0370 | 7,8549 | 7,8825 (build `b12588`) |
| Error estándar | ±0,33 | ±0,33 | no disponible |
| Escritura, prompt corto | 63,5 tokens/s | 57,6-58,9 tokens/s | no medido en `b13075` |
| Escritura a 43-45K | 47,1-47,5 tokens/s | 45,7 tokens/s | no medido |
| Lectura de prompt | 747 tokens/s | 700-720 tokens/s | no medido |
| Tamano | 7,65 GiB | 9,00 GiB | 7,77 GiB |

Condiciones de medida: RTX 4060 8 GB, Ryzen 5 5600X, 16 GB de RAM, Windows 11, contexto de 48K, llama.cpp de Unsloth `b13075-mix` con el parche del autor, KV cache de 4 bits y flash attention, sin tail-skip (el tail-skip añade +0,021 de perplejidad). El fichero original de Unsloth con ajustes por defecto de llama.cpp escribía a 20,4 tokens/s.

## Requisitos de hardware

- VRAM: los pesos ocupan 7,65-9,00 GiB según el fichero. Con el fichero de 7,65 GiB y una caché de expertos de 1300 MiB el conjunto es viable en 8 GB; con 1536 MiB solo en escritorio inactivo. El fichero de 9,00 GiB requiere reducir la caché a 512-768 MiB y depende de cuánta VRAM libre quede.
- GPU recomendadas: RTX 4060 8 GB es el objetivo declarado y el hardware de las mediciones. No hay datos para A100, H100 u otras GPUs.
- GPU de consumo: sí cabe en GPU de 8 GB, pero con condiciones estrictas. Cualquier desbordamiento a "shared GPU memory" de Windows degrada gravemente el rendimiento: 64 MiB de desbordamiento reducen la escritura un 11-15% y la lectura de prompt unas 3,5 veces.
- RAM del sistema: ~6,9 GB libres con `--load-mode none` en el equipo de pruebas (16 GB totales). Los expertos de las capas 0-5 y 18-23 residen en RAM fijada como `CUDA_Host`.
- Despliegue: llama.cpp (build `b13075-mix-55ce265` de Unsloth con el parche del autor y `build.cmd`), servido con `llama-server --jinja`. No se mencionan vLLM, Ollama ni TGI; el formato GGUF y las opciones específicas (`--moe-cache-mib`, `--moe-cache-cpu-share`, `--load-mode none`, `-ot`) apuntan a llama.cpp como única vía documentada.
- Latencia y throughput: 63,5 tokens/s de escritura con prompt corto, 47,1-47,5 tokens/s a 44-45K, 700-747 tokens/s de lectura de prompt. El tail-skip con `LLAMA_MOE_TAIL_SKIP_THRESH=0.10` y `LLAMA_MOE_TAIL_SKIP_KEEP=5` aporta un +4,5% de velocidad de escritura descartando expertos del 6.º al 8.º con peso de enrutado ≤0,10.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `xenecode/llm-inference-8gb-gpu` (UD-IQ2_XXS-q4att-loopf16) | 26,07B | 49.152 | Apache 2.0 | GGUF en HF | 7,65 GiB, 63,5 tokens/s en RTX 4060, perplejidad 8,0370 |
| `xenecode/llm-inference-8gb-gpu` (GSQ-RCO-Q2_K_XL-q4att-loopf16) | 26,07B | 49.152 | Apache 2.0 | GGUF en HF | 9,00 GiB, 57,6-58,9 tokens/s, perplejidad 7,8549 |
| `thinkingmachines/Inkling-2-Mini` (original) | 26,07B | no disponible | no disponible | HF | Referencia sin cuantizar; datos de rendimiento no disponibles en esta ficha |
| `ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-Q2_K_XL` | 26,07B | no disponible | no disponible | HF | Base del fichero de mayor calidad; el autor ahorra 118,7 MiB sobre él |
| Unsloth `UD-IQ2_XXS` de Inkling-2-Mini | 26,07B | no disponible | no disponible | HF | Base del fichero más rápido; 20,4 tokens/s con ajustes por defecto en RTX 4060 |

No hay en la información proporcionada datos de otros modelos de la misma categoría (por ejemplo, otros MoE cuantizados a 2 bits para 8 GB) con los que comparar parámetros, contexto y rendimiento.

## Limitaciones y advertencias

- Perplejidad alta en términos absolutos (7,85-8,04): la cuantización a 2 bits degrada la calidad respecto al modelo base sin cuantizar; no se publica la perplejidad del original para cuantificar la pérdida.
- El error estándar de las mediciones de perplejidad es ±0,33, por lo que la diferencia de 0,18 entre los dos ficheros principales no es concluyente desde el punto de vista estadístico.
- La medición de `UD-IQ2_XXS-q6att-loopf16` se hizo en una build anterior (`b12588`) y no es directamente comparable con las otras dos.
- Dependencia de un parche y una build concretos de llama.cpp (`b13075-mix-55ce265`): sin ellos no se obtienen los kernels F16 de bucle, los kernels de CPU rápidos ni el tail-skip, y el rendimiento cae a los ~20,4 tokens/s del fichero original.
- Sensibilidad extrema a la memoria: un desbordamiento de 64 MiB a memoria compartida de Windows reduce la escritura un 11-15% y la lectura de prompt unas 3,5 veces. Hay que vigilar el Administrador de tareas y bajar `--moe-cache-mib` si crece la memoria compartida.
- El tail-skip descarta expertos con peso de enrutado ≤0,10, lo que introduce un sesgo en la mezcla de expertos y añade +0,021 de perplejidad; se puede desactivar con `LLAMA_MOE_TAIL_SKIP_THRESH=0`.
- El modo de razonamiento puede consumir muchos tokens; sin `--reasoning-budget` el coste por consulta no está acotado.
- No hay información sobre idiomas soportados, sesgos, tasas de alucinación ni evaluación de seguridad del modelo base.
- La licencia Apache 2.0 del repositorio de cuantización no necesariamente cubre los términos del modelo base `thinkingmachines/Inkling-2-Mini`, cuya licencia no se detalla en la información disponible; conviene verificarla antes de uso comercial.
- Las mediciones son de un único equipo (RTX 4060, Ryzen 5 5600X, 16 GB RAM, Windows 11) y no se han replicado en otras plataformas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/xenecode/llm-inference-8gb-gpu
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Base de la variante de mayor calidad: https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-Q2_K_XL
- Código, parche y `build.cmd`: https://github.com/xenecodd/llm-inference-8gb-gpu
- Perfil del autor en GitHub: https://github.com/xenecodd
- Perfil del autor en LinkedIn: https://www.linkedin.com/in/eyuphandurmus/
- Build de llama.cpp de Unsloth referenciada: `b13075-mix-55ce265` (sin URL directa en la información proporcionada)
