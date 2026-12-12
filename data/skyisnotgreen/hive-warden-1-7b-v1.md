# SkyIsNotGreen/hive-warden-1.7b-v1

## Resumen

Hive Warden 1.7B es un adaptador LoRA sobre el modelo base LiquidAI/LFM3-1.7B-Base, desarrollado por SkyIsNotGreen. No se trata de un modelo de propósito general, sino de un componente especializado dentro de un sistema multi-rol denominado Hive Warden: un único adaptador que empaqueta ocho roles operativos (controller, planner, mechanics, RAG, placement, critic, dispatcher y agency) para tareas de planificación y orquestación estructurada.

El modelo resuelve el problema de coordinar múltiples roles de agente con un solo conjunto de pesos de 1.700 millones de parámetros, en lugar de mantener cinco especialistas separados. Según la model card, supera al roster de cinco especialistas en la suite de evaluación agregada (0,958 frente a 0,948 con guardián) y mejora sustancialmente al LFM3 base (0,719).

Es relevante por su enfoque en eficiencia: un adaptador de 1,7B con cuantizaciones que caben en 1,02-3,22 GiB, pensado para despliegue local con llama.cpp y con un guardián determinista externo que valida las salidas del rol controller. La arquitectura subyacente es la del LFM3 base de LiquidAI; el adaptador añade r=16 sobre ella.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base LiquidAI/LFM3-1.7B-Base) con adaptador LoRA |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (configurado en el ejemplo de llama-server; max length de entrenamiento 512) |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M (esta última medida pero no incluida en el repo) |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (license: other) |
| Formato de pesos | safetensors (adaptador), GGUF (bf16 y Q8_0) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-1.7B-Base y aplica un adaptador LoRA con r=16, alpha=32 y dropout de 0,05, entrenado durante 2 épocas con batch 4 × grad-accum 4, learning rate 1e-4, longitud máxima de 512 y 1.034 pasos. El entrenamiento completo duró 21,5 minutos con un pico de 16,95 GiB de memoria. Los datos consisten en 8.260 filas sintéticas validadas por checker, distribuidas por rol: controller 1.700, planner 1.700, placement 1.200, dispatcher 1.100, critic 1.000, mechanics 600, RAG 600 y agency 360. Los prompts de la suite de evaluación held-out quedaron excluidos.

Los cuatro roles extra (judge, router, face, risk) no forman parte de este adaptador: se entrenaron en un adaptador separado de 1.380 filas (2 épocas, 2,5 minutos) publicado como Hive Warden Extra 1.7B. La model card indica que añadir esos roles a este adaptador perjudicó las tareas de seat en el experimento v3. El componente más destacable no está en los pesos: el controller guard es un harness determinista externo que valida el plan generado contra las restricciones estructurales de la tarea (duraciones, capacidades, dependencias, release times, deadlines, makespan, skills, solapamiento de workers) y, si es inválido, vuelve a preguntar con el hallazgo y una checklist compacta hasta tres intentos, puntuando con el checker oficial de la tarea.

## Capacidades

- Generación de texto estructurado en JSON para ocho roles operativos diferenciados por system prompt.
- Planificación de tareas (planner) y asignación de recursos (placement, dispatcher).
- Lectura aumentada con pasajes (RAG) restringida al texto proporcionado.
- Mecánica de tareas y verificación de propuestas (mechanics, critic con respuesta sí/no).
- Razonamiento multi-paso orientado a agentes dentro de un pipeline orquestado.
- Soporte de tool calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Sin visión, sin generación ni reparación de juegos (según la model card, el rol game-medic es solo un plan).
- Modo thinking: no disponible; el ejemplo de despliegue usa `--reasoning off`.

## Casos de uso

- Orquestación de agentes en pipelines multi-rol: un único servidor llama.cpp sirve los ocho roles cambiando el system prompt, lo que simplifica el despliegue frente a mantener cinco especialistas separados.
- Planificación de proyectos con restricciones: el rol planner genera planes JSON que el controller guard valida contra dependencias, deadlines y capacidades antes de aceptarlos.
- Asignación de recursos y despacho: los roles placement y dispatcher distribuyen tareas entre workers respetando skills y solapamientos, útil en sistemas de scheduling internos.
- Respuestas ancladas a documentación: el rol RAG lee únicamente el pasaje proporcionado, adecuado para asistentes sobre bases documentales cerradas donde la fidelidad al contexto es crítica.
- Verificación automática de propuestas: el rol critic responde sí/no sobre una propuesta dada, integrable como paso de control de calidad en pipelines de generación.
- Despliegue en hardware modesto: con Q8_0 (1,80 GiB) o BF16 (3,22 GiB) cabe en GPUs de consumo y permite servir el sistema completo en local con llama-server.
- Prototipado de sistemas de agentes con presupuesto reducido: el adaptador permite experimentar con arquitecturas multi-rol sin entrenar especialistas desde cero.

## Benchmarks y rendimiento

Resultados de la suite de evaluación por rol (cinco especialistas frente a LFM3 base, Warden raw y Warden + guard):

