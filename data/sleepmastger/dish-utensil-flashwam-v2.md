# SleepMastger/dish-utensil-flashwam-v2

## Resumen

Dish-utensil FlashWAM v2 es un checkpoint de pesos de un modelo vision-language-action (VLA) orientado a manipulacion robotica de menaje de cocina, publicado por el usuario SleepMastger (autor identificado como George en la model card). El modelo aprende a ejecutar una tarea concreta de pick-and-place sobre una mesa a partir de dos camaras RGB y un estado propioceptivo del efector final, generando transiciones de accion a 10 Hz. Se entrena desde cero sobre el dataset propio `SleepMastger/dish-utensil-manipulation`, compuesto por 100 episodios teleoperados en un Franka (50 con tenedor y 50 con cuchara, 42.863 fotogramas).

Tecnicamente es un modelo hibrido: un experto de video derivado de Wan2.2 (Wan2.2-TI2V-5B) combinado con un ActionDiT de una sola capa, bajo la arquitectura denominada FlashWAM M1 con fused-KV y RoPE fijo. La version v2 es un relabel de la v1: mismos episodios, mismas acciones y misma normalizacion, pero con una nueva cadena de tarea que sustituye la instruccion original del dataset. El entrenamiento completo cubre 30 epocas (40.200 pasos) con batch global 32, LR coseno de 1e-4 y bf16 con DeepSpeed ZeRO-1 sobre 4 GPU.

