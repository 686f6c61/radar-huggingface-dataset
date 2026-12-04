# RivinduT/qwen2.5-1.5b-receipt-extractor-lora

## Resumen

El modelo `RivinduT/qwen2.5-1.5b-receipt-extractor-lora` es un adaptador LoRA entrenado sobre `Qwen/Qwen2.5-1.5B-Instruct` (en su variante cuantizada a 4 bits `mlx-community/Qwen2.5-1.5B-Instruct-4bit`) para la extraccion estructurada de informacion a partir de texto OCR de recibos y tickets de compra. Lo desarrolla el usuario RivinduT y se distribuye con licencia Apache 2.0. El adaptador convierte texto plano procedente de OCR en un objeto JSON con campos de linea de articulo (nombre, cantidad, precio unitario, precio total) y totales del documento (subtotal, impuestos, cargo por servicio, descuento, total, efectivo, cambio, tarjeta de credito y numero de articulos).

El modelo resuelve un problema muy concreto de los pipelines de digitalizacion de documentos: convertir la salida ruidosa de un motor OCR en datos estructurados y validables, sin necesidad de un LLM de gran tamano. Al partir de un modelo de 1.500 millones de parametros, el adaptador puede ejecutarse en hardware de consumo, incluidos equipos Apple Silicon gracias al soporte de MLX. La model card reporta un F1 de campo de 0,928 y un 57 % de coincidencia exacta a nivel de documento en el split de test de CORD v2 (100 recibos), frente a un F1 de 0,300 del modelo base sin adaptar.

Es relevante ahora porque demuestra que el ajuste fino ligero (LoRA) sobre modelos pequenos puede igualar o superar a modelos propietarios de gama ligera en una tarea de extraccion especializada, manteniendo la inferencia en local y la licencia permisiva. El adaptador esta entrenado exclusivamente en ingles y sobre el dataset CORD v2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA |
| Parametros totales | 1.500 millones (modelo base Qwen2.5-1.5B-Instruct); el adaptador LoRA anade un numero no disponible de parametros entrenables |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | 4 bits (MLX, `mlx-community/Qwen2.5-1.5B-Instruct-4bit`); variante GGUF Q4_K_M reportada en la evaluacion |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | adaptador LoRA compatible con MLX (`mlx_lm`); existe una variante GGUF Q4_K_M segun los resultados de evaluacion |
| Modelo base | Qwen/Qwen2.5-1.5B-Instruct |
| Dataset de entrenamiento | naver-clova-ix/cord-v2 |
| Libreria | mlx |

## Arquitectura y entrenamiento

El adaptador se entrena con `mlx_lm.lora` sobre la version cuantizada a 4 bits de Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parametros. El ajuste fino se realiza mediante LoRA, que congela los pesos del modelo base e inyecta matrices de bajo rango en las capas de atencion y proyeccion, reduciendo drasticamente el coste de entrenamiento y el tamano del artefacto resultante. El modelo base Qwen2.5-1.5B-Instruct incorpora entrenamiento con instrucciones y preferencias (RLHF/DPO) por parte de Alibaba; el adaptador hereda esas capacidades y las especializa en la tarea de extraccion.

El dataset de entrenamiento es CORD v2 (Naver Clova Information Extraction), una coleccion de imagenes de recibos con anotaciones a nivel de campo. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del split ni los hiperparametros de LoRA (rango, alpha, tasa de aprendizaje). La tarea se formula como generacion texto-a-JSON: se introduce el texto OCR del recibo y el modelo emite un objeto JSON con lineas de articulo y totales, copiando los valores literalmente del recibo. No se mencionan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Extraccion de informacion estructurada: convierte texto OCR de recibos en JSON con campos de linea de articulo (nombre, cantidad, precio unitario, precio) y totales del documento (subtotal, impuestos, cargo por servicio, descuento, total, efectivo, cambio, tarjeta de credito, numero de articulos).
- Copia literal de valores: los importes y nombres se transcriben tal cual aparecen en el recibo, sin normalizacion ni calculo.
- Generacion de JSON valido en el primer intento en el 99 % de los casos evaluados.
- Generacion de texto general: al estar basado en Qwen2.5-1.5B-Instruct, conserva capacidades basicas de generacion e instrucciones, aunque el adaptador esta especializado en la tarea de recibos.
- Soporte de tool calling / function calling: no documentado para el adaptador (el modelo base Qwen2.5-Instruct lo soporta, pero no se ha validado tras el ajuste).
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: limitadas al ingles; el adaptador se entreno solo con datos en ingles.
- Capacidades especiales: no se documentan modos de razonamiento explicito, vision ni audio. El modelo no procesa imagenes directamente: requiere texto OCR como entrada.

## Casos de uso

