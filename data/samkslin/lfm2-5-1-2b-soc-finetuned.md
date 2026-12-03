# samkslin/lfm2.5-1.2b-soc-finetuned

## Resumen

El modelo `samkslin/lfm2.5-1.2b-soc-finetuned` es un ajuste fino derivado de `LiquidAI/LFM2.5-1.2B-Instruct`, el modelo de lenguaje compacto de Liquid AI. Lo publica el usuario samkslin en Hugging Face y se distribuye unicamente en formato GGUF cuantizado a Q4_0, con un tamano de fichero de 695.751.040 bytes (aproximadamente 0,65 GB). El modelo base emplea una arquitectura propia de Liquid AI orientada a inferencia eficiente en CPU y dispositivos de borde, con 1.170.340.608 parametros totales.

La particularidad de esta publicacion es su proceso de construccion: el autor ha tomado el modelo base en una revision concreta y le ha aplicado una actualizacion SFT densa de 25.000 pasos (paso 2.029, semilla 482917), que despues ha mezclado al 75% con los pesos originales. El resultado se ha exportado a GGUF con proyectores Q4_0 y el embedding Q6_K atado. Es, por tanto, un modelo de proposito conversacional pensado para ejecutarse en hardware modesto, no una nueva arquitectura.

La relevancia de esta ficha es limitada pero concreta: sirve como ejemplo de finetune comunitario sobre un modelo pequeno de Liquid AI, con metricas declaradas por el autor (72,23% en una confirmacion congelada de 704 items y 82,96%-83,00% en un benchmark publico de CPU) que no deben interpretarse como resultados comparables a benchmarks academicos estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (heredada de LiquidAI/LFM2.5-1.2B-Instruct; familia LFM de Liquid AI) |
| Parametros totales | 1.170.340.608 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_0 (proyectores Q4_0, embedding Q6_K atado); unico fichero publicado |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (categoria "other" en Hugging Face) |
| Formato de pesos | GGUF (`q4_0.gguf`, 695.751.040 bytes) |
| SHA-256 del fichero | `63fc9a5c44bcead121745d4eed96ffcaac33889335d261daa506eea3cb4a3701` |
| Modelo base | LiquidAI/LFM2.5-1.2B-Instruct, revision `b9d816ab510f9a28dca37cb182e9da8b0226e13c` |
| Metodo de ajuste | SFT denso de 25.000 pasos, mezcla al 75% con pesos originales |
| Tamano del repo | 0,7 GB |
| Descargas | 149 |
| Likes | 0 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo LFM2.5 de Liquid AI, que esta disenada para eficiencia en inferencia sobre CPU y hardware de borde. La model card de esta publicacion no detalla la arquitectura interna (tipo de atencion, capas, dimensiones ocultas ni vocabulario), por lo que esos datos deben consultarse en la model card del modelo base. Lo que si se especifica es que se trata de un modelo denso de 1.170 millones de parametros, sin mezcla de expertos.

El entrenamiento de este derivado consiste en una actualizacion SFT densa de 25.000 pasos (registrada en el paso 2.029 con semilla 482917) aplicada sobre la revision fijada del modelo base. Esa actualizacion se mezclo al 75% con los pesos originales, un esquema de interpolacion de pesos que suaviza el ajuste y reduce el riesgo de degradacion. Posteriormente se exporto a GGUF con proyectores Q4_0 y embedding Q6_K atado, y el acelerador objetivo usa una proyeccion de salida Q4_0 efectiva. No se documentan datos sobre el dataset de SFT, numero de tokens, composicion ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional, heredada del modelo Instruct base.
- Razonamiento y respuesta a instrucciones en formato chat (tag `conversational`).
- Inferencia en CPU y dispositivos de borde gracias al formato GGUF Q4_0 y al tamano reducido.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Vision, audio o modo thinking: no disponible.

## Casos de uso

- Asistente conversacional local en CPU: el fichero Q4_0 de 0,65 GB permite ejecutar el modelo en portatiles sin GPU dedicada mediante llama.cpp u Ollama, gestionando dialogos de chat basicos.
- Prototipado rapido de aplicaciones de chat: al ser un GGUF ligero, se puede integrar en un backend de demostracion para validar flujos conversacionales antes de escalar a modelos mayores.
- Clasificacion y etiquetado de texto en lote: con 1,17B parametros y cuantizacion Q4_0, es viable procesar grandes volumenes de texto en CPU con coste energetico bajo.
- Filtrado y moderacion de contenido en el borde: su tamano permite desplegarlo en dispositivos con recursos limitados para tareas de cribado previo antes de enviar a un modelo mayor.
- Educacion e investigacion sobre finetuning: sirve como caso de estudio de interpolacion de pesos (mezcla al 75%) y exportacion GGUF para quienes quieran replicar el pipeline.
- Pruebas de integracion con endpoints compatibles: el tag `endpoints_compatible` sugiere su uso en entornos que consumen APIs estilo OpenAI, util para validar integraciones sin coste de GPU.

