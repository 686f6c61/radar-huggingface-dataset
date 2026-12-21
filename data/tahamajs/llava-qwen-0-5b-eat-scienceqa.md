# tahamajs/llava-qwen-0.5b-eat-scienceqa

## Resumen

`llava-qwen-0.5b-eat-scienceqa` es un checkpoint multimodal de tipo vision-lenguaje derivado de `llava-hf/llava-interleave-qwen-0.5b-hf` mediante una tecnica de cirugia de atencion y destilacion de conocimiento denominada EAT (Efficient Attention Transformer with Progressive Token Pruning), empaquetada en la libreria NeuralOps. El autor, `tahamajs`, lo publica como parte de su "Attention Surgery Zoo", un catalogo de variantes quirurgicas de modelos conocidos que sustituyen componentes internos por operadores adaptativos.

El modelo conserva la arquitectura base de LLaVA-Interleave con Qwen2: torre de vision SigLIP congelada, proyector MLP de dos capas y decodificador Qwen2 de 24 capas con dimension oculta 1024 y 16 cabezas de atencion. La intervencion quirurgica afecta a 18 de las 24 capas del decodificador, donde la atencion cuadratica se sustituye por bloques EAT con poda progresiva de tokens, manteniendo seis capas de anclaje cuadraticas en los indices 3, 7, 11, 15, 19 y 23.

Su relevancia radica en el ahorro de almacenamiento: el artefacto serializado ocupa 147,61 MB frente a los 1,66 GB del modelo base en FP16, lo que supone una reduccion del 91,3 %. Se evalua sobre ScienceQA en el subconjunto con imagenes, obteniendo un 61,25 % de precision y una perplejidad de 2,56, cifras cercanas al profesor original (63,75 % y 2,45) tras la destilacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA-Interleave (SigLIP vision tower + MLP projector + Qwen2 decoder de 24 capas, D=1024, H=16, head_dim=64) con atencion EAT en 18/24 capas |
| Parametros totales | No disponible (el modelo base es de 0,5B; el artefacto quirurgico almacena solo pesos delta) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; pesos delta en FP16 safetensors |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (delta quirurgico de 147,61 MB) + tokenizer.json, vocab.json, merges.txt |

## Arquitectura y entrenamiento

El modelo parte de `llava-hf/llava-interleave-qwen-0.5b-hf`, un VLM con torre de vision SigLIP de 27 capas congelada, un proyector multimodal MLP de dos capas y un decodificador Qwen2 de 24 capas. La cirugia EAT sustituye la atencion cuadratica estandar por bloques `EATBlock` (familia `adaptive`) en 18 de las 24 capas, configuracion `hybrid_3_1`, manteniendo seis capas de anclaje cuadraticas en los indices 3, 7, 11, 15, 19 y 23. Tambien se reentrenan los layernorms del decodificador. Quedan congelados la torre de vision, el proyector, los MLP del decodificador y los embeddings.

El entrenamiento se realizo por destilacion de conocimiento mediante la arquitectura de cache offline de representaciones de NeuralOps, sobre una NVIDIA GeForce RTX 3090 de 24 GB, con 0 MB de VRAM dedicados al profesor en GPU. Se ejecutaron 205 pasos de optimizacion (76 en la etapa 1 y 129 en la etapa 2) durante 120,6 segundos, con un pico de VRAM de 20.325 MB. El dataset de evaluacion y ajuste es `derek-thomas/ScienceQA`, en el subconjunto con imagenes de validacion. No se especifica el numero de tokens de entrenamiento ni la composicion completa del dataset.

## Capacidades

- Generacion de texto condicionada por imagen (image-text-to-text) en tareas de razonamiento visual.
- Respuesta a preguntas visuales de tipo STEM, especialmente en ScienceQA con imagenes.
- Razonamiento multimodal de un solo turno orientado a seleccion de opciones (A/B/C/D).
- Conversacion basica con plantilla de chat incluida (`chat_template.json`).
- Capacidad multilingue limitada al ingles.
- No se documenta soporte de tool calling, function calling ni comportamiento de agente multi-paso.
- No se documenta modo thinking, audio ni otras modalidades distintas de imagen y texto.

## Casos de uso

