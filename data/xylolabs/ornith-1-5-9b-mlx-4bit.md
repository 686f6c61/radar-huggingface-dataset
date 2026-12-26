# Xylolabs/Ornith-1.5-9B-MLX-4bit

## Resumen

Ornith-1.5-9B-MLX-4bit es una version cuantizada a 4 bits de los pesos de Ornith-1.5-9B (desarrollado por ornith-ai), publicada por Xylolabs para su uso con mlx-lm sobre Apple Silicon. El modelo base tiene 9.000 millones de parametros segun la nomenclatura del identificador, aunque el recuento de parametros del repositorio no esta verificado, y la arquitectura declarada en las etiquetas es qwen3_5, es decir, una familia de transformers de generacion de texto de Qwen.

El problema que resuelve esta ficha concreta es el de ejecutar un modelo de 9B en equipos Apple con memoria unificada limitada: el archivo de pesos ocupa 5.431 GB (alrededor de un 45 % menos que los pesos de 8 bits) y permite una ventana de contexto de 32K con 16 GB de memoria unificada. La relevancia practica es que ofrece inferencia local en macOS con una perdida de fidelidad medida frente a BF16 (KL media de 0,0417 y 91,1 % de acuerdo top-1) y soporte de decodificacion especulativa MTP en oMLX.

El modelo lleva 560 descargas y 1 me gusta en el momento de la consulta, con licencia MIT, y esta etiquetado como text-generation y conversational, con soporte de cuantizacion en formato MLX y safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia qwen3_5 (segun etiquetas); detalles de capas, atencion y FFN no disponibles |
| Parametros totales | 9.000 millones (segun el identificador; recuento sin verificar) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K (la ficha indica que 32K cabe con 16 GB de memoria unificada) |
| Tipos de cuantizacion | 4 bits (menos de 4,5 bits por peso segun la ficha); los pesos de 3, 6 y 8 bits estan en repositorios hermanos |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors en formato MLX (libreria mlx); tamano de pesos de 5.431 GB y tamano de repo de 5,5 GB |

## Arquitectura y entrenamiento

La ficha del repositorio no describe la arquitectura del modelo base ni su proceso de entrenamiento. Las etiquetas del repositorio indican la familia qwen3_5, lo que implica un transformer decoder-only de generacion de texto, pero no se detallan el numero de capas, la dimension oculta, el tipo de atencion (por ejemplo, grouped-query attention) ni el esquema de posiciones. Tampoco se indica si el modelo base emplea mezcla de expertos, aunque la ausencia de la etiqueta MoE y el tamano de 9B apuntan a un transformer denso.

En cuanto al entrenamiento, no hay informacion disponible sobre el numero de tokens, la composicion del corpus, ni el uso de RLHF, DPO u otras tecnicas de alineamiento en la informacion proporcionada. Lo unico documentado es el proceso de cuantizacion: Xylolabs publica pesos de 4 bits junto a repositorios de 3, 6 y 8 bits, y mide la fidelidad frente a BF16 en WikiText-2, chat y prosa reservada mediante divergencia KL y acuerdo top-1. La ficha menciona soporte de decodificacion especulativa MTP en oMLX (a partir de la version 0.8.6rc1, con `mtp_enabled = true`), sin detallar si el mecanismo proviene del modelo base o del runtime.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun las etiquetas text-generation y conversational.
- Ejecucion local en Apple Silicon mediante mlx-lm y oMLX.
- Decodificacion especulativa MTP en oMLX 0.8.6rc1 o superior.
- Soporte de ventana de contexto de 32K con 16 GB de memoria unificada.
- Cuantizacion alternativa disponible en 3, 6 y 8 bits, con metricas de fidelidad publicadas frente a BF16.
- No se documentan capacidades de vision, audio, tool calling, agentes ni modo de razonamiento extendido; no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local en portatiles Apple: un Mac con 16 GB de memoria unificada puede cargar los 5,431 GB de pesos y mantener 32K de contexto con `mlx_lm.generate`, lo que permite chat y generacion de texto sin GPU dedicada ni conexion a la nube.
- Prototipado de aplicaciones conversacionales en macOS: el flujo `omlx serve --model-dir ./models` expone el modelo como servidor local para integrarlo en un backend de pruebas antes de pasar a un despliegue en servidor.
- Evaluacion de fidelidad de cuantizacion: el repositorio publica KL y acuerdo top-1 frente a BF16 en tres dominios (WikiText-2, chat y prosa reservada), lo que sirve para decidir entre 3, 4, 6 u 8 bits segun la restriccion de RAM y la tolerancia a degradacion.
- Decodificacion especulativa en entornos con latencia critica: activando MTP en oMLX se puede reducir la latencia por token en intercambio de contexto largo, util en asistentes interactivos locales.
- Generacion de texto offline y confidencial: al ejecutarse en local con pesos descargados con `hf download`, el modelo es adecuado para procesar documentos que no deben salir del equipo, como borradores o resumenes con datos internos.
- Comparativa controlada de variantes cuantizadas dentro de un pipeline de evaluacion: los repositorios hermanos de 3, 6 y 8 bits permiten un barrido sistematico de calidad y tamano manteniendo el mismo runtime.

## Benchmarks y rendimiento

