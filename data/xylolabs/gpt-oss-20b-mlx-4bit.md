# Xylolabs/gpt-oss-20b-MLX-4bit

## Resumen

Xylolabs/gpt-oss-20b-MLX-4bit es una cuantizacion MLX en 4 bits del modelo openai/gpt-oss-20b, publicada por Xylolabs para su uso con la libreria `mlx-lm` en hardware Apple Silicon. El objetivo es reducir el peso en disco del modelo original hasta 11,468 GB manteniendo una fidelidad alta frente al modelo de referencia: segun la model card, el modelo elige el mismo siguiente token que el original el 79,4 % de las veces y presenta una divergencia KL media de 0,1097 sobre WikiText-2, chat y texto reservado.

El modelo base es un transformer de la familia GPT-OSS con arquitectura de mezcla de expertos (los pesos de expertos se conservan en MXFP4 segun la propia model card), y la variante cuantizada mantiene una ventana de contexto de hasta 32.000 tokens. Es relevante porque permite ejecutar un modelo de 20.000 millones de parametros en memoria unificada de Macs con 16-24 GB de RAM, un escenario donde las versiones en bf16 o fp16 no caben, y porque Xylolabs publica curvas de fidelidad comparativas frente a otras cuantizaciones de la misma familia (3, 6 y 8 bits, y una alternativa de halley-ai).

La ficha se centra en los datos verificables de la model card y el repositorio; los parametros exactos, idiomas y benchmarks de tareas no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) del modelo base openai/gpt-oss-20b |
| Parametros totales | No disponible (el repositorio indica que el recuento de parametros no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 32.000 tokens (segun la model card) |
| Tipos de cuantizacion | 4 bits (formato MLX); el repo publica tambien variantes de 3, 6 y 8 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con USAGE_POLICY y NOTICE adicionales en el repo) |
| Formato de pesos | Safetensors en formato MLX (libreria `mlx-lm`); tamano de pesos 11,468 GB, repo 11,5 GB |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint openai/gpt-oss-20b, un transformer con mezcla de expertos. Xylolabs aplica una cuantizacion especifica en 4 bits para el runtime MLX: segun la model card, los pesos de los expertos se mantienen en MXFP4 y el resto se cuantiza con un esquema propio (la model card cita como referencia su repositorio `tensix-bfp-gptq`). El resultado pesa 11,468 GB, frente a los 11,772 GB de la variante de 6 bits y los 9,981 GB de la de 3 bits.

No se dispone de informacion sobre los datos de entrenamiento del modelo base (numero de tokens, composicion del corpus, si hubo RLHF o DPO) ni sobre tecnicas de entrenamiento adicionales, mas alla de lo que el propio modelo base documente. La model card indica que el 4-bit sustituyo a una version anterior el 2026-12-02, sin detallar el metodo de la version previa.

## Capacidades

