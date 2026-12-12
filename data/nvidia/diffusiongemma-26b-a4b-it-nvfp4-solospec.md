# nvidia/diffusiongemma-26B-A4B-it-NVFP4-SoloSpec

## Resumen

DiffusionGemma-26B-A4B-it-NVFP4-SoloSpec es un adaptador LoRA publicado por NVIDIA que convierte el decodificador de DiffusionGemma en su propio modelo borrador para decodificación especulativa. En una primera pasada, el adaptador (rango 512) permite al decodificador congelado predecir un bloque de tokens enmascarados con atención bidireccional; en la segunda pasada, el mismo decodificador desactiva el adaptador y verifica las propuestas de izquierda a derecha. La regla de aceptación y corrección preserva la distribución de muestreo del objetivo causal con los mismos ajustes de decodificación.

El adaptador se entrena sobre los pesos BF16 del decodificador de DiffusionGemma cargados en un modelo de texto causal Gemma 4. El modelo subyacente es un MoE de 25,2B parámetros totales y 3,8B activos, con una ventana de contexto de hasta 262.144 tokens. El adaptador apunta a las proyecciones query, key, value y output de 30 capas de atención (115 proyecciones adaptadas en total, ya que cinco capas de atención global comparten key y value).

La relevancia de esta ficha es doble: por un lado, documenta una técnica de aceleración de inferencia (decodificación especulativa auto-generada) que no requiere un modelo borrador separado; por otro, aclara que el artefacto publicado es únicamente el adaptador LoRA (1,5 GB de repositorio, 367.656.960 parámetros FP32), no un modelo completo listo para usar. El checkpoint objetivo NVFP4 se distribuye por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre decodificador DiffusionGemma (MoE transformer con atención bidireccional en pasada de borrador) |
| Parametros totales | 367.656.960 parámetros LoRA FP32 (230 tensores); el modelo base tiene 25,2B totales |
| Parametros activos | 3,8B en el modelo base MoE |
| Longitud de contexto | 262.144 tokens (modelo base) |
| Tipos de cuantizacion | El adaptador se publica en FP32; el objetivo de referencia es NVFP4 (el nombre lo indica) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, 1.470.663.096 bytes) + adapter_config.json (rango 512, alpha 1.024) |

## Arquitectura y entrenamiento

El adaptador se entrenó sobre los pesos BF16 del decodificador de DiffusionGemma cargados en un modelo de texto causal Gemma 4. Cubre las proyecciones query, key, value y output de 30 capas de atención; cinco capas de atención global comparten sus proyecciones key y value, lo que da 115 proyecciones adaptadas. El entrenamiento alcanzó el paso 30.000 con una tasa de aprendizaje de 0,00003. Los tensores públicos están en FP32 y el NVFP4 del nombre hace referencia al checkpoint objetivo, no al adaptador.

El mecanismo de decodificación es una innovación destacable: el borrador y el verificador comparten pesos, tokenizador y caché de prefijo. La pasada de borrador activa el LoRA y predice tokens enmascarados con atención bidireccional; la pasada de verificación lo desactiva y comprueba causalmente las propuestas. La regla de aceptación preserva la distribución del objetivo causal. El decodificador de difusión por bloques nativo de Google usa un procedimiento de muestreo distinto.

Los datos de entrenamiento usaron prompts de código, matemáticas, STEM y conversación, con las continuaciones generadas por el objetivo congelado y con el modo de razonamiento desactivado. La receta de muestreo asignó un 5% a cada una de cuatro categorías del Nemotron Post-Training Dataset v2, un 40% a un pool Cascade-2 no de código y un 40% a un pool Cascade-2 de código (1.010.074 prompts registrados, de los cuales 13.712 filas tienen procedencia upstream no confirmada).

## Capacidades

- Generación de texto verificada para instrucciones, código, razonamiento y chat.
- Decodificación especulativa auto-generada: el propio modelo actúa como borrador y verificador, sin modelo borrador externo.
- Preservación de la distribución de muestreo del objetivo causal en los mismos ajustes de decodificación.
- Reutilización de pesos, tokenizador y caché de prefijo del objetivo, lo que reduce el coste de memoria frente a un borrador independiente.
- El modelo base DiffusionGemma acepta además imágenes y vídeo, aunque el paper no evaluó el adaptador en esas modalidades.
- No se documentan en la información disponible capacidades de tool calling, function calling ni agentes multi-paso específicas del adaptador.

## Casos de uso

- Aceleración de inferencia en producción: desplegar el adaptador junto al checkpoint NVFP4 para obtener hasta 2,52× de velocidad de decodificación en un GB300 (1,86× en DGX Spark) frente a Gemma-4-26B-A4B autorregresivo ajustado, manteniendo la distribución del objetivo.
- Servicio de chat interactivo de baja latencia: la verificación por bloques reduce el número de pasos de decodificación por token emitido, lo que mejora el tiempo hasta el primer token percibido en conversaciones multi-turno con contexto largo (hasta 262.144 tokens).
- Generación de código asistida: el adaptador se entrenó con un 40% de prompts de un pool de código y produce texto verificado para tareas de programación, adecuado para autocompletado en IDE o pipelines de CI/CD.
- Razonamiento matemático y STEM: la receta de entrenamiento incluye prompts de matemáticas y STEM, por lo que el adaptador es apto para asistentes de resolución de problemas donde la fidelidad de muestreo importa.
- Investigación en decodificación especulativa: sirve como referencia reproducible para estudiar aceptación, longitud de aceptación y preservación de distribución en decodificación especulativa sin borrador separado.
- Evaluación comparativa de infraestructuras: útil para medir throughput de tokens por segundo en hardware Blackwell (GB300, DGX Spark) con lote de tamaño uno, tal como se evaluó en el paper.
- Despliegue con cuantización NVFP4: el objetivo de referencia está en NVFP4, lo que permite servir el modelo en GPUs con menor huella de memoria manteniendo el adaptador en FP32.

