# trshen925/Qwen3.5-9B-SPAR-CoSFT-Sim-3ep

## Resumen

Qwen3.5-9B-SPAR-CoSFT-Sim-3ep es un ajuste fino supervisado del modelo multimodal Qwen3.5-9B de Qwen Team, realizado por el usuario trshen925 sobre el conjunto de datos SPAR-CoSFT-Sim de Meituan Robotics. El modelo adopta el formato de conversacion SPAR para tareas de vision-lenguaje-accion (VLA): recibe imagenes de multiples camaras, estados del robot e instrucciones de tarea, y predice acciones relativas del efector final como texto.

El checkpoint corresponde al paso de optimizador 2.844, al final de la epoca 3, con 965.339.522 tokens procesados en 30.308 episodios por epoca. Se ajustaron conjuntamente el modelo de lenguaje, el codificador de vision y la cabeza de salida, con hasta 9.409.813.744 parametros en BF16. Su relevancia es acotada: es un experimento de investigacion en simulacion robotica, sin evaluacion en tareas de bucle cerrado ni validacion en hardware fisico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5), sin cabeza opcional de prediccion multi-token |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint exportado en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, una arquitectura transformer multimodal con codificador de vision y modelo de lenguaje, y anade el formato conversacional SPAR para robotica. Durante el ajuste se entrenaron conjuntamente el modelo de lenguaje, el codificador de vision y la cabeza de salida, omitiendo la cabeza opcional de prediccion multi-token de la arquitectura original.

El entrenamiento utilizo 30.308 episodios por epoca repartidos en cinco configuraciones: calvin (4.924 episodios, 256x256), libero (6.429, 384x384), robocasa (9.278, 256x256), robotwin2_clean (2.375, 384x288) y robotwin2_rand (7.302, 384x288). Se excluyo RoboDojo. Se empleo historia causal completa, lotes de 32 episodios con ultimo lote parcial por epoca, AdamW con decaimiento coseno, 142 pasos de calentamiento y tasas de aprendizaje pico de 1e-5 para el modelo de lenguaje y 2.5e-6 para el codificador de vision. En total, 965.339.522 tokens en tres epocas.

## Capacidades

- Prediccion de acciones relativas del efector final en formato texto a partir de imagenes multi-camara, estados del robot e instruccion de tarea.
- Comprension de imagenes en resoluciones especificas por suite (256x256, 384x384, 384x288).
- Razonamiento multimodal en el formato conversacional SPAR.
- Generacion de texto conversacional heredada del modelo base Qwen3.5-9B.
- No se documenta soporte de tool calling, agentes, modo de razonamiento explicito ni capacidades de audio en la informacion disponible.

## Casos de uso

- Investigacion en manipulacion robotica simulada: el modelo genera acciones del efector final en entornos como CALVIN, LIBERO, RoboCasa y RoboTwin2, permitiendo estudiar politicas VLA basadas en texto sin entrenar desde cero.
- Generacion de conjuntos de datos sinteticos de acciones: a partir de trayectorias simuladas se pueden producir etiquetas de accion en texto para aumentar datos de entrenamiento.
- Evaluacion de formatos de conversacion SPAR: sirve como referencia para validar la integracion de imagenes multi-camara y estados del robot en prompts estructurados.
- Reproduccion de experimentos academicos: el checkpoint documenta hiperparametros y composicion del dataset, lo que facilita replicar o comparar configuraciones de ajuste.
- Estudio de ajuste conjunto de codificador de vision y modelo de lenguaje en tareas de robotica.
- Base para ajustes posteriores en simulacion: al estar bajo Apache 2.0 y en Transformers, puede partirse de este checkpoint para nuevos conjuntos de datos roboticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el checkpoint no ha sido evaluado en tareas de robotica en bucle cerrado y que la perdida de entrenamiento no demuestra exito ni generalizacion.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 18,8 GB solo de pesos, mas memoria de activaciones y cache; se recomienda al menos 24 GB para inferencia comoda.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para BF16 con margen limitado.
- No cabe en GPU consumer de 16 GB en BF16; requeriria cuantizacion, no documentada en la informacion disponible.
- Opciones de despliegue: Transformers con `Qwen3_5ForConditionalGeneration` y `AutoProcessor`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.5-9B-SPAR-CoSFT-Sim-3ep | 9.409.813.744 | no disponible | Apache 2.0 | Ajuste VLA en simulacion, sin evaluacion en bucle cerrado |
| Qwen/Qwen3.5-9B | no disponible | no disponible | no disponible | Modelo base multimodal generalista |
| Otros modelos VLA de 9B | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- No evaluado en tareas de robotica en bucle cerrado; el rendimiento en tareas reales es desconocido.
- Validacion en hardware fisico no realizada; uso previsto solo para investigacion en simulacion.
- La perdida de entrenamiento no garantiza exito de tarea ni generalizacion.
- El procesador no aplica automaticamente los tamanos de imagen por suite definidos en `image_sizes_by_suite.json`; deben configurarse manualmente.
- Requiere respetar el orden de camaras, las convenciones de coordenadas y el formato de mensajes del conjunto de datos original.
- Excluye RoboDojo del entrenamiento, por lo que su cobertura en esa suite no esta garantizada.
- Riesgo de alucinacion y sesgos del modelo base no documentados en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero el modelo solo ha sido validado para simulacion.

## Enlaces

- Hugging Face: https://huggingface.co/trshen925/Qwen3.5-9B-SPAR-CoSFT-Sim-3ep
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset: https://huggingface.co/datasets/manyuan97/SPAR-CoSFT-Sim
- Repositorio SPAR: https://github.com/manyuan97/spar
- Licencia: https://huggingface.co/trshen925/Qwen3.5-9B-SPAR-CoSFT-Sim-3ep/blob/main/LICENSE
