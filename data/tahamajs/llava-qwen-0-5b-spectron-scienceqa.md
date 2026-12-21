# tahamajs/llava-qwen-0.5b-spectron-scienceqa

## Resumen

`llava-qwen-0.5b-spectron-scienceqa` es un checkpoint multimodal de tipo vision-language derivado de `llava-hf/llava-interleave-qwen-0.5b-hf` mediante la tecnica de "attention surgery" implementada en el framework NeuralOps. El autor, `tahamajs`, sustituye las capas de atencion de 18 de las 24 capas del decoder Qwen2 por el operador `SpectronAttention` (familia lineal, combinacion de low-rank y sparse con conciencia de activaciones), manteniendo congelados el vision tower SigLIP, el proyector MLP de 2 capas y las 6 capas de atencion cuadratica originales como anclas. El modelo se ha afinado con destilacion de conocimiento sobre el subconjunto con imagenes de ScienceQA (tareas STEM de razonamiento visual).

Su relevancia es fundamentalmente metodologica: demuestra que es posible comprimir drasticamente el coste de atencion de un VLM pequeno (0,5B) preservando parte del rendimiento en una tarea concreta. El artefacto serializado pesa solo 58,79 MB frente a los 1,66 GB del modelo base en FP16 (una reduccion del 96,5 %), lo que lo hace interesante para investigacion sobre eficiencia, destilacion y despliegue en entornos con recursos muy limitados. No obstante, la accuracy final (45,00 %) queda muy por debajo del teacher baseline (63,75 %), por lo que no es un modelo recomendado para produccion generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA interleaved: vision tower SigLIP congelado (27 capas) + proyector MLP de 2 capas + decoder Qwen2 de 24 capas (D=1024, H=16, head_dim=64); atencion hibrida con 18/24 capas SpectronAttention (linear, low-rank + sparse) y 6 capas cuadraticas ancla en los indices [3, 7, 11, 15, 19, 23] |
| Parametros totales | 0,5B (heredados del base `llava-interleave-qwen-0.5b-hf`); el checkpoint solo serializa los tensores modificados de atencion (426 tensores, 58,79 MB en FP16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se serializan en FP16; el README no documenta cuantizaciones adicionales) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (delta quirurgico `attention_weights.safetensors`, FP16, solo atencion); requiere cargar el base subyacente con el manifiesto `surgical_manifest.json` |

## Arquitectura y entrenamiento

El modelo parte de `llava-hf/llava-interleave-qwen-0.5b-hf`, un VLM compuesto por un vision tower SigLIP congelado, un proyector MLP de dos capas y un decoder Qwen2 de 24 capas con dimension 1024 y 16 cabezas. La "cirugia" reemplaza las capas de self-attention de 18 de las 24 capas del decoder por `SpectronAttention`, un operador de la familia lineal que combina descomposicion low-rank con componentes dispersos y conciencia de activaciones. Las 6 capas restantes (indices 3, 7, 11, 15, 19 y 23) conservan la atencion cuadratica original como anclas para preservar capacidad expresiva, siguiendo un patron `hybrid_3_1`. Ademas de las capas de atencion, se entrenan los layernorms del decoder; el vision tower, el proyector, los MLP y los embeddings permanecen congelados.

El ajuste se realiza mediante destilacion de conocimiento en dos fases (56 pasos en la fase 1 y 93 pasos en la fase 2, 149 en total) sobre el dataset `derek-thomas/ScienceQA`, restringido al subconjunto con imagenes de validacion. El entrenamiento completo dura 120,9 segundos en una NVIDIA GeForce RTX 3090 (24 GB), con un pico de VRAM de 16.870 MB. El resultado es un delta de pesos de 58,79 MB (61.641.264 bytes, 426 tensores, formato `attention_only_fp16`) que se aplica sobre el base, frente a los 1,66 GB del modelo original en FP16.

## Capacidades

- Generacion de texto condicionada por imagen (pipeline `image-text-to-text`).
- Razonamiento visual sobre preguntas de ciencias (subconjunto STEM con imagenes de ScienceQA).
- Respuesta a preguntas de opcion multiple, segun el ejemplo de uso de la model card.
- Formato conversacional con plantilla de chat (`chat_template.json`).
- Capacidad multilingue limitada al ingles.
- No se documentan capacidades de tool calling, function calling, agentes, modo thinking, audio ni razonamiento multi-paso extendido.

## Casos de uso

