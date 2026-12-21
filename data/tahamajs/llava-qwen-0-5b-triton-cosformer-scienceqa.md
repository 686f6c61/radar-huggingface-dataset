# tahamajs/llava-qwen-0.5b-triton-cosformer-scienceqa

## Resumen

`llava-qwen-0.5b-triton-cosformer-scienceqa` es un checkpoint multimodal de tipo vision-language model publicado por el usuario tahamajs dentro del proyecto NeuralOps, una libreria de cirugia de atencion y compresion de modelos. Se construye sobre `llava-hf/llava-interleave-qwen-0.5b-hf` y sustituye la atencion cuadratica de 18 de las 24 capas del decodificador Qwen2 por una atencion lineal acelerada con Triton (`TritonCosformerAttention`), manteniendo seis capas como anclas cuadraticas en un patron `hybrid_3_1`.

El modelo no es un entrenamiento desde cero, sino un artefacto de "attention surgery": el torre de vision SigLIP, el proyector MLP de dos capas, los MLP del decodificador y los embeddings permanecen congelados, y solo se guardan los pesos de atencion modificados junto con los layernorms reentrenados. El resultado se evalua en el subconjunto con imagen de ScienceQA (validacion), donde declara un 42,5 % de exactitud y una perplejidad de 3,17 tras destilacion de conocimiento, frente a un 39,38 % y PPL 238,57 antes de la destilacion.

Su relevancia es fundamentalmente experimental: demuestra que es posible reemplazar atencion cuadratica por atencion lineal cosformer en un VLM pequeno (0,5B) con un artefacto resultante de 144,22 MB, un 91,5 % menor que el checkpoint FP16 completo (1,66 GB). No obstante, el rendimiento queda muy por debajo del profesor original (63,75 % de exactitud), por lo que debe tratarse como una prueba de concepto de tecnicas de compresion y no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA interleaved: vision tower SigLIP congelado (27 capas) + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64), con atencion lineal TritonCosformer en 18/24 capas |
| Parametros totales | No disponible de forma explicita; el modelo base es de 0,5B y el artefacto guardado contiene 174 tensores de atencion en FP16 (144,22 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP16 (formato de pesos guardado); no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, `weights_format=attention_only_fp16`), acompanado de `surgical_manifest.json` |

## Arquitectura y entrenamiento

La arquitectura parte de `llava-interleave-qwen-0.5b-hf`: una torre de vision SigLIP de 27 capas congelada, un proyector MLP de dos capas que mapea embeddings visuales al espacio del lenguaje y un decodificador Qwen2 de 24 capas con dimension oculta 1024, 16 cabezas y head_dim 64. Sobre esa base, NeuralOps aplica una cirugia selectiva: reemplaza el modulo `self_attn` en 18 de las 24 capas por `TritonCosformerAttention`, una implementacion de atencion lineal cosformer escrita en Triton con autograd completo, soporte de RoPE y atencion enmascarada. Las capas `[3, 7, 11, 15, 19, 23]` se conservan como anclas cuadraticas, configurando un patron hibrido `hybrid_3_1`.

El entrenamiento se realiza en dos etapas de destilacion de conocimiento sobre ScienceQA (subconjunto con imagen, validacion), con 233 pasos de optimizacion en total (76 en la etapa 1 y 157 en la etapa 2), 120,3 segundos de duracion y un pico de 12.465 MB de VRAM en una NVIDIA GeForce RTX 3090. Solo se actualizan los pesos de atencion modificados y los layernorms del decodificador; el resto de componentes permanece congelado. La destilacion reduce la perplejidad de 238,57 a 3,17 y sube la exactitud de 39,38 % a 42,50 %, pero el profesor original alcanza 63,75 % y PPL 2,45, lo que deja una brecha de mas de 21 puntos porcentuales en exactitud.

## Capacidades

- Generacion de texto condicionada por imagen (image-text-to-text) en formato conversacional.
- Razonamiento visual sobre preguntas de tipo STEM, orientado al formato de ScienceQA (pregunta con opciones y respuesta por letra).
- Soporte de plantilla de chat (`chat_template.json`) para conversaciones de un turno o multiturno.
- Capacidad de procesamiento de imagenes mediante el preprocesador SigLIP configurado en el repositorio.
- No se documenta soporte de tool calling, function calling ni comportamiento agentico.
- No se documenta modo de razonamiento explicito (etiquetas think) ni capacidades de audio o video.
- Multilingue: no; el modelo declara unicamente ingles.

## Casos de uso

