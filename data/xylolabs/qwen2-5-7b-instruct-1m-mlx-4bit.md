# Xylolabs/Qwen2.5-7B-Instruct-1M-MLX-4bit

## Resumen

Qwen2.5-7B-Instruct-1M-MLX-4bit es una cuantizacion a 4 bits en formato MLX del modelo Qwen/Qwen2.5-7B-Instruct-1M, publicada por Xylolabs. El modelo base es un transformer denso de 7.600 millones de parametros de la familia Qwen2.5 de Alibaba, en su variante Instruct-1M, que amplia la ventana de contexto nativa hasta 1.000.000 de tokens. Esta version cuantizada reduce el peso del repositorio a 4,4 GB (4,39 GB segun la model card) para ejecutarse en Apple Silicon mediante mlx-lm.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 7B con contexto de un millon de tokens en equipos Mac con memoria unificada desde 16 GB, algo inviable con los pesos en BF16 (que rondarian los 15 GB). La cuantizacion emplea una mezcla de precisiones 4-bit/6-bit/8-bit con calibracion OBS basada en Hessiano y parametros affine con grupo de 64, manteniendo normas, escalas y sesgos en BF16.

La model card reporta metricas de fidelidad frente a la referencia BF16: una divergencia KL media de 0,028371 en WikiText-2 y un 91,71% de acuerdo top-1, con 0,021682 de KL y 93,14% top-1 en prosa reservada. Existe tambien una variante de 8 bits del mismo autor (8,09 GB) con fidelidad mucho mayor (KL 0,00133 y 97,58% top-1 en WikiText-2).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen2.5, base Qwen/Qwen2.5-7B-Instruct-1M) |
| Parametros totales | 7,6 mil millones (modelo base Qwen2.5-7B; recuento no verificado en el repo) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.000.000 de tokens en el modelo base; la model card recomienda 32K en esta cuantizacion |
| Tipos de cuantizacion | 4-bit/6-bit/8-bit mixta affine con grupo g=64, calibracion OBS con Hessiano; normas, escalas y sesgos en BF16 |
| Idiomas soportados | No disponible en la model card (el modelo base Qwen2.5 soporta multiples idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), libreria mlx |
| Tamano del repositorio | 4,4 GB (4,39 GB segun la model card) |
| Modelo base | Qwen/Qwen2.5-7B-Instruct-1M (commit e28526f7) |
| Descargas / likes | 210 descargas, 0 likes |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-7B-Instruct-1M es un transformer denso de 7.600 millones de parametros con atencion estandar (no MoE, no SSM). La variante 1M extiende la longitud de contexto nativa hasta 1.000.000 de tokens mediante tecnicas de extension de contexto y ajuste instruccional, manteniendo el formato conversacional de la familia Qwen2.5-Instruct. La informacion proporcionada no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO; esos datos corresponden a la documentacion del modelo base original de Alibaba y no aparecen en esta ficha.

La contribucion tecnica de esta publicacion es la cuantizacion: Xylolabs aplica una cuantizacion mixta 4-bit/6-bit/8-bit con asignacion de precision basada en el criterio OBS (Optimal Brain Surgeon) con informacion de Hessiano, en lugar de una cuantizacion uniforme a 4 bits. Los parametros affine usan grupo de 64 y las normas, escalas y sesgos se conservan en BF16 para limitar la degradacion. La evaluacion de fidelidad se realiza mediante divergencia KL y acuerdo top-1 frente a la referencia BF16 en WikiText-2 y en un conjunto de prosa reservada, lo que permite cuantificar la perdida de calidad de la cuantizacion de forma objetiva.

## Capacidades

- Generacion de texto conversacional y de proposito general en el formato Instruct de Qwen2.5.
- Razonamiento y seguimiento de instrucciones multi-turno, heredados del modelo base Instruct.
- Generacion de codigo y matematicas (capacidades del modelo base Qwen2.5-7B-Instruct; no se detallan en la model card de esta cuantizacion).
- Procesamiento de contexto largo: el modelo base soporta hasta 1.000.000 de tokens, aunque la model card de esta cuantizacion recomienda 32K en todos los perfiles de hardware listados.
- Ejecucion local en Apple Silicon mediante mlx-lm (comando `mlx_lm.generate`).
- Capacidades multilingues: no disponibles en la model card; el modelo base Qwen2.5 declara soporte de multiples idiomas.
- Tool calling y function calling: no se documentan en esta model card (corresponden al modelo base, no verificados aqui).
- Modo thinking, vision o audio: no disponibles en esta publicacion.

## Casos de uso