- Generacion de texto conversacional y de proposito general (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo heredados del modelo base openai/gpt-oss-20b (el alcance exacto no se detalla en la informacion disponible).
- Instrucciones conversacionales con ventana de hasta 32.000 tokens.
- Compatibilidad con `mlx-lm` version 0.32.2 o superior mediante el comando `mlx_lm.generate`.
- No se documentan en la model card capacidades de vision, audio, tool calling ni modo de razonamiento con etiquetas think; deben considerarse no disponibles hasta verificar el modelo base.

## Casos de uso

- Inferencia local en Mac con memoria unificada de 16-24 GB: el modelo cabe en 11,468 GB y permite ejecutar un modelo de 20B en un portatil Apple Silicon sin GPU dedicada, usando `mlx-lm`.
- Asistentes conversacionales con contexto largo: la ventana de 32.000 tokens permite mantener conversaciones multi-turno con documentos extensos en local.
- Prototipado de aplicaciones de texto en entornos de desarrollo con macOS: al ser un formato MLX nativo, se integra directamente en scripts Python con `mlx_lm`.
- Evaluacion comparativa de cuantizaciones: el repo publica tablas de KL y Top-1 frente al modelo original, lo que permite decidir entre 3, 4, 6 u 8 bits segun el presupuesto de memoria.
- Generacion de texto por lotes en CPU/GPU unificada para tareas de resumen, clasificacion o reescritura, siempre que la fidelidad del 79,4 % de Top-1 sea suficiente para el caso de uso.
- Generacion de codigo en local para desarrolladores con Mac, aprovechando las capacidades heredadas del modelo base y la ventana de 32K; no se documenta tool calling, por lo que la integracion con agentes requiere validacion previa.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de la cuantizacion (KL media y Top-1 frente al modelo original), no benchmarks de tareas como MMLU o HumanEval.

| Cuantizacion | Tamano (GB) | KL media | Top-1 medio |
|---|---:|---:|---:|
| Xylolabs MLX 3-bit | 9,981 | 0,1245 | 77,6 % |
| Xylolabs MLX 4-bit | 11,468 | 0,1097 | 79,4 % |
| Xylolabs MLX 6-bit | 11,772 | 0,0720 | 84,9 % |
| mlx-lm RTN 6-bit (MXFP4 expertos + 6b affine) | 11,772 | 0,1005 | 81,6 % |
| Xylolabs MLX 8-bit | 12,076 | 0,0575 | 86,9 % |
| halley-ai 6-bit (gs=32) | 18,308 | 0,1311 | 78,4 % |

Las metricas se calculan sobre WikiText-2, chat y texto reservado. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM unificada: los pesos ocupan 11,468 GB; con overhead de activaciones y contexto de 32K conviene reservar al menos 16 GB de memoria unificada.
- Hardware objetivo: Apple Silicon con `mlx-lm` 0.32.2 o superior. No es un formato compatible con CUDA de forma directa.
- Cabe en Mac con 16 GB de RAM unificada de forma ajustada, y con margen en 24 GB o mas (M2 Pro/Max, M3 Pro/Max, M4 Pro/Max).
- Despliegue: `mlx_lm.generate`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano pesos | Contexto | Fidelidad (KL / Top-1) | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Xylolabs MLX 4-bit (este) | 11,468 GB | 32K | 0,1097 / 79,4 % | Apache 2.0 | Hugging Face |
| Xylolabs MLX 6-bit | 11,772 GB | 32K | 0,0720 / 84,9 % | Apache 2.0 | Hugging Face |
| Xylolabs MLX 8-bit | 12,076 GB | 32K | 0,0575 / 86,9 % | Apache 2.0 | Hugging Face |
| mlx-lm RTN 6-bit | 11,772 GB | 32K | 0,1005 / 81,6 % | Apache 2.0 | Hugging Face |
| halley-ai 6-bit (gs=32) | 18,308 GB | 32K | 0,1311 / 78,4 % | Apache 2.0 | Hugging Face |

La 6-bit de Xylolabs ocupa solo 0,3 GB mas y mejora la fidelidad de forma notable (KL 0,0720 frente a 0,1097); la propia model card recomienda preferirla si cabe en memoria.

## Limitaciones y advertencias

- Al ser una cuantizacion en 4 bits, pierde aproximadamente un 20 % de acuerdo Top-1 con el modelo original; errores acumulados en generaciones largas o razonamiento complejo son esperables.
- La model card advierte que la variante 4-bit sustituyo a una version anterior el 2026-12-02, por lo que usuarios de versiones antiguas deben revalidar resultados.
- Los pesos son especificos de MLX: no son directamente utilizables en CUDA, vLLM ni llama.cpp.
- No se documentan idiomas soportados; el comportamiento multilingue debe validarse antes de usar en produccion.
- Licencia Apache 2.0 con documentos adicionales `USAGE_POLICY` y `NOTICE` en el repositorio que deben revisarse antes de uso comercial.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni evals de seguridad del modelo base.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para dimensionar despliegues.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-4bit
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Variante 6-bit: https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-6bit
- Variante 3-bit: https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-3bit
- Variante 8-bit: https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-8bit
- Alternativa halley-ai 6-bit: https://huggingface.co/halley-ai/gpt-oss-20b-MLX-6bit-gs32
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/gpt-oss-20b-mlx-4bit/
- Repositorio de metodos de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Archivo de benchmarks: https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-4bit/blob/main/BENCHMARKS.md
