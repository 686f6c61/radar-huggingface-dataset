# tahamajs/llava-qwen-0.5b-full-attention-scienceqa

## Resumen

`llava-qwen-0.5b-full-attention-scienceqa` es un checkpoint multimodal de tipo vision-language model (VLM) publicado por el usuario tahamajs dentro del proyecto NeuralOps y de la iniciativa Attention Surgery Zoo de Hoosha AI. Se deriva del modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` y se ha ajustado sobre el subconjunto con imagenes del dataset ScienceQA para responder preguntas visuales de tipo STEM.

El modelo combina una torre de vision SigLIP congelada, un proyector MLP de dos capas y un decodificador Qwen2 de 24 capas con dimension oculta 1024 y 16 cabezas de atencion. La intervencion quirurgica sustituye 18 de las 24 capas de atencion por el operador `full_attention` (atencion multi-cabeza escalada estandar, familia densa), manteniendo seis capas de anclaje cuadraticas en los indices 3, 7, 11, 15, 19 y 23. El resultado se distribuye como un delta de pesos en safetensors de 147,61 MB, un 91,3 % mas pequeno que el modelo base completo en FP16.

Su relevancia radica en que forma parte de un banco de pruebas controlado para comparar arquitecturas de atencion bajo un mismo protocolo de destilacion y evaluacion, con metricas trazables y un artefacto de pesos reducido que facilita su inspeccion y reproduccion en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM LLaVA-Interleave: torre de vision SigLIP congelada (27 capas) + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64) |
| Parametros totales | no disponible (modelo base de 0,5B; el delta serializado ocupa 147,61 MB en FP16) |
| Parametros activos | no aplica (arquitectura densa, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos distribuidos en FP16 safetensors) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (delta modular `attention_weights.safetensors`, FP16) |

## Arquitectura y entrenamiento

La arquitectura sigue el patron LLaVA-Interleave: un codificador visual SigLIP congelado que alimenta un proyector MLP de dos capas, seguido de un decodificador de lenguaje Qwen2 de 24 capas. La intervencion de "cirugia de atencion" reemplaza el modulo `self_attn` en 18 de las 24 capas por el operador `full_attention`, es decir, atencion multi-cabeza escalada dot-product estandar (Vaswani et al., 2017), mientras que las capas 3, 7, 11, 15, 19 y 23 conservan atencion cuadratica como anclas. Tambien se entrenan los layernorms del decodificador; la torre de vision, el proyector, los MLP y los embeddings permanecen congelados.

El ajuste se realizo mediante destilacion de conocimiento con la arquitectura de cache offline de representaciones de NeuralOps (seccion 21.1), en una NVIDIA GeForce RTX 3090 de 24 GB con 0 MB de VRAM del profesor en GPU. El proceso consto de 229 pasos de optimizacion (87 en la etapa 1 y 142 en la etapa 2), duro 120,1 segundos y alcanzo un pico de 17.678 MB de VRAM. El conjunto de evaluacion es el subconjunto con imagenes de ScienceQA en split de validacion (`derek-thomas/ScienceQA`).

## Capacidades

- Generacion de texto condicionada por imagen (image-text-to-text) en formato conversacional.
- Razonamiento visual sobre preguntas de ciencia y STEM con soporte de imagenes.
- Respuesta a preguntas de opcion multiple en el dominio ScienceQA.
- Capacidad multilingue limitada al ingles.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte explicito de agentes o razonamiento multi-paso.
- No se documenta modo de pensamiento (etiquetas think), vision adicional, audio ni otras modalidades.

## Casos de uso

- Evaluacion comparativa de arquitecturas de atencion: el checkpoint sirve como variante `full_attention` dentro del Attention Surgery Zoo, permitiendo medir el efecto de sustituir capas de atencion bajo un protocolo identico de destilacion y evaluacion frente a otras variantes del mismo banco de pruebas.
- Investigacion en destilacion de conocimiento multimodal: reproduce un pipeline de destilacion offline con cache de representaciones y 0 MB de VRAM del profesor, util para experimentos de bajo coste en una unica GPU de consumo.
- Prototipado de asistentes educativos STEM: el modelo responde preguntas visuales de ciencia sobre el subconjunto ScienceQA, adecuado para demos de tutoria con imagenes en ingles.
- Auditoria de artefactos de pesos: el delta safetensors de 147,61 MB y el manifiesto quirurgico permiten inspeccionar que capas se modificaron y verificar la topologia de compresion en pipelines de investigacion reproducible.
- Integracion en entornos de bajo presupuesto de memoria: al distribuirse como delta de pesos y requerir una GPU de 24 GB durante el entrenamiento, resulta viable para experimentos en tarjetas consumer como la RTX 3090.
- Banco de pruebas de robustez de atencion: las seis capas cuadraticas ancla y las 18 capas full attention permiten estudiar el equilibrio entre coste computacional y precision en tareas de razonamiento visual.

## Benchmarks y rendimiento

| Metrica | Teacher baseline | Pre-KD / zero-shot | Post-KD / final | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) en ScienceQA (subconjunto con imagenes, validacion) | 63,75 | 32,50 | 66,88 | +34,38 |
| Perplexity en ScienceQA (subconjunto con imagenes, validacion) | 2,45 | 5,12 | 2,17 | -2,95 |

Los resultados declarados por el autor en el model-index no estan verificados (`verified: false`). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base es de 0,5B y el delta serializado ocupa 147,61 MB en FP16, por lo que la inferencia completa en FP16 deberia caber con holgura en GPUs de consumo.
- GPU recomendadas: no disponible; el entrenamiento se realizo en una NVIDIA GeForce RTX 3090 (24 GB) con un pico de 17.678 MB de VRAM.
- Cabe en GPU consumer: si, segun el telemetria de entrenamiento en RTX 3090; no se documentan pruebas en tarjetas de menor VRAM.
- Opciones de despliegue: la model card indica la libreria `neuralops` y la API publica `neuralops.hub.load_surgeried_model`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible; solo se conoce la duracion de entrenamiento (120,1 s para 229 pasos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `llava-qwen-0.5b-full-attention-scienceqa` (este) | base 0,5B; delta 147,61 MB | no disponible | 66,88 % accuracy / 2,17 PPL en ScienceQA (validacion) | MIT | Hugging Face, libreria neuralops |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (modelo base) | 0,5B | no disponible | teacher baseline 63,75 % accuracy / 2,45 PPL en ScienceQA | no disponible en la informacion | Hugging Face |
| Otras variantes del Attention Surgery Zoo | no disponible | no disponible | comparables en el leaderboard del zoo | no disponible | Hugging Face Spaces (Hooshaai/Attention-Zoo-Leaderboard) |

No se dispone de datos suficientes en la informacion proporcionada para comparar con modelos de terceros de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no documentado; el modelo esta ajustado a un dominio especifico (ScienceQA) y su generalizacion fuera de ese dominio no esta evaluada.
- Limitaciones de contexto o idioma: solo ingles; la longitud de contexto no esta documentada.
- Restricciones de licencia: MIT, por lo que el uso comercial esta permitido segun la licencia declarada, aunque el enlace de licencia apunta al repositorio GitHub de NeuralOps.
- Caveats para produccion: los resultados de benchmarks no estan verificados (`verified: false`); el checkpoint es un delta quirurgico que requiere la libreria `neuralops` y el modelo base para su carga; el ajuste se limita al subconjunto con imagenes de ScienceQA en validacion; no se documentan soporte de tool calling, agentes ni cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/llava-qwen-0.5b-full-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Leaderboard del Attention Surgery Zoo: https://huggingface.co/spaces/Hooshaai/Attention-Zoo-Leaderboard
- Dataset de metricas crudas: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion del operador full_attention: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/dense/full_attention.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
