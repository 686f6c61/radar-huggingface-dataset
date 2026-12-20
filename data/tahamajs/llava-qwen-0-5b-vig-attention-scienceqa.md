# tahamajs/llava-qwen-0.5b-vig-attention-scienceqa

## Resumen

`llava-qwen-0.5b-vig-attention-scienceqa` es un checkpoint multimodal de tipo vision-language model publicado por el usuario `tahamajs` dentro de su proyecto NeuralOps ("Attention Surgery Zoo"). No es un modelo entrenado desde cero: parte del modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` (torre de vision SigLIP congelada, proyector MLP de dos capas y decodificador Qwen2 de 24 capas con D=1024 y H=16) y sustituye el mecanismo de atencion en 18 de las 24 capas por un operador propio denominado `vig_attention` (ViGAttention), inspirado en Vision GNN.

El objetivo del experimento es evaluar el impacto de una "cirugia de atencion" (reemplazo del operador de atencion estandar por uno hibrido de grafos y atencion lineal) combinada con destilacion de conocimiento sobre un subconjunto de ScienceQA con imagenes. El resultado es un artefacto muy pequeno (148,74 MB de pesos safetensors frente a 1,66 GB del base en FP16, una reduccion del 91,3 %) que conserva solo los deltas de atencion modificados y los layernorms entrenados.

Su relevancia es fundamentalmente de investigacion: sirve como banco de pruebas reproducible para medir el coste en calidad de sustituir atencion cuadratica por atencion lineal/grafos en un VLM pequeno, y como ejemplo de empaquetado modular de pesos quirurgicos. No es un modelo pensado para produccion: la precision reportada en ScienceQA es del 36,88 % frente al 63,75 % del profesor original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA interleave: torre de vision SigLIP congelada (27 capas) + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64); atencion sustituida por ViGAttention en 18/24 capas (esquema `hybrid_3_1`) |
| Parametros totales | No disponible de forma explicita; el modelo base es de ~0,5B y el artefacto guardado contiene 318 tensores de atencion en FP16 (148,74 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en FP16; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (solo deltas de atencion en FP16) + `surgical_manifest.json` (esquema `neuralops.surgery/v2`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de `llava-interleave-qwen-0.5b-hf`: un VLM clasico con torre de vision SigLIP congelada, un proyector MLP de dos capas que mapea embeddings visuales al espacio del decodificador, y un decodificador Qwen2 de 24 capas. La intervencion quirurgica reemplaza la auto-atencion en 18 de esas 24 capas por `ViGAttention`, un operador que combina dos ramas paralelas: una rama de grafo con atencion dispersa (ventana local mas un token ancla inicial) y una rama lineal con kernel softplus y normalizacion L2 de complejidad O(N) en memoria, fusionadas mediante una compuerta aprendida por cabeza y por token. Se mantienen como anclas cuadraticas las capas 3, 7, 11, 15, 19 y 23 (patron `hybrid_3_1`). Quedan congelados y excluidos del artefacto la torre de vision, el proyector, los MLP del decodificador y los embeddings.

El entrenamiento combina cirugia de atencion con destilacion de conocimiento desde el modelo base (profesor) sobre el split de validacion del subconjunto con imagenes de `derek-thomas/ScienceQA`. Se realizaron 172 pasos de optimizacion en dos etapas (51 en la etapa 1 y 121 en la etapa 2), con una duracion total de 120,7 s y un pico de VRAM de 6609 MB en una NVIDIA GeForce RTX 3090. No se documentan el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto condicionada por imagen (pipeline `image-text-to-text`) en formato conversacional.
- Respuesta a preguntas visuales de tipo STEM, entrenado especificamente sobre el subconjunto con imagenes de ScienceQA.
- Soporte de plantilla de chat (`chat_template.json` incluido en el repositorio).
- Procesamiento de imagenes mediante preprocesador propio (`preprocessor_config.json`).
- Razonamiento multimodal basico limitado al dominio cientifico del dataset de evaluacion.
- No se documenta soporte de tool calling, function calling, agentes, modo thinking, audio ni capacidades multilingues mas alla del ingles.

## Casos de uso

- Investigacion sobre atencion lineal en VLMs: el checkpoint permite comparar directamente, con el mismo modelo base y el mismo dataset, el coste de reemplazar atencion cuadratica por ViGAttention en 18 de 24 capas, usando las metricas de accuracy y perplejidad ya publicadas como referencia.
- Reproduccion de experimentos de "attention surgery": el `surgical_manifest.json` y el esquema `neuralops.surgery/v2` documentan exactamente que tensores se modificaron, lo que facilita replicar o extender la intervencion a otras capas o a otros operadores del zoo.
- Evaluacion de destilacion de conocimiento en modelos pequenos: el par de metricas pre-KD (35,00 % de accuracy, PPL 5,95) y post-KD (36,88 %, PPL 3,05) sirve como caso de estudio de cuanto recupera la destilacion tras una cirugia agresiva.
- Prototipado de carga modular de pesos: el artefacto de 148,74 MB demuestra un flujo de distribucion de solo deltas de atencion sobre un modelo base congelado, util para pipelines de despliegue con almacenamiento limitado.
- Docencia y formacion en arquitecturas multimodales: al ser un modelo de 0,5B con intervenciones acotadas y trazabilidad completa, es adecuado para explicar el funcionamiento de un VLM LLaVA y de mecanismos de atencion hibridos en un entorno de laboratorio.
- Linea base negativa en benchmarks de razonamiento visual: su accuracy del 36,88 % en ScienceQA permite calibrar cuanto margen de mejora queda frente a VLMs de mayor escala en tareas STEM con imagen.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados):

| Metrica | Profesor (base) | Pre-KD / zero-shot | Post-KD / final | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) en ScienceQA (subconjunto con imagen, validation) | 63,75 | 35,00 | 36,88 | +1,88 |
| Perplejidad en ScienceQA (subconjunto con imagen, validation) | 2,45 | 5,95 | 3,05 | -2,90 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- El autor reporta un pico de 6609 MB de VRAM durante el entrenamiento (172 pasos) en una NVIDIA GeForce RTX 3090 de 24 GB.
- Para inferencia, el modelo base es de ~0,5B, por lo que cabe con holgura en GPU de consumo; no se proporcionan cifras de VRAM de inferencia medidas.
- GPU recomendadas: no disponibles de forma explicita; por tamano del modelo base, cualquier GPU con 8 GB o mas deberia ser suficiente, pero no hay datos confirmados.
- Opciones de despliegue: la model card solo documenta la API publica de NeuralOps (`neuralops.hub.load_surgeried_model`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y el formato de pesos quirurgico (solo deltas de atencion) no es un safetensors completo cargable por esos motores sin reconstruir el modelo base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en ScienceQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/llava-qwen-0.5b-vig-attention-scienceqa` | ~0,5B (base) | No disponible | 36,88 % accuracy, PPL 3,05 (subconjunto con imagen, validation) | MIT | Hugging Face, libreria `neuralops` |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (profesor) | ~0,5B | No disponible | 63,75 % accuracy, PPL 2,45 (segun el autor) | No disponible en la informacion | Hugging Face, transformers |
| Otros VLMs de ~0,5B (p. ej. variantes LLaVA-Qwen o SmolVLM) | ~0,5B | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base porque no se han proporcionado datos de terceros en la informacion disponible.

