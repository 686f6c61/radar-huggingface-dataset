# sarissio/Gemma4-26B-A4B-RAD

## Resumen

Gemma4-26B-A4B-RAD es una distribucion cuantizada en formato `.rad` del modelo google/gemma-4-26B-A4B-it, publicada por el usuario sarissio el 24 de diciembre de 2026. El modelo base es un Mixture-of-Experts (MoE) de Google con 26.000 millones de parametros totales y 4.000 millones activos por token, lo que lo situa en la gama de modelos eficientes en computo capaces de ofrecer calidad de un modelo denso grande con coste de inferencia de uno mucho menor.

El paquete incorpora, ademas del modelo cuantizado, un modelo drafter (`z-lab/gemma-4-26B-A4B-it-DFlash`) para decodificacion especulativa, pensado exclusivamente para ejecutarse en el motor Radiance o en el servicio gestionado Sarissio. No es una conversion generica a GGUF o safetensors: el formato de pesos y la libreria (`radiance`) condicionan por completo el despliegue.

Es relevante porque combina arquitectura MoE de ultima generacion con contexto declarado de 256k tokens y un esquema de decodificacion especulativa que reduce la latencia en generacion autoregresiva. Ahora bien, la propia model card advierte de que no ha sido probada por el autor, y el repo presenta un tamano de 36,7 GB que conviene verificar antes de descargar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer, modelo base google/gemma-4-26B-A4B-it |
| Parametros totales | 26B (26.000 millones) |
| Parametros activos | 4B (4.000 millones), segun la nomenclatura A4B |
| Longitud de contexto | 256k tokens (segun model card) |
| Tipos de cuantizacion | Cuantizacion especifica del formato `.rad` (bits exactos no disponibles) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache-2.0 (heredada del modelo base; ver Gemma 4 license page) |
| Formato de pesos | `.rad` (propietario de Radiance / Sarissio) + drafter DFlash |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-26B-A4B-it` emplea una arquitectura de mezcla de expertos con 26.000 millones de parametros totales y 4.000 millones activos por token, lo que clasifica el modelo como MoE disperso con factor de activacion aproximado de 6,5x. La variante `it` corresponde a la version ajustada a instrucciones. No se dispone en la informacion proporcionada de detalles sobre numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el entrenamiento del modelo base.

La contribucion especifica de esta distribucion es doble: por un lado, la conversion a un formato cuantizado `.rad` optimizado para el motor Radiance; por otro, la inclusion de un drafter (`z-lab/gemma-4-26B-A4B-it-DFlash`) que habilita decodificacion especulativa, tecnica por la que un modelo pequeno propone tokens que el modelo grande verifica en paralelo, reduciendo el numero de pasos secuenciales de generacion. El autor no documenta el metodo de cuantizacion aplicado ni la tasa de aceptacion del drafter.

## Capacidades

- Generacion de texto en modo chat e instruccion, dado que el base es la variante `-it`.
- Razonamiento (`reasoning`), etiquetado explicitamente en las tags del repo.
- Uso de herramientas (`tool-use`), con soporte de function calling declarado en tags.
- Contexto extenso de hasta 256.000 tokens, adecuado para documentos largos y conversaciones multi-turno.
- Decodificacion especulativa mediante drafter dedicado, orientada a reducir latencia.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponibles (el pipeline es `text-generation`).

## Casos de uso

- Atencion al cliente automatizada: la ventana de 256k tokens permite mantener el historial completo de conversaciones multi-turno y documentos de producto sin truncar, aunque el despliegue exige el motor Radiance.
- Asistentes de automatizacion con herramientas: las tags `tool-use` indican soporte de function calling, util para integrar el modelo en agentes que consultan APIs, bases de datos o lenguajes de programacion.
- Procesamiento de documentacion extensa: analisis de contratos, informes o codebases completos que caben en 256k tokens, reduciendo la necesidad de pipelines RAG fragmentados.
- Inferencia con requisitos de baja latencia: la inclusion del drafter DFlash hace esta build indicada para servicios interactivos donde la decodificacion especulativa reduce el tiempo por token respecto a generacion autoregresiva estandar.
- Razonamiento multi-paso en agentes: combinacion de razonamiento y uso de herramientas para tareas que requieren planificar y ejecutar varios pasos encadenados.
- Despliegue controlado en un stack especifico: organizaciones que ya operan Sarissio o Radiance pueden incorporar el modelo con `sarissio pull gemma4-26b-a4b`, sin reconvertir pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El repo ocupa 36,7 GB, cifra que incluye pesos cuantizados y drafter; el pico en memoria durante inferencia no esta documentado.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Encaje en GPU de consumo: no disponible; 36,7 GB supera la VRAM de una RTX 4090 (24 GB) en un solo dispositivo, aunque el reparto entre vLLM/Radiance y cuantizacion concreta puede cambiar el requisito real.
- Opciones de despliegue: Sarissio (`sarissio pull gemma4-26b-a4b`) y motor Radiance. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.rad` no es GGUF ni safetensors estandar.
- Latencia y throughput: no disponibles. La decodificacion especulativa del drafter deberia reducir latencia, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| sarissio/Gemma4-26B-A4B-RAD | 26B totales / 4B activos | 256k | `.rad` / Radiance, Sarissio | Apache-2.0 | Cuantizado, con drafter; no probado segun autor |
| google/gemma-4-26B-A4B-it | 26B totales / 4B activos | 256k (segun este repo) | Safetensors / stack estandar | Apache-2.0 | Modelo base oficial de Google |
| z-lab/gemma-4-26B-A4B-it-DFlash | No disponible | No disponible | No disponible | No disponible | Drafter incluido en esta build |

## Limitaciones y advertencias

- La model card indica explicitamente que el modelo no ha sido probado por el autor, por lo que no hay validacion publicada de la conversion cuantizada.
- El formato `.rad` ata el uso al motor Radiance o al servicio Sarissio; no es portable a llama.cpp, vLLM ni Ollama sin reconversion.
- El tamano del repo (36,7 GB) conviene contrastarlo con la cuantizacion declarada antes de desplegar.
- No se conoce el impacto de la cuantizacion en calidad respecto al modelo base oficial.
- Riesgo de alucinacion: no disponible en la informacion proporcionada; aplica el comportamiento general de los LLM del modelo base.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Soporte de idiomas: no especificado; el modelo base es de Google y probablemente multilingue, pero esta build no lo declara.
- Licencia Apache-2.0 con remision a la Gemma 4 license page; revisar condiciones de uso comercial del modelo base antes de produccion.
- La build no esta fabricada ni respaldada por Google ni por z-lab, segun indica la propia model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sarissio/Gemma4-26B-A4B-RAD
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Drafter DFlash: https://huggingface.co/z-lab/gemma-4-26B-A4B-it-DFlash
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Servicio Sarissio: https://sarissio.com
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
