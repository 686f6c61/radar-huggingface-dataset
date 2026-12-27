# Xylolabs/clairic-flash-MLX-8bit

## Resumen

Clairic Flash MLX 8-bit es una cuantizacion a 8 bits de los pesos de texto del modelo Cloudflare/clairic-flash, publicada por Xylolabs para su uso con la libreria mlx-lm en hardware Apple Silicon. El modelo base emplea una arquitectura de la familia qwen3_5 (segun las etiquetas del repositorio) y esta orientado a generacion de texto conversacional. Esta version cuantizada elimina la torre de vision y la cabeza de scoring del modelo original, por lo que solo conserva las capacidades de texto.

La relevancia de esta publicacion radica en que permite ejecutar un modelo de gran tamano en Macs con memoria unificada: los pesos ocupan 9,51 GB y, segun el autor, un Mac Studio M5 Max de 36 GB puede alojar una ventana de contexto de 256K. El autor reporta una concordancia del 99,0% en prediccion del siguiente token respecto a BF16 en texto reservado (held-out), con una divergencia KL media de 0,0006, lo que indica una perdida de calidad muy reducida frente al modelo sin cuantizar.

La ficha se publica bajo licencia Apache 2.0, con 495 descargas y actualizacion el 26 de diciembre de 2026. No hay informacion publicada sobre idiomas soportados ni sobre resultados de benchmarks estandar (MMLU, HumanEval, GSM8K).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Familia qwen3_5 (transformer, segun etiquetas del repositorio); detalles exactos no disponibles |
| Parametros totales | No disponible (el recuento de parametros no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 256K segun el autor (en Mac Studio M5 Max de 36 GB); limite nativo no disponible |
| Tipos de cuantizacion | 8 bits (MLX); el modelo original dispone de variantes adicionales no detalladas |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx, compatible con mlx-lm 0.32.2) |

## Arquitectura y entrenamiento

El modelo base Cloudflare/clairic-flash pertenece a la familia arquitectonica qwen3_5, segun las etiquetas del repositorio, lo que sugiere un transformer con las innovaciones propias de esa familia; sin embargo, la informacion disponible no detalla el numero de capas, dimensiones, mecanismo de atencion ni si incorpora componentes MoE o hibridos. La model card original del modelo base no se incluye en los datos proporcionados, por lo que no hay informacion sobre volumen de tokens de entrenamiento, composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

La innovacion tecnica principal de esta publicacion es la conversion a 8 bits para MLX, que omite la torre de vision y la cabeza de scoring del modelo original. El autor proporciona graficos y una tabla de precision (accuracy-by-size.csv, accuracy-kl-dark.png, accuracy-top1-dark.png) que miden la divergencia KL y la concordancia top-1 frente al GGUF en BF16 sobre WikiText-2, conversaciones y texto reservado. En texto reservado, la concordancia es del 99,0% con KL de 0,0006; en WikiText-2, 98,8% con KL de 0,0017; en chat, 98,5% con KL de 0,0041.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, tag conversational).
- Razonamiento y matematicas: no hay datos especificos publicados sobre estas capacidades.
- Generacion de codigo: no hay datos especificos publicados.
- Vision: no soportada en esta version; la conversion omite la torre de vision del modelo original.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; no se listan idiomas en el repositorio.
- Capacidades especiales (thinking mode, audio, etc.): no disponible. La model card menciona un agente de codigo para ejecutar el modelo en mlx-lm, pero no describe modos de razonamiento especiales.
- Scoring: no soportado en esta version; la conversion omite la cabeza de scoring.

## Casos de uso

- Asistente conversacional local en Apple Silicon: el modelo puede ejecutarse con mlx-lm en un Mac mediante el comando de chat, ofreciendo conversaciones multi-turno sin salida a la nube. Es adecuado por su formato MLX nativo y su reducido peso de 9,51 GB.
- Procesamiento de documentos largos: con hasta 256K tokens de contexto en un Mac Studio de 36 GB, el modelo puede resumir o analizar facturas, contratos o informes extensos, como muestra el ejemplo de la model card con una factura de Northwind Supply.
- Prototipado rapido de aplicaciones de texto en entornos Apple: desarrolladores que trabajan en macOS pueden integrar el modelo via mlx-lm en scripts y notebooks sin depender de GPUs NVIDIA ni servicios externos.
- Evaluacion de calidad de cuantizaciones: los graficos de divergencia KL y concordancia top-1 permiten a investigadores comparar variantes de cuantizacion (4, 6 y 8 bits) frente a BF16 en distintas cargas de trabajo, usando accuracy-by-size.csv como referencia.
- Automatizacion de tareas de resumen y extraccion de informacion: mediante mlx_lm.generate, el modelo puede procesar lotes de texto (correos, notas, facturas) para generar resumenes o campos estructurados en flujos locales.
- Entornos con requisitos de privacidad: al ejecutarse integramente en memoria local de un Mac con MLX, el modelo es apto para procesar datos sensibles que no pueden enviarse a APIs de terceros.
- Linea base para experimentos de inferencia en dispositivos de memoria unificada: sirve como referencia reproducible (version fijada de mlx-lm 0.32.2) para medir latencia y uso de memoria de modelos qwen3_5 cuantizados a 8 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor unicamente reporta metricas de fidelidad de la cuantizacion frente al GGUF en BF16:

