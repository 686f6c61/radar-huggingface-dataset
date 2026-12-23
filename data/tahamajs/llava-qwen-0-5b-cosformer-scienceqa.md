# tahamajs/llava-qwen-0.5b-cosformer-scienceqa

## Resumen

`tahamajs/llava-qwen-0.5b-cosformer-scienceqa` es un checkpoint multimodal de tipo vision-language derivado de `llava-hf/llava-interleave-qwen-0.5b-hf`, publicado por el autor tahamajs dentro del proyecto NeuralOps. No es un modelo entrenado desde cero, sino el resultado de una "cirugia de atencion" (attention surgery) sobre un VLM ya existente: se sustituye la atencion cuadratica de 18 de las 24 capas del decodificador Qwen2 por un operador lineal Cosformer, manteniendo congelados el tower de vision SigLIP, el proyector MLP y seis capas ancla cuadraticas. El objetivo es reducir el coste computacional de la atencion en un VLM pequeno (0,5B parametros) y recuperar calidad mediante destilacion de conocimiento.

El modelo se ha ajustado sobre el subconjunto con imagenes de ScienceQA (preguntas de tipo STEM con soporte visual) y declara una precision del 45,00 % y una perplejidad de 3,38 en validacion, frente a un 30,63 % y 121,07 en el estado previo a la destilacion. Su relevancia actual es fundamentalmente metodologica: sirve como ejemplo reproducible de sustitucion de atencion en modelos multimodales de borde, empaquetado como delta de pesos de 184,78 MB en lugar de los 1,66 GB del modelo base completo.

La ficha se apoya en la model card y en el model-index publicados por el autor; los resultados de benchmark estan declarados como no verificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM LLaVA: tower de vision SigLIP congelado (27 capas) + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64) con atencion lineal Cosformer en 18/24 capas |
| Parametros totales | 0,5B (heredados del modelo base `llava-interleave-qwen-0.5b-hf`); el delta guardado contiene los pesos de atencion de 18 capas |
| Parametros activos | No aplica (arquitectura densa, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en FP16 safetensors) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, delta quirurgico de 184,78 MB) + manifiesto y ficheros de tokenizer/procesador |

## Arquitectura y entrenamiento

El modelo parte de LLaVA Interleave con Qwen 0.5B: un tower de vision SigLIP congelado, un proyector de dos capas que mapea embeddings visuales al espacio del decodificador, y un transformer Qwen2 de 24 capas con dimension oculta 1024, 16 cabezas y dimension de cabeza 64. Sobre esa base se aplica un reemplazo selectivo de atencion: 18 de las 24 capas del decodificador pasan a usar `CosformerAttention` (familia de atencion lineal), mientras que 6 capas ancla `[3, 7, 11, 15, 19, 23]` conservan atencion cuadratica, siguiendo un patron hibrido `hybrid_3_1`. Los MLP, embeddings, proyector y tower de vision permanecen congelados; solo se modifican y guardan las subcapas `self_attn` de las 18 capas intervenidas junto con los layernorms del decodificador.

El ajuste se realiza por destilacion de conocimiento con la arquitectura de cache offline de representaciones de NeuralOps, en una unica NVIDIA GeForce RTX 3090 (24 GB) con 0 MB de VRAM dedicada al profesor. El proceso consta de 101 pasos de optimizacion (33 en la etapa 1 y 68 en la etapa 2), con una duracion total de 120,5 s y un pico de VRAM de 19.937 MB. El dataset de evaluacion y ajuste es `derek-thomas/ScienceQA`, en el subconjunto de preguntas STEM con imagen. No se especifica el numero de tokens de entrenamiento ni la composicion completa del dataset de destilacion.

## Capacidades

- Generacion de texto condicionada por imagen (pipeline `image-text-to-text`), orientada a respuesta a preguntas visuales.
- Razonamiento visual de tipo STEM sobre figuras y diagramas, entrenado especificamente en ScienceQA.
- Formato conversacional con plantilla de chat (`chat_template.json`).
- Razonamiento de un solo turno orientado a eleccion de opcion; no hay evidencia de soporte de tool calling ni de function calling.
- No se declara soporte de agentes ni de razonamiento multi-paso.
- Capacidad multilingue limitada al ingles.
- No se declaran capacidades de audio, thinking mode ni vision de video.

## Casos de uso

