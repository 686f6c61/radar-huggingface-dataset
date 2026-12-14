# zviratko/Qwen4-35B-A3B-Unbound-oQ4h-ngram-mtp

## Resumen

Qwen4-35B-A3B-Unbound-oQ4h-ngram-mtp es una cuantizacion de 4 bits del modelo nokeepai/Qwen4-35B-A3B-Unbound, un fine-tune de Qwen4-35B-A3B con las refusal eliminadas y ajuste de estilo de escritura. Lo publica el usuario zviratko y esta pensado especificamente para oMLX sobre Apple Silicon, no para el ecosistema estandar de MLX.

El modelo conserva sin cuantizar la torre de vision, la cabeza de prediccion multi-token (MTP) y la tabla de embeddings n-gram (PLE), que se mantienen en BF16 bit-exactos respecto al modelo fuente. El resto de matrices grandes (expertos enrutados, proyecciones de atencion y DeltaNet, expertos compartidos) se codifican con trellis (oQh v2), mientras que las matrices pequenas usan cuantizacion afin de 8 bits y el lm_head de 6 bits.

La relevancia practica es doble: por un lado demuestra que una cuantizacion de 4 bits calibrada con imatrix puede igualar en precision al modelo BF16 (197/200 en GSM8K, 180/200 en MMLU-Pro) reduciendo la memoria residente de 68,4 GB a 22,1 GB; por otro, exige un runtime no estandar (oMLX con soporte oQh v2), lo que limita su uso fuera de Macs con Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (DeltaNet + atencion), torre de vision y cabeza MTP |
| Parametros totales | 35B (segun nombre y model card; recuento sin verificar) |
| Parametros activos | 3B (8 de 256 expertos activos) |
| Longitud de contexto | 1M tokens (segun la model card del ancestro Qwen4-35B-A3B) |
| Tipos de cuantizacion | oQ4h trellis-coded (oQh v2) para matrices grandes; afin 8 bits grupo 64 para matrices pequenas; afin 6 bits grupo 64 para lm_head; BF16 para torre de vision, MTP y tabla n-gram |
| Idiomas soportados | en (declarado); el modelo base es multilingue segun Qwen, pero esta ficha solo declara ingles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, libreria mlx (requiere oMLX con oQh v2) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE de 35B parametros con 3B activos, 256 expertos (8 activos por token), 40 capas, ventana de contexto de 1M tokens, torre de vision y cabeza de prediccion multi-token. La variante Unbound de nokeepai aplica un LoRA fusionado sobre atencion, todos los expertos, el experto compartido y el lm_head, orientado a eliminar refusal y ajustar el estilo de escritura, ademas de corregir la fuga de caracteres chinos en respuestas en otros idiomas.

