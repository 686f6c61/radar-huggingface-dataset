# ProprietaryLegal/DGX-MegaSpeed-Honeypot-DeepSeek-V4.1-Flash-1214-EXL3-2xDGX-Spark-TP2

## Resumen

DGX-MegaSpeed-Honeypot-DeepSeek-V4.1-Flash-1214-EXL3-2xDGX-Spark-TP2 es un paquete de pesos cuantizados publicado por ProprietaryLegal (PLI Labs) a partir de DeepSeek-V4.1-Flash-1214, el modelo base multimodal (image-text-to-text) de DeepSeek. No se trata de un checkpoint general: es la carpeta de modelo que consume un servidor propio de PLI Labs denominado Mega Speed Honeypot, disenado para ejecutarse en dos NVIDIA DGX Spark con tensor parallelism 2 (TP2).

El trabajo de cuantizacion no es del autor de la ficha: los 45 archivos de pesos provienen, sin modificar, del pack EXL3 a 2.8 bits por peso de Plus-Ten, y seis tensores pequenos de la capa Engram se han copiado byte a byte del pack de Mia-AiLab. PLI Labs solo anade el archivo `model-engram-from-mia.safetensors` (0.6 GB) y un indice que lo referencia. El repo ocupa 203.8 GB y acumula 105 descargas y 1 like desde su creacion el 25 de diciembre de 2026.

Su relevancia es acotada pero concreta: demuestra un pipeline de inferencia de un MoE multimodal de gran tamano cuantizado a precision mixta (2.8 bits de media, con expertos de anchura variable y algunos en medios bits) sobre hardware GB10. Es un ejemplo de despliegue especializado, no una alternativa generalista a la carga mediante Transformers, vLLM o llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (deepseek_v41) con capas Engram, drafter MTP y torre de vision |
| Parametros totales | no disponible (el recuento de parametros del Hub no esta verificado; el tamano del repo es de 203.8 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 2.8 bits por peso, precision mixta con expertos de anchura variable (algunos en medios bits) |
| Idiomas soportados | no disponible |
| Licencia | MIT (copyright DeepSeek) |
| Formato de pesos | safetensors (indice `model.safetensors.index.json`, 52 archivos con `SHA256SUMS`) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1214, de arquitectura `deepseek_v41` y naturaleza MoE, con capacidad multimodal image-text-to-text. La distribucion cuantizada se organiza en 40 capas (`model-L00` a `model-L39.safetensors`, 193.1 GB), tres archivos de drafter MTP (`model-mtp0` a `model-mtp2`, 7.2 GB), un archivo `model-top` con embeddings, norma final y cabeza de salida (1.8 GB) y `model-vision.safetensors` para el lector de imagenes (1.0 GB). El pack de Plus-Ten no incluia las proyecciones de las dos capas Engram, por lo que PLI Labs incorpora los tensores `k_weight`, `q_weight` y `wkv.weight` de las capas 1 y 14 desde el pack de Mia-AiLab en un archivo adicional de 0.6 GB.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. Tampoco se detallan innovaciones de entrenamiento; si se documentan las tecnicas de despliegue: cuantizacion EXL3 de ExLlamaV3, tensor parallelism 2 sobre dos DGX Spark y un drafter MTP de tres archivos, asociado a decodificacion especulativa. El servidor de PLI Labs aplica, ademas, parches de motor y un guard activado por defecto contra respuestas rotas ante saludos muy cortos.

## Capacidades

- Generacion de texto conversacional en formato multimodal image-text-to-text (pipeline declarado: `image-text-to-text`).
- Procesamiento de imagenes mediante `model-vision.safetensors`.
- Decodificacion especulativa mediante el drafter MTP incluido en el pack.
- Razonamiento y generacion de codigo: no disponibles como capacidades verificadas en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el campo de idiomas del Hub no esta informado).
- Capacidad especial: cuantizacion a 2.8 bpw con precision mixta y expertos de anchura variable orientada a memoria limitada en GB10.

## Casos de uso

