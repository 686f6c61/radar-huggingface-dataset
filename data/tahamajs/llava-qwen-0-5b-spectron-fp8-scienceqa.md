# tahamajs/llava-qwen-0.5b-spectron-fp8-scienceqa

## Resumen

`llava-qwen-0.5b-spectron-fp8-scienceqa` es un checkpoint experimental de vision-language publicado por el usuario tahamajs dentro del proyecto NeuralOps. No es un modelo entrenado desde cero: parte de `llava-hf/llava-interleave-qwen-0.5b-hf` (torre visual SigLIP congelada, proyector MLP de dos capas y decodificador Qwen2 de 24 capas con D=1024 y 16 cabezas) y aplica una "cirugia de atencion" que sustituye el mecanismo de atencion cuadratico por un operador hibrido propio llamado `SpectronFP8Attention` en 18 de las 24 capas, manteniendo 6 capas ancla cuadraticas en los indices [3, 7, 11, 15, 19, 23].

El checkpoint se ha ajustado mediante destilacion de conocimiento sobre el subconjunto con imagenes de ScienceQA (split de validacion) y se distribuye como delta de pesos de atencion en safetensors FP16 de 106,42 MB, un 93,7 % mas pequeno que el modelo base completo (1,66 GB). Su relevancia es fundamentalmente metodologica: sirve como banco de pruebas reproducible para evaluar tecnicas de compresion y sustitucion de atencion en VLMs pequenos, no como un modelo listo para produccion.

El rendimiento declarado por el autor es modesto: 31,25 % de accuracy en ScienceQA (frente al 63,75 % del profesor original) y perplejidad de 3,62 tras la destilacion, lo que refleja el coste de comprimir la atencion en un modelo de solo 0,5B parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM LLaVA interleaved: torre visual SigLIP congelada (27 capas) + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64); atencion hibrida `hybrid_3_1` con operador `SpectronFP8Attention` en 18/24 capas |
| Parametros totales | No disponible de forma explicita; el modelo base es de ~0,5B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se serializan en FP16; el nombre del operador incluye "fp8", pero no se documenta una cuantizacion FP8 del checkpoint) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, delta de atencion en FP16) + `surgical_manifest.json`, `config.json`, tokenizer BPE |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de LLaVA-Interleave con Qwen2-0.5B: un codificador visual SigLIP congelado, un proyector multimodal de dos capas MLP y un decodificador transformer de 24 capas. La intervencion quirurgica reemplaza la self-attention de 18 capas del decodificador por `SpectronFP8Attention`, un operador de la familia `hybrid` implementado en `neuralops/layers/hybrid/spectron_fp8_attention.py`. Las 6 capas restantes conservan atencion cuadratica como anclas, lo que da lugar al patron `hybrid_3_1` (tres capas hibridas por cada capa cuadratica). Tambien se entrenan los layernorms del decodificador; quedan congelados la torre visual, el proyector, los MLP, los embeddings y las capas ancla.

El ajuste se realiza con destilacion de conocimiento desde el modelo base sobre el subconjunto con imagenes de ScienceQA. El autor reporta 74 pasos de optimizacion en dos etapas (25 + 49), 121,4 segundos de entrenamiento y un pico de 15.977 MB de VRAM en una NVIDIA GeForce RTX 3090. El artefacto final guarda 696 tensores en un manifiesto con esquema `neuralops.surgery/v2` y formato `attention_only_fp16`. No se documentan el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto condicionada por imagen (pipeline `image-text-to-text`).
- Respuesta a preguntas visuales de tipo STEM, orientada al formato de opcion multiple de ScienceQA.
- Conversacion multimodal basica con plantilla de chat (`chat_template.json` incluido).
- Razonamiento visual de un solo turno; no hay evidencia de soporte multi-turno complejo.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Modo "thinking", vision adicional o audio: no disponible.

## Casos de uso

