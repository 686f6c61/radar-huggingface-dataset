# Xylolabs/InternVL3.5-8B-GGUF

## Resumen

InternVL3.5-8B-GGUF es la coleccion de cuantizaciones GGUF del modelo multimodal InternVL3.5-8B, desarrollado originalmente por OpenGVLab (Shanghai AI Laboratory) y publicada por Xylolabs para su uso con llama.cpp. El modelo base es un transformer denso de unos 8.190 millones de parametros que combina un codificador visual con un modelo de lenguaje, lo que le permite procesar imagenes y texto de forma conjunta. Esta version GGUF resuelve el problema de despliegue en hardware de consumo: reduce el peso del modelo desde los aproximadamente 16 GB en BF16 hasta 2,1 GB en las cuantizaciones mas agresivas, manteniendo la fidelidad de la distribucion de tokens medida frente a la referencia BF16.

La publicacion incluye una escalera completa de cuantizaciones, desde IQ1_S hasta Q8_0, con calibracion mediante imatrix y evaluacion de divergencia KL sobre WikiText-2 y prosa reservada. Ademas, incorpora los ficheros mmproj necesarios para el procesamiento de vision en llama.cpp, lo que permite ejecutar el modelo completo (texto e imagen) en entornos locales. Es relevante ahora porque facilita el uso de un modelo multimodal de 8B en GPUs de consumo y en equipos Apple Silicon, con datos objetivos de degradacion por cuantizacion que permiten elegir el equilibrio adecuado entre tamano y calidad.

