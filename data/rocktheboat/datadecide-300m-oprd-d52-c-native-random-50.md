# RockTheBoat/DataDecide-300M-OPRD-D52-C-native-random-50

## Resumen

DataDecide-300M-OPRD-D52-C-native-random-50 es un modelo de lenguaje experimental de tipo decoder-only con arquitectura Llama, publicado por el usuario RockTheBoat en Hugging Face. Se trata de un checkpoint obtenido mediante destilación de conocimiento (knowledge distillation) sobre el modelo base allenai/DataDecide-dolma1_7-300M, un transformer denso de aproximadamente 371 millones de parámetros de la familia DataDecide de AI2, orientada al estudio de leyes de escalado y decisiones de datos de entrenamiento.

El modelo corresponde a un ablation concreto (denominado d52_ablation_native-random) que parte del checkpoint step42500-seed-default y utiliza como profesor el checkpoint step45787-seed-default. Los pesos se han convertido al formato de la arquitectura Llama, lo que facilita su carga en ecosistemas estándar (transformers, vLLM, llama.cpp). El entrenamiento usó un batch de 64 y un learning rate máximo de 2e-05.

Su relevancia es fundamentalmente metodológica: sirve como evidencia empírica de que la destilación OPRD aplicada a un modelo de 300M reduce ligeramente la pérdida NLL en el conjunto de validación Dolma (2.3597466 frente a 2.3606719 del modelo de partida). No es un modelo destinado a producción, sino una pieza de investigación reproducible con código de entrenamiento público.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama) |
| Parametros totales | 371.491.840 |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; conversiones a GGUF no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso con la arquitectura Llama, resultante de convertir los pesos del checkpoint original de DataDecide (allenai/DataDecide-dolma1_7-300M) al formato Llama. El proceso de entrenamiento es una destilación de conocimiento etiquetada como OPRD (on-policy / offline preference-style distillation, según la nomenclatura del repositorio OPRD-Link), en la variante de ablation d52_ablation_native-random, partiendo del checkpoint step42500-seed-default y tomando como profesor el checkpoint step45787-seed-default.

Los hiperparámetros registrados son batch de 64 y learning rate máximo de 2e-05. El resultado reportado es una pérdida NLL en held-out Dolma de 2.3597466, ligeramente inferior a la del modelo de partida (2.3606719), lo que indica una mejora marginal pero medible tras la destilación. El código de entrenamiento está disponible en el repositorio OPRD-Link (carpeta olmicro). No se dispone de información sobre el número total de tokens de entrenamiento, la composición exacta del dataset ni la existencia de fases de RLHF o DPO.

## Capacidades

- Generación de texto autoregresiva en inglés (el corpus Dolma es predominantemente anglófono; no hay confirmación explícita de multilingüismo).
- Modelo base sin ajuste de instrucciones: no está entrenado para seguir instrucciones ni para formato conversacional.
- Razonamiento y conocimiento limitados por su escala (300M de parámetros); apto para tareas simples de continuación de texto y perplejidad.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo de razonamiento extendido (thinking): no disponible.

## Casos de uso

- Investigación sobre destilación de conocimiento: el modelo permite reproducir y comparar el efecto de OPRD frente al modelo base en un régimen de 300M, usando la NLL de Dolma como métrica de referencia.
- Estudios de leyes de escalado y ablations de datos: al pertenecer a la familia DataDecide, sirve para analizar cómo distintas decisiones de datos afectan a la pérdida en modelos pequeños antes de extrapolar a escalas mayores.
- Evaluación de pipelines de conversión de pesos: al estar convertido a arquitectura Llama, es útil para validar herramientas de conversión y carga entre formatos (por ejemplo, de checkpoints DataDecide a Llama y posteriormente a GGUF).
- Benchmarking de infraestructura de inferencia: su tamaño (0,37B parámetros, repo de 0,7 GB) lo hace adecuado para pruebas rápidas de vLLM, llama.cpp u Ollama en GPUs consumer, midiendo throughput y latencia sin coste elevado.
- Docencia y formación en NLP: ejemplo práctico y reproducible de un modelo base pequeño con código de entrenamiento público, ideal para explicar destilación, NLL y evaluación held-out.
- Generación de texto de bajo coste en entornos de laboratorio: continuación de texto y cálculo de perplejidad sobre corpus de dominio para validar hipótesis antes de escalar a modelos mayores.

## Benchmarks y rendimiento

| Metrica | Modelo | Modelo base (step42500) |
|---|---|---|
| Held-out Dolma NLL | 2.3597466 | 2.3606719 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 0,75 GB de pesos más overhead de activaciones y KV cache; en la práctica, menos de 2 GB.
- VRAM estimada en cuantización de 8 bits: alrededor de 0,4 GB; en 4 bits, alrededor de 0,2 GB (estimaciones teóricas, no publicadas por el autor).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; también cabe en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 2 GB de VRAM.
- Opciones de despliegue: transformers (carga directa en safetensors), llama.cpp y Ollama tras conversión a GGUF, vLLM y TGI para serving (compatibilidad con arquitectura Llama).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| DataDecide-300M-OPRD-D52-C-native-random-50 | 371M | no disponible | no disponible | Checkpoint destilado experimental |
| allenai/DataDecide-dolma1_7-300M | ~300M | no disponible | no disponible | Modelo base de partida |
| Modelos Llama de ~300-400M (familia no oficial) | ~300-400M | no disponible | no disponible | No hay alternativas equivalentes publicadas en la información disponible |

No se dispone de datos suficientes para comparar rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Modelo experimental de investigación: no está ajustado para instrucciones ni para uso conversacional; no debe desplegarse en producción sin fine-tuning adicional.
- Licencia no disponible: no se puede confirmar si permite uso comercial; conviene consultar la licencia del modelo base allenai/DataDecide-dolma1_7-300M antes de cualquier uso.
- Idiomas no confirmados: el entrenamiento se basa en Dolma (predominantemente inglés); el rendimiento en castellano u otros idiomas es incierto.
- Riesgo de alucinación alto por su escala reducida (300M) y por ser un modelo base sin alineación.
- Sesgos heredados del corpus Dolma y del proceso de destilación; no se han publicado análisis de sesgo.
- Longitud de contexto no documentada: no se puede asumir una ventana concreta sin consultar la configuración del modelo base.
- Mejora marginal: la reducción de NLL respecto al modelo de partida es de aproximadamente 0,0009, por lo que el beneficio práctico de la destilación en este checkpoint es muy limitado.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/RockTheBoat/DataDecide-300M-OPRD-D52-C-native-random-50
- Modelo base: https://huggingface.co/allenai/DataDecide-dolma1_7-300M
- Código de entrenamiento: https://github.com/adamo1139/OPRD-Link/tree/62fa848/olmicro
