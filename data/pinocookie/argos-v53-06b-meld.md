# PinoCookie/argos-v53-06b-meld

## Resumen

ARGOS v5.3 0.6B MELD es un detector de texto generado por IA en ingles, empaquetado como release `anagram-detector/2` para la extension de navegador Anagram y para cualquier host de ONNX Runtime. Lo desarrolla el usuario PinoCookie y deriva de `Qwen/Qwen3-0.6B-Base`, sobre el que se ha fusionado (merge) un adaptador LoRA de la rama hnr2 (seed 17) y una cabeza de clasificacion MELD v2. El modelo devuelve una unica probabilidad por pasaje, en el rango [0, 1], sin etiquetas por token ni por frase.

Su relevancia es practica: permite ejecutar deteccion de texto IA localmente, incluso en navegador via WebGPU/WASM, sin depender de una API externa. El pipeline es de clasificacion de texto binaria (`human`, `ai_generated`) con ventanas de 1024 tokens y stride de 512. El modelo base tiene 0,6B parametros y 28 capas con dimension oculta 1024; el checkpoint se distribuye en ONNX FP32 (2,38 GB de pesos externos) y el repositorio ocupa 2,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-0.6B-Base) + cabeza de clasificacion MELD v2 sobre salida pooled |
| Parametros totales | 0,6B (aprox., heredados de Qwen3-0.6B-Base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens por ventana, stride 512; entrada minima 60 palabras |
| Tipos de cuantizacion | no disponible (release en FP32) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (backbone `model.onnx` + `model.onnx.data`, y `meld_head.onnx`) |

## Arquitectura y entrenamiento

El backbone es Qwen3-0.6B-Base, un transformer decoder-only de 28 capas y dimension oculta 1024, exportado a ONNX en FP32. Sobre el backbone se ha fusionado un LoRA de la rama hnr2 (seed 17) y se le ha anadido una cabeza MELD v2 que recibe `hidden_states` y `pool_mask` y produce `p_machine` (una probabilidad por ventana). La tokenizacion usa el tokenizer BPE byte-level de Qwen3 sin tokens especiales.

El procedimiento de scoring es especifico: se canonicaliza el texto (`canonicalise_v2`: elimina HTML y markdown, normaliza comillas y guiones, colapsa espacios), se corta en ventanas de 1024 tokens con stride 512, cada ventana se duplica (`chunk + chunk`, atencion `repeat2`) y la cabeza hace pooling sobre las posiciones de la segunda copia. La puntuacion del documento es `sigmoid(mean(logit(p_window)))`. El umbral operativo de la extension es 0,5. Los detalles completos del receta de entrenamiento y evaluacion estan en la model card del modelo fuente `PinoCookie/argos-v53-06b`.

## Capacidades

- Clasificacion binaria de texto (humano vs. generado por IA) por pasaje, con una probabilidad en [0, 1].
- Deteccion de texto IA en ingles sobre ventanas de hasta 1024 tokens con solapamiento (stride 512).
- Ejecucion local en CPU con ONNX Runtime y en navegador (WebGPU o WASM/CPU).
- Integracion como motor de la extension Anagram (`anagram-detector/2`).
- Verificacion de integridad por SHA-256 de los ficheros del tag de release.
- No proporciona etiquetas por token ni por frase; solo score a nivel de pasaje.

## Casos de uso

- Moderacion de contenido en foros y comentarios: pasar cada pasaje por el detector para marcar posible texto generado por IA antes de revision humana, usando el score como senal de cribado.
- Extension de navegador para usuarios finales: detectar texto IA en paginas web o en textos pegados, con inferencia local en WebGPU y sin enviar datos a servidores.
- Auditoria de articulos y publicaciones: analizar documentos largos troceados en ventanas de 1024 tokens y agregar el score por documento.
- Verificacion en flujos academicos o editoriales: usar el score como indicador preliminar (nunca como prueba) para priorizar revisiones manuales.
- Integracion en pipelines de ingestion de datos: filtrar corpus antes de entrenar o indexar, descartando pasajes con alta probabilidad de ser generados por IA.
- Evaluacion comparativa de generadores: medir la "humanidad" de salidas de distintos modelos o prompts contando la proporcion de pasajes por debajo del umbral 0,5.
- Procesamiento offline en entornos sin conectividad: el ONNX Runtime en CPU permite ejecutar el detector sin acceso a red ni GPU dedicada.

## Benchmarks y rendimiento

Resultados del seed 17 publicados en la model card fuente:

| Metrica | Este modelo (s17) | Baseline 0.6B, media 3 seeds |
|---|---:|---:|
| RAID-v4 AUROC | 0,9705 | 0,9695 |
| RAID-v4 T@1% (umbral propio) | 0,8549 | 0,8252 |
| RAID-v4 T@1% (umbral compartido 0,8737) | 0,7972 | 0,8234 |
| human_v2 FP@0,5 | 93 / 6.319 | 219 / 6.319 |
| hardpool2 FP@0,5 | 18 / 2.000 | 45,7 / 2.000 |
| sealed FP (39.826 docs, umbral 0,8737) | 70 (0,176%) | 155 (0,389%) |

Paridad de exportacion (eval_raid_v4, diferencias < 2e-7 frente a referencia PyTorch):

| Fila | PyTorch | ONNX Runtime (Python) | Anagram (WASM) |
|---|---:|---:|---:|
| 3 | 0,092567906 | 0,092567764 | 0,092567928 |
| 295 | 0,038660083 | 0,038660106 | 0,038660079 |
| 856 | 0,997285247 | 0,997285247 | 0,997285247 |

La comparativa indica un intercambio precision/recall: los falsos positivos humanos aproximadamente se reducen a la mitad, pero el recall de IA baja en consecuencia. No es una victoria en T@1% con umbral compartido; la ventaja con umbral propio se invierte. La brecha T@1% entre seeds s17 y s23 es de 0,044.

## Requisitos de hardware

- VRAM/RAM para inferencia: alrededor de 8 GB de memoria en el caso de la extension; el backbone FP32 pesa 2,38 GB mas overhead de ejecucion.
- GPU recomendadas: no se especifican modelos concretos en la documentacion. Con WebGPU acelera en navegador; en Python con ONNX Runtime funciona en CPU.
- Cabe en consumer GPU: si (0,6B en FP32), aunque no se detalla cual es el minimo recomendado.
- Despliegue: ONNX Runtime (Python), extension de navegador con WebGPU o WASM/CPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: en navegador con CPU, aproximadamente 25-40 s por ventana de 1024 tokens (dato de la model card). No hay cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ARGOS v5.3 0.6B MELD | 0,6B | 1024 tokens/ventana | Detector texto IA (ONNX) | Apache-2.0 | HF + extension Anagram |
| ARGOS v5.3 0.6B hnr2 s17 (fuente) | 0,6B | 1024 tokens/ventana | Detector texto IA (PyTorch) | Apache-2.0 | HF |
| Baseline 0.6B (media 3 seeds) | 0,6B | no disponible | Detector texto IA | Apache-2.0 | no disponible |
| Qwen3-0.6B-Base | 0,6B | segun Qwen3 | LLM base | Apache-2.0 | HF |

No se dispone de informacion de otros detectores externos (por ejemplo, clasificadores tipo RoBERTa de deteccion de IA) en la documentacion proporcionada, por lo que la comparativa se limita a las variantes del propio proyecto.

## Limitaciones y advertencias

- No es prueba de autoria: el score mide similitud con el lado IA de pares de corpus espejo. Debe usarse como senal de cribado, nunca como evidencia por si sola.
- No validado fuera de prosa en ingles, ni en textos cortos o formularios; pasajes de menos de 60 palabras se marcan como demasiado cortos.
- Solo clasifica a nivel de pasaje; no ofrece etiquetas por token ni por oracion.
- Sensibilidad al preprocesado: los scores solo coinciden con la referencia si el texto se pasa por `canonicalise_v2`.
- Riesgo de falsos positivos: aunque reduce los FP frente al baseline, sigue habiendo 93 FP en 6.319 documentos humanos y 18 en 2.000 del hardpool.
- Variabilidad entre seeds: la brecha T@1% s17-s23 es 0,044, por lo que un unico seed no garantiza el rendimiento mostrado.
- El umbral 0,5 es el operativo de la extension; el punto de trabajo real conviene ajustarlo segun el caso de uso.
- Licencia Apache-2.0 para codigo y pesos; el modelo base tambien es Apache-2.0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PinoCookie/argos-v53-06b-meld
- Modelo fuente (checkpoint hnr2 s17): https://huggingface.co/PinoCookie/argos-v53-06b-hnr2-s17
- Model card con receta y evaluacion: https://huggingface.co/PinoCookie/argos-v53-06b
- Extension Anagram: https://github.com/cal-data-audit/anagram-plugin
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