| Rol | Cinco especialistas | LFM3 base | Warden raw | Warden + guard |
|---|---:|---:|---:|---:|
| controller | 59/60 (0.983) | 32/60 (0.533) | 51/60 (0.850) | 59/60 (0.983) |
| planner | 67/77 (0.870) | 37/77 (0.480) | 70/77 (0.909) | 70/77 (0.909) |
| mechanics | 39/40 (0.975) | 35/40 (0.875) | 40/40 (1.000) | 40/40 (1.000) |
| RAG | 40/40 (1.000) | 39/40 (0.975) | 40/40 (1.000) | 40/40 (1.000) |
| placement | 44/46 (0.957) | 36/46 (0.783) | 43/46 (0.935) | 43/46 (0.935) |
| critic | 35/38 (0.921) | 37/38 (0.974) | 37/38 (0.974) | 37/38 (0.974) |
| dispatcher | 38/40 (0.950) | 23/40 (0.575) | 39/40 (0.975) | 39/40 (0.975) |
| agency | 42/43 (0.977) | 37/43 (0.861) | 40/43 (0.930) | 40/43 (0.930) |
| overall | 364/384 (0.948) | 276/384 (0.719) | 360/384 (0.938) | 368/384 (0.958) |

Resultados del tier extra (adaptador separado):

| Rol | BF16 / Q8_0 | Q4_K_M |
|---|---:|---:|
| judge | 0.905 | 0.905 |
| router | 1.000 | 0.800 |
| face | 1.000 | 1.000 |
| risk | 1.000 | 1.000 |
| overall | 33/35 (0.943) | 31/35 (0.886) |

Resultados combinados por cuantización:

| Tier | Tamano por tier | Ambos | Seat raw | Seat + guard | Extra | Combinado |
|---|---:|---:|---:|---:|---:|---:|
| BF16 | 3.22 GiB | 6.44 GiB | 360/384 | 368/384 (0.958) | 33/35 | 401/419 (0.957) |
| Q8_0 | 1.80 GiB | 3.60 GiB | 360/384 | 368/384 (0.958) | 33/35 | 401/419 (0.957) |
| Q4_K_M | 1.02 GiB | 2.04 GiB | 355/384 | 361/384 (0.940) | 31/35 | 392/419 (0.936) |

La model card señala que el run BF16 en Hugging Face obtiene controller 52/60 raw y 60/60 con guardián, mientras que los GGUF desplegados en BF16/Q8 dan 51/60 raw y 59/60 con guardián; la diferencia es un schedule difícil (`229` en BF16, `221` en Q8).

## Requisitos de hardware

- VRAM estimada: BF16 3,22 GiB; Q8_0 1,80 GiB; Q4_K_M 1,02 GiB por tier. El sistema completo (seat + extra) requiere 6,44 GiB en BF16 o 3,60 GiB en Q8_0.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para BF16 en solitario; para el sistema completo en BF16 se recomienda 8 GB o más. No se especifican modelos concretos (A100, H100, RTX 4090) en la información disponible.
- Cabe en GPU de consumo: sí, con Q8_0 o Q4_K_M en tarjetas de 4-8 GB; el entrenamiento requirió un pico de 16,95 GiB.
- Opciones de despliegue: llama.cpp mediante llama-server con flags `-ngl 999 -c 8192 -np 2 --jinja --reasoning off --no-webui`; el adaptador safetensors es compatible con transformers.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hive Warden 1.7B | 1.728.801.600 | 8192 (configurado) | Multi-rol sobre LFM3 base | LFM Open License v1.0 | Hugging Face (GGUF + adaptador) |
| LiquidAI/LFM3-1.7B-Base | ~1,7B | no disponible | Modelo base generalista | LFM Open License v1.0 | Hugging Face |
| Hive Warden Extra 1.7B | no disponible | no disponible | Cuatro roles extra (judge, router, face, risk) | LFM Open License v1.0 | Hugging Face |

No se dispone de datos de benchmarks de modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El controller raw obtiene 51-52/60; el resultado de 59-60/60 corresponde a modelo más guardián. No debe citarse como capacidad del modelo en bruto.
- El adaptador de seat cubre ocho roles; los cuatro roles extra requieren un segundo adaptador. Añadirlos a este adaptador degradó las tareas de seat en el experimento v3.
- Entrenamiento con una sola semilla y datos sintéticos; una única ejecución por rol.
- Las suites extra son pequeñas: judge 21 ejemplos, router 10, face 2, risk 2, lo que limita la fiabilidad estadística de esos resultados.
- Sin visión y sin generación ni reparación de juegos; el rol game-medic es solo un plan.
- El guardián es un componente del harness, no parte de los pesos: el rendimiento depende de su implementación externa.
- Licencia LFM Open License v1.0: revisar las condiciones para uso comercial antes de desplegar en producción.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SkyIsNotGreen/hive-warden-1.7b-v1
- Tier extra: https://huggingface.co/SkyIsNotGreen/hive-warden-extra-1.7b-v1
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-Base
- Licencia: https://huggingface.co/LiquidAI/LFM3-1.7B-Base/blob/main/LICENSE
