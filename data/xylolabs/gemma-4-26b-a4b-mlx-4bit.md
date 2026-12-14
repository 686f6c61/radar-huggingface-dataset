# Xylolabs/gemma-4-26B-A4B-MLX-4bit

## Resumen

Gemma 4 26B A4B MLX 4-bit es una cuantizacion en 4 bits del modelo multimodal google/gemma-4-26B-A4B, publicada por Xylolabs en formato MLX para su uso con la libreria mlx-lm en hardware Apple Silicon. El modelo base, desarrollado por Google DeepMind, emplea una arquitectura Mixture-of-Experts (MoE) con 26 mil millones de parametros totales y aproximadamente 4 mil millones de parametros activos por token, lo que permite un equilibrio entre capacidad y eficiencia computacional. Esta version cuantizada ocupa 14,5 GB en disco y esta pensada para ejecutarse en equipos con memoria unificada de 32 GB o superior, como un Mac Studio M5 Max.

La relevancia de esta ficha radica en que permite desplegar localmente un modelo de la familia Gemma 4 con capacidades de razonamiento, codigo y soporte de agentes en hardware de consumo de gama alta, sin depender de GPUs dedicadas. La cuantizacion a 4 bits reduce el peso a aproximadamente la mitad respecto a la version de 8 bits (26,8 GB), manteniendo una fidelidad alta frente a los pesos BF16 originales, con una divergencia KL media de 0,0297 y una tasa de coincidencia top-1 del 92,5% en los conjuntos de evaluacion empleados.

