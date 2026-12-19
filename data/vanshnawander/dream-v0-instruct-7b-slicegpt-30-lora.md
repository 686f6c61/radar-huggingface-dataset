# vanshnawander/Dream-v0-Instruct-7B-SliceGPT-30-LoRA

## Resumen

Dream-v0-Instruct-7B-SliceGPT-30-LoRA es un adaptador LoRA publicado por el usuario vanshnawander sobre el modelo podado vanshnawander/Dream-v0-Instruct-7B-SliceGPT-30, que a su vez deriva de Dream-v0-Instruct-7B, un modelo de difusión para generación de texto de 7.000 millones de parámetros. El adaptador se ha entrenado de forma secuencial sobre tres conjuntos de datos (WikiText-2, C4 y Alpaca) y se fusiona en la arquitectura SliceGPT guardada, según indica la model card.

El modelo combina dos técnicas de compresión: poda estructurada mediante SliceGPT (que reduce las dimensiones internas de las capas del transformer) y ajuste fino con LoRA. El resultado es un checkpoint de aproximadamente 11,9 GB en formato safetensors con código personalizado, orientado a escenarios de inferencia con requisitos de memoria reducidos respecto al modelo original.

La relevancia de esta ficha es acotada: se trata de un experimento de investigación con cero descargas y cero likes en el momento de la consulta, sin licencia declarada ni benchmarks publicados en la información disponible. Su interés técnico radica en documentar el flujo de poda más LoRA sobre un modelo de difusión de texto, no en su uso directo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión para texto (Dream), podado con SliceGPT y ajustado con LoRA |
| Parametros totales | 7B nominales en el modelo base; el número exacto tras la poda del 30 % no está disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors, con código personalizado (`custom_code`) y adaptadores en el directorio `adapters/` |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Dream, un modelo de difusión para generación de texto que aplica un proceso de denoising iterativo sobre representaciones discretas en lugar de la decodificación autorregresiva clásica. Sobre ese modelo se ha aplicado SliceGPT, una técnica de poda estructurada que elimina filas y columnas de las matrices de pesos mediante rotaciones ortogonales, reduciendo el tamaño efectivo de las capas sin necesidad de hardware especializado. El sufijo "30" del identificador sugiere una poda del 30 %, aunque la model card no lo confirma explícitamente.

El adaptador LoRA se ha entrenado de forma secuencial sobre tres conjuntos de datos en el orden WikiText-2, C4 y Alpaca. La model card indica que los adaptadores intermedios y el final se encuentran en el directorio `adapters/`, que los ajustes y las revisiones de origen están registrados en `finetune_manifest.json` y que la verificación de recarga y forward pass se superó correctamente. No se especifican hiperparámetros de entrenamiento, número de tokens procesados, ni si hubo fases de RLHF o DPO. Tampoco se documenta la innovación de decodificación especulativa ni mecanismos de atención lineal.

## Capacidades

- Generación de texto mediante difusión iterativa (denoising), no autorregresiva.
- Razonamiento y generación de código: el ajuste sobre Alpaca indica capacidad de seguir instrucciones, aunque no hay evaluación publicada que lo cuantifique.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; los datasets de ajuste (WikiText-2, C4, Alpaca) son predominantemente en inglés.
- Capacidades especiales: el modelo base Dream está diseñado para generación de texto con relleno de huecos (infilling), pero la model card no confirma que esta capacidad se preserve tras la poda y el ajuste LoRA.

## Casos de uso

