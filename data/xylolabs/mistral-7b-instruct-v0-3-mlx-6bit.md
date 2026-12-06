# Xylolabs/Mistral-7B-Instruct-v0.3-MLX-6bit

## Resumen

Mistral-7B-Instruct-v0.3-MLX-6bit es una cuantizacion en formato MLX de 6 bits del modelo mistralai/Mistral-7B-Instruct-v0.3, publicada por Xylolabs. Se trata de una version optimizada para inferencia en Apple Silicon (chips M-series) mediante la libreria MLX de Apple, que reduce el peso del modelo de los aproximadamente 14,5 GB en BF16 a 5,957 GB manteniendo una fidelidad alta respecto al original. El modelo base es un transformer decoder-only de 7.248 millones de parametros con vocabulario extendido a 32.768 tokens y soporte de function calling.

El problema que resuelve es el de ejecutar un modelo instruct de 7B en equipos con memoria unificada limitada (MacBook con 16 o 24 GB de RAM unificada) sin recurrir a CUDA ni a servidores. La cuantizacion se ha realizado con una tecnica propietaria de Xylolabs (Full-Hessian 2-pass OBS con reconstruccion por bloques), que segun la model card mantiene un 97,90 % de coincidencia top-1 con el modelo BF16 en WikiText-2, muy por encima de una cuantizacion ingenua de 6 bits.

Es relevante ahora porque el ecosistema MLX ha madurado lo suficiente como para servir modelos instruct de 7B con calidad casi identica al original en hardware de consumo Apple, y porque el autor publica la familia completa en 8, 6, 4 y 3 bits con metricas de divergencia KL, lo que permite elegir el punto de equilibrio entre memoria y fidelidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Mistral 7B v0.3) |
| Parametros totales | 7.248.023.552 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Mistral-7B-Instruct-v0.3 soporta 32.768 tokens) |
| Tipos de cuantizacion | MLX affine de 6 bits (6,57 bpw); pesos de atencion y MLP en 6 bits grupo 64, embeddings y LM head en 8 bits grupo 64, RMSNorm en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 2 shards, 6,0 GB de repo |

## Arquitectura y entrenamiento

El modelo base Mistral-7B-Instruct-v0.3 es un transformer decoder-only denso de 7B parametros con atencion por ventana deslizante (sliding window attention) y activacion SwiGLU en el MLP, entrenado por Mistral AI. La version v0.3 amplia el vocabulario a 32.768 tokens con el tokenizer v3 y anade soporte nativo de function calling. Es una version instruct afinada sobre Mistral-7B-v0.3; la model card no detalla la composicion exacta del dataset de instruccion ni si hubo RLHF o DPO.

Esta publicacion concreta no reentrena el modelo: aplica una cuantizacion post-entrenamiento sobre el checkpoint BF16 fijado en el commit c170c708c41d. La innovacion tecnica esta en el metodo de cuantizacion: Full-Hessian 2-pass OBS (Optimal Brain Surgeon) con reconstruccion por bloques, que calcula la matriz Hessiana de forma completa en dos pasadas para minimizar el error de reconstruccion capa a capa. Se aplica un mapa de precision mixta: proyecciones de atencion (q/k/v/o_proj) y de MLP (gate/up/down_proj) en 6 bits affine con grupo de 64, embeddings y LM head en 8 bits, y RMSNorm en BF16. El resultado son 6,57 bits por peso y 5,957 GB.

## Capacidades

- Generacion de texto conversacional multi-turno en modo instruct.
- Razonamiento general y respuesta a preguntas.
- Generacion de codigo y explicacion de fragmentos de codigo.
- Matematicas de nivel basico y medio (el modelo base no destaca en razonamiento matematico complejo).
- Function calling / tool calling nativo, heredado de Mistral-7B-Instruct-v0.3.
- Tokenizer v3 con vocabulario de 32.768 tokens.
- Capacidades multilingues limitadas y no documentadas en esta publicacion (el modelo base esta orientado principalmente a ingles, con soporte parcial de otras lenguas europeas).
- No dispone de vision, audio, modo thinking explicito ni decodificacion especulativa integrada.

## Casos de uso