- Evaluacion de tecnicas de atencion lineal en VLMs: el checkpoint permite comparar directamente la precision de Cosformer frente a la atencion cuadratica del modelo base en el mismo subconjunto de ScienceQA (45,00 % frente a 63,75 % del profesor).
- Investigacion academica sobre destilacion de representaciones: el delta de 184,78 MB y el manifiesto quirurgico permiten reproducir el experimento de sustitucion de atencion con 18 capas modificadas y 6 anclas.
- Prototipado de VLM de borde: al derivar de un modelo de 0,5B y empaquetarse como delta de 184,78 MB, es util para validar pipelines multimodales en entornos con restricciones de memoria antes de escalar a modelos mayores.
- Clasificacion de preguntas STEM con imagen en entornos educativos: puede usarse como linea base para responder preguntas de opcion multiple sobre figuras cientificas, siempre que se acepte la precision declarada del 45 %.
- Pruebas de regresion de operadores de atencion: sirve como caso de test en librerias de atencion lineal para verificar la integracion de `CosformerAttention` en un decodificador Qwen2 con proyector multimodal.
- Referencia para auditoria de artefactos: el repositorio incluye manifiesto quirurgico, metricas de entrenamiento y auditoria de ficheros, lo que lo hace util como plantilla de trazabilidad en publicaciones de modelos derivados.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados, `verified: false`) sobre ScienceQA, subconjunto de preguntas STEM con imagen, split de validacion:

| Metrica | Profesor (baseline) | Pre-KD / zero-shot | Post-KD / final | Delta |
|---|---:|---:|---:|---:|
| Precision (%) | 63,75 | 30,63 | 45,00 | +14,37 |
| Perplejidad | 2,45 | 121,07 | 3,38 | -117,69 |

Telemetria de entrenamiento declarada: 101 pasos de optimizacion (33 en etapa 1, 68 en etapa 2), 120,5 s de duracion, 19.937 MB de VRAM pico en una RTX 3090 de 24 GB.

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base es de 0,5B parametros y el delta guardado ocupa 184,78 MB en FP16, por lo que la inferencia completa en FP16 deberia situarse en el rango de 1 a 2 GB de VRAM sumando tower de vision, proyector y decodificador.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM es suficiente en teoria para un modelo de 0,5B; el autor uso una RTX 3090 (24 GB) para el proceso de destilacion, con un pico de 19.937 MB.
- Cabe en GPU consumer: si, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares; no se proporcionan mediciones concretas de latencia por GPU.
- Opciones de despliegue: la model card solo documenta carga mediante la API `neuralops.hub.load_surgeried_model` de la libreria NeuralOps. No se declara soporte de vLLM, llama.cpp, Ollama ni TGI, y al tratarse de un delta quirurgico con atencion Cosformer no es directamente compatible con runtimes estandar sin reconstruir los pesos completos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/llava-qwen-0.5b-cosformer-scienceqa` | 0,5B (delta de 184,78 MB) | No disponible | ScienceQA (subconjunto con imagen, val): 45,00 % accuracy, PPL 3,38 | MIT | Hugging Face, libreria NeuralOps |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (modelo base) | 0,5B | No disponible en esta ficha | No disponible en esta ficha; actua como profesor con 63,75 % en ScienceQA segun el autor | No disponible en esta ficha | Hugging Face |
| LLaVA-Interleave Qwen 0.5B con atencion cuadratica sin destilar | 0,5B | No disponible | 30,63 % accuracy y PPL 121,07 (pre-KD, segun el autor) | No disponible en esta ficha | Derivado del base |

No se dispone de datos suficientes para comparar con otros VLMs de tamano similar (por ejemplo, variantes de SmolVLM o PaliGemma) en las mismas condiciones de evaluacion.

## Limitaciones y advertencias

- Precision limitada: el 45,00 % en ScienceQA (subconjunto con imagen) esta muy por debajo del 63,75 % del modelo profesor; no es adecuado para tareas STEM donde se requiera alta exactitud.
- Resultados no verificados: el model-index marca `verified: false`; las cifras proceden del propio autor y no han sido replicadas de forma independiente.
- Idioma: solo ingles; no hay evaluacion en castellano ni en otros idiomas.
- Contexto: no se documenta la longitud de contexto soportada, lo que impide planificar usos con conversaciones largas o documentos extensos.
- Dependencia de la libreria NeuralOps: la carga requiere `neuralops.hub.load_surgeried_model`; no se documenta compatibilidad con transformers, vLLM o llama.cpp, lo que complica el despliegue en produccion.
- Naturaleza de delta quirurgico: el repositorio contiene pesos modificados de atencion y layernorms, no el modelo completo; es necesario reconstruir el checkpoint a partir del base `llava-interleave-qwen-0.5b-hf`.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni de tasas de alucinacion; en un VLM de 0,5B ajustado por destilacion sobre un dominio estrecho, el riesgo en dominios fuera de ScienceQA es alto.
- Sesgos: no se documentan analisis de sesgos; el ajuste sobre ScienceQA puede inducir sesgo hacia el formato de opcion multiple y hacia el dominio STEM.
- Licencia MIT: permite uso comercial, pero la licencia del modelo base y de los componentes de vision no se detalla en la informacion disponible y debe verificarse antes de un despliegue comercial.
- Uso en produccion: el autor no declara garantias de robustez, seguridad ni soporte; se recomienda tratar el checkpoint como artefacto de investigacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/llava-qwen-0.5b-cosformer-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion de CosformerAttention: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/linear/cosformer.py
- Licencia MIT del proyecto: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
