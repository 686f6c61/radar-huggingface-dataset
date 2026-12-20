# tahamajs/llava-qwen-0.5b-svd-mamba-scienceqa

## Resumen

`llava-qwen-0.5b-svd-mamba-scienceqa` es un checkpoint multimodal de tipo vision-language derivado de `llava-hf/llava-interleave-qwen-0.5b-hf`, publicado por el usuario tahamajs dentro del proyecto NeuralOps. No es un modelo entrenado desde cero, sino el resultado de una cirugia de atencion ("attention surgery") que sustituye las proyecciones de autoatencion de 18 de las 24 capas del decoder Qwen2 por un modulo SVD-Mamba: proyecciones factorizadas mediante SVD, convolucion causal y SSM selectivo. El resto de componentes (torre de vision SigLIP, proyector MLP, embeddings, MLPs y seis capas de ancla cuadraticas) permanece congelado.

El modelo se ha ajustado sobre el subconjunto con imagenes de ScienceQA (validacion) mediante destilacion de conocimiento en dos etapas, con el objetivo de demostrar que es posible reemplazar atencion cuadratica por operadores lineales de estado en un VLM pequeno manteniendo una fraccion razonable del rendimiento del profesor. El artefacto empaquetado ocupa 229,74 MB en safetensors FP16, un 86,5 % menos que el modelo base completo (1,66 GB), lo que lo hace relevante para experimentacion en GPUs de consumo y para investigacion sobre eficiencia arquitectonica en VLMs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA interleaved: torre de vision SigLIP congelada (27 capas) + proyector MLP de 2 capas + decoder Qwen2 de 24 capas (D=1024, H=16, head_dim=64) con 18/24 capas de atencion sustituidas por SVD-Mamba |
| Parametros totales | No disponible (el repo empaqueta solo 912 tensores de atencion modificados, 229,74 MB en FP16; el modelo base completo ocupa 1,66 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16 safetensors) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, formato `attention_only_fp16`) + `surgical_manifest.json`, `config.json`, tokenizer BPE |

## Arquitectura y entrenamiento

El modelo parte de `llava-interleave-qwen-0.5b-hf`, un VLM que combina un encoder visual SigLIP con un decoder de lenguaje Qwen2 de 24 capas y dimension oculta 1024. La intervencion aplica el operador `svd_mamba` (familia `svd`) sobre 18 de las 24 capas del decoder segun un patron `hybrid_3_1`, es decir, tres capas convertidas por cada capa de atencion cuadratica conservada. Las seis capas de ancla cuadraticas son las indices `[3, 7, 11, 15, 19, 23]`. El modulo SVDMamba emplea proyecciones factorizadas por SVD, convolucion causal y un SSM selectivo. La torre de vision, el proyector multimodal, los MLPs del decoder y los embeddings quedan congelados y excluidos del guardado.

El ajuste se realizo mediante destilacion de conocimiento sobre ScienceQA (subconjunto con imagenes, split de validacion), en dos etapas: 19 pasos en la etapa 1 y 43 en la etapa 2, para un total de 62 pasos de optimizacion. El entrenamiento completo duro 121,1 segundos en una NVIDIA GeForce RTX 3090 (24 GB), con un pico de VRAM de 17.471 MB. El profesor de referencia alcanza 63,75 % de accuracy y perplejidad 2,45; el modelo sin destilacion (zero-shot tras la cirugia) cae a 39,38 % de accuracy y una perplejidad de 1.551,51, y tras la destilacion recupera hasta 43,75 % de accuracy con perplejidad 4,34.

## Capacidades

- Generacion de texto condicionada por imagen (pipeline `image-text-to-text`).
- Respuesta a preguntas visuales de tipo STEM (ScienceQA): seleccion de opcion, razonamiento breve sobre figuras.
- Formato conversacional con plantilla de chat (`chat_template.json` incluido).
- Procesamiento de imagenes mediante preprocesador SigLIP (`preprocessor_config.json`).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Modo de razonamiento explicito (etiquetas think): no disponible.
- Vision: si (unica modalidad adicional al texto).
- Audio: no.

## Casos de uso