- Investigacion en compresion de modelos: sirve como referencia reproducible para medir el impacto de sustituir atencion cuadratica por atencion lineal cosformer en un VLM de 0,5B, comparando exactitud y perplejidad antes y despues de la destilacion.
- Experimentos de destilacion de conocimiento: el par de metricas pre-KD (39,38 %, PPL 238,57) y post-KD (42,50 %, PPL 3,17) permite evaluar recetas de KD sobre arquitecturas hibridas con pocos pasos de optimizacion.
- Prototipado de atencion lineal en Triton: util para validar la implementacion `TritonCosformerAttention` con autograd, RoPE y mascaras en un caso real de vision-lenguaje antes de escalar a modelos mayores.
- Evaluacion de artefactos quirurgicos: el `surgical_manifest.json` y el formato `attention_only_fp16` permiten estudiar flujos de carga modular de pesos delta en pipelines de investigacion.
- Docencia y divulgacion tecnica: ejemplo didactico de cirugia de atencion y de como se degrada el rendimiento al comprimir un VLM pequeno.
- Linea base negativa en benchmarks STEM: util como referencia de lo que NO debe esperarse de un modelo linealizado sin destilacion extensiva, frente al profesor de 63,75 %.
- No es adecuado para atencion al cliente, generacion de codigo en produccion ni tareas generales de VQA fuera del dominio ScienceQA.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Metrica | Profesor (baseline) | Pre-KD / zero-shot | Post-KD / final | Delta |
|---|---:|---:|---:|---:|
| Exactitud (%) en ScienceQA (subconjunto con imagen, validacion) | 63,75 | 39,38 | 42,50 | +3,12 |
| Perplejidad en ScienceQA (subconjunto con imagen, validacion) | 2,45 | 238,57 | 3,17 | -235,40 |

Telemetria de entrenamiento declarada: 233 pasos de optimizacion (76 etapa 1, 157 etapa 2), 120,3 s de duracion, 12.465 MB de VRAM pico en RTX 3090, marca temporal 2026-11-11T10:58:28Z.

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el artefacto de pesos de atencion ocupa 144,22 MB en FP16 y el paquete completo 159,41 MB, pero para ejecutar el modelo completo hay que cargar tambien la torre SigLIP y el decodificador Qwen2 del checkpoint base (1,66 GB en FP16).
- GPU recomendadas: cualquier GPU con al menos ~4 GB de VRAM para el modelo completo en FP16; el autor uso una RTX 3090 (24 GB) para el entrenamiento con 12.465 MB de pico.
- Cabe en GPU de consumo: si, en tarjetas tipo RTX 3060, RTX 4060 o superiores con >= 4 GB de VRAM en FP16.
- Opciones de despliegue: la model card solo documenta carga mediante la API publica de NeuralOps (`neuralops.hub.load_surgeried_model`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/llava-qwen-0.5b-triton-cosformer-scienceqa` | 0,5B (base) | No disponible | 42,50 % exactitud, PPL 3,17 | MIT | Hugging Face (62 descargas) |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (profesor) | 0,5B | No disponible | 63,75 % exactitud, PPL 2,45 | No disponible en la informacion | Hugging Face |
| Otros VLM de ~0,5B (p. ej. variantes LLaVA-Qwen) | ~0,5B | No disponible | No disponible | Variable | Variable |

La comparativa directa con el profesor muestra una perdida de 21,25 puntos porcentuales de exactitud a cambio de un artefacto 11,80 veces mas pequeno (144,22 MB frente a 1,66 GB). No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Brecha de rendimiento frente al profesor: 42,50 % frente a 63,75 % de exactitud en ScienceQA; mas de 21 puntos porcentuales de degradacion.
- Entrenamiento muy corto: solo 233 pasos de optimizacion en 120,3 s, lo que sugiere convergencia incompleta y alto riesgo de sobreajuste al subconjunto de validacion.
- Metrica no verificada: el model-index marca `verified: false` para exactitud y perplejidad; los resultados son declarados por el autor.
- Dominio muy restringido: evaluado solo en el subconjunto con imagen de ScienceQA; no hay evidencia de generalizacion a otras tareas de VQA, generacion libre o codigo.
- Idioma: solo ingles; no se garantiza comportamiento en castellano ni en otros idiomas.
- Licencia MIT: permite uso comercial, pero el modelo base y los datos de ScienceQA pueden tener sus propias condiciones que no se detallan en la model card.
- Dependencia de la libreria NeuralOps: la carga requiere `neuralops.hub.load_surgeried_model`; no hay formatos estandar (GGUF, safetensors completos) listados para despliegue con herramientas convencionales.
- Artefacto parcial: `attention_weights.safetensors` contiene solo pesos de atencion y layernorms; el modelo completo requiere combinar con el checkpoint base, lo que complica la reproducibilidad.
- Riesgo de alucinacion: no evaluado; al tratarse de un modelo de 0,5B con destilacion limitada, el riesgo es alto en preguntas fuera de dominio.
- Longitud de contexto no documentada: no se puede garantizar el comportamiento en conversaciones largas.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/llava-qwen-0.5b-triton-cosformer-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion TritonCosformerAttention: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/linear/triton_cosformer.py
- Licencia MIT: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
