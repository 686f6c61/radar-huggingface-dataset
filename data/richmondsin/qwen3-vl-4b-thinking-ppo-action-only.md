# richmondsin/Qwen3-VL-4B-Thinking-PPO-Action-Only

## Resumen

Qwen3-VL-4B-Thinking-PPO-Action-Only es un ajuste fino del modelo multimodal Qwen/Qwen3-VL-4B-Thinking publicado por el usuario richmondsin en Hugging Face. Se distribuye como modelo completo (no como adaptador) tras fusionar un LoRA de rango 16 y alpha 32 en los pesos base, con un total de 4.437.815.808 parámetros y un repositorio de 8,9 GB en formato safetensors. La nomenclatura "PPO-Action-Only" sugiere un entrenamiento con optimización de política proximal centrado únicamente en las acciones generadas, aunque la model card no documenta el proceso de entrenamiento, el dataset ni la tarea concreta.

El modelo hereda la arquitectura Qwen3-VL, un transformer multimodal diseñado para entrada de imagen y texto y salida de texto, con capacidad de razonamiento en modo thinking. Al estar fusionado en bf16 sobre el modelo base, conserva las capacidades de visión, generación de texto y razonamiento del original, pero no se han publicado evaluaciones que cuantifiquen el efecto del ajuste. Es relevante para quienes experimentan con ajustes de RL sobre modelos de visión-lenguaje pequeños y quieren reproducir o inspeccionar un checkpoint ya fusionado sin gestionar adaptadores.

La información disponible es muy limitada: no se especifican licencia, idiomas, contexto, cuantizaciones ni resultados de benchmarks. Cualquier dato de arquitectura interna, entrenamiento o rendimiento que no aparezca en la model card debe considerarse no disponible y no debe inferirse sin verificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3-VL (image-text-to-text), derivada del modelo base Qwen/Qwen3-VL-4B-Thinking |
| Parametros totales | 4.437.815.808 |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (transformers) |
| Tamano del repositorio | 8,9 GB |
| LoRA fusionado | r 16, alpha 32, 252 modulos, escala 2, fusion en fp32, almacenamiento bf16 |
| SHA256 del adaptador | 53b32418d8834c4d7cd51b462824d2231eedc7bf2f778fda9fe7a3a44c02f21d |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-4B-Thinking, un transformer multimodal de la familia Qwen3-VL que procesa pares imagen-texto y genera texto, con un modo de razonamiento explícito (thinking). Sobre esa base se aplicó un adaptador LoRA de rango 16, alpha 32 y 252 módulos, que posteriormente se fusionó en los pesos mediante la regla W <- W + (lora_alpha / r) * B @ A, es decir, con escala 2, calculada en fp32 y almacenada en bf16. El resultado es un checkpoint completo que no requiere cargar el adaptador por separado.

No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, la tarea exacta de RL ni los hiperparámetros del PPO. El nombre "Action-Only" apunta a que la optimización se restringió a las acciones del modelo, pero se trata de una inferencia a partir del nombre y no de un dato confirmado. Tampoco se detalla si hubo RLHF, DPO u otras fases adicionales sobre el modelo base.

## Capacidades

- Generación de texto e imagen-texto a texto, heredada del modelo base Qwen3-VL-4B-Thinking.
- Razonamiento en modo thinking, según la denominación del modelo base; la model card no detalla su funcionamiento.
- Comprensión de imágenes y respuesta conversacional multimodal (pipeline image-text-to-text).
- Compatibilidad con endpoints de Hugging Face (tag endpoints_compatible) y con la librería transformers.
- Soporte de tool calling, agentes, multilingüismo, audio o matemáticas: no disponible en la información proporcionada.
- Capacidades específicas adquiridas con el ajuste PPO: no documentadas.

## Casos de uso

- Investigación sobre RL multimodal: el checkpoint permite inspeccionar el efecto de un LoRA fusionado entrenado con PPO sobre un modelo de visión-lenguaje de 4B, sin necesidad de reconstruir el adaptador.
- Reproducción de experimentos: al incluir el SHA256 del adaptador y la regla de fusión, sirve para verificar que la fusión se realizó correctamente en fp32 y bf16.
- Evaluación comparativa frente al modelo base: útil para medir si el ajuste "Action-Only" altera el comportamiento en tareas de descripción de imágenes o respuesta a preguntas visuales.
- Prototipado de asistentes visuales: puede desplegarse con transformers para probar interacciones imagen-texto en entornos de desarrollo con recursos moderados (4,4B parámetros).
- Docencia y formación: ejemplo práctico de fusión de LoRA y de flujo de publicación de checkpoints en Hugging Face.
- Base para nuevos ajustes: al ser un modelo completo en safetensors, puede servir como punto de partida para fine-tuning adicional con PEFT o TRL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 8,9 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda al menos 16 GB para inferencia cómoda.
- Cuantización: no se han publicado versiones GGUF ni AWQ/GPTQ; habría que generarlas a partir de los safetensors.
- GPU consumer: cabe en GPUs de 16-24 GB (RTX 4080, RTX 4090, RTX 3090) en bf16 con margen ajustado; en 12 GB requeriría cuantización a 8 o 4 bits.
- GPU profesional: A100, H100 o L40S para despliegue concurrente y contexto largo.
- Opciones de despliegue: transformers (soporte nativo por la librería declarada), y previsiblemente vLLM o TGI si la arquitectura Qwen3-VL está soportada; llama.cpp/Ollama requerirían conversión a GGUF, no disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| richmondsin/Qwen3-VL-4B-Thinking-PPO-Action-Only | 4,44B | no disponible | no disponible | LoRA fusionado sobre Qwen3-VL-4B-Thinking |
| Qwen/Qwen3-VL-4B-Thinking | ~4B | no disponible en esta ficha | la del modelo base Qwen | Modelo original sin ajuste PPO |
| Otros ajustes de la familia Qwen3-VL-4B | variable | no disponible | variable | No se dispone de datos comparativos publicados |

No se dispone de datos de rendimiento que permitan comparar cuantitativamente este checkpoint con alternativas.

## Limitaciones y advertencias

- La model card no documenta la tarea, el dataset ni los hiperparámetros del entrenamiento PPO, por lo que no es posible evaluar qué comportamiento se ha optimizado.
- No se especifica la licencia; antes de cualquier uso comercial debe contactarse con el autor o verificar la licencia del modelo base Qwen3-VL-4B-Thinking.
- No se declaran idiomas soportados; el comportamiento multilingüe es incierto.
- No hay benchmarks ni evaluaciones de sesgo, alucinación o robustez para este checkpoint concreto.
- Al ser un ajuste con RL sobre un modelo de 4B, existe riesgo de degradación de capacidades generales si el entrenamiento se centró en una tarea estrecha.
- El repositorio tiene pocas descargas (107) y likes (2), lo que indica escasa validación por parte de la comunidad.
- La fusión del LoRA en bf16 puede introducir pequeñas diferencias numéricas respecto a cargar el adaptador en fp32; el autor documenta la regla de fusión, pero no una comparación de equivalencia.
- No se ofrecen versiones cuantizadas, lo que limita el despliegue en hardware modesto sin trabajo adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/richmondsin/Qwen3-VL-4B-Thinking-PPO-Action-Only
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Thinking
