# tahamajs/llava-qwen-0.5b-adaptive-svd-attention-scienceqa

## Resumen

`tahamajs/llava-qwen-0.5b-adaptive-svd-attention-scienceqa` es un modelo de vision-lenguaje (VLM) derivado de `llava-hf/llava-interleave-qwen-0.5b-hf`, que combina un codificador visual SigLIP congelado, un proyector MLP de dos capas y un decodificador Qwen2 de 24 capas con dimension oculta D=1024 y 16 cabezas de atencion. Lo desarrolla Taha Majlesi dentro del proyecto NeuralOps, una coleccion de experimentos de "cirugia de atencion" orientada a mecanismos subcuadraticos.

La particularidad del modelo es que 18 de las 24 capas de atencion del decodificador han sido sustituidas por `adaptive_svd_attention` (atencion multi-cabeza con SVD adaptativa y proyecciones residuales factorizadas), manteniendo 6 capas cuadraticas de anclaje en los indices [3, 7, 11, 15, 19, 23] segun el patron `hybrid_3_1`. Posteriormente se destilo sobre preguntas con imagen del conjunto ScienceQA. Su relevancia radica en que documenta de forma medible el coste de sustituir atencion cuadratica por una alternativa factorizada en un VLM pequeno: la precision visual cae del 63,75 % del profesor al 40,00 % tras la destilacion, con una perplejidad de respuesta de 3,05 frente a 2,45 del profesor.

Es un artefacto de investigacion, no un modelo listo para produccion: el repositorio empaqueta unicamente los pesos de atencion y normalizacion (398,69 MB en FP16) que deben cargarse sobre el modelo base congelado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM LLaVA: SigLIP (vision encoder congelado) + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas con atencion `adaptive_svd_attention` en 18/24 capas (patron `hybrid_3_1`) |
| Parametros totales | No disponible (el decodificador tiene 24 capas, D=1024, H=16, d_h=64; los pesos empaquetados de atencion y layernorm suman 398,69 MB en FP16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos empaquetados en FP16) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (FP16) mas configuraciones de processor y tokenizer; requiere cargar sobre `llava-hf/llava-interleave-qwen-0.5b-hf` |

## Arquitectura y entrenamiento

El modelo parte de `llava-hf/llava-interleave-qwen-0.5b-hf`, donde los tokens de parche extraidos por el vision tower SigLIP se intercalan con los tokens de texto dentro de `language_model.model.layers`. En esta variante, el vision tower y el multi_modal_projector permanecen completamente congelados, de modo que el experimento aisla la capacidad de `adaptive_svd_attention` para gestionar el enrutamiento denso vision-texto. `AdaptiveSVDAttention` es una atencion multi-cabeza con descomposicion SVD adaptativa y proyecciones residuales factorizadas, implementada en `neuralops/layers/svd/adaptive_svd_attention.py`.

El entrenamiento consistio en destilacion de conocimiento sobre preguntas con imagen de `derek-thomas/ScienceQA`, en dos etapas: 85 pasos en la etapa 1 y 144 en la etapa 2, para un total de 229 pasos de optimizacion. La ejecucion duro 120,6 segundos con un pico de 18.025 MB de VRAM en una NVIDIA RTX 3090 de 24 GB. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion completa del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto condicionada por imagen (pipeline `image-text-to-text`), orientada a respuesta a preguntas visuales.
- Razonamiento visual multimodal en el dominio de ScienceQA (ciencia, con apoyo de imagen).
- Conversacion multi-turno segun los tags del repositorio (`conversational`), aunque el entrenamiento reportado se centra en VQA de ScienceQA.
- Capacidad multilingue limitada al ingles.
- No se documenta soporte de tool calling, function calling, modo agente, razonamiento multi-paso explicito, modo thinking, audio ni otras modalidades distintas de imagen y texto.

## Casos de uso