- Investigacion sobre eficiencia de atencion en VLMs: el checkpoint sirve como referencia reproducible para comparar `SpectronAttention` frente a atencion cuadratica en el mismo base, ya que el manifiesto `surgical_manifest.json` expone exactamente que capas se modificaron.
- Experimentos de destilacion de conocimiento: el par (teacher baseline 63,75 %, student final 45,00 %) permite medir la brecha de rendimiento tras comprimir 18/24 capas de atencion, y el script de entrenamiento cabe en una sola RTX 3090 en ~2 minutos.
- Prototipado de asistentes educativos acotados a preguntas STEM con imagen: para un dominio fijo como ScienceQA, el modelo responde preguntas de opcion multiple con un coste de almacenamiento de 58,79 MB sobre el base.
- Despliegue en entornos con restricciones severas de memoria: el delta de pesos de 58,79 MB resulta atractivo para investigacion en dispositivos edge o notebooks, siempre que se asuma la perdida de precision.
- Evaluacion comparativa de operadores lineales: util como punto de partida para probar otros operadores del "Attention Surgery Zoo" de NeuralOps sobre el mismo base y comparar accuracy y perplexity.
- Docencia y divulgacion tecnica: ejemplo didactico de como sustituir capas de atencion en un VLM y medir el impacto con metricas de validacion verificables (accuracy y PPL).
- No se recomienda para atencion al cliente, generacion de codigo en produccion ni tareas generales fuera de ScienceQA: la accuracy del 45 % en la propia tarea de destino indica un margen amplio de mejora.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Teacher baseline | Zero-shot / pre-KD | Final / post-KD | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) en ScienceQA (image-bearing STEM, validation) | 63,75 | 43,12 | 45,00 | +1,88 |
| Perplexity en ScienceQA (image-bearing STEM, validation) | 2,45 | 4,03 | 3,17 | -0,86 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible. El autor marca los resultados como `verified: false`.

## Requisitos de hardware

- Entrenamiento: cabe en una NVIDIA GeForce RTX 3090 (24 GB), con pico de 16.870 MB de VRAM y 120,9 segundos de duracion total (149 pasos de optimizacion).
- Inferencia: los pesos quirurgicos son de 58,79 MB en FP16, pero el modelo requiere cargar el base `llava-hf/llava-interleave-qwen-0.5b-hf` (1,66 GB en FP16) y aplicar el delta; el coste real de inferencia es el del base con 18/24 capas de atencion lineal.
- GPU recomendadas: no disponibles en la documentacion; por tamano del base (0,5B), deberia caber en GPUs consumer como RTX 3090, RTX 4090 o RTX 3060 12 GB en FP16, aunque no hay mediciones publicadas de latencia.
- Despliegue: la model card usa la libreria `neuralops` (`load_surgeried_model`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy ScienceQA (image-bearing STEM, val) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| `tahamajs/llava-qwen-0.5b-spectron-scienceqa` | 0,5B (delta 58,79 MB) | no disponible | 45,00 % | MIT | Hugging Face, libreria `neuralops` |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (teacher baseline) | 0,5B | no disponible | 63,75 % | no disponible | Hugging Face |
| Otros VLMs de ~0,5B (p. ej. variantes Qwen-VL pequenas) | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa con datos en la informacion proporcionada es frente al teacher baseline del propio autor, que supera al estudiante en 18,75 puntos de accuracy y 0,72 puntos de perplexity. No se dispone de datos de benchmarks de otros modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- Degradacion significativa respecto al teacher: 45,00 % frente a 63,75 % de accuracy en ScienceQA, y perplexity 3,17 frente a 2,45.
- El modelo esta especializado en ScienceQA (subconjunto con imagenes); su comportamiento fuera de ese dominio no se ha evaluado.
- Solo soporta ingles (`language: en`).
- No se documenta longitud de contexto, tipos de cuantizacion ni soporte en motores de inferencia estandar (vLLM, llama.cpp, Ollama, TGI); el unico camino documentado es la API `neuralops.hub.load_surgeried_model`.
- El checkpoint contiene unicamente los pesos de atencion modificados; es imprescindible disponer del modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` y del manifiesto `surgical_manifest.json` para reconstruir el modelo completo.
- Los resultados de benchmarks estan marcados como `verified: false` por el autor.
- Riesgo de alucinacion: no se documenta explicitamente; por el tamano (0,5B) y la compresion de atencion, es esperable un riesgo elevado en preguntas abiertas, aunque no hay mediciones publicadas.
- Licencia MIT: permite uso comercial, pero el modelo base subyacente tiene su propia licencia no documentada en la informacion disponible, que debe verificarse antes de produccion.
- El modelo no declara capacidades de tool calling, agentes ni razonamiento multi-paso, por lo que no es adecuado para pipelines agenticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/llava-qwen-0.5b-spectron-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion de SpectronAttention: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/linear/spectron.py
- Licencia MIT del proyecto: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
