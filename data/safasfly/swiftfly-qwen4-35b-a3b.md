# Safasfly/Swiftfly-Qwen4-35B-A3B

## Resumen

Swiftfly-Qwen4-35B-A3B es un ajuste fino (finetune) del modelo Qwen/Qwen4-35B-A3B, desarrollado por Safasfly, orientado a reducir el "sobrepensamiento" (overthinking) en modelos con capacidad de razonamiento. El objetivo es que el modelo deje de dar vueltas innecesariamente en sus cadenas de pensamiento, manteniendo la precision en las tareas. Para ello se aplica un post-entrenamiento de "razonamiento conciso" mediante Dense-Trunk RPO-DPO y un empalme byte-exacto de pesos GGUF.

El modelo conserva la arquitectura MoE del Qwen4-35B-A3B original (con 256 expertos y cabezas de decodificacion especulativa MTP) y sus modos de razonamiento nativos (off, low, high, xhigh). La innovacion principal es que solo se reemplazan las 310 matrices densas de atencion, GatedDeltaNet y MLP densa (1,02 GB del total), dejando intactos los expertos MoE y los embeddings PLE, lo que elimina la perdida por re-cuantizacion de expertos.

El modelo es relevante para desarrolladores que despliegan Qwen4-35B-A3B en produccion y necesitan reducir coste de computo y latencia sin sacrificar precision. Segun la model card, consigue una reduccion media del 38,9% en tokens de pensamiento y una mejora de +4,2 puntos en precision sobre benchmarks oficiales, con un speedup de 1,51x en tiempo por tarea. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atencion densa, GatedDeltaNet, MLP densa y 256 expertos MoE; incluye cabezas MTP de decodificacion especulativa |
| Parametros totales | 56.376.690.560 (56,38 mil millones) |
| Parametros activos | no disponible (el nombre indica ~3B activos, dato no confirmado en la informacion) |
| Longitud de contexto | no disponible (la model card menciona presupuestos de razonamiento de 2k, 8k y 16k tokens, pero no el contexto maximo del modelo) |
| Tipos de cuantizacion | GGUF UD-IQ3_S (Unsloth Dynamic 2.0); safetensors en precision completa; otras cuantizaciones no detalladas |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer MoE con 256 expertos y modulos de atencion densa, GatedDeltaNet y MLP densa, ademas de cabezas MTP (Multi-Token Prediction) para decodificacion especulativa. El post-entrenamiento de Swiftfly se aplica exclusivamente sobre las 310 matrices densas (atencion, GatedDeltaNet y MLP densa), que suman 1,02 GB, mediante una tecnica denominada Dense-Trunk RPO-DPO (Relative Preference Optimization combinado con DPO). Los pesos de los expertos MoE y los embeddings PLE se mantienen bit-identicos al modelo original mediante empalme byte-exacto en el GGUF, lo que evita cualquier perdida por re-cuantizacion.

El entrenamiento se realizo sobre 2.982 prompts de entrenamiento y se evaluo con 458 prompts retenidos, verificados mecanicamente para descartar solapamiento (0 fugas). No se detalla el numero total de tokens de entrenamiento ni la composicion exacta del dataset. La innovacion tecnica clave es la preservacion de los modos de razonamiento nativos (off, low, high, xhigh) y de la cabeza MTP, de forma que el modelo mantiene la paridad en modo off (94,0% en IFEval + JSON/tool-calling) y mejora la aceptacion de borradores MTP (73,2% frente a 71,5-72,2% del original).

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso con modos de esfuerzo configurables (off, low, high, xhigh).
- Razonamiento conciso: reduce tokens de pensamiento entre un 37% y un 45% segun la model card, con reduccion del 51% en cortes por longitud desbordada.
- Razonamiento matematico: evaluado en MATH-500, AIME 2024 y AIME 2025.
- Generacion de codigo: evaluado en LiveCodeBench v6 (nivel medio y dificil).
- Razonamiento cientifico: evaluado en GPQA-Diamond.
- Soporte de tool calling / function calling: mantiene paridad en modo off con JSON y herramientas (94,0% en IFEval + JSON Tools).
- Capacidad de agentes y razonamiento multi-paso: heredada del modelo base, con modos de esfuerzo ajustables.
- Decodificacion especulativa mediante cabezas MTP, con aceptacion de borradores del 73,2%.
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Razonamiento matematico en produccion: el modelo mantiene precision alta en MATH-500 (92,0%) y AIME 2024 (80,0%) con un 36,3% menos de tokens de pensamiento, adecuado para sistemas de resolucion de problemas que necesitan respuestas rapidas y verificables.
- Generacion de codigo en pipelines de CI/CD: con LiveCodeBench v6 al 34,0% en nivel medio y dificil y un speedup de 1,54x en tiempo por tarea, puede integrarse en revisiones automatizadas de codigo o generacion de tests donde la latencia importa.
- Atencion al cliente automatizada: el modo off mantiene paridad exacta (94,0%) en IFEval y tool calling, por lo que puede gestionar conversaciones multi-turno y llamadas a funciones sin coste de razonamiento adicional.
- Evaluacion cientifica asistida: en GPQA-Diamond alcanza 78,8% con un 44,9% menos de tokens de pensamiento y un speedup de 1,68x, util para asistentes de investigacion que responden preguntas de nivel doctorado.
- Despliegue en hardware de consumo: al mantener los expertos MoE bit-identicos y caber en cuantizacion UD-IQ3_S (29,9 GB de repo), puede ejecutarse en GPUs de gama alta de consumo como la AMD RX 9070 XT, segun los datos de la model card (150,4 tok/s).
- Sistemas de agentes con presupuesto de computo limitado: el modo high de Swiftfly supera al modo xhigh del modelo original (74,0% frente a 72,7%) usando un 64,7% menos de tokens de pensamiento, lo que permite reducir costes en orquestaciones de agentes multi-paso.
- Razonamiento con control de latencia: la reduccion de cortes por desbordamiento (de 89 a 46) y el speedup de 1,51x en tiempo por tarea lo hacen adecuado para aplicaciones interactivas donde el tiempo de respuesta es critico.