- Investigacion sobre atencion subcuadratica en VLMs: el modelo sirve como punto de comparacion controlado frente al profesor `llava-interleave-qwen-0.5b-hf` para medir la perdida de precision al sustituir 18 de 24 capas de atencion por una variante SVD factorizada.
- Evaluacion de tecnicas de destilacion post-cirugia: permite reproducir el salto de 31,25 % a 40,00 % de precision en ScienceQA y estudiar que hiperparametros de destilacion reducen la brecha con el profesor.
- Prototipado de asistentes educativos de ciencias en ingles: con 40 % de precision en ScienceQA es adecuado solo para demos internas y no para respuestas a usuarios finales sin supervision.
- Banco de pruebas de pipelines de carga modular: el flujo con `apply_qwen_attention_surgery` y `load_surgeried_model` sirve para validar integraciones de pesos quirurgicos sobre modelos base congelados.
- Analisis de eficiencia memoria/latencia en GPUs de consumo: el modelo cabe en una RTX 3090 de 24 GB durante el entrenamiento, lo que facilita experimentos de ablation en hardware asequible.
- Generacion de datos sinteticos de bajo coste para preentrenamiento de modelos mayores: util como generador debil en destilacion, siempre que se filtre la calidad de las respuestas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Metrica | Profesor (`llava-interleave-qwen-0.5b`) | Zero-shot pre-KD (`adaptive_svd_attention`) | Post-KD (`adaptive_svd_attention`) | Delta |
|---|---:|---:|---:|---:|
| Precision visual ScienceQA (%) | 63,75 | 31,25 | 40,00 | +8,75 |
| Perplejidad de respuesta condicionada por imagen | 2,45 | 10,22 | 3,05 | -7,17 |

Conjunto de evaluacion: `derek-thomas/ScienceQA`, subconjunto con imagen, split de validacion. Tarea: visual question answering. Telemetria de entrenamiento: 229 pasos, 120,6 s, pico de 18.025 MB de VRAM en RTX 3090 24 GB.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el entrenamiento requirio un pico de 18.025 MB en FP16 sobre una RTX 3090 de 24 GB, por lo que la inferencia en FP16 deberia caber holgadamente en GPUs de 16-24 GB.
- GPU recomendadas: NVIDIA RTX 3090 (validada por el autor para entrenamiento); cualquier GPU con al menos 16 GB de VRAM para inferencia en FP16.
- Cabe en GPU de consumo: si, en RTX 3090 y previsiblemente en RTX 4080/4090; no se documenta comportamiento en GPUs de 8-12 GB.
- Opciones de despliegue: carga mediante `transformers` (`LlavaForConditionalGeneration` + `AutoProcessor`) aplicando `apply_qwen_attention_surgery`, o mediante la API `neuralops.hub.load_surgeried_model`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/llava-qwen-0.5b-adaptive-svd-attention-scienceqa` | No disponible (decodificador Qwen2 24 capas, D=1024, H=16) | No disponible | 40,00 % precision visual, PPL 3,05 | MIT | Hugging Face, requiere modelo base |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (profesor) | No disponible | No disponible | 63,75 % precision visual, PPL 2,45 | No disponible en la informacion | Hugging Face |
| Otras variantes del Attention Zoo de NeuralOps | No disponible | No disponible | No disponible | MIT (repositorio NeuralOps) | Hugging Face |

No se dispone de datos de benchmarks de alternativas externas en la informacion proporcionada.

## Limitaciones y advertencias

- Brecha de rendimiento notable frente al profesor: 40,00 % frente a 63,75 % de precision en ScienceQA, lo que limita su uso en tareas reales de razonamiento visual.
- El repositorio no contiene un modelo completo: solo incluye `attention_weights.safetensors` (398,69 MB) y configuraciones de processor y tokenizer; es obligatorio descargar el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` y aplicar la cirugia de atencion antes de cargar los pesos.
- Dependencia de codigo externo (`scripts.benchmarks.qwen_zoo_train_mix` o el paquete `neuralops`) para reconstruir la arquitectura; sin ese codigo los pesos no son utilizables.
- Entrenado y evaluado unicamente en ingles y en el dominio de ScienceQA; el rendimiento fuera de ese dominio no esta medido.
- Riesgo de alucinacion no cuantificado; dado el tamano reducido del decodificador y la precision del 40 %, es esperable en preguntas abiertas.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia MIT, permisiva para uso comercial, pero el modelo base tiene su propia licencia que debe verificarse por separado.
- Resultados de benchmarks declarados por el autor y marcados como no verificados (`verified: false`).
- Artefacto de investigacion con 69 descargas y 0 likes en el momento de la consulta; sin soporte comunitario documentado.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/llava-qwen-0.5b-adaptive-svd-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion de `AdaptiveSVDAttention`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/svd/adaptive_svd_attention.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