La informacion disponible incluye metricas de fidelidad de la cuantizacion frente a los pesos BF16 del modelo base, no benchmarks de tareas estandar (MMLU, HumanEval, GSM8K u otros). Se reproducen tal cual:

| Archivo | Tamano (GB) | KL media | KL WikiText-2 | KL chat | KL reservado | Top-1 medio |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 4,126 | 0,1621 | 0,1716 | 0,1379 | 0,1769 | 83,0 % |
| Xylolabs MLX 4-bit | 5,431 | 0,0417 | 0,0463 | 0,0328 | 0,0461 | 91,1 % |
| ornith-ai MLX 6-bit | 7,276 | 0,0109 | 0,0135 | 0,0072 | 0,0119 | 95,6 % |
| Xylolabs MLX 6-bit | 7,566 | 0,0045 | 0,0055 | 0,0032 | 0,0048 | 97,3 % |
| Xylolabs MLX 8-bit | 9,805 | 0,0018 | 0,0027 | 0,0011 | 0,0015 | 98,0 % |

La variante de 4 bits obtiene 0,0417 de KL media y 91,1 % de acuerdo top-1 con BF16, lo que supone entre dos y cuatro veces menos divergencia que la variante de 3 bits (0,1621 / 83,0 %) y una perdida moderada frente a la de 6 bits (0,0045 / 97,3 %). No se han publicado resultados de benchmarks de tareas (razonamiento, codigo, matematicas o multilingue) en la informacion disponible.

## Requisitos de hardware

- Pesos en disco: 5,431 GB (tamano de repositorio 5,5 GB).
- Memoria unificada: 16 GB permiten cargar los pesos y mantener una ventana de 32K; el requisito exacto por debajo de ese margen no esta detallado.
- GPU recomendadas: Apple Silicon con memoria unificada; el runtime objetivo es mlx-lm, orientado a M-series. No se documenta ejecucion en A100, H100 ni RTX 4090 con este formato de pesos.
- Equipos de consumo: el formato esta disenado para Apple Silicon, no para GPU NVIDIA o AMD; para estas plataformas haria falta un formato compatible, que no se distribuye en este repositorio.
- Despliegue: mlx-lm (`mlx_lm.generate`) y oMLX (`omlx serve`), con soporte de MTP especulativo a partir de oMLX 0.8.6rc1. No se mencionan vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles; solo se indica que MTP reduce el coste de decodificacion, sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formatos | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Ornith-1.5-9B-MLX-4bit | 9B (renombrado, sin verificar) | 32K | MLX, 4 bits | MIT | KL media 0,0417; Top-1 91,1 % |
| Xylolabs/Ornith-1.5-9B-MLX-3bit | 9B (renombrado, sin verificar) | 32K (no confirmado para esta variante) | MLX, 3 bits | MIT | 4,126 GB; KL media 0,1621; Top-1 83,0 % |
| Xylolabs/Ornith-1.5-9B-MLX-6bit | 9B (renombrado, sin verificar) | 32K (no confirmado para esta variante) | MLX, 6 bits | MIT | 7,566 GB; KL media 0,0045; Top-1 97,3 % |
| ornith-ai/Ornith-1.5-9B (base) | 9B (renombrado, sin verificar) | No disponible | No disponible | No disponible en la informacion proporcionada | Modelo base en BF16 del que derivan las cuantizaciones |

No se dispone de datos para comparar con modelos de otros autores de la misma categoría o tamano; no disponible.

## Limitaciones y advertencias

- La degradacion de cuantizacion es medible: con 4 bits, el acuerdo top-1 con BF16 es del 91,1 %, de modo que aproximadamente uno de cada once tokens difiere en la distribucion predicha respecto al modelo de referencia.
- El recuento de parametros del repositorio no esta verificado; el tamano de 9B proviene del identificador y no debe usarse para estimar requisitos de memoria sin comprobacion.
- El recuento de parametros de alcance indica que no se infiera tamano de pesos ni VRAM a partir de el; los unicos datos de memoria fiables son los publicados (5,431 GB de pesos y 32K con 16 GB).
- Restriccion de plataforma: los pesos estan en formato MLX y solo son ejecutables con mlx-lm/oMLX sobre Apple Silicon; no hay version GGUF ni safetensors genericos en este repositorio.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingue ni evaluar calidad fuera del ingles sin pruebas propias.
- No hay informacion sobre sesgos, riesgo de alucinacion, datos de entrenamiento ni alineamiento; al ser una cuantizacion de un modelo base sin documentacion de seguridad, cualquier uso en produccion debe acompanarse de evaluacion propia.
- Contexto de 32K: el limite indicado asume 16 GB de memoria unificada; con contextos mas largos o menor memoria el modelo puede no cargar o degradarse.
- Licencia MIT: permite uso comercial y modificacion con atribucion, pero las condiciones del modelo base (ornith-ai/Ornith-1.5-9B) no estan detalladas en la informacion disponible y conviene verificarlas antes de distribuirlo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-4bit
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Variante 3 bits: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-3bit
- Variante 6 bits: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-6bit
- Variante 8 bits: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-8bit
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/ornith-1.5-9b-mlx-4bit/
- Metodologia y benchmarks de cuantizacion: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-4bit/blob/main/BENCHMARKS.md
- Repositorio de herramientas de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