- Evaluacion de tecnicas de cirugia de atencion: el checkpoint sirve como referencia reproducible para comparar el impacto de sustituir atencion cuadratica por bloques EAT en un VLM de 0,5B, con metricas de precision y perplejidad ya publicadas.
- Investigacion en destilacion de conocimiento multimodal: permite reproducir el flujo de cache offline de representaciones sobre ScienceQA con un presupuesto de VRAM de 24 GB.
- Prototipado de asistentes educativos STEM: el modelo responde preguntas con imagen sobre ciencias y matematicas elementales, adecuado para demos de bajo coste en entornos academicos.
- Despliegue en entornos con almacenamiento restringido: al ocupar 147,61 MB en lugar de 1,66 GB, encaja en contenedores o dispositivos con cuotas de disco estrictas para tareas de VQA sencillas.
- Benchmark de referencia para nuevos operadores adaptativos: el par (61,25 % de precision, PPL 2,56) sirve como linea base al evaluar variantes propias del zoo.
- Filtrado o clasificacion visual de preguntas de ciencias: puede usarse para etiquetar preguntas con imagen en pipelines de curacion de datasets educativos, siempre con supervision humana.
- Docencia sobre arquitecturas VLM: la separacion explicita entre componentes congelados y modificados en `surgical_manifest.json` facilita explicar la anatomia de un LLaVA-Interleave.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Metrica | Teacher baseline | Pre-KD / zero-shot | Post-KD / final | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) | 63,75 | 32,50 | 61,25 | +28,75 |
| Perplexity (PPL) | 2,45 | 5,12 | 2,56 | -2,56 |

Dataset: ScienceQA (Image-Bearing STEM Subset, split validation). Hardware de entrenamiento: NVIDIA GeForce RTX 3090 (24 GB). Pasos: 205 (76 etapa 1 + 129 etapa 2). Duracion: 120,6 s. Pico de VRAM: 20.325 MB.

## Requisitos de hardware

- El artefacto quirurgico pesa 147,61 MB en safetensors FP16, pero requiere cargar el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` (1,66 GB en FP16) para reconstruir el modelo completo.
- VRAM estimada para inferencia del modelo completo en FP16: aproximadamente 2-3 GB, incluyendo activaciones y cache KV; no se han publicado mediciones oficiales.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (RTX 3050, RTX 3060, RTX 4060, RTX 4090) deberia ser suficiente para inferencia en FP16; el autor uso una RTX 3090 para el entrenamiento.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 4 GB o mas.
- Opciones de despliegue: la model card solo documenta la API `neuralops.hub.load_surgeried_model`; no se mencionan vLLM, llama.cpp, Ollama ni TGI. Al ser un VLM con torre SigLIP, llama.cpp y Ollama no son compatibles de forma estandar.
- Latencia y throughput: no disponibles. El entrenamiento completo (205 pasos) tardo 120,6 s en una RTX 3090, pero no hay mediciones de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `llava-qwen-0.5b-eat-scienceqa` | ~0,5B (base) | No disponible | 61,25 % (validation, image-bearing) | MIT | Hugging Face |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (profesor) | ~0,5B | No disponible | 63,75 % (validation, image-bearing) | No disponible | Hugging Face |
| Otros VLM de ~0,5B (p. ej. SmolVLM, Qwen2-VL-2B) | 0,5B-2B | No disponible | No disponible | No disponible | Hugging Face |

La comparativa con modelos de la misma categoria no esta documentada en la informacion disponible; solo se dispone de la comparacion directa con el modelo profesor.

## Limitaciones y advertencias

- El checkpoint almacena solo pesos delta quirurgicos; no es autocontenido y requiere el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` para funcionar.
- La evaluacion se limita a un unico dataset (ScienceQA, subconjunto con imagenes) y a un unico split (validation); no hay resultados en otros benchmarks visuales o de texto.
- Los resultados del model-index estan marcados como `verified: false`, es decir, no han sido verificados de forma independiente.
- El modelo esta entrenado y evaluado solo en ingles; el rendimiento en castellano u otros idiomas no esta caracterizado.
- La precision final (61,25 %) es inferior a la del profesor (63,75 %), por lo que hay una perdida de 2,5 puntos porcentuales tras la cirugia.
- El modo zero-shot del modelo quirurgico cae a 32,50 % de precision; sin el ajuste por destilacion, el modelo es practicamente inutilizable.
- No hay informacion sobre sesgos, tasas de alucinacion, longitud de contexto efectiva ni comportamiento en conversaciones multi-turno.
- La licencia MIT se aplica al artefacto publicado; no se especifica la licencia del modelo base, lo que debe verificarse antes de uso comercial.
- El uso en produccion no esta documentado: no hay guia de despliegue, versionado de la API NeuralOps ni pruebas de robustez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/llava-qwen-0.5b-eat-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion del operador EAT: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/adaptive/eat.py
- Licencia MIT del proyecto: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