La cuantizacion de zviratko se construyo con oMLX (build de desarrollo del 2026-12-13, commit upstream 99817e05 con parches sin fusionar) sobre un M5 Max de 128 GB, con busqueda trellis repartida entre ese Mac y una RTX PRO 6000 alquilada en Runpod. Se uso calibracion imatrix con el dataset oqe_code_multilingual, rotacion de Hadamard, grupo de tamano 64 y dtype BF16. El proceso completo duro 2 h 37 min. La model card verifica que los 31 tensores de la cabeza MTP son byte-identicos a la cabeza "1207" actualizada de Qwen y que los shards de la tabla n-gram son byte-identicos a los de Qwen.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de pensamiento (thinking) configurable via reasoning_effort.
- Razonamiento matematico: 197/200 en GSM8K en las pruebas del autor.
- Conocimiento general y profesional: 180/200 en MMLU-Pro.
- Vision: pipeline image-text-to-text con torre de vision sin cuantizar.
- Codigo: el dataset de calibracion incluye codigo multilingue; la model card menciona prompts de codigo en las pruebas.
- Decodificacion especulativa via cabeza MTP (multi-token prediction) preservada en BF16.
- Soporte de tabla de embeddings n-gram (PLE) para decodificacion asistida por n-gram.
- Multilingue segun el modelo base Qwen4; esta ficha solo declara ingles oficialmente.
- Sin refusal (variante Unbound), con estilo de escritura ajustado.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el modelo cabe en 22,1 GB de memoria residente con offload de PLE a SSD, lo que permite ejecutarlo en un M5 Max de 128 GB y, presumiblemente, en Macs con 32 GB o mas. Adecuado para desarrolladores que quieren un MoE de 35B en local sin GPU dedicada.
- Razonamiento matematico y analisis cuantitativo: con 197/200 en GSM8K y modo thinking configurable, sirve para resolver problemas paso a paso en cuadernos o asistentes de analisis.
- Procesamiento de documentos con imagenes: la torre de vision sin cuantizar permite tareas image-text-to-text como extraccion de datos de capturas, graficos o formularios, con la ventaja de que la vision no pierde precision por la cuantizacion.
- Generacion de codigo en local: el dataset de calibracion incluye codigo multilingue y el modelo conserva la cabeza MTP para decodificacion especulativa, lo que acelera la generacion en editores o pipelines locales.
- Evaluacion de cuantizaciones: sirve como referencia para estudiar el impacto de oQ4h trellis frente a BF16 (KL media de 0,019, precision estadisticamente indistinguible), util en investigacion sobre compresion de modelos.
- Asistentes sin refusal para escritura creativa o role-play: la variante Unbound elimina las refusal y ajusta el estilo, adecuada para generacion de ficcion o dialogos donde los modelos alineados rechazan contenido.
- Prototipado de agentes con contexto largo: la ventana de 1M tokens del modelo base permite mantener historiales extensos o documentos completos en memoria, aunque el throughput de 243 tok/s en M5 Max limita la escala.

## Benchmarks y rendimiento

Datos medidos por el autor el 2026-12-14 en un M5 Max de 128 GB con oMLX, MTP activado, offload de PLE a SSD y cache KV sin cuantizar. GSM8K y MMLU-Pro sobre 200 preguntas cada uno, hasta 2.048 tokens por respuesta, 4 peticiones en paralelo.

| Modelo | GSM8K | MMLU-Pro | Memoria residente | Throughput |
|---|---|---|---|---|
| Este build | 197 | 180 | 22,1 GB | 243 tok/s |
| Unbound oQ4h FP16 | 197 | 181 | 22,9 GB | 232 tok/s |
| Unbound BF16 | 197 | 179 | 68,4 GB | 159 tok/s |
| Jundot oQ4h (Qwen4 stock) | 196 | 183 | no disponible | 240 tok/s |

Cercania al BF16 (40 prompts, greedy, 200 tokens, top-20 log-probabilities):

| Comparacion | Salidas identicas | Primer token distinto (mediana) | KL media | KL peor 1% |
|---|---|---|---|---|
| Este build consigo mismo (suelo de ruido) | 40/40 | - | 0,033 | 0,02 |
| Este build vs Unbound BF16 | 3/40 | 14,5 | 0,019 | 0,31 |
| Este build vs build FP16 | 4/40 | 20,5 | 0,081 | 0,29 |
| Este build vs Qwen4 stock BF16 | 1/40 | 0 | 0,165 | 3,32 |

El autor indica que ninguna diferencia de precision es estadisticamente significativa (McNemar p = 1,0 frente a BF16 y FP16; p = 0,80 frente a Qwen4 stock). Con razonamiento bajo (reasoning_effort: low), el modelo razona aproximadamente la mitad de tiempo que la cuantizacion basada en Qwen4 stock, segun la model card.

## Requisitos de hardware