La licencia Apache 2.0 del modelo base se mantiene en esta redistribucion, lo que habilita uso comercial sin restricciones adicionales conocidas. El repositorio ocupa 75,5 GB en total y acumula casi 4.900 descargas desde su publicacion en diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (codificador visual + modelo de lenguaje) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32K (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_S, IQ3_M, IQ4_NL, IQ4_XS, Q2_K, Q3_K_M, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0; mmproj en BF16 y Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base InternVL3.5-8B sigue la familia InternVL, que empareja un codificador visual con un modelo de lenguaje de gran tamano mediante un proyector que alinea los embeddings visuales con el espacio de tokens del LLM. Se trata de un transformer denso de 8.190 millones de parametros, sin mezcla de expertos. La model card de esta redistribucion no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si se aplicaron tecnicas de RLHF o DPO; esa informacion corresponde a la model card del modelo base de OpenGVLab, no incluida en la informacion proporcionada.

La innovacion tecnica destacable de esta publicacion es el proceso de cuantizacion: Xylolabs aplica calibracion con imatrix (importance matrix) y evalua la fidelidad de cada cuantizacion mediante divergencia KL y acuerdo top-1 frente a la referencia BF16 en WikiText-2 y en prosa reservada. Las cuantizaciones marcadas como "pending" (IQ1_M a IQ4_NL) ajustan los tipos de tensor al tamano de una cuantizacion publica de referencia y estan pensadas para entornos con memoria limitada, por debajo de 4,5 bits por peso. El repositorio incluye tambien los ficheros mmproj en BF16 y Q8_0 para habilitar la torre de vision en llama.cpp.

## Capacidades

- Generacion de texto y razonamiento multimodal: procesa imagenes junto con texto gracias a los ficheros mmproj incluidos.
- Comprension de imagenes: al ser una cuantizacion de InternVL3.5, hereda las capacidades de vision del modelo base (descripcion de imagenes, VQA, OCR y similares), si bien la model card no detalla el alcance exacto.
- Generacion de codigo y matematicas: capacidades propias del LLM subyacente del modelo base, no documentadas en esta ficha.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el campo de idiomas no esta cumplimentado.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Procesamiento local de imagenes y documentos: con los ficheros mmproj y una cuantizacion Q4_K_M (5,03 GB), el modelo puede ejecutarse en una GPU de 8-12 GB para tareas de descripcion de imagenes, extraccion de texto y respuesta a preguntas visuales sin enviar datos a la nube.
- Asistente multimodal en estaciones de trabajo: en una RTX 4090 o 3090 (24 GB) se puede cargar Q8_0 (8,71 GB) con contexto de 32K, adecuado para analizar capturas, diagramas o documentacion tecnica en sesiones largas.
- Despliegue en Apple Silicon: la tabla de hardware indica que un Mac Studio M5 Max con 128 GB ejecuta Q8_0 a 32K de contexto, lo que permite prototipado multimodal en local sin GPU dedicada.
- Evaluacion y experimentation de cuantizaciones: la escalera completa con metricas KL y top-1 permite a investigadores medir el impacto de la cuantizacion en sus propias tareas antes de fijar una version para produccion.
- Integracion en pipelines con llama.cpp: al ser GGUF compatible con llama.cpp, puede integrarse en herramientas como llama-cli, servidores compatibles con la API de OpenAI (tag endpoints_compatible) y aplicaciones basadas en llama-cpp-python.
- Entornos con memoria muy limitada: las cuantizaciones IQ2 e IQ1 (2,1-3,1 GB) permiten ejecutar el modelo en dispositivos con poca VRAM o RAM, aceptando la perdida de fidelidad documentada en la tabla de precision.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Si incluye metricas de fidelidad de cuantizacion frente a la referencia BF16:

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out |
|---|---:|---:|---:|---:|---:|
| Q2_K | 3,28 GB | 0,370268 | 76,19% | 0,563895 | 72,51% |
| Q3_K_M | 4,12 GB | 0,244798 | 83,60% | 0,273383 | 82,15% |
| IQ4_XS | 4,56 GB | 0,105761 | 90,08% | 0,059973 | 90,21% |
| Q4_K_S | 4,80 GB | 0,043666 | 91,81% | 0,052669 | 90,51% |
| Q4_K_M | 5,03 GB | 0,030895 | 92,77% | 0,066071 | 91,47% |
| Q5_K_M | 5,85 GB | 0,020468 | 94,66% | 0,013339 | 94,79% |
| Q6_K | 6,73 GB | 0,012574 | 96,12% | 0,013232 | 95,63% |
| Q8_0 | 8,71 GB | 0,001352 | 98,19% | 0,002113 | 97,68% |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: desde unos 2,5 GB para IQ1_S/IQ2_XXS hasta unos 9 GB para Q8_0, mas el espacio del contexto y los tensores de vision (mmproj Q8_0 ocupa 0,365 GB; BF16, 0,679 GB).
- GPU recomendadas segun la model card: RTX 4090/3090 (24 GB) con Q8_0 y 32K de contexto; RTX 5090 (32 GB), RTX 6000 Ada (48 GB), H100 (80 GB) y RTX PRO 6000 (96 GB) con el mismo fichero y contexto.
- Cabe en GPU de consumo: si. Las cuantizaciones Q4_K_M (5,03 GB) o IQ4_XS (4,56 GB) son viables en GPUs de 8-12 GB; las IQ2/IQ1 permiten incluso entornos de 4 GB.
- Apple Silicon: la model card cita un Mac Studio M5 Max (128 GB) ejecutando Q8_0 a 32K.
- Opciones de despliegue: llama.cpp (llama-cli con `-hf Xylolabs/InternVL3.5-8B-GGUF:Q4_K_M`), servidores compatibles con la API de OpenAI (tag endpoints_compatible) y cualquier runtime que consuma GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| InternVL3.5-8B-GGUF (esta ficha) | 8,19B | 32K | GGUF | Apache 2.0 | Cuantizaciones con imatrix y metricas KL publicadas |
| OpenGVLab/InternVL3_5-8B | 8,19B | no disponible | safetensors | Apache 2.0 | Modelo base en BF16; referencia de calidad |
| Otros GGUF multimodales de ~8B | no disponible | no disponible | GGUF | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de benchmarks de tareas que permitan una comparacion cuantitativa con alternativas; la comparativa se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- Las cuantizaciones por debajo de 4 bits (IQ3, IQ2, IQ1) muestran una degradacion notable: Q2_K baja al 76,19% de acuerdo top-1 en WikiText-2 y al 72,51% en held-out, por lo que no son recomendables para tareas sensibles a la calidad.
- Las cuantizaciones marcadas como "pending" (IQ1_M a IQ4_NL) ajustan los tipos de tensor al tamano de una cuantizacion publica de referencia; su calidad no esta avalada por las metricas KL de la tabla principal.
- La model card no documenta sesgos, riesgo de alucinacion ni limitaciones de idioma del modelo base; deben consultarse en la model card de OpenGVLab/InternVL3_5-8B.
- El campo de idiomas no esta cumplimentado, por lo que no se puede confirmar el soporte multilingue desde esta ficha.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base y de los datos de entrenamiento originales.
- El rendimiento de la torre de vision en llama.cpp depende de la version del runtime y de la carga correcta del fichero mmproj; sin el, el modelo solo procesa texto.
- El repositorio completo ocupa 75,5 GB; descargar solo la cuantizacion necesaria y el mmproj correspondiente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/InternVL3.5-8B-GGUF
- Modelo base: https://huggingface.co/OpenGVLab/InternVL3_5-8B
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- llama.cpp: https://github.com/ggerganov/llama.cpp