- Investigacion sobre eficiencia arquitectonica en VLMs: el checkpoint permite comparar directamente el efecto de sustituir atencion cuadratica por SVD-Mamba en 18/24 capas frente al modelo base, con metricas de accuracy y perplejidad ya registradas sobre ScienceQA.
- Experimentos de destilacion de conocimiento: el par (profesor 63,75 % / estudiante 43,75 %) sirve como referencia reproducible para estudiar cuantos pasos de KD son necesarios para recuperar capacidad tras una cirugia agresiva de atencion.
- Prototipado rapido de asistentes visuales educativos en ingles: para preguntas de ciencias con imagen y opciones multiples, el modelo puede integrarse en demos o notebooks que quepan en una GPU de consumo.
- Evaluacion de tecnicas de compresion de pesos: el artefacto de 229,74 MB (frente a 1,66 GB del base) es un caso de estudio de reduccion de huella en disco mediante guardado selectivo de tensores modificados.
- Banco de pruebas para pipelines de carga modular: el formato `neuralops.surgery/v2` con `surgical_manifest.json` permite validar flujos de carga de checkpoints parciales sobre un modelo base congelado.
- Docencia y formacion en arquitecturas hibridas atencion/SSM: el patron `hybrid_3_1` con anclas cuadraticas en indices fijos es un ejemplo concreto y reproducible de diseno hibrido para explicar en clase o talleres.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados):

| Metrica | Profesor (base) | Pre-KD (zero-shot tras cirugia) | Post-KD (final) | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) en ScienceQA (subconjunto con imagenes, validacion) | 63,75 | 39,38 | 43,75 | +4,37 |
| Perplejidad en ScienceQA (subconjunto con imagenes, validacion) | 2,45 | 1.551,51 | 4,34 | -1.547,17 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el entrenamiento con destilacion consumio un pico de 17.471 MB en una RTX 3090 (24 GB), por lo que la inferencia en FP16 del modelo completo deberia caber con holgura en GPUs de 16-24 GB.
- GPU recomendadas: NVIDIA RTX 3090 (probada por el autor); cualquier GPU con 16 GB o mas de VRAM es un punto de partida razonable.
- Cabe en GPU de consumo: si, al menos en RTX 3090; no hay datos para GPUs de 8-12 GB.
- Opciones de despliegue: carga mediante la API publica de NeuralOps (`neuralops.hub.load_surgeried_model`), que reconstruye el modelo aplicando el manifiesto quirurgico sobre el base `llava-hf/llava-interleave-qwen-0.5b-hf`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Como referencia de coste de entrenamiento, 62 pasos de optimizacion tardaron 121,1 segundos en RTX 3090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA (validacion, con imagen) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/llava-qwen-0.5b-svd-mamba-scienceqa` | No disponible (base 0,5B; artefacto 229,74 MB) | No disponible | 43,75 % accuracy / 4,34 PPL | MIT | Hugging Face (68 descargas) |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (profesor) | ~0,5B | No disponible | 63,75 % accuracy / 2,45 PPL (segun el autor) | No disponible en la informacion | Hugging Face |
| Otros VLMs de ~0,5B (p. ej. variantes Qwen-VL pequenas) | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo solo ha sido ajustado y evaluado en ScienceQA (subconjunto con imagenes, validacion); no hay evidencia de generalizacion fuera de ese dominio.
- La caida respecto al profesor es sustancial: 43,75 % frente a 63,75 % de accuracy (-20 puntos), por lo que no es un sustituto directo del base en tareas STEM.
- La perplejidad final (4,34) sigue siendo casi el doble que la del profesor (2,45), lo que sugiere calibracion degradada.
- Solo soporta ingles.
- No hay informacion sobre tool calling, agentes, modo de razonamiento ni capacidades multilingues; no deben asumirse.
- El checkpoint no contiene pesos completos: requiere el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` y la libreria NeuralOps para cargarse, lo que limita su portabilidad a ecosistemas estandar (transformers, vLLM, llama.cpp).
- Los resultados de benchmarks estan marcados como no verificados (`verified: false`) en el model-index.
- Licencia MIT declarada, pero el enlace de licencia apunta al repositorio GitHub del proyecto NeuralOps; conviene revisar las condiciones del modelo base antes de uso comercial.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; en un modelo de 0,5B con destilacion limitada (62 pasos) es esperable un riesgo elevado en preguntas abiertas.
- Sesgos conocidos: no documentados.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/llava-qwen-0.5b-svd-mamba-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion del operador SVDMamba: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/svd/svd_mamba.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