- Asistente local en MacBook Air o Mac mini de 16 GB: con 4,39 GB de pesos y contexto recomendado de 32K, el modelo cabe en memoria unificada de 16 GB y permite un asistente conversacional privado sin conexion a la nube, algo inviable con los pesos BF16 del modelo base.
- Analisis de documentos largos en local: el modelo base admite hasta 1M de tokens de contexto; en esta cuantizacion, con 32K recomendados, se pueden procesar contratos, informes o articulos extensos en un Mac de 24 GB o mas sin enviar datos a terceros.
- Desarrollo de prototipos de IA en Apple Silicon: al usar la libreria mlx y un unico comando (`mlx_lm.generate`), es adecuado para validar prompts, flujos conversacionales y evaluaciones rapidas en un entorno de desarrollo Mac antes de escalar a produccion.
- Generacion de codigo asistida en el editor local: el modelo base Qwen2.5-7B-Instruct tiene capacidad de codigo; la cuantizacion 4-bit con 91,71% de acuerdo top-1 en WikiText-2 permite usarlo como autocompletado o asistente de codigo en local con calidad aceptable para tareas no criticas.
- Clasificacion y extraccion de informacion en lotes: con 4,4 GB de pesos y contexto de 32K, se pueden procesar lotes de documentos o correos en una Mac Studio de 64 GB o mas, ejecutando varias instancias o secuencias largas sin GPU dedicada.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye BENCHMARKS.md y graficas de KL y top-1 frente a la variante de 8 bits, por lo que sirve como caso de estudio para medir el impacto de la cuantizacion mixta OBS en un modelo de 7B.
- Experimentacion academica con contexto largo en hardware de consumo: investigadores sin acceso a GPUs A100/H100 pueden reproducir experimentos con ventanas de 32K en Mac de 16-24 GB, aunque con la perdida de fidelidad que implica la cuantizacion a 4 bits.

## Benchmarks y rendimiento

La model card reporta metricas de fidelidad de la cuantizacion frente a la referencia BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K no aparecen en la informacion disponible).

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS (4/6/8-bit mixta, g=64, BF16 normas/escalas/sesgos) | 4,39 GB | 0,028371 | 91,71% | 0,021682 | 93,14% |
| Xylolabs MLX 8-bit | 8,09 GB | 0,0013347587305921776 | 97,58333333333333% | 0,0010893536569864443 | 98,07843137254902% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada: la model card lista compatibilidad con MacBook Air / Mac mini de 16 GB, MacBook Pro / Mac mini de 24 GB, MacBook Pro de 36 GB, MacBook Pro / Mac mini de 48 GB, MacBook Pro / Mac Studio de 64 GB, Mac Studio de 128 GB y Mac Studio Ultra de 256 GB, todos con contexto recomendado de 32K.
- VRAM / memoria estimada: el repositorio ocupa 4,4 GB (4,39 GB segun la model card); el modelo base en BF16 rondaria los 15 GB, por lo que la cuantizacion permite ejecutarlo en equipos de 16 GB de memoria unificada.
- GPU recomendadas: exclusivamente Apple Silicon (MLX); no se documenta soporte para GPU NVIDIA en esta publicacion.
- Cabe en GPU de consumo: si, en Mac con memoria unificada desde 16 GB (MacBook Air, Mac mini, MacBook Pro, Mac Studio). No aplica a GPUs NVIDIA de consumo con este formato.
- Opciones de despliegue: mlx-lm (`mlx_lm.generate --model Xylolabs/Qwen2.5-7B-Instruct-1M-MLX-4bit --prompt "Hello"`). No se documentan vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-7B-Instruct-1M-MLX-4bit | 7,6B (base) | 1M en base; 32K recomendado en esta cuantizacion | MLX 4/6/8-bit mixta, 4,39 GB | Apache 2.0 | Hugging Face, 210 descargas |
| Xylolabs/Qwen2.5-7B-Instruct-1M-MLX-8bit | 7,6B (base) | 1M en base | MLX 8-bit, 8,09 GB | Apache 2.0 | Hugging Face (mismo autor) |
| Qwen/Qwen2.5-7B-Instruct-1M (base) | 7,6B | 1.000.000 tokens | BF16 safetensors | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base documentadas en la informacion disponible; no se proporcionan datos de modelos comparables de otros autores.

## Limitaciones y advertencias

- Perdida de fidelidad por cuantizacion: el acuerdo top-1 frente a BF16 es del 91,71% en WikiText-2 y 93,14% en prosa reservada, con KL de 0,028371 y 0,021682 respectivamente; para tareas sensibles a la precision conviene usar la variante de 8 bits (97,58% top-1 en WikiText-2).
- Contexto reducido en la practica: aunque el modelo base soporta 1M de tokens, la model card recomienda 32K en todos los perfiles de hardware listados; no hay datos sobre el rendimiento con contextos mayores en esta cuantizacion.
- Dependencia de Apple Silicon: el formato MLX solo se ejecuta de forma nativa en hardware Apple; no hay soporte documentado para CUDA, ROCm ni CPU generica en esta publicacion.
- Sesgos y alucinaciones: no se documentan sesgos conocidos ni tasas de alucinacion en la informacion proporcionada; al ser una cuantizacion del modelo base Qwen2.5-7B-Instruct-1M, hereda los sesgos del modelo original, no evaluados aqui.
- Idiomas: la model card no declara idiomas soportados; el modelo base Qwen2.5 declara soporte multilingue, pero no se ha verificado en esta cuantizacion.
- Tool calling y agentes: no se documentan en esta model card; no debe asumirse su funcionamiento sin validacion previa.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar los terminos del modelo base Qwen2.5-7B-Instruct-1M por si anaden condiciones adicionales.
- Repositorio con bajo uso (210 descargas, 0 likes): no hay evidencia comunitaria de produccion ni reportes independientes de calidad; la validacion recae en las metricas del propio autor.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-1M-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct-1M
- Variante 8-bit del mismo autor: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-1M-MLX-8bit
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/qwen2.5-7b-instruct-1m-mlx-4bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- BENCHMARKS.md (relativo al repositorio): https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-1M-MLX-4bit/blob/main/BENCHMARKS.md
