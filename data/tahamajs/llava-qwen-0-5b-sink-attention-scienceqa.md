# tahamajs/llava-qwen-0.5b-sink-attention-scienceqa

## Resumen

`llava-qwen-0.5b-sink-attention-scienceqa` es un checkpoint experimental de un modelo vision-lenguaje (VLM) multimodal derivado de `llava-hf/llava-interleave-qwen-0.5b-hf`, publicado por el autor `tahamajs` dentro de su proyecto NeuralOps "Attention Surgery Zoo". No es un modelo entrenado desde cero: se trata de una cirugia de atencion sobre un VLM ya existente, en la que se sustituye el mecanismo de atencion cuadratico por una variante `SinkAttention` (estilo StreamingLLM, con tokens sumidero y cache KV deslizante) en 18 de las 24 capas del decodificador Qwen2, dejando 6 capas ancla cuadraticas.

El proposito del checkpoint es demostrar la viabilidad de operadores de atencion adaptativos sobre arquitecturas multimodales pequenas, evaluandolo en el subconjunto con imagenes de ScienceQA (razonamiento visual STEM). El resultado declarado es modesto: 28,12 % de exactitud y perplejidad 1,21, frente a un 63,75 % del modelo profesor original en el mismo benchmark. Su relevancia es mas metodologica (investigacion sobre cirugia de atencion y destilacion de conocimiento) que practica para produccion.