## Benchmarks y rendimiento

Datos de la model card, evaluados sobre UD-IQ3_S, 458 prompts retenidos, seed 42, temperatura 0,6, top_p 0,95, cap de 8.192 tokens en modo high.

| Benchmark | Split / Esfuerzo | Stock UD-IQ3_S | Swiftfly v1.0 UD-IQ3_S | Delta precision | Tokens pensamiento (media) | Delta tokens | Speedup |
|---|---|---|---|---|---|---|---|
| GPQA-Diamond | 198 · high | 73,2% | 78,8% | +5,6 | 2.636 → 1.452 | -44,9% | 1,68x |
| MATH-500 | 100 · high | 90,0% | 92,0% | +2,0 | 415 → 265 | -36,3% | 1,30x |
| LiveCodeBench v6 | 50 medio+dificil · high | 22,0% | 34,0% | +12,0 | 6.070 → 3.948 | -35,0% | 1,54x |
| AIME 2024 | 30 · high | 76,7% | 80,0% | +3,3 | 3.129 → 2.515 | -19,6% | 1,24x |
| AIME 2025 | 30 · high | 66,7% | 56,7% | -10,0 | 4.130 → 3.095 | -25,1% | 1,22x |
| Todos los oficiales de razonamiento | 408 · high | 70,8% | 75,0% | +4,2 | 2.659 → 1.666 | -37,3% | 1,51x |
| IFEval + JSON Tools | 50 · off | 94,0% | 94,0% | 0,0 | 0 → 0 | 0,0% | 1,08x |

La model card indica ademas que, en el subconjunto de prompts high donde ningun modelo alcanza el cap de 8k tokens (n=315/408), el modelo original promedia 90,8% frente a 87,9% de Swiftfly (-2,9 puntos), concentrado en AIME 2025 y GPQA en modo xhigh. La mejora neta de +4,2 puntos se logra rescatando 43 fallos por desbordamiento de longitud.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 29,9 GB; en cuantizacion UD-IQ3_S se necesita aproximadamente esa cantidad de VRAM, mas overhead de contexto.
- GPU recomendadas: AMD RX 9070 XT (16 GB) segun los datos de la model card (150,4 tok/s con 73,2% de aceptacion MTP); GPUs de 24 GB o mas para cuantizaciones mayores; A100/H100 para precision completa.
- Cabe en GPU de consumo: si, en cuantizacion UD-IQ3_S segun la model card (RX 9070 XT). Otras GPUs de consumo con suficiente VRAM no estan confirmadas.
- Opciones de despliegue: llama.cpp / llama-server (usado en las evaluaciones), GGUF compatible con Ollama y otros runners de llama.cpp; vLLM y TGI no confirmados en la informacion.
- Latencia y throughput: 150,4 tok/s en AMD RX 9070 XT con aceptacion MTP del 73,2%; throughput de decodificacion de ~35,2 tok/s por slot en las evaluaciones comparativas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Swiftfly-Qwen4-35B-A3B | 56,38B totales | no disponible | Apache 2.0 | Hugging Face (Safasfly) | Finetune con razonamiento conciso, +4,2 pts en benchmarks oficiales high |
| Qwen/Qwen4-35B-A3B (stock) | 56,38B totales | no disponible | Apache 2.0 | Hugging Face (Qwen) | Modelo base; 70,8% en benchmarks oficiales high, mas tokens de pensamiento |
| Alternativas de razonamiento conciso | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros finetunes comparables en la informacion |

## Limitaciones y advertencias

- En el subconjunto de prompts high sin desbordamiento de longitud, el modelo rinde -2,9 puntos por debajo del original (87,9% frente a 90,8%), con perdida concentrada en AIME 2025 (-10,0 puntos) y GPQA en modo xhigh.
- El modelo esta entrenado y evaluado principalmente en ingles; el soporte multilingue es limitado segun la model card.
- Riesgo de alucinacion inherente al modelo base, no cuantificado en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen4-35B-A3B.
- Los benchmarks se han realizado en una unica cuantizacion (UD-IQ3_S) y con una configuracion concreta (seed 42, temperatura 0,6); el rendimiento puede variar en otros entornos.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta, por lo que su validacion por la comunidad es practicamente inexistente.
- La fecha de creacion (2026-12-05) es posterior a la fecha actual de referencia, lo que puede indicar datos inconsistentes en el repositorio.
- No se dispone de informacion sobre sesgos especificos del finetune.

## Enlaces

- Hugging Face: https://huggingface.co/Safasfly/Swiftfly-Qwen4-35B-A3B
- Perfil del autor en X: https://x.com/Safasfly
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