- Investigación en compresión de modelos de difusión de texto: el checkpoint permite reproducir el flujo SliceGPT más LoRA secuencial y comparar la calidad del modelo podado frente al original en tareas de generación condicionada.
- Evaluación de robustez tras poda estructurada: útil para medir cómo afecta una poda del 30 % a la coherencia de las muestras generadas por denoising en WikiText-2 y C4.
- Experimentos de ajuste eficiente en memoria: el adaptador LoRA fusionado sirve como referencia para estudiar el impacto de entrenar secuencialmente sobre dominios distintos (texto general, web e instrucciones).
- Prototipado de generación de texto no autorregresiva: permite explorar latencias y patrones de error de la difusión de texto en un entorno con menos memoria que el modelo de 7B completo.
- Base para cuantización posterior: al ser un checkpoint safetensors con código personalizado, puede servir de punto de partida para experimentos de cuantización y despliegue en GPUs de consumo.
- Reproducción de pipelines de evaluación: la model card menciona un "structured-diffusion-eval portable runner", por lo que el modelo encaja en flujos de evaluación comparativa de modelos de difusión de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que las puntuaciones se publican por separado, pero no se incluye enlace ni cifra alguna.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el repositorio ocupa 11,9 GB en safetensors, lo que sugiere que el checkpoint podado ronda los 6-7 GB en precisión de 16 bits. En cuantización de 8 bits cabría en torno a 4 GB y en 4 bits alrededor de 2-3 GB, aunque estos valores son estimaciones y no están confirmados por el autor.
- GPU recomendadas: no especificadas. Por tamaño, una RTX 3090 o RTX 4090 (24 GB) debería poder cargar el modelo en fp16 sin problemas; una GPU de 8-12 GB requeriría cuantización.
- Compatibilidad con GPU de consumo: probable en tarjetas de 12 GB o más en fp16, y en tarjetas de 8 GB con cuantización, aunque no hay confirmación del autor.
- Opciones de despliegue: la model card indica cargar con `snapshot_download` y `load_checkpoint.py` incluido, o mediante el "structured-diffusion-eval portable runner". No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y el uso de `custom_code` sugiere que la integración con esos motores requeriría trabajo adicional.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dream-v0-Instruct-7B-SliceGPT-30-LoRA | 7B nominales (podado ~30 %) | No disponible | Sin benchmarks publicados | No disponible | Hugging Face, 0 descargas |
| Dream-v0-Instruct-7B (base) | 7B | No disponible | No disponible en esta ficha | No disponible | Hugging Face |
| Dream-v0-Instruct-7B-SliceGPT-30 | 7B nominales (podado ~30 %) | No disponible | No disponible | No disponible | Hugging Face |
| Modelos de difusión de texto comparables (p. ej. LLaDA, Diffusion-LM) | Variable | Variable | No disponible en esta ficha | Variable | No disponible |

La comparativa se limita a los modelos de la misma familia porque no se dispone de datos de benchmarks ni de especificaciones verificadas de alternativas en la información proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial permitido; es necesario contactar con el autor o consultar el modelo base antes de cualquier despliegue.
- Cero descargas y cero likes: el checkpoint no ha sido validado por la comunidad y no hay evidencia externa de su calidad.
- Sin benchmarks publicados: no hay forma de verificar que la poda del 30 % y el ajuste LoRA preserven las capacidades del modelo original.
- Riesgo de alucinación: inherente a los modelos de difusión de texto y a los modelos de 7B ajustados sobre Alpaca; sin evaluación no se puede acotar.
- Idiomas: los datos de ajuste son en inglés (WikiText-2, C4, Alpaca), por lo que el rendimiento en castellano es previsiblemente pobre y no está medido.
- Contexto: no se documenta la longitud máxima de secuencia, lo que impide planificar casos de uso con contexto largo.
- Código personalizado: requiere confiar en el código incluido en el repositorio (`custom_code`), lo que añade riesgo de seguridad y de compatibilidad con versiones de `transformers`.
- Entrenamiento secuencial: el ajuste en cadena WikiText-2, C4 y Alpaca puede provocar olvido catastrófico de las capacidades adquiridas en fases anteriores; no hay evaluación que lo descarte.
- Uso en producción: no recomendado sin una evaluación propia y sin aclarar la licencia.

## Enlaces

- Hugging Face: https://huggingface.co/vanshnawander/Dream-v0-Instruct-7B-SliceGPT-30-LoRA
- Modelo base (podado): https://huggingface.co/vanshnawander/Dream-v0-Instruct-7B-SliceGPT-30
- No se han encontrado en la información proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