- Digitalizacion de tickets en aplicaciones de gastos: el adaptador recibe el texto OCR de un recibo y devuelve JSON listo para insertar en una base de datos de gastos, con lineas de articulo y totales separados. Es adecuado porque su salida es JSON valido en el 99 % de los casos y el F1 de campo es de 0,928.
- Automatizacion contable y conciliacion de facturas: se puede integrar en un pipeline que procese lotes de recibos, extraiga subtotal, impuestos y total, y los cruce con los movimientos bancarios. La latencia mediana de 2,86 s por documento permite procesar volumenes moderados en local.
- Procesamiento en local con privacidad: al ejecutarse sobre MLX en Apple Silicon con cuantizacion de 4 bits, permite extraer datos de recibos sin enviar documentos a servicios externos, util para sectores con requisitos de confidencialidad.
- Servicio de extraccion como API o servidor MCP: el repositorio del autor incluye codigo de API y servidor MCP, lo que facilita exponer el extractor como herramienta para agentes u otras aplicaciones.
- Preprocesado para sistemas de gestion de gastos corporativos: normaliza la salida OCR heterogenea de distintos comercios en un esquema JSON unico antes de alimentar el ERP.
- Prototipado e investigacion en extraccion de documentos: sirve como linea base reproducible sobre CORD v2 para comparar tecnicas de ajuste fino, cuantizacion o prompts, con resultados publicados en la model card.
- Despliegue en CPU con GGUF: la variante Q4_K_M en Docker sobre CPU alcanza un F1 de 0,925 con 3,88 s de latencia mediana, adecuada para entornos sin GPU.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el split de test de CORD v2 (100 recibos):

| Ejecucion | F1 de campo | Coincidencia exacta de documento | JSON valido (primer intento) | Latencia p50 |
|---|---:|---:|---:|---:|
| base-qwen2.5-1.5b (sin adaptador) | 0,300 | 0,00 | 0,97 | 3,76 s |
| gemini-3.5-flash-lite | 0,900 | 0,43 | 0,99 | 0,94 s |
| lora-gguf-q4km-docker-cpu | 0,925 | 0,56 | 0,99 | 3,88 s |
| lora-qwen2.5-1.5b (MLX) | 0,928 | 0,57 | 0,99 | 2,86 s |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1.500 millones de parametros en 4 bits ocupa aproximadamente 1 GB de pesos; con overhead de contexto y runtime se puede estimar en torno a 2-3 GB, aunque la cifra exacta no esta documentada.
- GPU recomendadas: no se especifican en la model card. Por tamano, cualquier GPU con 4 GB o mas de memoria deberia ser suficiente; las GPU de datacenter (A100, H100) no son necesarias.
- Cabe en GPU de consumo: si. La variante MLX esta pensada para Apple Silicon (M1/M2/M3/M4); la variante GGUF Q4_K_M se ha ejecutado en Docker sobre CPU.
- Opciones de despliegue: `mlx_lm` (Apple Silicon), llama.cpp / Ollama mediante el GGUF Q4_K_M, y el codigo de API y servidor MCP del repositorio del autor. vLLM y TGI no estan documentados para este adaptador.
- Latencia y throughput: latencia mediana de 2,86 s por recibo con MLX y 3,88 s con GGUF Q4_K_M en CPU. No se reporta throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 de campo (CORD v2) | Coincidencia exacta | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este adaptador (LoRA sobre Qwen2.5-1.5B) | 1,5 B + LoRA | no disponible | 0,928 | 0,57 | Apache 2.0 | Hugging Face, MLX y GGUF |
| Qwen2.5-1.5B-Instruct (base) | 1,5 B | no disponible | 0,300 | 0,00 | Apache 2.0 | Hugging Face |
| gemini-3.5-flash-lite | no disponible | no disponible | 0,900 | 0,43 | propietaria | API de Google |
| Variante GGUF Q4_K_M del mismo adaptador | 1,5 B + LoRA | no disponible | 0,925 | 0,56 | Apache 2.0 | Docker/CPU |

No se dispone de datos de otros adaptadores especializados en CORD v2 en la informacion proporcionada para ampliar la comparativa.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles: el rendimiento en recibos en castellano u otros idiomas no esta validado y probablemente sea inferior.
- Especializado en el formato de CORD v2: recibos con estructuras muy distintas, idiomas diferentes o layouts no representados en el dataset pueden degradar el F1 y la coincidencia exacta.
- Riesgo de alucinacion: aunque la tarea pide copia literal, el modelo puede omitir lineas, duplicar articulos o inventar importes cuando el texto OCR es ambiguo o esta corrupto.
- Dependencia de la calidad del OCR: la entrada es texto plano; errores del motor OCR se propagan directamente a la salida JSON.
- No procesa imagenes: requiere un paso previo de OCR externo.
- Valores copiados sin normalizacion: los importes y nombres se transcriben tal cual, por lo que el consumidor debe normalizar formatos numericos y de moneda.
- Sin datos de tool calling ni de comportamiento agentico tras el ajuste: no se debe asumir que conserva esas capacidades del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene validar el modelo con datos propios antes de produccion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validacion muy limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RivinduT/qwen2.5-1.5b-receipt-extractor-lora
- Repositorio con codigo de entrenamiento, evaluacion, API, servidor MCP y demo: https://github.com/RivinduT/receipt-extractor-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Variante cuantizada del modelo base usada en MLX: https://huggingface.co/mlx-community/Qwen2.5-1.5B-Instruct-4bit
- Dataset CORD v2: https://huggingface.co/datasets/naver-clova-ix/cord-v2
