# Xylolabs/clairic-MLX-8bit

## Resumen

Clairic MLX 8-bit es una cuantizacion en 8 bits del modelo multimodal Cloudflare/clairic (27B parametros, familia Qwen3.5) realizada por Xylolabs para el runtime MLX de Apple, orientada a su uso con la libreria `mlx-lm`. El modelo original convierte un estado (texto o JSON) junto con un esquema de campos tipados en respuestas estructuradas, con soporte de extraccion de datos, estimaciones numericas y pronosticos, tanto sobre texto como sobre imagenes.

Esta variante concreta es solo texto: segun la model card, se ha convertido a MLX sin la torre de vision ni la cabeza de scoring del modelo base. El repositorio ocupa 28,6 GB y la cuantizacion 8-bit reporta una divergencia KL media de 0,001003 frente al modelo BF16 en WikiText-2 a 512 tokens de contexto, con un 98,230 % de acuerdo top-1.

Su relevancia practica radica en que permite ejecutar un modelo de 27B con calidad muy cercana al BF16 en hardware Apple Silicon mediante MLX, algo relevante para desarrolladores que necesitan extraccion estructurada de datos en local sin depender de GPUs CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.5), convertido a MLX solo texto |
| Parametros totales | 27B (segun model card del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la evaluacion de calidad se realiza a 512 tokens) |
| Tipos de cuantizacion | 8-bit (existe tambien una variante 4-bit mixed de 17,83 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX, libreria `mlx-lm`) |

## Arquitectura y entrenamiento

El modelo base Cloudflare/clairic es un modelo multimodal de 27B parametros construido sobre Qwen3.8-27B, con entradas de texto o JSON, imagenes opcionales y un mapeo de nombres de campo a especificaciones tipadas. Genera valores tipados, listas, nulos, estimaciones y trayectorias de pronostico, acompanados de informacion de scoring (confianza de extraccion, probabilidades de nulo y cuantiles opcionales para estimaciones). En el runtime original se usa PyTorch y Transformers, con restricciones de esquema mediante `xgrammar` a traves de un logits processor.

La variante Xylolabs/clairic-MLX-8bit es una conversion a MLX del checkpoint `2c161be5cc` de Cloudflare/clairic, cuantizada a 8 bits y despojada de la torre de vision y de la cabeza de scoring, por lo que solo conserva la parte de texto del modelo. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y respuestas estructuradas a partir de un estado y un esquema de campos tipados (texto, numeros, fechas, listas).
- Extraccion de informacion de documentos e facturas en el modelo base; en esta variante MLX, solo sobre texto, al haberse eliminado la torre de vision.
- Estimaciones numericas con rangos declarados y pronosticos con horizonte e intervalo, con cuantiles opcionales.
- Scoring de confianza de extraccion y probabilidades de nulo en el modelo base (la cabeza de scoring no esta incluida en esta conversion).
- Entrada de imagenes (PIL o base64) y documentos PDF en el modelo base; no disponible en esta variante MLX.
- Soporte de tool calling y de agentes multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo de razonamiento con etiquetas think: no disponible.

## Casos de uso

- Extraccion estructurada de facturas y recibos en local: en el modelo base se pasa el texto del documento y un esquema de campos (proveedor, total, fecha, items) y se obtienen valores tipados; esta variante MLX permite ejecutar esa extraccion de texto en un Mac con Apple Silicon sin GPU CUDA.
- Procesamiento de formularios y documentos administrativos: el esquema tipado con fechas, numeros con decimales y listas ordenadas encaja con la digitalizacion de formularios, siempre que la entrada sea texto (OCR previo) en esta variante.
- Pronostico de series temporales sencillas: el tipo `forecast` con horizonte e intervalo permite generar trayectorias de demanda o ventas a partir de una serie historica en texto, con cuantiles para medir incertidumbre.
- Estimacion de magnitudes con rango: el tipo `estimate` con minimo y maximo es adecuado para tareas como estimar costes o cantidades a partir de descripciones textuales.
- Pipelines de datos en estaciones de trabajo Apple: al usar `mlx-lm`, el modelo se integra en scripts Python locales para normalizar y estructurar registros antes de cargarlos en una base de datos.
- Prototipado de asistentes de extraccion en entornos sin conectividad: la licencia Apache-2.0 y la ejecucion local permiten desplegar el modelo en portatiles Mac para pruebas de concepto con datos sensibles que no deben salir del dispositivo.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de la cuantizacion frente al modelo BF16 de texto, medidas como divergencia KL media y acuerdo top-1 a 512 tokens de contexto:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 28,58 GB | 0,001003 | 98,230 % | 0,009460 | 97,858 % | 0,001054 | 98,451 % |
| Xylolabs MLX 4-bit mixed | 17,83 GB | 0,012139 | 94,765 % | 0,079188 | 91,510 % | 0,028625 | 94,412 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 28,6 GB, por lo que la inferencia en 8 bits requiere al menos esa cantidad de memoria unificada o VRAM, mas overhead del runtime.
- Hardware objetivo: Apple Silicon con MLX (`mlx-lm`), es decir, Mac con chip M-series y memoria unificada suficiente (los modelos de 32 GB o mas son el minimo realista para 28,6 GB de pesos).
- GPU CUDA (A100, H100, RTX 4090): no aplica directamente, ya que el formato es MLX y no esta pensado para esos runtimes; para CUDA habria que usar el modelo base Cloudflare/clairic en PyTorch.
- Opciones de despliegue: `mlx-lm` (version 0.32.2 en el ejemplo de la model card) mediante `mlx_lm.generate`; no se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/clairic-MLX-8bit | 27B | no disponible | MLX safetensors 8-bit | Apache-2.0 | Solo texto, sin torre de vision ni scoring |
| Xylolabs/clairic-MLX-4bit | 27B | no disponible | MLX safetensors 4-bit mixed | Apache-2.0 | 17,83 GB, menor fidelidad (KL 0,012 en WikiText-2) |
| Cloudflare/clairic | 27B | no disponible | PyTorch/Transformers | Apache-2.0 | Modelo base completo con vision, scoring y xgrammar |
| Cloudflare/clairic-flash | no disponible | no disponible | no disponible | no disponible | Otro modelo de la familia Clairic, sin datos en la informacion disponible |

## Limitaciones y advertencias

- Esta variante no incluye la torre de vision ni la cabeza de scoring: no puede procesar imagenes ni devolver confianza de extraccion ni probabilidades de nulo, a diferencia del modelo base.
- No hay datos publicados sobre sesgos, idiomas soportados ni comportamiento fuera del ingles.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; al ser un modelo de extraccion estructurada, los errores pueden manifestarse como valores plausibles pero incorrectos en campos tipados.
- La evaluacion de fidelidad de la cuantizacion se limita a 512 tokens de contexto; el comportamiento a contextos mas largos no esta documentado.
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es portable a GPUs CUDA sin reconvertir.
- El recuento de parametros del repositorio no esta verificado; el dato de 27B procede de la model card del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/clairic-MLX-8bit
- Modelo base: https://huggingface.co/Cloudflare/clairic
- Variante 4-bit: https://huggingface.co/Xylolabs/clairic-MLX-4bit
- Clairic Flash: https://huggingface.co/Cloudflare/clairic-flash
- Qwen3.8-27B (base del modelo original): https://huggingface.co/Qwen/Qwen3.8-27B
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/clairic-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio tensix-bfp-gptq de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- MLX: https://github.com/ml-explore/mlx