Su relevancia es acotada y experimental: es un artefacto de investigacion de un solo autor, con 6 descargas y sin evaluacion en robot real segun la propia model card. No es un modelo de proposito general ni un asistente conversacional; es un bundle de inferencia muy especializado que exige coincidencia byte a byte del prompt de condicionamiento y el VAE de Wan2.2 para funcionar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FlashWAM M1 (fused-KV, RoPE fijo), experto de video Wan2.2 + ActionDiT de 1 capa con init por interpolacion lineal |
| Parametros totales | no disponible (el repo pesa 60,8 GB, pero no se desglosa el conteo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens para el stack de texto T5; horizonte de 33 observaciones (32 transiciones de accion) |
| Tipos de cuantizacion | no disponible (solo se publican pesos `.pt` en bf16 para entrenamiento) |
| Idiomas soportados | no disponible (la condicion de tarea esta en ingles) |
| Licencia | no disponible (el autor no declara licencia; el codigo upstream de Wan conserva sus terminos originales) |
| Formato de pesos | PyTorch `.pt` (checkpoints por paso); requiere VAE de Wan2.2 y codigo FastWAM incluido |

## Arquitectura y entrenamiento

El modelo combina un experto de video basado en Wan2.2-TI2V-5B con un ActionDiT de una sola capa inicializado por interpolacion lineal. La variante FlashWAM M1 usa atencion fused-KV y RoPE fijo, y se entrena desde cero sin reanudar desde LIBERO. La entrada son dos camaras de 256x256 redimensionadas a 224x224 y concatenadas horizontalmente a 224x448, mas un estado de 8 dimensiones (`eef_xyz`, `eef_rpy` y dos canales de anchura real de pinza). La salida es una accion de 7 dimensiones: delta XYZ, delta de rotacion XYZ y pinza; en este dataset los deltas de rotacion son identicamente cero porque la teleoperacion es solo traslacional.

El entrenamiento usa 30 epocas (40.200 pasos) con batch global 32, LR coseno de 1e-4, bf16 y DeepSpeed ZeRO-1 sobre 4 GPU. El condicionamiento textual se congela: el config resuelto fija `load_text_encoder: false` y el bundle incluye `conditioning/text_embedding.pt`, el embedding T5 exacto consumido en entrenamiento (contexto 128). El runtime resuelve ese embedding por SHA-256 del prompt formateado, por lo que el texto debe coincidir byte a byte. La normalizacion usa `dataset_stats.json` recalculado sobre este dataset, sin estadisticas preentrenadas. Se publican seis checkpoints (pasos 6.700 a 40.200) con sus SHA-256.

## Capacidades

- Generacion de acciones roboticas de pick-and-place a partir de observaciones visuales y estado propioceptivo, con horizonte de 32 transiciones a 10 Hz.
- Percepcion visual multi-camara: vista de agente y vista de muneca concatenadas en una sola entrada.
- Condicionamiento por instruccion de lenguaje natural mediante embedding T5 cacheado (una unica tarea fija).
- Manipulacion de objetos especificos: tenedor y cuchara, con colocacion en platos de colores (gris y rosa) y extraccion de menaje de un escurridor.
- Control de pinza con anchuras reales en metros (rango aproximado 0,0002 a 0,080 m), no binario.
- No soporta tool calling, function calling, agentes multi-paso, dialogo, codigo, matematicas, vision general, audio ni modo thinking.

## Casos de uso

- Investigacion en VLA para manipulacion de menaje: sirve como referencia reproducible de un pipeline completo (dataset, estadisticas, embedding cacheado, checkpoints) para estudiar como se comporta un experto de video acoplado a un ActionDiT de una capa en tareas de pick-and-place.
- Reproduccion de experimentos de relabel: al diferir de la v1 solo en la cadena de tarea y su embedding T5, permite aislar el efecto del condicionamiento textual sobre el aprendizaje de la misma politica.
- Benchmark interno de arquitecturas hibridas video-accion: util para comparar FlashWAM M1 frente a politicas de difusion o ACT en el mismo dataset de 100 episodios.
- Pruebas de robustez de preprocesado: el requisito de coincidencia byte a byte del prompt y el uso de anchuras reales de pinza lo convierten en un caso de prueba exigente para validar pipelines de inferencia antes de desplegar en robot.
- Generacion de video condicionado por accion: el experto Wan2.2 subyacente puede emplearse para estudiar prediccion de fotogramas futuros en escenas de cocina controladas.
- Docencia y divulgacion sobre VLA: su tamano de repo (60,8 GB) y su naturaleza de bundle completo lo hacen adecuado para demostrar el ciclo completo de entrenamiento e inferencia en un entorno de laboratorio con 4 GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el modelo aun no ha sido evaluado en un robot.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repo de 60,8 GB incluye todos los checkpoints, pero no se desglosa el tamano de un unico checkpoint ni el del VAE de Wan2.2.
- GPU recomendadas: el entrenamiento se realizo sobre 4 GPU con bf16 y DeepSpeed ZeRO-1, lo que sugiere un entorno multi-GPU de clase A100 o H100; no se especifica el modelo exacto.
- Cabe en GPU de consumo: no disponible; el componente de video Wan2.2-TI2V-5B y el VAE asociado hacen poco probable un despliegue comodo en GPUs de consumo, pero no hay datos confirmados.
- Opciones de despliegue: no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI; el bundle exige el codigo FastWAM incluido en `training_code/`, el VAE de Wan2.2 y la carga de ficheros `.pt` en un entorno de confianza.
- Latencia y throughput: no disponibles; solo se conoce la frecuencia de control de 10 Hz del dataset, que no equivale al rendimiento de inferencia del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dish-utensil FlashWAM v2 | no disponible | 128 tokens de texto, horizonte 33 | Sin evaluar en robot | no disponible | Hugging Face, 6 descargas |
| Modelos VLA de proposito general (p. ej. familias OpenVLA o pi0) | no disponible en esta ficha | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos verificables en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo no evaluado en robot real; no hay evidencia publicada de exito en la tarea.
- Una sola tarea y un solo dataset (100 episodios, 42.863 fotogramas); no generaliza a otras instrucciones ni a otros objetos.
- El prompt de condicionamiento debe coincidir byte a byte con el texto de entrenamiento; cualquier variacion rompe la resolucion del embedding por SHA-256.
- Requiere alimentar anchuras reales de pinza en metros; usar valores binarios invalida la inferencia.
- Los deltas de rotacion son identicamente cero en el dataset, por lo que el modelo no ha aprendido rotaciones.
- El checkpoint no es autonomo: depende de Wan2.2-TI2V-5B, su VAE y el codigo FastWAM incluido.
- Los ficheros `.pt` pueden contener objetos serializados con pickle; deben cargarse solo en entornos de confianza.
- Sin licencia declarada: no hay autorizacion explicita para uso comercial, y el codigo upstream de Wan conserva sus terminos originales.
- Riesgo de sobreajuste al entorno de laboratorio concreto (iluminacion, camaras, robot Franka) y de alucinacion de acciones fuera de distribucion.
- Sesgos conocidos: no documentados en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SleepMastger/dish-utensil-flashwam-v2
- Dataset de entrenamiento: https://huggingface.co/datasets/SleepMastger/dish-utensil-manipulation
- Modelo base de video: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
