# tahamajs/llava-qwen-0.5b-flash-attention3-fp8-scienceqa

## Resumen

`llava-qwen-0.5b-flash-attention3-fp8-scienceqa` es un checkpoint quirurgico multimodal publicado por el autor tahamajs dentro del proyecto NeuralOps. No es un modelo entrenado desde cero: parte de `llava-hf/llava-interleave-qwen-0.5b-hf` (torre de vision SigLIP congelada, proyector MLP de dos capas y decodificador Qwen2 de 24 capas con dimension 1024 y 16 cabezas) y sustituye el mecanismo de atencion de 18 de las 24 capas del decodificador por una implementacion `FlashAttention3FP8`, dejando seis capas ancla en atencion cuadratica nativa.

El checkpoint se ha ajustado mediante destilacion de representaciones sobre el subconjunto con imagenes de ScienceQA (split de validacion), con el objetivo de recuperar la calidad del profesor tras la cirugia de atencion. El resultado declarado por el autor es un 59,38 % de exactitud frente al 63,75 % del modelo base y un 32,50 % del modelo intervenido sin destilacion, con una perplejidad de 2,10. El artefacto en disco ocupa 147,62 MB, un 91,3 % menos que el base en FP16 (1,66 GB).

Su relevancia es fundamentalmente metodologica: sirve como ejemplo reproducible de cirugia de atencion combinada con destilacion offline en una GPU de consumo (RTX 3090 de 24 GB), y como punto de partida para quien quiera evaluar kernels FP8 de FlashAttention-3 en modelos vision-lenguaje pequenos sin reentrenar desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer: torre SigLIP congelada (27 capas) + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64), con atencion hibrida `hybrid_3_1` |
| Parametros totales | no disponible (modelo base de ~0,5B en el decodificador; el checkpoint solo serializa pesos delta de atencion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (e4m3fn) en los kernels de atencion FlashAttention-3; pesos delta serializados en FP16 safetensors |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, 147,62 MB) mas manifiesto `surgical_manifest.json`, `config.json` y tokenizer BPE |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura LLaVA-Interleave con backbone Qwen2 de 0,5B: un codificador visual SigLIP congelado de 27 capas, un proyector multimodal de dos capas MLP y un decodificador de 24 capas con dimension oculta 1024, 16 cabezas de atencion y dimension de cabeza 64. La intervencion quirurgica afecta a 18 de las 24 capas del decodificador, en las que se reemplaza la atencion nativa por `FlashAttention3FP8`, un operador de la familia `fast_kernels` que acelera la atencion multi-cabeza usando precision FP8 (e4m3fn) con kernels FlashAttention-3 en GPU Hopper (SM 9.0+) y que degrada a SDPA nativo de PyTorch en hardware anterior o CPU. Las capas `[3, 7, 11, 15, 19, 23]` se mantienen como anclas cuadraticas, junto con los MLP, los embeddings, el proyector y toda la torre de vision, que quedan congelados y excluidos del artefacto.

El ajuste se realizo mediante destilacion de conocimiento con la arquitectura de cache offline de representaciones de NeuralOps, sobre el dataset `derek-thomas/ScienceQA`. El entrenamiento consta de 239 pasos (91 en la etapa 1 y 148 en la etapa 2), con una duracion de 120,4 segundos y un pico de VRAM de 17.809 MB en una NVIDIA GeForce RTX 3090 de 24 GB, sin ocupar VRAM del profesor en GPU. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion completa del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto condicionada por imagen (pipeline `image-text-to-text`), orientada a respuesta a preguntas visuales de tipo STEM.
- Razonamiento visual sobre diagramas y figuras cientificas del dominio ScienceQA.
- Conversacion multimodal de un solo turno o multi-turno mediante plantilla de chat (`chat_template.json`).
- Capacidad multilingue limitada al ingles, segun el campo `language` de la model card.
- No se documenta soporte de tool calling, function calling, modo de razonamiento explicito ni capacidades de audio en la informacion disponible.
- El operador `FlashAttention3FP8` aporta aceleracion en hardware Hopper y retroceso automatico a SDPA en hardware anterior.

## Casos de uso