Es importante senalar que esta version omite la torre de vision del modelo original, por lo que solo procesa texto. El modelo base soporta contexto de hasta 256K tokens, aunque la model card de esta cuantizacion recomienda 32K en los escenarios de hardware listados. La licencia es Apache 2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), segun modelo base |
| Parametros totales | 26B (segun denominacion del modelo base; recuento no verificado) |
| Parametros activos | Aproximadamente 4B (segun denominacion "A4B") |
| Longitud de contexto | Hasta 256K en el modelo base; 32K recomendado en la tabla de hardware de esta cuantizacion |
| Tipos de cuantizacion | 4-bit (esta version); existe version 8-bit del mismo autor |
| Idiomas soportados | No disponible en la informacion proporcionada (el modelo base declara mas de 140 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (repo de 14,5 GB) |

## Arquitectura y entrenamiento

El modelo base Gemma 4 26B A4B es un transformer con arquitectura Mixture-of-Experts, disenado por Google DeepMind dentro de la familia Gemma 4. La familia incluye variantes densas y MoE en cinco tamanos (E2B, E4B, 12B, 26B A4B y 31B), con soporte multimodal de texto, imagen, video y audio (audio nativo en E2B, E4B y 12B). El modelo base incorpora modos de razonamiento configurables ("thinking modes"), soporte nativo del rol `system` y capacidades de function calling. La model card del modelo base no detalla en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Esta cuantizacion concreta ha sido realizada por Xylolabs mediante conversion de los pesos originales a formato MLX y cuantizacion a 4 bits, omitiendo la torre de vision. La model card reporta metricas de fidelidad frente a los pesos BF16 de Transformers: divergencia KL de 0,030878 en WikiText-2, 0,026823 en chat crudo y 0,031417 en texto reservado, con tasas de coincidencia top-1 de 92,9%, 93,0% y 91,7% respectivamente. La comprobacion de respuestas ("answer check") es de 6/7. La version 8-bit del mismo autor alcanza una divergencia KL media de 0,0042 y un top-1 del 97,2%, a costa de duplicar el tamano (26,8 GB).

## Capacidades

- Generacion de texto y razonamiento con modos de pensamiento configurables (etiquetas think en el modelo base).
- Generacion de codigo y soporte de function calling nativo, segun el modelo base.
- Capacidades agenticas y razonamiento multi-paso, orientadas a agentes autonomos.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Multilingue en el modelo base (mas de 140 idiomas); esta cuantizacion no declara lista de idiomas propia.
- Vision: no disponible en esta version, ya que la torre de vision fue omitida durante la conversion.
- Audio: no disponible en esta version (el modelo base solo lo soporta nativamente en E2B, E4B y 12B).

## Casos de uso

- Asistente de codigo local en Mac: el modelo puede integrarse en editores o terminales mediante mlx-lm para autocompletado, explicacion y refactorizacion de codigo, aprovechando sus capacidades de codigo y su ejecucion completamente local en equipos con 32 GB de memoria unificada.
- Agentes autonomos en estaciones de trabajo Apple: con soporte de function calling y razonamiento multi-paso, puede orquestar llamadas a herramientas en flujos de automatizacion locales sin enviar datos a la nube.
- Procesamiento de documentacion tecnica: con contexto de hasta 32K tokens en el escenario recomendado, permite resumir y consultar manuales, especificaciones o repositorios de documentacion extensos.
- Prototipado de aplicaciones de chat multi-turno: el soporte del rol `system` y los modos de razonamiento configurables facilitan construir asistentes con instrucciones persistentes y comportamiento controlado.
- Analisis y generacion de texto en entornos con requisitos de privacidad: al ejecutarse en local con licencia Apache 2.0, es adecuado para pipelines internos donde no se permite el envio de datos a APIs externas.
- Educacion e investigacion: sirve como banco de pruebas para estudiar el comportamiento de modelos MoE cuantizados, comparando la fidelidad de la cuantizacion 4-bit frente a 8-bit y BF16 con las metricas KL y top-1 publicadas.
- Generacion de contenido multilingue: aunque esta version no declara idiomas propios, hereda del modelo base el soporte de mas de 140 idiomas, util para traduccion y redaccion en entornos locales.

## Benchmarks y rendimiento

La model card de esta cuantizacion reporta metricas de fidelidad frente a los pesos BF16, no benchmarks de tareas estandar:

| Metrica | MLX 4-bit (14,468 GB) | MLX 8-bit (26,811 GB) |
|---|---:|---:|
| WikiText-2 KL | 0,030878 | 0,004689 |
| WikiText-2 top-1 | 92,902% | 97,373% |
| Raw chat KL | 0,026823 | 0,004118 |
| Raw chat top-1 | 92,961% | 97,098% |
| Held-out KL | 0,031417 | 0,003810 |
| Held-out top-1 | 91,686% | 97,255% |
| Media KL (tres conjuntos) | 0,029706 | 0,004206 |
| Media top-1 | 92,516% | 97,242% |
| Answer check | 6/7 | 6/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 14,5 GB de pesos en 4 bits; se recomienda un equipo con al menos 32 GB de memoria unificada para dejar margen al contexto y a la cache KV.
- Hardware recomendado por el autor: Mac Studio M5 Max de 32 nucleos de GPU con 36 GB de memoria unificada (4-bit, contexto 32K). Para 8-bit, Mac Studio M5 Max de 40 nucleos (48 GB o mas) o M5 Ultra.
- GPU dedicadas: no disponible; esta cuantizacion esta pensada para Apple Silicon mediante MLX, no para CUDA.
- Cabe en GPU de consumo: no aplica en el sentido habitual; el equivalente es memoria unificada de Apple Silicon de 32 GB o superior.
- Opciones de despliegue: mlx-lm (version 0.32.2 indicada en la model card), con el comando `mlx_lm.generate`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs gemma-4-26B-A4B MLX 4-bit | 26B totales / ~4B activos | 32K recomendado (256K en base) | MLX 4-bit, 14,5 GB | Apache 2.0 | Solo texto; top-1 medio 92,5% frente a BF16 |
| Xylolabs gemma-4-26B-A4B MLX 8-bit | 26B totales / ~4B activos | 32K recomendado (256K en base) | MLX 8-bit, 26,8 GB | Apache 2.0 | Solo texto; top-1 medio 97,2%; requiere mas memoria |
| google/gemma-4-26B-A4B (BF16) | 26B totales / ~4B activos | Hasta 256K | Safetensors BF16 | Apache 2.0 | Multimodal completo (texto e imagen); referencia de fidelidad |

No se dispone en la informacion proporcionada de comparaciones con modelos de otros fabricantes (por ejemplo, alternativas MoE de tamano similar); se indica como no disponible.

## Limitaciones y advertencias

- Esta version omite la torre de vision: no procesa imagenes ni video, a diferencia del modelo base.
- No soporta audio, capacidad que en el modelo base esta limitada a E2B, E4B y 12B.
- La cuantizacion a 4 bits introduce degradacion medible: divergencia KL media de 0,0297 y top-1 del 92,5% frente a BF16, inferior a la version 8-bit (0,0042 y 97,2%).
- El contexto recomendado en la tabla de hardware es de 32K, muy por debajo de los 256K del modelo base; usos con contextos mayores no estan validados por el autor de la cuantizacion.
- La lista de idiomas soportados no esta declarada en esta ficha; el multilingue se hereda del modelo base pero no se ha verificado en la version cuantizada.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de sesgo o robustez para esta cuantizacion.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- Licencia Apache 2.0: permite uso comercial, pero deben conservarse los avisos de licencia y el fichero NOTICE del autor de la conversion.
- Dependencia de mlx-lm 0.32.2 y de hardware Apple Silicon; no es portable a entornos CUDA sin reconversion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-MLX-4bit
- Version 8-bit del mismo autor: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B
- Informe tecnico (arXiv): https://arxiv.org/abs/2607.02770
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion de Gemma: https://ai.google.dev/gemma/docs/core
- Repositorio GitHub de Google Gemma: https://github.com/google-gemma
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de Gemma en Google DeepMind: https://deepmind.google/models/gemma/
- Repositorio de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
