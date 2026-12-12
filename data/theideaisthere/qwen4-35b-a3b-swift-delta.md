# theideaisthere/Qwen4-35B-A3B-Swift-Delta

## Resumen

Qwen4-35B-A3B-Swift-Delta es un artefacto de pesos diferenciales (delta) publicado por el usuario theideaisthere. No es un modelo entrenado de forma independiente, sino la extraccion por tensor de la diferencia entre los pesos del modelo base Qwen/Qwen4-35B-A3B y la variante afinada ukisai/Swift-Qwen4-35B-A3B. El delta se almacena en BF16 para poder sumarse sobre cualquier copia BF16 del modelo base, incluidas copias que ya tengan adaptadores fusionados.

El modelo base Qwen4-35B-A3B es un transformer hibrido con arquitectura MoE (35B parametros totales, 3B activos segun la nomenclatura A3B), con capas de atencion lineal GatedDeltaNet combinadas con capas de atencion completa cada cuatro capas, ademas de torre de vision y cabeza MTP. Swift es un reajuste del base orientado a razonamiento conciso: segun sus numeros reportados reduce la longitud de salida un 54,2 % en mediana (48,2 % en media) en Terminal-Bench 2.1 mejorando la precision en varias pruebas.

La relevancia de este repositorio es tecnica: demuestra que el afinado de Swift solo modifico 130 tensores, todos ellos en modulos de atencion (90 en atencion lineal y 40 en atencion completa/indexer), dejando expertos enrutados, mezcladores hyper-connection, normas, torre de vision, cabeza MTP, embeddings y lm_head bit a bit identicos al modelo base. El delta ocupa 2,38 GiB y permite transferir el comportamiento de Swift a otras variantes fusionadas sin redistribuir los 105,84 GiB completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE con atencion lineal GatedDeltaNet y atencion completa cada 4 capas; incluye torre de vision y cabeza MTP |
| Parametros totales | 35B (nomenclatura del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | El delta se distribuye en BF16; el modelo base admite las cuantizaciones habituales, no detalladas en la informacion disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Delta en NPZ (BF16, uint16); modelo base en safetensors BF16 (33 shards, 1466 tensores, total_size 105,84157323092222 GiB) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado, sino un delta por tensor calculado como `delta[W] = Swift(W) - stock(W)`, en el mismo layout HF que el modelo base. La fusion se realiza como `merged = BF16(target(W) + delta[W])` con redondeo unico a par mas cercano. El delta contiene 130 tensores (2.558.572.434 bytes, 1.279.262.720 valores) y se prunaron 1336 tensores con delta exactamente cero, tres tensores I64 de metadatos (`layers.1.ple.ple_embedding.*`) y las claves se codifican sustituyendo `.` por `__`.

El modelo base combina 30 capas GatedDeltaNet (tres tensores cada una: `in_proj_qkv`, `in_proj_z`, `out_proj`) con 10 capas de atencion completa en las capas con `(L+1) % 4 == 0` (3, 7, 11, ..., 39, coincidiendo con `full_attention_interval=4`), cuatro tensores cada una (`q/k/v/o_proj`). El afinado Swift, descrito como destilacion desacoplada por modulos, actuo de forma agresiva sobre la ruta MoE/MLP y anclo la atencion con KL sobre el base; empiricamente los MLP enrutados quedaron intactos. Las magnitudes del delta tienen rms entre 2,3e-5 y 5,3e-5 (mediana 3,0e-5), maximo elemento 0,0078, frente a pesos base con |W| hasta 0,42, es decir, perturbaciones relativas del orden de 1e-4. No se detallan en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento conciso: el delta transfiere el comportamiento de Swift, reajustado para reducir longitud de salida manteniendo o mejorando precision.
- Razonamiento de multiples pasos y agentes: los numeros reportados por Swift se miden en Terminal-Bench 2.1 y DeepSWE v1.1, tareas agenticas de terminal e ingenieria de software.
- Generacion de codigo: mejora reportada de +7,1 pp en LiveCodeBench.
- Matematicas: mejora reportada de +1,3 pp en AIME 2026.
- Conocimiento general: MMLU-Pro con una regresion de -0,43 pp, la unica negativa reportada.
- Vision: el modelo base incluye torre de vision, pero el delta no modifica ningun tensor `visual.*`, por lo que la capacidad visual queda identica al base.
- Tool calling y function calling: no confirmado explicitamente en la informacion disponible.
- Multilingue: no disponible.

## Casos de uso

- Transferencia de comportamiento sobre fine-tunes existentes: aplicar el delta sobre una copia BF16 del base que ya tenga fusionados otros merges (por ejemplo Dark-Frost, Cyber-Frost o las ablaciones de `Qwen4-35B-A3B-Unbound`) para anadir el estilo conciso de Swift sin reentrenar.
- Reduccion de coste de inferencia en agentes: al recortar la longitud de salida un 54,2 % en mediana en Terminal-Bench 2.1, se reducen tokens facturados y latencia en pipelines agenticos de terminal.
- Generacion de codigo en produccion: el delta mejora LiveCodeBench (+7,1 pp) sobre el base, adecuado para asistentes de codigo que ya operan sobre Qwen4-35B-A3B.
- Razonamiento matematico conciso: util en entornos donde se necesita respuesta breve con precision en AIME 2026 (+1,3 pp), por ejemplo tutoria automatizada o verificacion de soluciones.
- Experimentacion en MLX en Apple Silicon: el repositorio esta etiquetado como `mlx`, lo que facilita probar el merge en equipos con memoria unificada de gama alta.
- Investigacion sobre destilacion desacoplada por modulos: el delta sirve como evidencia reproducible de que un ajuste puede confinarse a la atencion y dejar intactos los expertos enrutados, util para estudiar tecnicas de fine-tuning selectivo.
- Auditoria y comparacion de merges: al ser un delta puro, permite aislar que parte de un merge comunitario proviene de Swift y cual de otras fuentes.

## Benchmarks y rendimiento

Resultados reportados por Swift (medidos a esfuerzo de razonamiento `xhigh`, temperatura 1,0, top_p 0,95, top_k 20, presupuesto de 200k tokens, 5 semillas), expresados como variacion frente al modelo base:

| Benchmark | Variacion frente al base |
|---|---|
| Terminal-Bench 2.1 (precision) | +7,0 pp |
| Terminal-Bench 2.1 (longitud de salida) | -54,2 % mediana / -48,2 % media |
| LiveCodeBench | +7,1 pp |
| AIME 2026 | +1,3 pp |
| DeepSWE v1.1 | +1,2 pp |
| MMLU-Pro | -0,43 pp |

No se han publicado resultados absolutos de benchmarks para el modelo base en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en BF16 ocupa 105,84 GiB de pesos, por lo que requiere al menos 120-140 GiB de memoria para inferencia comoda con cache KV; en cuantizacion de 8 bits se situaria en torno a 53 GiB y en 4 bits en torno a 27 GiB, aunque estas cifras no se detallan en la informacion disponible.
- El delta en si solo requiere 2,38 GiB adicionales durante el proceso de fusion, no en inferencia.
- GPU recomendadas: para BF16, multiples A100 80 GB o H100 80 GB; para cuantizaciones bajas, una RTX 4090 de 24 GB podria alojar variantes de 4 bits, sin confirmacion en la informacion disponible.
- Cabe en consumer GPU solo en cuantizaciones agresivas; no en BF16.
- Opciones de despliegue: el repositorio esta orientado a MLX; el modelo base es compatible con vLLM, llama.cpp, Ollama y TGI segun el ecosistema habitual de Qwen, aunque no se confirma en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Apache-2.0 | Referencia stock, sin el reajuste de concision |
| ukisai/Swift-Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | Apache-2.0 | Fine-tune completo del que se extrae este delta |
| Qwen4-35B-A3B-Fast-Delta (Lucebox) | 35B totales / 3B activos | no disponible | Apache-2.0 | Delta alternativo con la misma receta, pero con transformaciones de layout |
| Qwen4-35B-A3B-Unbound | 35B totales / 3B activos | no disponible | Apache-2.0 | Ablaciones sobre el base, compatible con este delta |

## Limitaciones y advertencias

- Este repositorio no es un modelo autonomo: no puede cargarse directamente en un runtime de inferencia sin fusionarlo antes con los pesos BF16 del modelo base.
- El delta no debe aplicarse dos veces sobre un directorio ya fusionado; la model card lo advierte explicitamente.
- La fusion debe hacerse sobre pesos BF16 y con redondeo unico; aplicar sobre cuantizaciones intermedias degrada el resultado.
- El delta solo modifica la atencion; cualquier expectativa de mejora en vision, embeddings o expertos enrutados es infundada.
- Los benchmarks reportados son variaciones relativas al base, no cifras absolutas, y provienen del autor de Swift, no de una evaluacion independiente.
- La unica regresion reportada es MMLU-Pro (-0,43 pp); en tareas de conocimiento general puede haber una ligera perdida.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; heredados del modelo base.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar la licencia del fine-tune Swift y de cualquier otro merge sobre el que se aplique el delta.
- El shard `model-00019-of-00033.safetensors` de Swift tiene cabecera JSON de 672 bytes frente a 704 del stock; lectores que asuman un inicio fijo de la seccion de datos truncaran el ultimo tensor. Los scripts del repositorio leen hasta EOF y son agnosticos a la longitud de cabecera.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria.

## Enlaces

- Repositorio del delta: https://huggingface.co/theideaisthere/Qwen4-35B-A3B-Swift-Delta
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fine-tune Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Delta alternativo Lucebox Fast: https://huggingface.co/theideaisthere/Qwen4-35B-A3B-Fast-Delta
- Ablaciones Unbound: https://huggingface.co/theideaisthere/Qwen4-35B-A3B-Unbound
