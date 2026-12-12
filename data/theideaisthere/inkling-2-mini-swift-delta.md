# theideaisthere/Inkling-2-Mini-Swift-Delta

## Resumen

Inkling-2-Mini Swift Delta es un artefacto de pesos en formato delta publicado por el usuario theideaisthere. No es un modelo entrenado desde cero ni un fine-tune convencional: es la diferencia tensorial (delta) entre el modelo base thinkingmachines/Inkling-2-Mini y la variante Swift-Inkling-2-Mini de UkisAI, extraida tensor a tensor y almacenada en float32 para poder aplicarse sobre cualquier copia BF16 del modelo base. El objetivo es distribuir el comportamiento "reasoning-efficient" de Swift como un parche de pesos, sin necesidad de redistribuir el checkpoint completo.

El modelo subyacente, Inkling-2-Mini, es un transformer con mezcla de expertos (MoE) de 128 expertos enrutados y 24 capas, con una ventana de contexto que la model card situa en 1M tokens y una cabeza MTP (multi-token prediction) para decodificacion especulativa. El delta afecta exclusivamente a la atencion (96 tensores) y a una proyeccion de salida (1 tensor), dejando los expertos enrutados bit-identicos al modelo base.

La relevancia de este artefacto es practica: permite reproducir la mejora de eficiencia de Swift (58,6% menos tokens de razonamiento con menos del 1% de perdida segun el autor) sobre pesos que ya incorporan otras modificaciones, como el edit Unbound v3.1 y el LoRA pi. El repositorio ocupa 3,7 GB y se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Delta de pesos sobre transformer MoE (Inkling-2-Mini, 128 expertos enrutados, 24 capas) |
| Parametros totales | no disponible (el checkpoint base ocupa 19.525.870.752 bytes en un shard, sin recuento de parametros publicado) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.000.000 tokens (modelo base; los benchmarks se ejecutaron a 131.072 y 262.144 tokens) |
| Tipos de cuantizacion | Delta almacenado en float32; pesos base en BF16, F32, F8_E4M3 y U8 (expertos enrutados ya cuantizados) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.npz` (97 tensores delta, 3.664.607.344 bytes) sobre safetensors del modelo base |

## Arquitectura y entrenamiento

El delta se extrae mediante resta tensorial directa: `delta[W] = Swift(W) − stock(W)` para cada tensor en layout HF, y la fusion se realiza como `merged = BF16(target(W) + delta[W])` con redondeo nearest-even una sola vez. No hay transformaciones de layout: ambos checkpoints comparten exactamente 1.244 tensores con los mismos key sets y mapas de dtype (994 BF16, 154 F32, 48 F8_E4M3, 48 U8), sin discrepancias de forma ni de tipo. El script de extraccion `swift_inkling_delta.py` lee ambos checkpoints mediante una cache perezosa de cabeceras por shard, verifica la igualdad de claves, formas y dtypes, resta y almacena en float32.

El dato estructural mas relevante es que solo 97 tensores tienen delta distinto de cero: 96 en atencion (`attn.wv_dv`, `attn.wo_ud`, `attn.wk_dv` en 24 capas) y uno en la proyeccion de salida (`model.llm.unembed`). Los 48 tensores de expertos enrutados (codigos U8 con escalas F8_E4M3 por grupo) se podan como identicos tras comprobar `np.array_equal` entre Swift y stock, y los 154 tensores F32 y 897 BF16 restantes se podan por delta exactamente cero. La magnitud del delta va de 4,4e-5 a 1,28e-4 de RMS, con un maximo absoluto de 0,0203 en `model.llm.unembed.weight`. El entrenamiento que origino Swift (penalizacion de tokens de sobrepensamiento patologico sin recompensar directamente la brevedad, seguido de destilacion on-policy contextual) no forma parte de este repositorio; aqui solo se distribuye el resultado como delta.

## Capacidades

- Razonamiento con modo thinking eficiente: hereda de Swift la reduccion de tokens de razonamiento (58,6% menos en mediana sobre MMLU-Pro) con perdida inferior al 1% en la mayoria de benchmarks.
- Generacion de codigo: LiveCodeBench v6 al 85,99% y Terminal-Bench 2.1 al 57,75% segun el harness del autor.
- Razonamiento matematico: AIME 2024-2026 al 97,11% y HMMT (nov 2025) al 64,67%.
- Conocimiento y examen: GPQA-Diamond al 85,45%, MMLU-Pro al 82,41%, C-Eval al 84,40%.
- Instrucciones y formato: IFBench al 73,73%.
- Razonamiento visual: ERQA al 61,50% (el modelo base admite entrada multimodal, aunque la model card no detalla la arquitectura de vision).
- Decodificacion especulativa: la cabeza MTP del modelo base se conserva intacta; la aceptacion en GPQA-Diamond sube del 48,7% al 49,4% con llama.cpp.
- Capacidades multilingues: no disponible (la model card no documenta idiomas).
- Tool calling y agentes: no disponible de forma explicita en la informacion proporcionada.

## Casos de uso

- Razonamiento en produccion con coste de tokens reducido: aplicar el delta sobre el checkpoint base permite servir un modelo que genera aproximadamente la mitad de tokens de pensamiento en tareas de MMLU-Pro o GPQA, lo que reduce directamente el coste por consulta en APIs de inferencia.
- Despliegue local en Apple Silicon: el formato MLX y el tamano del artefacto (3,7 GB) permiten aplicar el delta y ejecutar el modelo fusionado en equipos con memoria unificada, sin descargar un checkpoint Swift completo adicional.
- Personalizacion acumulativa de pesos: al ser un delta puro, se puede sumar sobre copias que ya incorporan otros merges (por ejemplo, el edit Unbound v3.1 mas el LoRA pi) para combinar comportamientos sin reentrenar.
- Evaluacion comparativa de eficiencia de razonamiento: investigadores pueden aislar el efecto de Swift aplicando y revirtiendo el delta sobre el mismo checkpoint, controlando todas las demas variables.
- Pipelines de codigo asistido: con LiveCodeBench al 85,99% y Terminal-Bench al 57,75%, el modelo fusionado es adecuado para agentes de terminal y generacion de parches en CI/CD, siempre que se valide el comportamiento tras el merge.
- Decodificacion especulativa en llama.cpp: la cabeza MTP intacta permite usar draft heads existentes para acelerar la inferencia sin reentrenar el cabezal.
- Replicacion de recetas de merging: sirve como referencia tecnica para equipos que quieran implementar extraccion y aplicacion de deltas tensor a tensor en sus propios pipelines.

## Benchmarks y rendimiento

Resultados del harness de UkisAI, media de cinco semillas por modelo contra Inkling 2 Mini base:

| Benchmark | Base | Swift | Tokens medios (reduccion) | Tokens mediana (reduccion) |
|---|---|---|---|---|
| GPQA-Diamond | 86,67% | 85,45% | 42,9% | 56,6% |
| MMLU-Pro | 83,19% | 82,41% | 53,9% | 58,6% |
| C-Eval | 82,15% | 84,40% | 51,4% | 52,4% |
| IFBench | 76,07% | 73,73% | 59,8% | 53,5% |
| AIME 2024-2026 | 99,33% | 97,11% | 40,3% | 44,0% |
| HMMT (nov 2025) | 66,67% | 64,67% | 26,2% | 40,1% |
| ERQA | 63,25% | 61,50% | 60,0% | 58,6% |
| LiveCodeBench v6 | 86,41% | 85,99% | 30,3% | 33,7% |
| Terminal-Bench 2.1 | 57,98% | 57,75% | 25,2% | 57,0% |
| DeepSWE v1.1 | 28,32% | 36,58% | 38,1% | 41,1% |

Terminal-Bench se ejecuto a 131.072 tokens de contexto y DeepSWE a 262.144, no a la ventana completa de 1M. Aceptacion de la cabeza MTP en GPQA-Diamond (32 preguntas, llama.cpp): 48,7% en base frente a 49,4% en Swift.

## Requisitos de hardware

- VRAM estimada: el checkpoint base ocupa 19,5 GB en BF16 mas 636 MB de la cabeza MTP; en cuantizacion de 4 bits se situaria en torno a 10-11 GB, aunque no se publican mediciones para este delta.
- Aplicacion del delta: requiere cargar simultaneamente los pesos BF16 objetivo y el `.npz` de 3,41 GiB en float32, por lo que el proceso de merge necesita al menos el tamano del checkpoint mas el delta en RAM o memoria unificada.
- GPU recomendadas: A100 40/80 GB o H100 para BF16 completo; RTX 4090 (24 GB) para BF16 ajustado o cuantizaciones de 8 bits.
- Consumer GPU: viable en RTX 4090 y, con cuantizacion agresiva, en GPUs de 12-16 GB; el formato MLX apunta a Apple Silicon con memoria unificada.
- Opciones de despliegue: llama.cpp (usado en las pruebas de aceptacion MTP), MLX, y cualquier runtime que cargue safetensors BF16 para el merge previo.
- Latencia y throughput: no disponible; la model card solo reporta una aceleracion de 2,4x en varias tareas atribuida a la reduccion de tokens, no a mejoras de throughput por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini Swift Delta (este) | Delta sobre MoE de 128 expertos | 1M (heredado) | Apache-2.0 | `.npz` float32 | Solo 97 tensores no nulos; requiere modelo base |
| thinkingmachines/Inkling-2-Mini | no disponible | 1M | no disponible | safetensors | Modelo base stock |
| ukisai/Swift-Inkling-2-Mini | no disponible | 1M | Apache-2.0 | safetensors | Checkpoint completo con el comportamiento Swift |
| Qwen4-35B-A3B-Swift-Delta | MoE A3B | no disponible | no disponible | uint16 (BF16 empaquetado) | Misma receta de delta, con residuo por empaquetado |

## Limitaciones y advertencias

- No es un modelo autonomo: sin el checkpoint base BF16 no puede ejecutarse; el repositorio solo contiene el delta.
- No debe reaplicarse sobre un directorio ya fusionado: la model card advierte explicitamente de no aplicar el delta dos veces.
- El delta solo modifica la atencion y la proyeccion de salida; no altera los expertos enrutados, por lo que cualquier expectativa de cambio en el conocimiento factual de los expertos es infundada.
- Los benchmarks proceden del harness propio de UkisAI con cinco semillas; no hay validacion independiente publicada.
- La ventana de 1M tokens no se exercised en los benchmarks: Terminal-Bench y DeepSWE se limitaron a 131.072 y 262.144 tokens.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Idiomas soportados: no documentados; no se debe asumir cobertura multilingue.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado ni validacion de la comunidad.
- Aunque la licencia es Apache-2.0, el cumplimiento depende tambien de las condiciones del modelo base y del checkpoint Swift de origen.

## Enlaces

- Repositorio del delta: https://huggingface.co/theideaisthere/Inkling-2-Mini-Swift-Delta
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Checkpoint Swift de origen: https://huggingface.co/ukisai/Swift-Inkling-2-Mini
- Delta equivalente para Qwen4 (referencia de receta): https://huggingface.co/theideaisthere/Qwen4-35B-A3B-Swift-Delta
- Delta Fast equivalente para Qwen4: https://huggingface.co/theideaisthere/Qwen4-35B-A3B-Fast-Delta
