# Xylolabs/gemma-4-26B-A4B-MLX-8bit

## Resumen

`Xylolabs/gemma-4-26B-A4B-MLX-8bit` es una cuantizacion en 8 bits para MLX de `google/gemma-4-26B-A4B`, el modelo multimodal de Google con arquitectura de mezcla de expertos (MoE) y 26B parametros totales. El identificador indica 4B de parametros activos por token, aunque la model card de esta ficha no detalla la arquitectura interna del modelo base. Lo publica Xylolabs, un tercero que convierte y cuantiza pesos para su uso con `mlx-lm` en Apple Silicon.

El modelo resuelve el problema de ejecutar un modelo multimodal de gran tamano en hardware de Apple con memoria unificada limitada: la version 8-bit ocupa 26,811 GB en disco frente a los pesos BF16 originales, y la version 4-bit del mismo autor ocupa 14,468 GB. La cuantizacion 8-bit mantiene una divergencia KL media de 0,0047 frente a BF16 con un 97,37% de coincidencia top-1 en WikiText-2, lo que la hace adecuada para despliegues donde se prioriza fidelidad sobre ahorro extremo de memoria.

Es relevante ahora porque permite ejecutar localmente un modelo de 26B con capacidades de vision y texto (pipeline `image-text-to-text`) en Mac Studio de 48 GB o mas, con una ventana de contexto de 32K segun la tabla de hardware de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), segun el identificador A4B; detalles internos no disponibles |
| Parametros totales | 26B (segun el identificador del modelo base) |
| Parametros activos | 4B (segun el identificador A4B); no verificado en la model card |
| Longitud de contexto | 32K (segun la tabla de recomendacion de hardware de la model card) |
| Tipos de cuantizacion | 8-bit (esta version); el autor publica tambien una version 4-bit |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), libreria `mlx-lm` |
| Tamano del repo | 26,8 GB |
| Pipeline | `image-text-to-text` |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-26B-A4B` emplea una arquitectura de mezcla de expertos con 26B de parametros totales y aproximadamente 4B activos por token, segun el identificador. La model card de esta cuantizacion no proporciona detalles sobre el numero de capas, dimensiones de atencion, numero de expertos, datos de entrenamiento, tokens vistos ni si hubo RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas del modelo base.

Esta ficha corresponde a una conversion y cuantizacion realizadas por Xylolabs sobre los pesos BF16 originales de Transformers, orientadas a `mlx-lm` en Apple Silicon. La cuantizacion es de 8 bits y la model card reporta metricas de fidelidad frente a BF16 (divergencia KL y coincidencia top-1) en tres conjuntos: WikiText-2, chat crudo y texto reservado. No se documenta el metodo exacto de cuantizacion (por ejemplo, GPTQ, AWQ o cuantizacion simple por grupo), aunque el enlace al repositorio `tensix-bfp-gptq` sugiere el uso de GPTQ.

## Capacidades

- Generacion de texto y procesamiento de imagenes (pipeline `image-text-to-text`), segun la etiqueta del modelo.
- Razonamiento y conversacion multi-turno, inferido del uso de `mlx_lm.generate` con prompts de chat en la model card.
- Capacidad multimodal imagen-texto: el modelo base acepta entradas de imagen, aunque la model card no detalla tareas concretas (VQA, captioning, OCR).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el campo de idiomas del modelo no esta poblado.
- Modo de razonamiento extendido (etiquetas think): no disponible en la informacion proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Asistente multimodal local en Mac: ejecutar el modelo con `mlx-lm` en un Mac Studio de 48 GB o mas para responder preguntas sobre imagenes y texto sin enviar datos a la nube, aprovechando los 32K de contexto.
- Analisis de documentos con imagenes: procesar capturas, diagramas o paginas escaneadas junto con instrucciones de texto para extraer informacion estructurada, gracias al pipeline `image-text-to-text`.
- Chat de soporte tecnico con contexto largo: mantener conversaciones multi-turno de hasta 32K tokens con historial extenso, usando la version 8-bit para preservar fidelidad en respuestas tecnicas.
- Prototipado de aplicaciones de IA en Apple Silicon: desarrollar y validar pipelines con `mlx-lm==0.32.2` antes de desplegar en infraestructura mayor, dado que el formato MLX esta optimizado para el framework de Apple.
- Generacion de codigo asistida en local: usar el modelo como asistente de programacion en editores integrados via `mlx-lm`, con la ventaja de no requerir conexion externa.
- Evaluacion comparativa de cuantizaciones: emplear la version 8-bit como referencia de alta fidelidad (97,37% top-1 en WikiText-2) frente a la 4-bit (92,90%) para decidir el equilibrio entre memoria y precision en produccion.
- Investigacion en multimodalidad: estudiar el comportamiento de un MoE de 26B con vision en entornos controlados, dado que la licencia Apache 2.0 permite uso comercial y modificacion.

## Benchmarks y rendimiento

La model card reporta metricas de fidelidad de la cuantizacion frente a los pesos BF16 de Transformers, no benchmarks de tareas (MMLU, HumanEval, GSM8K no estan disponibles).

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Raw chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 26,811 GB | 0,004689 | 97,373% | 0,004118 | 97,098% | 0,003810 | 97,255% | 6/7 |
| Xylolabs MLX 4-bit | 14,468 GB | 0,030878 | 92,902% | 0,026823 | 92,961% | 0,031417 | 91,686% | 6/7 |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 26,8 GB de pesos en 8-bit; la model card recomienda 48 GB de memoria unificada como minimo para esta version con contexto de 32K.
- Hardware recomendado segun la model card: Mac Studio M5 Max con GPU de 40 nucleos y 48 GB o 64 GB; Mac Studio M5 Ultra con 96 GB, 256 GB o 512 GB.
- Alternativa para equipos mas pequenos: la version 4-bit (14,5 GB) cabe en Mac Studio M5 Max de 32 nucleos con 36 GB de memoria unificada.
- GPU consumer: no aplica directamente, ya que el formato MLX esta disenado para Apple Silicon; no hay informacion sobre ejecucion en GPU NVIDIA.
- Opciones de despliegue: `mlx-lm==0.32.2` (unica libreria documentada en la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-26B-A4B-MLX-8bit | 26B totales / 4B activos | 32K | 8-bit MLX | Apache 2.0 | Hugging Face, 325 descargas |
| Xylolabs/gemma-4-26B-A4B-MLX-4bit | 26B totales / 4B activos | 32K | 4-bit MLX | Apache 2.0 | Hugging Face |
| google/gemma-4-26B-A4B (BF16 original) | 26B totales / 4B activos | No disponible | BF16 | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento en tareas para comparar con otros modelos de la misma categoria; la unica comparacion disponible es entre cuantizaciones del mismo modelo base.

## Limitaciones y advertencias

- La cuantizacion 8-bit introduce una divergencia KL de 0,0047 frente a BF16 y un 97,37% de coincidencia top-1; no es identica al modelo original y puede degradar tareas sensibles a precision numerica.
- El recuento de parametros del identificador (26B totales, 4B activos) no esta verificado en la model card; la propia ficha de Hugging Face advierte que el recuento no es verificado y no debe inferirse tamano de pesos ni VRAM a partir de el.
- Los idiomas soportados no estan documentados; no se puede asumir cobertura multilingue sin verificar el modelo base.
- No hay datos sobre sesgos, riesgo de alucinacion ni evaluaciones de seguridad en la informacion disponible.
- El formato MLX limita el despliegue a Apple Silicon; no es portable a GPU NVIDIA sin conversion adicional.
- La licencia Apache 2.0 permite uso comercial, pero el autor indica que la conversion y cuantizacion son propias y remite a `NOTICE` para avisos adicionales.
- La version 8-bit requiere al menos 48 GB de memoria unificada con contexto de 32K segun la model card; en equipos de 36 GB solo cabe la version 4-bit.
- No se documenta el metodo de cuantizacion ni si se aplico calibracion, lo que dificulta reproducir o auditar el proceso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B
- Version 4-bit del mismo autor: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-MLX-4bit
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-26b-a4b-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio tensix-bfp-gptq (mencionado en los assets de la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
