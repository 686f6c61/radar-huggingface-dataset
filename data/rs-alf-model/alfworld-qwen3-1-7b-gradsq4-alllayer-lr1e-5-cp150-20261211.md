# RS-ALF-Model/alfworld-qwen3-1.7b-gradsq4-alllayer-lr1e-5-cp150-20261211

## Resumen

El modelo `alfworld-qwen3-1.7b-gradsq4-alllayer-lr1e-5-cp150-20261211` es un ajuste fino (fine-tuning) del modelo base Qwen/Qwen3-1.7B, desarrollado por el usuario RS-ALF-Model y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo experimental especializado en el entorno ALFWorld, un benchmark de tareas de agente basadas en texto que simulan un hogar doméstico, donde el modelo debe ejecutar secuencias de acciones para completar objetivos como mover objetos o limpiar superficies.

El entrenamiento emplea una técnica denominada "gradsq" con un alcance de candidatos que abarca las 28 capas del transformer. El proceso incluye una fase de warmup con learning rate 1e-6 durante los pasos 1-10, seguida de una fase dispersa con learning rate 1e-5 durante los pasos 11-150. El modelo parte del checkpoint `RS-ALF-Model/base-alfworld-qwen3-1.7b-cp10` y finaliza en el checkpoint 150. Se almacena una unión de capas de proyección descendente (down-projection) en las capas 7, 8, 10, 11, 13, 14 y 15 (indexación basada en uno).

Con solo 1.700 millones de parámetros, este modelo es relevante para investigadores que exploran el ajuste eficiente de modelos pequeños en tareas de agentes y razonamiento multi-paso, ya que permite iterar rápidamente con recursos de hardware limitados. Su contexto y capacidades heredan las del Qwen3-1.7B base, aunque la model card no detalla explícitamente estos parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3-1.7B) |
| Parametros totales | 1.700 millones (aproximado, segun modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de Qwen3-1.7B, no especificada en la model card) |
| Tipos de cuantizacion | No disponible (el repositorio almacena tensores FP32 retenidos y base compartida verificada por hash) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (se mencionan tensores FP32 retenidos y reconstruccion mediante hash; no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura transformer de Qwen3-1.7B, un modelo denso de 1.700 millones de parámetros. El ajuste fino se realizó mediante un método denominado "gradsq", que selecciona un subconjunto de capas para actualizar. En este caso, el alcance de candidatos abarca las 28 capas del modelo, y se almacena una unión de capas de proyección descendente en las capas 7, 8, 10, 11, 13, 14 y 15 (indexación basada en uno). El entrenamiento se dividió en dos fases: warmup con learning rate 1e-6 durante los pasos 1-10, y fase dispersa con learning rate 1e-5 durante los pasos 11-150. El checkpoint final es el 150, partiendo del checkpoint `base-alfworld-qwen3-1.7b-cp10`.

La evaluación se realizó en el entorno ALFWorld con modo "thinking", TP2, semillas de generación 42/43/44, conjuntos seen140 y unseen134, temperatura 0.4, longitud de prompt/respuesta 2048/512, horizonte 50 e historial 2. Los resultados y registros por pregunta se encuentran en el directorio `evaluation/`. El modelo retiene tensores FP32 que, junto con la base compartida verificada por hash, reconstruyen exactamente el modelo final. El tokenizer se referencia en su revisión oficial verificada. No se especifican detalles sobre el dataset de entrenamiento (número de tokens, composición) ni sobre técnicas de RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento multi-paso en el contexto del entorno ALFWorld (tareas de agente basadas en texto).
- Ejecución de secuencias de acciones para completar objetivos domésticos (mover objetos, limpiar, calentar, etc.).
- Modo "thinking" habilitado durante la evaluación, lo que sugiere capacidad de razonamiento explícito (etiquetas think).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: sí, orientado específicamente a ALFWorld.
- Capacidades multilingües: no disponibles.
- Capacidades especiales: entrenamiento con "gradsq" y capas de proyección descendente seleccionadas; no se mencionan visión ni audio.

## Casos de uso

- Investigación en agentes basados en texto: el modelo puede utilizarse como banco de pruebas para evaluar estrategias de ajuste fino eficiente (gradsq) en tareas de planificación y ejecución de acciones en ALFWorld, gracias a su tamaño reducido y a los registros de evaluación incluidos.
- Experimentación con razonamiento multi-paso: al habilitar el modo "thinking", permite estudiar cómo modelos pequeños (1.7B) descomponen objetivos complejos en secuencias de acciones, con horizonte 50 e historial 2.
- Reproducción de experimentos: la reconstrucción exacta del modelo mediante tensores FP32 retenidos y base verificada por hash facilita la reproducibilidad en entornos de investigación.
- Evaluación comparativa de métodos de ajuste: sirve como referencia para comparar "gradsq" frente a otras técnicas de fine-tuning selectivo en tareas de agente.
- Desarrollo de entornos simulados: puede integrarse en pipelines de investigación que simulan hogares domésticos para entrenar o validar políticas de agente.
- Docencia y formación: su tamaño (1.7B) y licencia Apache 2.0 permiten usarlo en cursos o talleres sobre ajuste fino y evaluación de agentes sin requerir hardware de gama alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que los resultados y registros por pregunta se encuentran en el directorio `evaluation/`, pero no se proporcionan cifras concretas (MMLU, HumanEval, GSM8K, etc.) en el texto extraído.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Para un modelo de 1.7B en FP16 se estiman aproximadamente 3.4 GB de pesos, pero no se confirma en la model card.
- GPU recomendadas: no disponible.
- Si cabe en consumer GPU: no disponible (por tamaño, un modelo de 1.7B suele caber en GPUs consumer con suficiente VRAM, pero no se especifica).
- Opciones de despliegue: no disponible (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld-qwen3-1.7b-gradsq4-alllayer-lr1e-5-cp150-20261211 | 1.7B | No disponible | No disponible | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3-1.7B (base) | 1.7B | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Otros ajustes ALFWorld sobre Qwen3-1.7B | 1.7B | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas. La comparación se limita a parámetros y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al heredar el modelo base Qwen3-1.7B, podría presentar sesgos similares, pero no se confirma.
- Riesgo de alucinación: no evaluado en la model card; en tareas de agente, puede generar acciones inválidas o secuencias incorrectas.
- Limitaciones de contexto o idioma: no se especifican la longitud de contexto ni los idiomas soportados; la evaluación se realizó con prompt/response 2048/512, lo que sugiere un contexto efectivo limitado en la práctica.
- Restricciones de licencia para uso comercial: licencia Apache 2.0 permite uso comercial, pero el modelo está orientado a investigación en ALFWorld y no se garantiza su rendimiento fuera de ese dominio.
- Caveats para producción: el modelo es experimental (0 descargas, 0 likes), sin pipeline definido ni formatos de pesos estándar confirmados; requiere reconstrucción mediante tensores FP32 y base verificada por hash, lo que complica su despliegue directo. No se recomienda su uso en producción sin una evaluación adicional.

## Enlaces

- Hugging Face: https://huggingface.co/RS-ALF-Model/alfworld-qwen3-1.7b-gradsq4-alllayer-lr1e-5-cp150-20261211
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Checkpoint de partida: https://huggingface.co/RS-ALF-Model/base-alfworld-qwen3-1.7b-cp10
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