- Despliegue de inferencia multimodal en dos DGX Spark: el pack esta pensado para el servidor Mega Speed Honeypot con TP2, de modo que se usa ejecutando los parches del repositorio de GitHub y el script `scripts/download.sh` con la revision fijada.
- Reproduccion de experimentos de cuantizacion EXL3 extrema: permite validar el comportamiento de un MoE multimodal a 2.8 bpw y compararlo con el pack original de Plus-Ten a 2.8 bpw o el de Mia-AiLab a 2.9 bpw.
- Evaluacion de precision y velocidad en GB10: el repositorio documenta medidas de exactitud y de velocidad, utiles para analisis de coste-rendimiento en hardware consumer con memoria unificada.
- Pruebas de decodificacion especulativa con drafter MTP: los tres archivos `model-mtp` permiten medir el impacto del drafter en latencia de generacion.
- Estudio de la capa Engram en modelos DeepSeek: la inclusion de los tensores `k_weight`, `q_weight` y `wkv.weight` de las capas 1 y 14 facilita analisis sobre el mecanismo Engram en una ejecucion funcional.
- Integracion en pipelines de verificacion de integridad de pesos: el repo publica `SHA256SUMS` para los 52 archivos, aplicable a controles de cadena de suministro en entornos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la pagina de GitHub del servidor (seccion "What it costs in accuracy") y a la pagina de Plus-Ten para las mediciones de exactitud, y a la seccion "Speed" del mismo GitHub para los datos de velocidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo pesa 203.8 GB y el README indica que el pack se ejecuta sobre dos NVIDIA DGX Spark, ademas de requerir los archivos 47 y 48 del checkpoint de DeepSeek (203 GB) para las tablas Engram.
- GPU recomendadas: dos NVIDIA DGX Spark (GB10) con tensor parallelism 2, configuracion para la que fue empaquetado.
- Compatibilidad con GPU consumer: no declarada; la model card indica explicitamente que Transformers, llama.cpp, Ollama, LM Studio y vLLM no pueden cargarlo.
- Opciones de despliegue: exclusivamente el servidor Mega Speed Honeypot (parches de motor y scripts del repositorio de GitHub); no hay soporte anunciado para vLLM, TGI, llama.cpp, Ollama ni LM Studio.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; la model card remite a la seccion "Speed" del repositorio de GitHub.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | referencia completa sin cuantizar | MIT | Hugging Face, revision fijada `1589ebaa` |
| DeepSeek-V4.1-Flash-1214-EXL3-2.8bpw (Plus-Ten) | no disponible | no disponible | pack original en 2.8 bpw; sin las proyecciones Engram | MIT | Hugging Face, revision `3953ff76` |
| DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw (Mia-AiLab) | no disponible | no disponible | 2.9 bpw; origen de los seis tensores Engram | MIT | Hugging Face, revision `d6b31baf` |
| Este pack (PLI Labs) | no disponible | no disponible | 2.8 bpw con las proyecciones Engram anadidas; solo para el servidor Mega Speed Honeypot | MIT | Hugging Face, 105 descargas, 1 like |

Todos comparten el mismo modelo base, por lo que las diferencias reales estan en la cuantizacion y en el motor de ejecucion, no en la arquitectura.

## Limitaciones y advertencias

- Cuantizacion a 2.8 bits por peso: el modelo no equivale al checkpoint completo; la degradacion de exactitud documentada esta fuera de esta ficha, en el GitHub del proyecto y en la pagina de Plus-Ten.
- No es un checkpoint general: Transformers, llama.cpp, Ollama, LM Studio y vLLM no pueden cargarlo; sin los parches del servidor Mega Speed Honeypot los pesos no son utilizables.
- Requiere un segundo descarga: los archivos 47 y 48 del checkpoint original de DeepSeek (203 GB) para las tablas Engram, que no estan en este repo.
- Degradacion conocida ante entradas cortas: el modelo base 1214 puede romper una respuesta a un saludo muy breve ("Hi"); el guard que lo evita vive en el servidor, no en los archivos de pesos.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no disponible; cabe esperar el propio de un modelo cuantizado y de un MoE multimodal, pero no hay datos publicados aqui.
- Cobertura idiomatica: no disponible; el Hub no informa idiomas.
- Licencia MIT con copyright de DeepSeek en el archivo `LICENSE`; las atribuciones a Plus-Ten, Mia-AiLab y turboderp figuran en `CREDITS.md` del repositorio. No se indican restricciones adicionales de uso comercial.
- Aviso de cadena de suministro: el nombre del repo incluye la palabra "Honeypot" y el autor es una entidad denominada ProprietaryLegal; conviene verificar los checksums (`SHA256SUMS`) y auditar el script de descarga del GitHub antes de ejecutar codigo de terceros.
- No existe informacion publicada sobre el recuento de parametros, la ventana de contexto ni el rendimiento en benchmarks.

## Enlaces

- [ProprietaryLegal/DGX-MegaSpeed-Honeypot-DeepSeek-V4.1-Flash-1214-EXL3-2xDGX-Spark-TP2 (Hugging Face)](https://huggingface.co/ProprietaryLegal/DGX-MegaSpeed-Honeypot-DeepSeek-V4.1-Flash-1214-EXL3-2xDGX-Spark-TP2)
- [Repositorio del servidor Mega Speed Honeypot (GitHub)](https://github.com/ProprietaryLegal/MegaSpeed-Honeypot-DeepSeek-V4.1-Flash-1214-EXL3-2xDGX-Spark-TP2)
- [Script de union de pesos Engram (GitHub)](https://github.com/ProprietaryLegal/MegaSpeed-Honeypot-DeepSeek-V4.1-Flash-1214-EXL3-2xDGX-Spark-TP2/blob/main/weights/engram_from_mia.py)
- [Creditos del proyecto (GitHub)](https://github.com/ProprietaryLegal/MegaSpeed-Honeypot-DeepSeek-V4.1-Flash-1214-EXL3-2xDGX-Spark-TP2/blob/main/CREDITS.md)
- [Modelo base: deepseek-ai/DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)
- [Cuantizacion original: Plus-Ten/DeepSeek-V4.1-Flash-1214-EXL3-2.8bpw](https://huggingface.co/Plus-Ten/DeepSeek-V4.1-Flash-1214-EXL3-2.8bpw)
- [Pack de Mia-AiLab: DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw](https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw)
- [Organizacion DeepSeek en Hugging Face](https://huggingface.co/deepseek-ai)
- [PLI Labs (proprietarylegal.com)](https://proprietarylegal.com/labs.html)
- [ExLlamaV3 y formato EXL3 (turboderp-org)](https://github.com/turboderp-org)
- [LICENSE del repo](https://huggingface.co/ProprietaryLegal/DGX-MegaSpeed-Honeypot-DeepSeek-V4.1-Flash-1214-EXL3-2xDGX-Spark-TP2/blob/main/LICENSE)