El modelo tiene 0,5 mil millones de parametros en su base, arquitectura LLaVA-Interleave (torre de vision SigLIP congelada + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas, D=1024, H=16, head_dim=64), licencia MIT y un artefacto de pesos de 370,62 MB en formato safetensors FP16 (solo pesos de atencion modificados).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA-Interleave: torre de vision SigLIP (27 capas, congelada) + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64) con `SinkAttention` en 18/24 capas |
| Parametros totales | 0,5 mil millones (base `llava-interleave-qwen-0.5b-hf`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (artefacto publicado en FP16) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors FP16 (`attention_weights.safetensors`, 714 tensores, solo pesos de atencion modificados) |

## Arquitectura y entrenamiento

La arquitectura base es LLaVA-Interleave sobre Qwen2-0.5B: un codificador visual SigLIP congelado de 27 capas, un proyector multimodal MLP de 2 capas y un decodificador Qwen2 de 24 capas con dimension oculta 1024, 16 cabezas de atencion y `head_dim` 64. La modificacion aplicada es una cirugia de atencion: se reemplaza la atencion cuadratica estandar por `SinkAttention` en 18 de las 24 capas (esquema `hybrid_3_1`), manteniendo 6 capas ancla cuadraticas en los indices `[3, 7, 11, 15, 19, 23]`. La implementacion de `SinkAttention` sigue el paradigma StreamingLLM: la secuencia completa de `hidden_states` se usa para las consultas (Q), mientras que K/V se acumulan en cache y se podan a `[primeros num_sink_tokens] ++ [ultimos window_size - num_sink_tokens]`, preservando las posiciones absolutas para el enmascaramiento causal. Funciona tanto en modo bidireccional como causal.

Quedan congelados el `vision_tower` (SigLIP, 27 capas), el `multi_modal_projector`, las 6 capas ancla, los MLP del decodificador y los embeddings. El entrenamiento consistio en una destilacion de conocimiento en dos etapas sobre el dataset `derek-thomas/ScienceQA`: 376 pasos de optimizacion en total (etapa 1: 179; etapa 2: 197), 120,1 segundos de entrenamiento en una NVIDIA GeForce RTX 3090 (24 GB) con un pico de VRAM de 11.903 MB. El artefacto serializado es un delta quirurgico de 370,62 MB (388.627.152 bytes) frente a los 1,66 GB del modelo base completo en FP16, lo que supone un ahorro de 1,30 GB (-78,2 %, 4,59x mas pequeno).

## Capacidades

- Generacion de texto a partir de imagen y texto (`image-text-to-text`), orientada a preguntas visuales sobre contenido STEM.
- Razonamiento visual multimodal de preguntas y respuestas (VQA) en el dominio de ScienceQA.
- Conversacion multimodal con plantilla de chat (`chat_template.json` incluido).
- Soporte de atencion con tokens sumidero y cache KV deslizante para secuencias largas, con posiciones absolutas preservadas.
- Capacidad de ejecucion con pesos quirurgicos parciales (solo atencion) sobre el modelo base.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita.
- Capacidades multilingues: solo ingles.
- Capacidades especiales (modo thinking, audio, etc.): no disponibles.

## Casos de uso

- Investigacion sobre cirugia de atencion: el checkpoint sirve como caso de estudio reproducible para medir el impacto de sustituir atencion cuadratica por `SinkAttention` en un VLM pequeno, con telemetria de entrenamiento y manifiesto quirurgico incluidos.
- Experimentos de destilacion de conocimiento multimodal: el par profesor (63,75 %) frente a estudiante (28,12 %) permite analizar la brecha de rendimiento tras destilar con solo 376 pasos en una RTX 3090.
- Evaluacion de operadores adaptativos en la libreria NeuralOps: se puede cargar mediante `neuralops.hub.load_surgeried_model` para comparar el registro `sink_attention` frente a otros operadores del zoo.
- Prototipado de VQA STEM en entornos con recursos muy limitados: con 0,5B de parametros y un artefacto de 370 MB, es viable en GPU de consumo para pruebas de concepto, aunque su exactitud de 28,12 % no es apta para uso real.
- Analisis de compresion de artefactos: el delta de pesos de atencion (78,2 % menos que el base FP16) sirve para estudiar estrategias de empaquetado quirurgico en repositorios de modelos.
- Docencia y formacion tecnica: como ejemplo didactico de arquitectura LLaVA-Interleave, proyector multimodal y tecnicas StreamingLLM aplicadas a decodificadores Qwen2.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` (no verificados):

| Metrica | Profesor base | Pre-KD / zero-shot | Post-KD / final | Delta |
|---|---:|---:|---:|---:|
| Exactitud (%) en ScienceQA (subconjunto STEM con imagen, validacion) | 63,75 | 30,00 | 28,12 | -1,88 |
| Perplejidad en ScienceQA (subconjunto STEM con imagen, validacion) | 2,45 | 4,57 | 1,21 | -3,36 |

Observacion: la exactitud final (28,12 %) es inferior al baseline zero-shot (30,00 %) y muy inferior al profesor (63,75 %), mientras que la perplejidad mejora notablemente (de 4,57 a 1,21). El autor no publica resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el entrenamiento uso 11.903 MB de pico en una RTX 3090; para inferencia en FP16 con el base de 0,5B se estima un consumo del orden de 1-2 GB mas el coste de la torre SigLIP, aunque no se proporciona una cifra oficial de inferencia.
- GPU recomendadas: NVIDIA GeForce RTX 3090 (24 GB) fue la usada en entrenamiento; cualquier GPU con al menos 8-12 GB deberia ser suficiente para inferencia en FP16 o cuantizada, si bien no hay datos oficiales.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas de 8 GB o superiores (RTX 3060, RTX 4070, etc.), aunque no hay mediciones publicadas.
- Opciones de despliegue: la model card solo documenta la carga via `neuralops.hub.load_surgeried_model`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato delta quirurgico (`attention_only_fp16` + `surgical_manifest.json`) requiere el runtime NeuralOps para reconstruir el modelo completo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/llava-qwen-0.5b-sink-attention-scienceqa` | 0,5B | No disponible | 28,12 % acc / 1,21 PPL (declarado) | MIT | Hugging Face, runtime NeuralOps |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (profesor) | 0,5B | No disponible | 63,75 % acc / 2,45 PPL (declarado por el autor) | No disponible en la informacion | Hugging Face |
| Otros VLM de ~0,5B (p. ej. familias Qwen-VL o SmolVLM) | ~0,5B | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base del que deriva, ya que la informacion proporcionada no incluye datos de otros modelos de la misma categoria.

## Limitaciones y advertencias

- Rendimiento muy bajo: 28,12 % de exactitud en ScienceQA, por debajo incluso del baseline zero-shot (30,00 %) y menos de la mitad del profesor (63,75 %). No es adecuado para uso en produccion.
- Sesgos: no se documentan sesgos especificos, pero al estar entrenado solo con ScienceQA en ingles, el dominio y la distribucion de datos son muy restringidos.
- Riesgo de alucinacion: alto en preguntas fuera del dominio STEM o en idiomas distintos del ingles, dado el ajuste tan limitado (376 pasos).
- Limitaciones de contexto e idioma: solo ingles; la longitud de contexto no esta documentada.
- Restricciones de licencia: MIT, uso comercial permitido segun la licencia, pero el modelo base (`llava-hf/llava-interleave-qwen-0.5b-hf`) tiene su propia licencia que debe verificarse por separado antes de un uso comercial.
- Caveat de despliegue: el repositorio contiene solo pesos de atencion modificados (`attention_only_fp16`) y un manifiesto quirurgico; no es un checkpoint autonomo y requiere el runtime NeuralOps y el modelo base para funcionar.
- Los resultados de benchmarks estan marcados como no verificados (`verified: false`) en el `model-index`.
- El repositorio tiene muy poca traccion (38 descargas, 0 likes) y fue creado en noviembre de 2026; no hay evidencia de mantenimiento continuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/llava-qwen-0.5b-sink-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion de SinkAttention: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/adaptive/sink_attention.py
- Licencia MIT: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