| Metrica | WikiText-2 | Chat | Texto reservado |
|---|---:|---:|---:|
| Divergencia KL | 0,0017 | 0,0041 | 0,0006 |
| Concordancia Top-1 | 98,8% | 98,5% | 99,0% |

Tamano de los pesos: 9,51 GB (8 bits MLX).

## Requisitos de hardware

- VRAM / memoria unificada estimada: 9,51 GB solo para los pesos; con la ventana de contexto completa de 256K, el autor indica que se necesita un Mac Studio M5 Max de 36 GB.
- GPU recomendadas: Apple Silicon (Mac Studio M5 Max de 36 GB explicitamente mencionado); no se indican GPUs NVIDIA o AMD compatibles con MLX.
- Cabida en GPU de consumo: el modelo esta pensado para Mac con memoria unificada; no se ofrecen datos para GPUs de consumo genericas. Un Mac con al menos 16 GB de memoria unificada podria cargar los pesos con contexto corto, aunque no es una cifra confirmada por el autor.
- Opciones de despliegue: mlx-lm 0.32.2 (comandos mlx_lm.generate y mlx_lm.chat), junto con la guia Model Zoo run en modelzoo.xylolabs.com. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos verificados sobre modelos comparables en la informacion proporcionada. La unica comparacion cuantitativa disponible es frente al propio modelo base en BF16 (GGUF), con la concordancia top-1 descrita en la seccion de benchmarks. Otras variantes de cuantizacion del mismo modelo (4, 6 y 8 bits) aparecen referenciadas en las graficas comparativas del autor, pero sus valores concretos no se detallan en el texto disponible.

| Modelo | Parametros | Contexto | Metrica publicada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/clairic-flash-MLX-8bit | No disponible | Hasta 256K (en 36 GB) | Top-1 99,0% vs BF16 en texto reservado | Apache 2.0 | Hugging Face (495 descargas) |
| Cloudflare/clairic-flash (BF16) | No disponible | No disponible | Referencia | No disponible | Hugging Face (modelo base) |
| Otras variantes de cuantizacion | No disponible | No disponible | Ver accuracy-by-size.csv | No disponible | No disponible |

## Limitaciones y advertencias

- Sin torre de vision ni cabeza de scoring: no puede procesar imagenes ni realizar tareas de scoring; las funciones correspondientes del modelo base quedan eliminadas.
- Fidelidad no absoluta: la cuantizacion introduce divergencias frente a BF16 (98,5%–99,0% de concordancia top-1), lo que puede afectar a tareas sensibles a la precision.
- Idiomas soportados no documentados: no hay informacion sobre el comportamiento multilingue; se desconoce si el modelo rinde correctamente en castellano u otros idiomas distintos del ingles.
- Contexto de 256K condicionado al hardware: la ventana completa solo se ha verificado en un Mac Studio M5 Max de 36 GB; en equipos con menos memoria habra que reducir el contexto.
- Sin resultados en benchmarks estandar: no hay datos de MMLU, HumanEval, GSM8K ni similares que permitan evaluar capacidades de razonamiento, codigo o matematicas.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como cualquier modelo de texto generativo, requiere verificacion en produccion.
- Sesgos: no documentados.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe cumplir las condiciones del modelo base Cloudflare/clairic-flash, cuya licencia no se detalla en los datos proporcionados.
- Entorno de ejecucion restringido: dependencia de mlx-lm 0.32.2 y de hardware Apple Silicon; no hay soporte documentado para GPUs NVIDIA ni para frameworks como vLLM o llama.cpp.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/clairic-flash-MLX-8bit
- Modelo base: https://huggingface.co/Cloudflare/clairic-flash
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/clairic-flash-mlx-8bit/
- Repositorio Tensix BFP GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- Archivo de precision por tamano: https://huggingface.co/Xylolabs/clairic-flash-MLX-8bit/resolve/main/accuracy-by-size.csv
- Metodologia de benchmarks: https://huggingface.co/Xylolabs/clairic-flash-MLX-8bit/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/clairic-flash-MLX-8bit/blob/main/LICENSE
