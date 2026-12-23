# tahamajs/llava-qwen-0.5b-rpc-attention-scienceqa

## Resumen

`llava-qwen-0.5b-rpc-attention-scienceqa` es un checkpoint multimodal de tipo vision-language derivado de `llava-hf/llava-interleave-qwen-0.5b-hf`, publicado por el autor tahamajs dentro del ecosistema NeuralOps. El modelo aplica una cirugia de atencion ("attention surgery") que sustituye la atencion cuadratica estandar por un operador lineal denominado RPCAttention (Random Projection Compressed Attention) en 18 de las 24 capas del decoder Qwen2, manteniendo seis capas cuadraticas como anclas. El resultado es un artefacto de pesos de 87,14 MB, un 94,9 % mas pequeno que el modelo base en FP16 (1,66 GB).

El checkpoint se ha ajustado y destilado sobre el subconjunto con imagenes de ScienceQA (split de validacion) y esta pensado como pieza de investigacion reproducible para estudiar el impacto de operadores de atencion lineales en modelos vision-language pequenos. No es un modelo de proposito general: su accuracy declarada en ScienceQA es del 30,00 % frente al 63,75 % del profesor original, lo que refleja el coste de compresion de la atencion.

Su relevancia actual es metodologica: demuestra un flujo completo de "attention zoo" con manifiesto de cirugia, pesos delta en safetensors FP16 y telemetria de entrenamiento (274 pasos, 120,1 s, 16.827 MB de VRAM pico en una RTX 3090), todo bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA interleaved: torre de vision SigLIP congelada (27 capas) + proyector MLP de 2 capas + decoder Qwen2 de 24 capas (D=1024, H=16, head_dim=64); atencion lineal RPCAttention en 18/24 capas (esquema `hybrid_3_1`), 6 capas cuadraticas ancla en indices [3, 7, 11, 15, 19, 23] |
| Parametros totales | No disponible de forma explicita; el modelo base es de ~0,5B y el artefacto delta guarda 876 tensores |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en FP16; no se documentan variantes GGUF, GPTQ ni AWQ) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT (enlace a LICENSE del repositorio NeuralOps) |
| Formato de pesos | Safetensors FP16 (`attention_weights.safetensors`, 87,14 MB) mas manifiesto `surgical_manifest.json` (`schema_version=neuralops.surgery/v2`, `weights_format=attention_only_fp16`) |

## Arquitectura y entrenamiento

El modelo parte de `llava-hf/llava-interleave-qwen-0.5b-hf`, que combina una torre de vision SigLIP congelada, un proyector multimodal de dos capas MLP y un decoder Qwen2 de 24 capas con dimension oculta 1024, 16 cabezas y head_dim 64. La intervencion quirurgica reemplaza las capas de self-attention en 18 de las 24 capas del decoder por el operador `RPCAttention` (familia `linear`, implementado en `neuralops/layers/linear/rpc_attention.py`), dejando seis capas cuadraticas como anclas para preservar capacidad expresiva. Se guardan unicamente las 18 capas modificadas y los layernorms del decoder entrenados; la torre de vision, el proyector, los MLP y los embeddings permanecen congelados y excluidos del artefacto.

El entrenamiento se realizo en dos etapas (119 + 155 pasos, 274 en total) durante 120,1 segundos en una NVIDIA GeForce RTX 3090 de 24 GB, con un pico de 16.827 MB de VRAM. El proceso combina ajuste con destilacion de conocimiento (tags `knowledge-distillation` y `attention-surgery`) sobre el dataset `derek-thomas/ScienceQA`. La evaluacion reportada muestra el efecto de la destilacion: la perplexity baja de 6,10 (pre-KD) a 3,08 (post-KD), aunque la accuracy cae de 41,88 % a 30,00 %, por debajo del 63,75 % del profesor base.

## Capacidades