- Evaluacion comparativa de kernels de atencion: el checkpoint permite medir el impacto de sustituir atencion cuadratica por FlashAttention-3 FP8 en un VLM pequeno, comparando exactitud y perplejidad contra el modelo base y contra la variante sin destilar.
- Prototipado de tutoria educativa en ciencias: con 59,38 % de exactitud en el subconjunto con imagenes de ScienceQA, es util como base para experimentos de respuesta a preguntas sobre figuras de biologia, fisica o quimica en entornos de investigacion, no en produccion.
- Banco de pruebas de destilacion offline: sirve para reproducir el flujo de cache de representaciones de NeuralOps con un profesor congelado y validar que la recuperacion de calidad tras la cirugia es viable en una GPU de consumo.
- Investigacion sobre atencion hibrida: la configuracion `hybrid_3_1` con seis capas ancla cuadraticas permite estudiar el equilibrio entre coste computacional y fidelidad de representacion en decodificadores pequenos.
- Despliegue en entornos con memoria muy limitada: al ocupar 147,62 MB de pesos delta, es adecuado para experimentos en GPUs de gama media o en entornos contenedorizados donde el modelo base completo de 1,66 GB no cabe con holgura.
- Generacion de datos sinteticos de QA visual para aumento de datasets: puede usarse para producir respuestas candidatas sobre imagenes STEM que luego se filtran manualmente o con un modelo mayor.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica | Profesor (base) | Pre-KD / zero-shot | Post-KD / final | Delta |
|---|---:|---:|---:|---:|
| Exactitud (%) en ScienceQA (subconjunto STEM con imagen, validacion) | 63,75 | 32,50 | 59,38 | +26,88 |
| Perplejidad | 2,45 | 5,12 | 2,10 | -3,02 |

Telemetria de entrenamiento declarada: 239 pasos de optimizacion, 120,4 segundos, pico de 17.809 MB de VRAM en RTX 3090 (24 GB), marca temporal 2026-11-11T06:02:29Z.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint delta ocupa 147,62 MB, aunque la inferencia requiere cargar el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` (1,66 GB en FP16) junto con los pesos quirurgicos.
- GPU recomendadas: NVIDIA Hopper (H100, H200) para aprovechar los kernels FlashAttention-3 FP8; en hardware pre-Hopper el operador retrocede a SDPA de PyTorch.
- GPU de consumo: el entrenamiento se realizo en una RTX 3090 de 24 GB con un pico de 17.809 MB, por lo que una GPU de 24 GB es suficiente para el flujo de destilacion; para inferencia, el modelo base de 0,5B cabe en GPUs de 8 GB o menos en FP16.
- Opciones de despliegue: la libreria declarada es `neuralops` (API `neuralops.hub.load_surgeried_model`); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/llava-qwen-0.5b-flash-attention3-fp8-scienceqa` | ~0,5B (decodificador) | no disponible | 59,38 % en ScienceQA (subconjunto con imagen, validacion) | MIT | Hugging Face, 31 descargas |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (base) | ~0,5B (decodificador) | no disponible | 63,75 % en el mismo subconjunto (segun el autor) | no disponible en la informacion proporcionada | Hugging Face |
| Variante pre-KD del mismo checkpoint | ~0,5B (decodificador) | no disponible | 32,50 % en el mismo subconjunto | MIT | No distribuida como artefacto independiente |

No se dispone de datos de benchmarks de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La exactitud final (59,38 %) queda 4,37 puntos por debajo del modelo base (63,75 %), por lo que la cirugia no es neutral en calidad.
- El checkpoint solo contiene pesos delta de atencion y un manifiesto quirurgico; no es un modelo autonomo y requiere el modelo base y la libreria `neuralops` para cargarse.
- El rendimiento declarado no esta verificado (`verified: false` en el `model-index`) y procede unicamente del autor.
- El ajuste se limita a un unico dataset (ScienceQA, subconjunto con imagenes) y a un unico split de validacion; no hay evidencia de generalizacion fuera de ese dominio.
- El modelo solo declara soporte de ingles.
- La aceleracion FP8 de FlashAttention-3 solo se aprovecha en GPU Hopper (SM 9.0+); en hardware anterior se ejecuta la ruta SDPA, con lo que se pierde la ventaja del operador.
- Riesgo de alucinacion en preguntas visuales fuera de distribucion: no se documentan evaluaciones de calibracion ni de robustez.
- La licencia MIT del repositorio remite a `https://github.com/tahamajs/NeuralOps/blob/main/LICENSE`; conviene revisar las condiciones del modelo base `llava-hf/llava-interleave-qwen-0.5b-hf`, cuya licencia no se detalla en la informacion disponible.
- El repositorio tiene 31 descargas y 0 likes, sin senales de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/llava-qwen-0.5b-flash-attention3-fp8-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion del operador: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/fast_kernels/flash_attention3_fp8.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset: https://huggingface.co/datasets/derek-thomas/ScienceQA
