# olka-fi/Qwen3-4B-DNeo

## Resumen

Qwen3-4B-DNeo es un drafter especulativo (modelo auxiliar de decodificación especulativa) diseñado para acelerar la inferencia de Qwen/Qwen3-4B. Lo publica el usuario olka-fi y se distribuye en formato speculators, el estándar del proyecto vLLM para este tipo de modelos. No es un modelo de lenguaje autónomo: no genera respuestas por sí mismo, sino que propone bloques de 16 tokens que el modelo objetivo verifica, reduciendo el número de pasos de decodificación necesarios.

El modelo se ha entrenado desde cero sobre el dataset nvidia/Llama-Nemotron-Post-Training-Dataset y emplea una arquitectura DNeo descrita en el paper arXiv:2611.21925. Incorpora una innovación clave: memoria de rechazo (rejection memory), que permite a las consultas del drafter atender, como K/V, a las características del verificador en las posiciones rechazadas en la ronda anterior. Esto mejora la tasa de aceptación de los tokens propuestos.

Con 638,6 millones de parámetros y un repositorio de 1,3 GB, es un componente ligero que se sirve junto al modelo base de 4B. Su relevancia actual radica en que la decodificación especulativa es una de las vías más eficaces para reducir latencia en producción sin degradar la calidad de salida, y este drafter alcanza una longitud media de aceptación de 4,42 tokens en los seis conjuntos de evaluación del paper.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DNeo (drafter especulativo): 5 capas decoder Qwen3 con convoluciones DFlash-2, encoder MoFA compartido, atención prefix-only, cabeza causal plegada |
| Parametros totales | 638.568.743 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (custom_code, formato speculators) |

## Arquitectura y entrenamiento

El drafter sigue la arquitectura DNeo del paper de referencia. Toma como entrada las características de las capas del modelo objetivo en los índices [0, 17, 21, 24, 28, 31, 35] (entradas de atención normalizadas), que se mezclan mediante un encoder MoFA compartido. Sobre esa representación operan 5 capas decoder de Qwen3 con convoluciones DFlash-2. La atención es prefix-only: cada posición del borrador ve el contexto y el slot ancla de su propio bloque, lo que permite generar un bloque de 16 tokens en un único forward pass. La cabeza causal es la cabeza plegada, condicionada al token anterior.

La innovación principal es la memoria de rechazo: las consultas del drafter atienden, únicamente como K/V, a las características del verificador en las posiciones rechazadas durante la ronda anterior. Según los datos del autor, esta memoria aporta +0,25 de longitud media de aceptación. El modelo se entrenó desde cero sobre nvidia/Llama-Nemotron-Post-Training-Dataset; no se especifican el número de tokens ni si hubo etapas de RLHF o DPO. Los embeddings y la LM head se comparten con el modelo base.

## Capacidades