- Asistente local en Mac: ejecucion de un chatbot instruct privado en un MacBook con 16 GB de memoria unificada usando mlx-lm, sin enviar datos a la nube. Los 5,957 GB del modelo dejan margen para el contexto y el sistema.
- Prototipado rapido en Apple Silicon: desarrolladores que quieren validar prompts, plantillas de chat y flujos de function calling en local antes de desplegar en GPU o en la nube.
- Generacion de codigo en editor local: autocompletado y explicacion de funciones en un IDE integrado mediante mlx-lm, adecuado para equipos sin GPU NVIDIA.
- Extraccion de informacion estructurada: uso del soporte de function calling para convertir texto libre en llamadas a funciones o JSON con esquema definido, en pipelines ligeros ejecutados en portatiles.
- Educacion e investigacion: experimentacion con tecnicas de cuantizacion comparando las variantes 8/6/4/3 bits del mismo autor con las metricas KL publicadas, sin necesidad de infraestructura dedicada.
- Atencion al cliente de bajo volumen en edge: despliegue de un asistente conversacional en un Mac mini como servidor local para demos o entornos de staging, con la ventaja de la licencia Apache 2.0.
- Generacion de resumenes y reescritura de documentos en local: tareas de procesamiento de lenguaje natural sobre textos de oficina en un portatil, aprovechando el contexto del modelo base.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de la cuantizacion frente al modelo BF16, no benchmarks de capacidad (MMLU, HumanEval, GSM8K). Se reproducen a continuacion:

| Variante | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 7,701 | 0,000540 | 98,60 | 0,000732 | 98,65 | 6/7 |
| Xylolabs MLX 6-bit | 5,957 | 0,001894 | 97,90 | 0,002579 | 97,77 | 6/7 |
| Xylolabs MLX 4-bit | 4,203 | 0,021049 | 93,50 | 0,025143 | 93,57 | 6/7 |
| Xylolabs MLX 3-bit | 3,390 | 0,102687 | 86,45 | 0,133357 | 84,07 | 6/7 |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 5,957 GB solo para los pesos; con contexto y overhead de MLX, prever entre 7 y 9 GB en funcion de la longitud de contexto.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). La libreria MLX no soporta CUDA.
- Cabe en consumer GPU Apple: si, en cualquier Mac con 16 GB o mas de memoria unificada; en Macs de 8 GB es ajustado y limita el contexto.
- GPU NVIDIA: no soportadas por MLX; para A100, H100 o RTX 4090 habria que usar el modelo base en otro formato (GGUF, safetensors para transformers, vLLM).
- Opciones de despliegue: mlx-lm (CLI `mlx_lm.generate` y API Python), mlx-lm.server para exponer una API compatible con OpenAI, y cualquier framework basado en MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| Xylolabs Mistral-7B-Instruct-v0.3 MLX 6-bit (este) | 7,25B | no disponible (base: 32k) | MLX 6-bit, 5,957 GB | Apache 2.0 | Apple Silicon |
| Xylolabs Mistral-7B-Instruct-v0.3 MLX 4-bit | 7,25B | no disponible (base: 32k) | MLX 4-bit, 4,203 GB | Apache 2.0 | Apple Silicon |
| mistralai/Mistral-7B-Instruct-v0.3 (BF16) | 7,25B | 32.768 tokens | BF16, ~14,5 GB | Apache 2.0 | GPU NVIDIA/AMD, CPU |
| Mistral 7B Instruct en GGUF Q6_K (comunidad) | 7,25B | 32.768 tokens | GGUF 6-bit, ~6,0 GB | Apache 2.0 | llama.cpp (CPU, CUDA, Metal) |

La comparativa de rendimiento entre estas variantes no esta disponible mas alla de las metricas KL frente a BF16 publicadas por el autor.

## Limitaciones y advertencias

- Alucinacion: al ser un modelo de 7B, la tasa de alucinacion es mayor que en modelos de mayor tamano; no debe usarse como fuente de verdad sin verificacion.
- Sesgos: hereda los sesgos del dataset de entrenamiento de Mistral-7B-Instruct-v0.3, no documentados en esta publicacion.
- Idioma: no se documentan los idiomas soportados; el modelo base esta optimizado para ingles y su rendimiento en castellano es limitado.
- Contexto: la longitud de contexto no se especifica en esta model card; conviene verificar la configuracion del modelo base (32.768 tokens) antes de asumirla.
- Plataforma: requiere Apple Silicon y MLX; no es portable a CUDA sin reconvertir el modelo.
- Cuantizacion: la variante de 6 bits pierde aproximadamente un 2 % de coincidencia top-1 frente a BF16; para tareas sensibles a la fidelidad exacta, valorar la variante de 8 bits.
- Uso comercial: la licencia Apache 2.0 lo permite sin restricciones adicionales, pero conviene revisar los terminos del modelo base de Mistral AI por si hubiera condiciones adicionales en la distribucion derivada.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni de validacion independiente de las metricas publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-6bit
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Variante 8-bit: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-4bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-3bit
- Repositorio del metodo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Libreria MLX: https://github.com/ml-explore/mlx
- mlx-lm: https://github.com/ml-explore/mlx-lm
- mistral-inference: https://github.com/mistralai/mistral-inference