- Banco de pruebas de investigacion en compresion de atencion: permite comparar el operador `SpectronFP8Attention` frente a atencion cuadratica en un VLM de 0,5B con un protocolo reproducible (ScienceQA, split de validacion) y un delta de pesos pequeno de 106 MB.
- Prototipado rapido de pipelines VLM en equipos con poca VRAM: el checkpoint ocupa 0,1 GB en disco y se puede cargar en una GPU consumer para validar la API `load_surgeried_model` antes de escalar a modelos mayores.
- Evaluacion de tecnicas de destilacion de conocimiento: el par de metricas pre-KD (33,12 % accuracy, PPL 22,74) y post-KD (31,25 %, PPL 3,62) permite medir el efecto de la destilacion sobre un estudiante hibrido.
- Docencia y divulgacion sobre atencion hibrida: el manifiesto quirurgico (`surgical_manifest.json`) documenta que capas se modificaron y cuales quedaron congeladas, lo que facilita explicar el patron `hybrid_3_1` con un caso real.
- Integracion en pipelines de investigacion sobre ScienceQA: sirve como linea base de un estudiante de 0,5B para comparar contra el profesor de 63,75 % de accuracy.
- Analisis de artefactos de despliegue: el desglose de ficheros (tokenizer, merges, config, manifiesto) permite estudiar el coste real de empaquetar un checkpoint quirurgico frente a un modelo completo.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Metrica | Profesor (baseline) | Pre-KD / zero-shot | Post-KD / final | Delta |
|---|---:|---:|---:|---:|
| Accuracy ScienceQA (%) | 63,75 | 33,12 | 31,25 | -1,87 |
| Perplejidad (PPL) | 2,45 | 22,74 | 3,62 | -19,12 |

Dataset: `derek-thomas/ScienceQA`, subconjunto con imagenes, split de validacion. Tarea: visual question answering. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el entrenamiento consumio 15.977 MB en una RTX 3090 (24 GB), pero la inferencia del checkpoint de 106 MB mas el modelo base deberia caber holgadamente en 8-12 GB en FP16.
- GPU recomendadas: NVIDIA RTX 3090 (validada por el autor para el ajuste); cualquier GPU consumer con >=8 GB es candidata para inferencia.
- Cabe en GPU consumer: si, previsiblemente en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares.
- Opciones de despliegue: el checkpoint usa la libreria `neuralops` (`neuralops.hub.load_surgeried_model`); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/llava-qwen-0.5b-spectron-fp8-scienceqa` | ~0,5B (base) | No disponible | 31,25 % accuracy, PPL 3,62 | MIT | Hugging Face (76 descargas) |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (profesor) | ~0,5B | No disponible | 63,75 % accuracy, PPL 2,45 | No disponible en la informacion | Hugging Face |
| Alternativas de ~0,5B VLM | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con otros modelos de la misma categoria mas alla del propio modelo base.

## Limitaciones y advertencias

- Caida de rendimiento notable frente al profesor: -32,5 puntos de accuracy en ScienceQA, lo que limita su uso fuera de experimentos controlados.
- El checkpoint es un delta de pesos de atencion, no un modelo completo: requiere cargar el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` y aplicar el manifiesto quirurgico con la libreria `neuralops`.
- Solo ingles; no hay soporte multilingue documentado.
- Riesgo de alucinacion elevado en un modelo de 0,5B con atencion comprimida y destilado sobre un unico dataset STEM.
- Sesgos conocidos: no documentados por el autor.
- Restricciones de licencia: MIT, permite uso comercial, pero la licencia del modelo base debe verificarse por separado.
- El nombre del operador incluye "fp8", pero los pesos se serializan en FP16; no debe asumirse una aceleracion FP8 real.
- Los resultados de benchmarks son declarados por el autor y no estan verificados (`verified: false`).
- No se documenta longitud de contexto, numero de tokens de entrenamiento ni composicion del dataset de destilacion.
- El ecosistema de despliegue es muy limitado: depende de `neuralops`, sin soporte documentado en vLLM, llama.cpp, Ollama o TGI.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/llava-qwen-0.5b-spectron-fp8-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion del operador: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/hybrid/spectron_fp8_attention.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset: https://huggingface.co/datasets/derek-thomas/ScienceQA