- Decodificación especulativa: propone bloques de 16 tokens en un solo forward pass para que el modelo objetivo Qwen3-4B los verifique.
- Memoria de rechazo: mejora la aceptación reutilizando las características del verificador de la ronda anterior (requiere `rejection_memory: true` en la configuración).
- Integración con vLLM mediante el método `dneo` (PR vllm-project/vllm#70113, aún no fusionado).
- Formato speculators: compatible con el ecosistema de drafters de vLLM.
- No soporta generación autónoma, tool calling, agentes ni capacidades multimodales por sí mismo; hereda las del modelo objetivo al que acompaña.

## Casos de uso

- Aceleración de inferencia en producción con Qwen3-4B: desplegar el drafter junto al modelo base en vLLM para reducir el número de pasos de decodificación y, con ello, la latencia por token generado.
- Servicio de chat de baja latencia: con una longitud media de aceptación de 4,42 tokens, se reducen los ciclos de verificación en conversaciones multi-turno, lo que mejora el tiempo hasta el primer token efectivo en flujos interactivos.
- Generación de código asistida: el drafter rinde especialmente bien en HumanEval (4,66) y MBPP (4,85), por lo que es adecuado para autocompletado y generación de código donde priman la velocidad y la coherencia local.
- Razonamiento matemático en producción: con 4,66 en GSM8K y 5,20 en MATH-500, acelera pipelines de resolución de problemas matemáticos servidos con Qwen3-4B.
- Evaluación comparativa de drafters: sirve como referencia para medir el impacto de la memoria de rechazo frente a otros drafters del mismo modelo base, como J-sandler/Qwen3-4B-DNeo.
- Despliegue en hardware modesto: al ocupar 1,3 GB, puede acompañar al modelo de 4B en GPUs de gama consumer o en entornos con VRAM limitada, siempre que el backend soporte el método `dneo`.

## Benchmarks y rendimiento

Longitud media de aceptación en los conjuntos del paper. Configuración: T=0, 40 prompts por conjunto, hasta 1024 tokens, 8 peticiones concurrentes, 15 borradores, 1x NVIDIA GB10.

| Modelo | GSM8K | MATH-500 | HumanEval | MBPP | GPQA | MT-Bench | Media |
|---|---|---|---|---|---|---|---|
| Este, memoria activada | 4,66 | 5,20 | 4,66 | 4,85 | 3,80 | 3,33 | 4,42 |
| Este, memoria desactivada | 4,40 | 4,86 | 4,39 | 4,53 | 3,60 | 3,20 | 4,17 |
| J-sandler/Qwen3-4B-DNeo, memoria activada | 4,64 | 5,43 | 4,62 | 4,72 | 3,69 | 3,56 | 4,44 |
| J-sandler/Qwen3-4B-DNeo, memoria desactivada | 4,16 | 4,77 | 4,12 | 4,21 | 3,38 | 3,19 | 3,97 |

La dispersión entre ejecuciones por conjunto es de aproximadamente ±0,1; en otra ejecución consecutiva el modelo obtuvo 4,40. Frente a la versión de J-sandler, este drafter va por delante en GSM8K, HumanEval, MBPP y GPQA, y por detrás en MATH-500 y MT-Bench. Su memoria de rechazo aporta +0,25, frente a +0,47 en la versión de J-sandler.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,3 GB en safetensors a precisión original; no se dispone de datos de cuantización.
- GPU recomendadas: los benchmarks se ejecutaron en 1x NVIDIA GB10; cualquier GPU con VRAM suficiente para Qwen3-4B más el drafter debería servir.
- GPU consumer: cabe en GPUs de gama consumer con al menos 8-12 GB de VRAM en conjunto con el modelo base cuantizado, aunque no se han publicado mediciones específicas.
- Despliegue: vLLM con el método `dneo` (requiere el PR vllm-project/vllm#70113, no fusionado todavía); no se documentan opciones para llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; solo se publica la longitud media de aceptación como métrica de eficiencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rendimiento (media de aceptación) | Disponibilidad |
|---|---|---|---|---|---|
| olka-fi/Qwen3-4B-DNeo | 638,6 M | no disponible | apache-2.0 | 4,42 (memoria on) | Hugging Face, vLLM (PR pendiente) |
| J-sandler/Qwen3-4B-DNeo | no disponible | no disponible | no disponible | 4,44 (memoria on) | Hugging Face |
| Otros drafters speculators para Qwen3-4B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo autónomo: solo funciona como drafter especulativo de Qwen/Qwen3-4B; no puede usarse para generación directa.
- Requiere memoria de rechazo activada (`rejection_memory: true`); con la memoria desactivada la aceptación cae de 4,42 a 4,17.
- Depende de una implementación de vLLM aún no fusionada (PR #70113), lo que limita su uso en producción estable.
- No se han publicado datos sobre sesgos, alucinación o comportamiento multilingüe del drafter; al heredar la salida del modelo objetivo, estos riesgos dependen de Qwen3-4B.
- No se documentan tipos de cuantización ni longitud de contexto, lo que dificulta planificar despliegues con restricciones de VRAM.
- La licencia apache-2.0 permite uso comercial, pero la dependencia de código no fusionado puede condicionar el soporte a largo plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olka-fi/Qwen3-4B-DNeo
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Paper DNeo: https://arxiv.org/abs/2611.21925
- Repositorio speculators: https://github.com/vllm-project/speculators
- PR de vLLM para el método dneo: https://github.com/vllm-project/vllm/pull/70113
- Drafter de referencia: https://huggingface.co/J-sandler/Qwen3-4B-DNeo
- Dataset de entrenamiento: https://huggingface.co/datasets/nvidia/Llama-Nemotron-Post-Training-Dataset