- Generacion de texto condicionada por imagen (pipeline `image-text-to-text`), orientada a preguntas y respuestas visuales de tipo STEM.
- Razonamiento visual de opcion multiple sobre figuras cientificas (subconjunto con imagenes de ScienceQA).
- Conversacion multimodal basica: el repositorio incluye `chat_template.json`, lo que indica soporte de plantilla de chat.
- Procesamiento de imagenes mediante el preprocesador SigLIP incluido (`preprocessor_config.json`).
- No se documenta soporte de tool calling, function calling ni uso como agente multi-paso.
- No se documenta modo de razonamiento explicito ni etiquetas think.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Investigacion sobre atencion lineal en VLM: el checkpoint sirve como punto de comparacion reproducible para medir la degradacion de accuracy al sustituir atencion cuadratica por RPCAttention en 18/24 capas, gracias al manifiesto `surgical_manifest.json` que documenta exactamente que prefijos se modificaron.
- Experimentos de destilacion de conocimiento: la telemetria incluida (accuracy y perplexity antes y despues de KD) permite replicar y extender el protocolo de dos etapas sobre otros subconjuntos de ScienceQA.
- Prototipado de bajo coste en hardware consumer: con 87,14 MB de pesos delta y un modelo base de ~0,5B, se puede cargar en una GPU de 8-12 GB para pruebas rapidas de pipelines multimodales sin infraestructura dedicada.
- Auditoria de artefactos comprimidos: el formato `attention_only_fp16` con 876 tensores y el desglose de ficheros del repositorio sirven para validar herramientas de compresion y verificacion de manifiestos en flujos MLOps.
- Educacion y demostraciones: ejemplo didactico de "attention surgery" sobre un VLM pequeno, con codigo de carga via `neuralops.hub.load_surgeried_model` y generacion condicionada por imagen.
- Benchmark interno de operadores: util como baseline negativo o de referencia al evaluar nuevos operadores lineales registrados en el "attention zoo" de NeuralOps frente a la atencion cuadratica original.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y en la model card (no verificados, `verified: false`):

| Metrica | Profesor base | Pre-KD / zero-shot | Post-KD / final | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) en ScienceQA (subconjunto con imagenes, validacion) | 63,75 | 41,88 | 30,00 | -11,88 |
| Perplexity en ScienceQA (subconjunto con imagenes, validacion) | 2,45 | 6,10 | 3,08 | -3,02 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base es de ~0,5B y el artefacto delta ocupa 87,14 MB, por lo que en FP16 el conjunto completo (base + delta) deberia caber holgadamente en GPUs consumer de 8 GB o menos.
- GPU recomendadas: cualquier GPU con al menos ~4-8 GB de VRAM para el modelo base en FP16; el entrenamiento reportado se realizo en una RTX 3090 (24 GB) con pico de 16.827 MB.
- Cabe en GPU consumer: si, previsiblemente en RTX 3060/4060 y superiores; no se documentan cifras exactas de consumo en inferencia.
- Opciones de despliegue: el repositorio usa la libreria `neuralops` (`neuralops.hub.load_surgeried_model`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se reporta tiempo de entrenamiento (120,1 s para 274 pasos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `llava-qwen-0.5b-rpc-attention-scienceqa` | ~0,5B (base) | No disponible | 30,00 % accuracy en ScienceQA (subconjunto con imagenes) | MIT | Hugging Face, 38 descargas |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (profesor) | ~0,5B | No disponible | 63,75 % accuracy en ScienceQA segun la model card | No disponible | Hugging Face |
| Otros VLM de ~0,5B | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Degradacion significativa de accuracy: 30,00 % frente al 63,75 % del profesor, una perdida de 33,75 puntos porcentuales; el modelo no es apto para uso en produccion en tareas STEM reales.
- El checkpoint no contiene el modelo completo: solo incluye pesos delta de atencion (876 tensores, 87,14 MB) y requiere cargar el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` para funcionar.
- Dependencia de la libreria `neuralops`, poco extendida; no hay soporte documentado en ecosistemas estandar como transformers, vLLM o llama.cpp.
- Solo ingles; no hay capacidades multilingues.
- Entrenado y evaluado exclusivamente sobre ScienceQA (subconjunto con imagenes), por lo que la generalizacion a otros dominios visuales es desconocida.
- Riesgo de alucinacion: no se documenta evaluacion de fidelidad ni de tasas de alucinacion; en un modelo de 0,5B con atencion comprimida el riesgo es previsiblemente alto.
- Sesgos conocidos: no documentados; el dataset ScienceQA puede introducir sesgos de dominio educativo.
- Licencia MIT permite uso comercial, pero la utilidad practica del checkpoint es de investigacion.
- Los resultados de benchmark estan marcados como no verificados (`verified: false`).
- No se documenta longitud de contexto, cuantizaciones soportadas ni latencia, lo que dificulta planificar despliegues.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/llava-qwen-0.5b-rpc-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion de RPCAttention: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/linear/rpc_attention.py
- Licencia MIT: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
