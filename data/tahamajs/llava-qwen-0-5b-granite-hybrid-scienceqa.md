# tahamajs/llava-qwen-0.5b-granite-hybrid-scienceqa

## Resumen

`llava-qwen-0.5b-granite-hybrid-scienceqa` es un checkpoint multimodal vision-language derivado de `llava-hf/llava-interleave-qwen-0.5b-hf` mediante cirugia de atencion ("attention surgery") y destilacion de conocimiento, empaquetado con la libreria `neuralops` del autor `tahamajs`. El modelo sustituye 18 de las 24 capas del decoder Qwen2 original por bloques hibridos denominados `GraniteHybridBlock`, que combinan atencion cuadratica, una rama Mamba-2 y una FFN con MoE y LoRA, manteniendo congelados el vision tower SigLIP y el proyector MLP.

El objetivo del artefacto es reducir el peso en disco del modelo base (1,66 GB en FP16) a 798,22 MB (una reduccion del 53,1 %) y evaluar el impacto de la cirugia sobre una tarea concreta: preguntas visuales de tipo STEM con imagen en el conjunto de validacion de ScienceQA. El resultado declarado por el autor es de 33,12 % de precision y perplejidad 6,92, frente a 63,75 % y PPL 2,45 del modelo profesor.

Es relevante para desarrolladores e investigadores que trabajen en compresion de modelos multimodales, arquitecturas hibridas atencion-Mamba y pipelines de destilacion con cache offline de representaciones, ya que publica la topologia quirurgica completa (`surgical_manifest.json`) y las metricas de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: transformer con bloques `GraniteHybridBlock` (atencion + Mamba-2 + fusion con gate LoRA + MoE FFN), sobre decoder Qwen2 de 24 capas (D=1024, H=16, head_dim=64) con vision tower SigLIP congelado y proyector MLP de 2 capas |
| Parametros totales | No disponible de forma explicita; el nombre del checkpoint indica 0,5B en el modelo base |
| Parametros activos | No disponible (el bloque incluye MoE, pero la model card no declara el numero de expertos ni de parametros activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos serializados en safetensors FP16) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, 798,22 MB) mas `surgical_manifest.json`, `config.json` y tokenizer BPE |

## Arquitectura y entrenamiento

El modelo parte de `llava-hf/llava-interleave-qwen-0.5b-hf`, que combina un vision tower SigLIP congelado de 27 capas, un proyector MLP de dos capas y un decoder Qwen2 de 24 capas. La cirugia reemplaza las capas de auto-atencion de 18 de las 24 capas del decoder por un `GraniteHybridBlock` con la ruta `x_in -> [Attention; Mamba-2] -> gated fusion -> MoE FFN -> x_out`. Las capas cuadraticas ancla `[3, 7, 11, 15, 19, 23]` se mantienen sin modificar. La fusion entre la rama de atencion y la de Mamba-2 se controla con un gate `sigmoid(lora_alpha)` inicializado con `lora_alpha = +6,0` (sigmoid ~0,9975), de modo que en el paso 0 la rama Mamba contribuye practicamente cero y el modelo arranca como atencion pura, igual que el profesor preentrenado.

El entrenamiento consistio en destilacion de conocimiento mediante la arquitectura de cache offline de representaciones de NeuralOps (seccion 21.1 de la documentacion del autor), ejecutada en una NVIDIA GeForce RTX 3090 de 24 GB con 0 MB de VRAM del profesor. Se realizaron 134 pasos de optimizacion (42 en la primera etapa y 92 en la segunda) en 120,7 segundos, con un pico de VRAM de 21.868 MB. Se congelaron el vision tower, el proyector multimodal, las capas ancla, las MLPs del decoder y los embeddings; solo se entrenaron las 18 capas de auto-atencion modificadas y los layernorm del decoder. El autor no declara el numero de tokens ni la composicion del dataset de destilacion; la evaluacion se realiza sobre `derek-thomas/ScienceQA`.

## Capacidades

- Generacion de texto condicionada por imagen (image-text-to-text) en tareas de razonamiento visual STEM (ScienceQA).
- Respuesta a preguntas de opcion multiple con contexto visual.
- Conversacion multi-turno mediante plantilla de chat (`chat_template.json` incluido).
- Razonamiento visual sobre ciencias, matematicas y conocimiento de dominio STEM con soporte de imagenes.
- Capacidades multilingues limitadas al ingles.
- No se declara soporte de tool calling, function calling, agentes, modo thinking ni audio.