## Benchmarks y rendimiento

Los unicos resultados publicados son los declarados por el autor en la model card, que no corresponden a benchmarks academicos estandar y no son directamente comparables con MMLU, HumanEval o GSM8K:

| Evaluacion | Resultado | Notas |
|---|---|---|
| Confirmacion congelada (704 items) | 72,23% | Conjunto de confirmacion fijado por el autor |
| Benchmark publico de CPU (layout efectivo) | 82,96% | Resultado de software |
| Benchmark publico de CPU (fichero exacto de release) | 83,00% | Resultado de software |

No se han publicado resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el caso principal, ya que el unico fichero publicado es GGUF Q4_0 de 0,65 GB pensado para CPU. En GPU, cabria en cualquier tarjeta con al menos 1-2 GB de memoria libre.
- GPU recomendadas: no disponible; el modelo esta orientado a CPU. Cualquier GPU consumer moderna (GTX 1650, RTX 3060, RTX 4090) podria ejecutarlo con llama.cpp con offload parcial o total.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer actuales por su tamano reducido.
- Opciones de despliegue: llama.cpp, Ollama (previa conversion o importacion del GGUF), y entornos compatibles con endpoints (tag `endpoints_compatible`). vLLM y TGI no soportan GGUF de forma nativa en todos los casos, por lo que requeririan conversion a safetensors.
- Latencia y throughput: no disponibles. El autor menciona un benchmark publico de CPU, pero no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| samkslin/lfm2.5-1.2b-soc-finetuned | 1,17B | No disponible | GGUF Q4_0 | LFM Open License v1.0 | Finetune comunitario, solo CPU-friendly |
| LiquidAI/LFM2.5-1.2B-Instruct | 1,17B | No disponible | No disponible en esta ficha | LFM Open License v1.0 | Modelo base oficial, mas formatos y documentacion |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens (segun documentacion publica de Qwen) | safetensors, GGUF | Apache 2.0 | Alternativa de tamano similar con licencia permisiva |
| Llama 3.2 1B Instruct | 1,24B | 128.000 tokens (segun documentacion publica de Meta) | safetensors, GGUF | Llama 3.2 Community License | Alternativa ampliamente soportada en tooling |

La comparativa con Qwen2.5-1.5B y Llama 3.2 1B se basa en datos publicos de sus respectivas documentaciones; no se dispone de evaluaciones cruzadas con este finetune.

## Limitaciones y advertencias

- Es un finetune comunitario con 149 descargas y 0 likes: no ha pasado por una validacion independiente ni por revision por pares.
- Las metricas declaradas (72,23%, 82,96%, 83,00%) proceden de conjuntos definidos por el autor y no son comparables con benchmarks academicos.
- La model card no documenta el dataset de SFT, por lo que se desconoce que sesgos o comportamientos especificos se han introducido.
- Solo se publica un fichero GGUF Q4_0; no hay safetensors ni otras cuantizaciones, lo que limita la inspeccion de pesos y la conversion a otros formatos.
- La licencia LFM Open License v1.0 impone condiciones especificas de uso comercial que deben revisarse antes de desplegar en produccion; no es una licencia permisiva tipo Apache o MIT.
- Riesgo de alucinacion inherente a un modelo de 1,17B parametros, especialmente en tareas de conocimiento factual o razonamiento complejo.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento adecuado fuera del ingles sin evaluacion previa.
- Longitud de contexto no disponible: no se debe asumir una ventana amplia para conversaciones largas o documentos extensos.
- El SHA-256 del fichero esta publicado, lo que permite verificar integridad, pero no hay garantia de reproducibilidad del proceso de mezcla de pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/samkslin/lfm2.5-1.2b-soc-finetuned
- Modelo base (revision fijada): https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct/tree/b9d816ab510f9a28dca37cb182e9da8b0226e13c
- Modelo base (pagina principal): https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Licencia LFM Open License v1.0: incluida en el repositorio como `LICENSE`