## Benchmarks y rendimiento

| Metrica | Resultado | Configuracion |
|---|---|---|
| Aceleracion de decodificacion | 2,52× | GB300, lote 1, frente a Gemma-4-26B-A4B autorregresivo ajustado |
| Aceleracion de decodificacion | 1,86× | DGX Spark, lote 1, misma comparacion |
| Longitud de aceptacion | no disponible como cifra en la informacion proporcionada | Medida de tokens emitidos por paso de verificacion |
| Benchmarks cualitativos | no disponible | SPEED-Bench qualitative y long-context, MT-Bench identificado como dataset de evaluacion |

Las cifras de aceleración corresponden a configuraciones que combinaban este adaptador con un scorer LiteTree separado de 4,7M parámetros; esta release contiene solo el adaptador LoRA. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador LoRA ocupa unos 1,5 GB en FP32; el modelo base de 25,2B en NVFP4 requiere aproximadamente 13-15 GB solo para pesos, más caché KV para contexto largo.
- GPU recomendadas: NVIDIA Blackwell (GB300, DGX Spark) según la evaluación del paper; el modelo base NVFP4 está pensado para GPUs con soporte NVFP4.
- Cabe en GPU de consumo: no disponible de forma concluyente; el modelo base de 25,2B en NVFP4 podría caber en GPUs de 24 GB, pero el adaptador requiere un runtime que cargue el decodificador en modo causal y alterne LoRA entre pasadas.
- Opciones de despliegue: se requiere un runtime que cargue el decodificador de texto DiffusionGemma en modo causal, aplique LoRA en la pasada de borrador y lo desactive en la verificación; el código de referencia está en el repositorio de NVlabs SoloSpec y se menciona NVIDIA Model Optimizer.
- Latencia y throughput: 2,52× de velocidad de decodificación en GB300 y 1,86× en DGX Spark frente al baseline autorregresivo, con lote de tamaño uno y Linux.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DiffusionGemma-26B-A4B-it-NVFP4-SoloSpec (este) | 367M LoRA sobre 25,2B MoE | 262.144 | Decodificacion especulativa auto-generada | Apache 2.0 | Hugging Face (adaptador) |
| DiffusionGemma-26B-A4B-it (Google DeepMind) | 25,2B MoE (3,8B activos) | 262.144 | Difusion por bloques nativa | no disponible en la informacion | Hugging Face |
| Gemma-4-26B-A4B autorregresivo ajustado | 25,2B MoE | no disponible | Autorregresivo con decodificacion especulativa | no disponible en la informacion | Baseline del paper |
| Borrador especulativo independiente (generico) | variable | depende del objetivo | Decodificacion especulativa con modelo separado | variable | variable |

La comparativa se limita a los modelos citados en la información proporcionada; no se dispone de datos de benchmarks de calidad para contrastar rendimiento entre alternativas.

## Limitaciones y advertencias

- El repositorio contiene únicamente el adaptador LoRA; el checkpoint objetivo NVFP4 se distribuye por separado y es imprescindible para el funcionamiento.
- Requiere un runtime específico que alterne LoRA entre pasadas de borrador y verificación; no funciona con un servidor de inferencia estándar sin adaptación.
- Las cifras de aceleración del paper incluyen un scorer LiteTree de 4,7M parámetros que no está en esta release, por lo que el rendimiento real puede diferir.
- El paper evaluó solo entrada de texto; no se evaluaron imágenes ni vídeo aunque el modelo base los acepte.
- Evaluación limitada a hardware Blackwell con lote de tamaño uno; el comportamiento en otros lotes o GPUs no está documentado.
- Riesgo de alucinación inherente al modelo base; la verificación preserva la distribución del objetivo, no la corrección factual.
- La información sobre sesgos conocidos e idiomas soportados no está disponible en la documentación proporcionada.
- 13.712 filas del pool de código de entrenamiento tienen procedencia upstream no confirmada, lo que puede afectar a la trazabilidad de los datos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base DiffusionGemma tiene su propia licencia que debe verificarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/nvidia/diffusiongemma-26B-A4B-it-NVFP4-SoloSpec
- Modelo base NVFP4: https://huggingface.co/nvidia/diffusiongemma-26B-A4B-it-NVFP4
- Modelo original de Google DeepMind: https://huggingface.co/google/diffusiongemma-26B-A4B-it
- Paper (PDF): https://nvlabs.github.io/SoloSpec/downloads/SoloSpec.pdf
- GitHub: https://github.com/NVlabs/SoloSpec
- Project page: https://nvlabs.github.io/SoloSpec/
- NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer
- Nemotron Post-Training Dataset v2: https://huggingface.co/datasets/nvidia/Nemotron-Post-Training-Dataset-v2
- Nemotron Cascade 2 SFT Data: https://huggingface.co/datasets/nvidia/Nemotron-Cascade-2-SFT-Data
- Nemotron Cascade 2 RL Data: https://huggingface.co/datasets/nvidia/Nemotron-Cascade-2-RL-data
- SPEED-Bench: https://huggingface.co/datasets/nvidia/