## Casos de uso

- Evaluacion comparativa de tecnicas de cirugia de atencion: el checkpoint sirve como referencia reproducible (con manifest quirurgico y metricas) para medir el coste de sustituir capas de atencion por bloques Mamba-2 en un VLM de 0,5B.
- Investigacion en destilacion con cache offline de representaciones: el artefacto demuestra el flujo completo de entrenamiento sin profesor en GPU y permite replicarlo sobre otros datasets.
- Prototipado de asistentes educativos STEM con imagen: para preguntas escolares de ciencias con diagramas, el modelo responde en un unico paquete de 813 MB desplegable en hardware de consumo.
- Experimentos de arquitecturas hibridas (atencion + Mamba-2 + MoE) para validar el comportamiento del gate `sigmoid(lora_alpha)` y su efecto sobre perplejidad y precision.
- Benchmarking de compresion de modelos multimodales: comparar el delta de precision (-13,13 puntos frente al profesor) y la reduccion de peso (-53,1 %) con otras estrategias de poda o destilacion.
- Pruebas de integracion con la libreria `neuralops` y el hub de NeuralOps (`load_surgeried_model`) en entornos de investigacion con RTX 3090 o similar.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados externamente), en ScienceQA, subconjunto con imagen de validacion (`derek-thomas/ScienceQA`):

| Metrica | Profesor (base) | Zero-shot / pre-KD | Checkpoint final | Delta |
|---|---:|---:|---:|---:|
| Precision (%) | 63,75 | 46,25 | 33,12 | -13,13 |
| Perplejidad (PPL) | 2,45 | 1.245.460,23 | 6,92 | -1.245.453,31 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El artefacto pesa 798,22 MB en safetensors FP16 y el paquete full 813,44 MB; la model card no declara VRAM de inferencia, pero por tamanio de pesos cabe con holgura en GPUs de 16 GB y, probablemente, en GPUs de 8 GB si se cuantiza.
- GPU recomendadas: NVIDIA GeForce RTX 3090 (usada por el autor en entrenamiento) u otras GPUs de 16-24 GB; no se declara compatibilidad explicita con A100, H100 ni RTX 4090.
- Para entrenamiento completo segun la telemetria: RTX 3090 de 24 GB con pico de 21.868 MB de VRAM.
- Opciones de despliegue: la model card solo documenta `neuralops.hub.load_surgeried_model`; no menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota de compatibilidad: al ser un checkpoint quirurgico con bloques hibridos, requiere la libreria `neuralops` (no disponible la version en la informacion) para cargar los bloques modificados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/llava-qwen-0.5b-granite-hybrid-scienceqa` | 0,5B (base) | No disponible | 33,12 % acc, PPL 6,92 (validacion, subconjunto con imagen) | MIT | Hugging Face, libreria `neuralops` |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (profesor) | 0,5B | No disponible | 63,75 % acc, PPL 2,45 (segun el autor) | No disponible en la informacion | Hugging Face |
| Otras alternativas de 0,5B VLM | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Caida de precision de 63,75 % a 33,12 % en ScienceQA tras la cirugia y la destilacion: el modelo pierde mas de 30 puntos frente al profesor.
- Solo apto para ingles; no se declara soporte de otros idiomas.
- Dataset de evaluacion restringido a ScienceQA (subconjunto con imagen, validacion); no hay evaluacion en otras tareas multimodales.
- Las metricas estan marcadas como no verificadas externamente; proceden de `training_metrics.json` y de la model card.
- La rama Mamba-2 esta inicialmente desactivada por diseno (`lora_alpha = +6,0`, gate ~0,9975); no se documenta el comportamiento del gate tras el entrenamiento.
- Requiere la libreria `neuralops` para cargar los bloques modificados; no se confirma compatibilidad con transformadores estandar, vLLM ni llama.cpp.
- Sesgos y riesgo de alucinacion: no documentados por el autor; por el reducido tamanio (0,5B) debe asumirse un riesgo no despreciable de respuestas incorrectas en ciencias.
- Licencia MIT con enlace a `https://github.com/tahamajs/NeuralOps/blob/main/LICENSE`; no se detallan restricciones adicionales para uso comercial.
- Tamano de contexto y cuantizaciones no declarados, lo que complica planificar integraciones de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/llava-qwen-0.5b-granite-hybrid-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion del bloque hibrido: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/hybrid/granite_hybrid.py
- Licencia MIT: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
