# Pentar0o/Qwen4-35B-A3B-MLX-6bit

## Resumen

Pentar0o/Qwen4-35B-A3B-MLX-6bit es una conversion a formato MLX del modelo Qwen/Qwen4-35B-A3B, realizada por el usuario Pentar0o. Se trata de una cuantizacion a 6 bits pensada para ejecucion en Apple silicon (Macs con chip M-series), generada con la herramienta `mlx_lm convert` sin fine-tuning ni otras modificaciones sobre los pesos originales. El modelo base pertenece a la familia Qwen4 de Alibaba Cloud y, por su nomenclatura, corresponde a una arquitectura MoE (Mixture of Experts) con 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token.

La relevancia de esta publicacion radica en que permite ejecutar un modelo de 35B en equipos Apple con memoria unificada de 64 GB o mas, algo inviable con los pesos en precision completa (que ocuparian del orden de 70 GB). La cuantizacion a 6 bits reduce el tamano en disco a unos 43 GB manteniendo una precision superior a la cuantizacion de 4 bits, lo que la convierte en un compromiso razonable entre calidad y huella de memoria para inferencia local en Mac.

El repositorio incluye los pesos cuantizados y el tokenizer en formato estandar (`tokenizer.json`, `vocab.json`, `merges.txt` y `chat_template.jinja`), de modo que la carpeta se carga directamente en Swift con mlx-swift-lm y swift-transformers sin necesidad de codigo Python. Los pesos de vision del modelo original estan incluidos, pero solo se ha probado la generacion de texto con estos archivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), segun el tag `qwen4_moe`; detalles internos no disponibles |
| Parametros totales | 35B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | A3B, aproximadamente 3B activos por token (segun el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (MLX); existen variantes 4-bit y 8-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (formato nativo de MLX para Apple silicon) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base: unicamente los tags indican `qwen4_moe` y `qwen4`, lo que apunta a un transformer con capas de mezcla de expertos. Con 35B parametros totales y unos 3B activos, el modelo sigue el patron habitual de los MoE dispersos, donde cada token activa solo una fraccion de los expertos, reduciendo el coste computacional por token frente a un modelo denso del mismo tamano.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO en el modelo original. Esta publicacion concreta no introduce entrenamiento adicional: segun la model card, los pesos se convirtieron a MLX y se cuantizaron a 6 bits con `mlx_lm convert`, el tokenizer se exporto a `tokenizer.json` y no se realizo ningun fine-tuning ni otra modificacion.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo: capacidades propias de la familia Qwen4, aunque no verificadas en esta cuantizacion concreta.
- Pesos de vision incluidos en el repositorio, pero solo se ha probado la generacion de texto con estos archivos.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponible (no se listan idiomas en la model card).
- Integracion con APIs compatibles con OpenAI y Anthropic mediante Tohru AI Engine, que sirve el modelo en `localhost:8090/v1`.

## Casos de uso

- Inferencia local en Mac: el caso principal de esta publicacion es ejecutar un modelo MoE de 35B en Apple silicon con 64 GB o mas de memoria unificada, usando mlx-lm o mlx-swift-lm, sin depender de GPUs dedicadas ni de servicios en la nube.
- Desarrollo de aplicaciones nativas en Swift: al incluir el tokenizer en formato estandar, la carpeta se carga directamente con mlx-swift-lm y swift-transformers, lo que permite integrar el modelo en apps de macOS o iOS sin capa Python.
- Servidor local compatible con OpenAI/Anthropic: mediante Tohru AI Engine se expone el modelo en `http://localhost:8090/v1`, de modo que clientes existentes (SDKs de OpenAI, herramientas de agentes) pueden apuntar a el sin cambios de codigo.
- Prototipado de asistentes conversacionales: el tag `conversational` y la plantilla de chat (`chat_template.jinja`) permiten construir asistentes multi-turno locales para pruebas de concepto o entornos con requisitos de privacidad donde no se quiere enviar datos a la nube.
- Evaluacion de cuantizacion: al existir variantes 4-bit, 6-bit y 8-bit del mismo autor, este repositorio sirve para comparar el impacto de la cuantizacion en calidad y memoria sobre un mismo modelo base.
- Generacion de texto por lotes en local: con `mlx_lm.generate` se pueden ejecutar tareas de generacion o resumen sobre documentos en maquinas Apple, aprovechando la inferencia en memoria unificada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria recomendada por el autor: 64 GB o mas de memoria unificada en Mac (Apple silicon).
- Tamano en disco de los pesos: aproximadamente 43 GB (tamano del repo: 46,0 GB).
- No cabe en GPUs consumer con 24 GB de VRAM (RTX 4090, etc.) en esta cuantizacion; el formato MLX esta orientado a Apple silicon, no a CUDA.
- Opciones de despliegue: mlx-lm (`mlx_lm.generate --model Pentar0o/Qwen4-35B-A3B-MLX-6bit`), mlx-swift-lm con swift-transformers, y Tohru AI Engine (app de Mac que sirve APIs compatibles con OpenAI y Anthropic en `localhost:8090/v1`).
- Nota del autor: el soporte de Qwen 4 en mlx-lm y mlx-swift-lm es reciente, por lo que se recomienda usar una version actualizada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Pentar0o/Qwen4-35B-A3B-MLX-6bit | 35B totales, ~3B activos | no disponible | MLX 6-bit | Apache 2.0 | Conversion comunitaria para Apple silicon |
| Pentar0o/Qwen4-35B-A3B-MLX-4bit | 35B totales, ~3B activos | no disponible | MLX 4-bit | Apache 2.0 | Misma base, menor huella de memoria y presumiblemente menor calidad |
| Pentar0o/Qwen4-35B-A3B-MLX-8bit | 35B totales, ~3B activos | no disponible | MLX 8-bit | Apache 2.0 | Misma base, mayor precision y mayor consumo de memoria |
| Qwen/Qwen4-35B-A3B | 35B totales, ~3B activos | no disponible | Pesos originales | Apache 2.0 | Modelo base oficial de Alibaba Cloud |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de estas variantes entre si ni con modelos de otras familias.

## Limitaciones y advertencias

- Solo se ha probado la generacion de texto con estos archivos; los pesos de vision estan incluidos pero su funcionamiento no esta verificado en esta conversion.
- El recuento de parametros del repositorio no esta verificado; los datos de 35B totales y 3B activos provienen del nombre del modelo.
- El soporte de Qwen 4 en mlx-lm y mlx-swift-lm es reciente; versiones antiguas de estas librerias pueden no cargar el modelo correctamente.
- Requiere Apple silicon con 64 GB o mas de memoria unificada; no es desplegable en GPUs NVIDIA ni en entornos CUDA con el formato MLX.
- No hay informacion disponible sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto, por lo que deben evaluarse empiricamente antes de un uso en produccion.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia; no obstante, al ser una conversion comunitaria, conviene verificar que los terminos del modelo base se mantienen.
- La cuantizacion a 6 bits puede introducir degradaciones de calidad frente a los pesos originales; no se han publicado evaluaciones que lo cuantifiquen.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso ni validacion independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Pentar0o/Qwen4-35B-A3B-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 4-bit: https://huggingface.co/Pentar0o/Qwen4-35B-A3B-MLX-4bit
- Variante 8-bit: https://huggingface.co/Pentar0o/Qwen4-35B-A3B-MLX-8bit
- MLX: https://github.com/ml-explore/mlx
- mlx-swift-lm: https://github.com/ml-explore/mlx-swift-lm
- Tohru AI Engine: https://r0o.wtf/tohru-engine/