- Memoria residente en oMLX con offload de PLE a SSD: 22,1 GB. Sin offload, la huella seria mayor (el repo ocupa 63,4 GB en disco).
- Disco: 63,4 GB para los pesos en safetensors.
- GPU recomendadas: Apple Silicon exclusivamente en la practica; el autor lo probo en un M5 Max de 128 GB. No hay soporte para CUDA ni ROCm en este formato.
- Cabe en Macs con Apple Silicon y memoria unificada suficiente (22,1 GB residentes con offload); no aplica a GPUs consumer NVIDIA por falta de runtime compatible.
- Despliegue: exclusivamente oMLX con soporte oQh v2 (trellis-coded weights, jundot/omlx#6211). mlx-lm y mlx-vlm estandar no pueden cargarlo. No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido: 243 tok/s en M5 Max de 128 GB con MTP y offload de PLE activados. Latencia no reportada de forma explicita.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K / MMLU-Pro | Memoria | Licencia | Runtime |
|---|---|---|---|---|---|---|
| Este build (oQ4h BF16 n-gram) | 35B MoE, 3B activos | 1M | 197 / 180 | 22,1 GB | apache-2.0 | oMLX (oQh v2) |
| Unbound oQ4h FP16 build (zviratko) | 35B MoE, 3B activos | 1M | 197 / 181 | 22,9 GB | apache-2.0 | oMLX (oQh v2) |
| Unbound BF16 (nokeepai) | 35B MoE, 3B activos | 1M | 197 / 179 | 68,4 GB | apache-2.0 | mlx / oMLX |
| Jundot oQ4h (Qwen4 stock) | 35B MoE, 3B activos | 1M | 196 / 183 | no disponible | apache-2.0 | oMLX (oQh v2) |

La diferencia principal frente al build FP16 es que este conserva la tabla n-gram en BF16 bit-exacta; ambos puntuan igual en las pruebas del autor. Frente al BF16 sin cuantizar, la ganancia es de memoria (22,1 GB frente a 68,4 GB) y throughput (243 frente a 159 tok/s) sin perdida de precision medible.

## Limitaciones y advertencias

- Runtime no estandar: requiere oMLX con soporte oQh v2; mlx-lm, mlx-vlm, vLLM, llama.cpp, Ollama y TGI no pueden cargarlo. Esto lo inutiliza en la mayoria de stacks de produccion.
- Plataforma: disenado para Apple Silicon; no hay soporte CUDA ni ROCm.
- Idioma: la model card solo declara ingles, aunque el modelo base Qwen4 sea multilingue. El fine-tune Unbound corrige la fuga de caracteres chinos, pero no hay garantia de calidad en otros idiomas.
- Sin refusal: la variante Unbound elimina los rechazos, lo que implica riesgo de generar contenido inapropiado o danino sin filtros. Requiere moderacion externa en produccion.
- Alucinacion: no se reportan evaluaciones de factualidad; el modelo hereda los sesgos y limitaciones del Qwen4 base y del fine-tune.
- Sesgos: no documentados en la informacion disponible.
- Licencia apache-2.0 permite uso comercial, pero el modelo base Qwen4 y el fine-tune Unbound deben verificarse por separado; la model card enlaza a la licencia de Qwen.
- Reproducibilidad: construido con un build de desarrollo de oMLX con parches sin fusionar; los resultados pueden no reproducirse con versiones estables.
- Cero descargas y cero likes en Hugging Face en el momento de la ficha; no hay validacion independiente de las metricas del autor.
- El recuento de parametros (35B totales, 3B activos) procede del nombre y la model card, no de un recuento verificado de pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zviratko/Qwen4-35B-A3B-Unbound-oQ4h-ngram-mtp
- Modelo base (fine-tune Unbound): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit de la cabeza MTP "1207": https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f2e6c3f4c2c91984926a3e1619f296d
- Build hermano FP16: https://huggingface.co/zviratko/Qwen4-35B-A3B-Unbound-oQ4h-fp16-ngram-mtp
- Cuantizacion de referencia sobre Qwen4 stock: https://huggingface.co/Jundot/Qwen4-35B-A3B-oQ4h-ngram-mtp
- Runtime oMLX: https://github.com/jundot/omlx
- Issue de soporte oQh v2: jundot/omlx#6211
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