## Limitaciones y advertencias

- La accuracy en ScienceQA cae del 63,75 % del profesor al 36,88 % tras la cirugia y la destilacion: es una degradacion de casi 27 puntos porcentuales, inaceptable para uso en produccion.
- El checkpoint no es un modelo completo: contiene solo los deltas de atencion (318 tensores) y los layernorms entrenados; requiere cargar el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` y aplicar el manifiesto quirurgico con NeuralOps.
- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- Dominio muy restringido: entrenado y evaluado unicamente sobre el subconjunto con imagenes de ScienceQA; el rendimiento fuera de ese dominio no esta medido.
- Riesgo de alucinacion no evaluado; no se reportan metricas de fidelidad ni de calibracion.
- Las metricas del model-index estan marcadas como `verified: false`, es decir, son declaraciones del autor sin verificacion independiente.
- La licencia MIT se aplica al artefacto publicado, pero la licencia del modelo base debe verificarse por separado antes de cualquier uso comercial.
- No se documentan longitudes de contexto, cuantizaciones ni compatibilidad con motores de inferencia estandar, lo que complica su integracion en stacks de produccion.
- El modelo es un experimento de investigacion con 65 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni mantenimiento continuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/llava-qwen-0.5b-vig-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion de ViGAttention: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/modern/vig_attention.py
- Licencia MIT del proyecto: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
