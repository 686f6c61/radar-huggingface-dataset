# Xylolabs/gpt-oss-20b-MLX-8bit

## Resumen

Xylolabs/gpt-oss-20b-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo openai/gpt-oss-20b, publicada por Xylolabs para su uso con la libreria mlx-lm en hardware de Apple Silicon. El modelo base es un modelo de lenguaje de tipo gpt_oss orientado a generacion de texto y conversacion, y esta version cuantizada conserva el comportamiento del original con una divergencia KL media de 0,0575 frente al modelo sin cuantizar.

El paquete ocupa 12,076 GB de pesos y admite una ventana de contexto de hasta 32K tokens segun la model card. La propuesta es ofrecer una alternativa de inferencia local en Mac con una fidelidad numerica superior a la conversion estandar de 6 bits de mlx-lm (KL media de 0,1005) a costa de un incremento moderado de tamano (11,772 GB a 12,076 GB).

La relevancia actual reside en que permite ejecutar un modelo de 20B parametros en equipos Apple Silicon con memoria unificada, con cuantizacion de 8 bits y sin depender de GPU dedicadas, dentro de un ecosistema (mlx-lm 0.32.2) con comandos de generacion directos. La licencia Apache 2.0 facilita el uso comercial, sujeto a la politica de uso publicada por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gpt_oss (modelo base openai/gpt-oss-20b); detalles internos no disponibles |
| Parametros totales | El ID indica 20b en el modelo base; recuento sin verificar, no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 32K tokens (segun la model card) |
| Tipos de cuantizacion | 8 bits en formato MLX (variantes publicadas por el mismo autor: 3, 4, 6 y 8 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con USAGE_POLICY y NOTICE adicionales) |
| Formato de pesos | safetensors para MLX (libreria mlx-lm) |

## Arquitectura y entrenamiento

La ficha corresponde a una cuantizacion, no a un entrenamiento nuevo: se parte de openai/gpt-oss-20b y se generan pesos de 8 bits compatibles con mlx-lm. La model card no detalla la arquitectura interna del modelo base (tipo de atencion, capas, si emplea mezcla de expertos) ni los datos de entrenamiento, el numero de tokens o el uso de RLHF/DPO; esos datos no estan disponibles en la informacion proporcionada.

La innovacion documentada es el proceso de cuantizacion de Xylolabs, evaluado con divergencia KL y acuerdo Top-1 frente al modelo original sobre WikiText-2, conversacion y texto reservado. Los resultados publicados sitúan la version de 8 bits en 0,0575 de KL media y 86,9% de Top-1, frente a 0,0720 y 84,9% de la version de 6 bits, 0,1097 y 79,4% de la de 4 bits y 0,1245 y 77,6% de la de 3 bits. La comparacion con la conversion estandar de mlx-lm a 6 bits (0,1005 de KL a 11,772 GB) es favorable a la version de 8 bits, con un coste de 0,304 GB adicionales.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante el pipeline text-generation.
- Ventana de contexto de hasta 32K tokens, adecuada para documentos y dialogos largos.
- Ejecucion local en Apple Silicon a traves de mlx-lm (version recomendada 0.32.2).
- Comportamiento heredado del modelo base openai/gpt-oss-20b en razonamiento, codigo y matematicas; no se documentan metricas especificas en la informacion disponible.
- Soporte de tool calling, agentes y modos de razonamiento: no disponible en la informacion proporcionada para esta cuantizacion.
- Capacidades multilingues: no disponible.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: ejecutar un modelo de 20B en memoria unificada con 12,076 GB de pesos usando mlx-lm, sin GPU dedicada, para prototipado y desarrollo offline.
- Asistentes conversacionales en escritorio: aprovechar los 32K tokens de contexto para mantener conversaciones largas con historial y documentos adjuntos en aplicaciones locales.
- Procesamiento de documentos extensos: resumir, extraer informacion y responder preguntas sobre textos que caben en la ventana de 32K tokens, con la fidelidad de una cuantizacion de 8 bits.
- Evaluacion de cuantizaciones: usar las metricas KL y Top-1 publicadas para comparar el impacto de la cuantizacion en tareas de generacion antes de desplegar en produccion.
- Generacion de codigo asistida en local: integrar el modelo en flujos de edicion y revision de codigo en el portatil del desarrollador, sin enviar datos a servicios externos.
- Automatizacion de agentes con prompt de arranque: la model card incluye un prompt para que un agente de codigo instale y ejecute el modelo con mlx-lm, lo que facilita la incorporacion en entornos de desarrollo automatizados.
- Educacion e investigacion: reproducir experimentos de cuantizacion y evaluar el compromiso entre tamano (9,981 GB a 12,076 GB) y calidad (KL de 0,1245 a 0,0575) con las cuatro variantes publicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card si publica metricas de fidelidad de cuantizacion frente al modelo original:

| Variante | Tamano (GB) | KL media | Top-1 medio |
|---|---:|---:|---:|
| Xylolabs MLX 3-bit | 9,981 | 0,1245 | 77,6% |
| Xylolabs MLX 4-bit | 11,468 | 0,1097 | 79,4% |
| Xylolabs MLX 6-bit | 11,772 | 0,0720 | 84,9% |
| Xylolabs MLX 8-bit | 12,076 | 0,0575 | 86,9% |
| Conversion estandar mlx-lm 6-bit (referencia citada) | 11,772 | 0,1005 | no disponible |

La KL compara las probabilidades del siguiente token frente al modelo original sobre WikiText-2, conversacion y texto reservado; valores menores indican mayor fidelidad. Top-1 mide la coincidencia del siguiente token elegido.

## Requisitos de hardware

- Memoria: los pesos ocupan 12,076 GB; con cache KV y overhead de mlx-lm se recomienda al menos 16 GB de memoria unificada, y de forma realista 24 GB o mas para contexto largo (hasta 32K tokens).
- Hardware objetivo: Apple Silicon (serie M). La model card no especifica chips concretos; no disponible.
- GPU dedicadas (A100, H100, RTX 4090): no aplica, el formato MLX esta pensado para Apple Silicon.
- Despliegue: mlx-lm 0.32.2 mediante `mlx_lm.generate`; no se documentan vLLM, llama.cpp, Ollama ni TGI para estos pesos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/gpt-oss-20b-MLX-8bit | 20B (segun ID, sin verificar) | 32K | MLX safetensors, 8 bits | Apache 2.0 | KL media 0,0575; 12,076 GB |
| Xylolabs/gpt-oss-20b-MLX-6bit | 20B (segun ID, sin verificar) | no disponible | MLX safetensors, 6 bits | Apache 2.0 | KL media 0,0720; 11,772 GB |
| Xylolabs/gpt-oss-20b-MLX-4bit | 20B (segun ID, sin verificar) | no disponible | MLX safetensors, 4 bits | Apache 2.0 | KL media 0,1097; 11,468 GB |
| openai/gpt-oss-20b | 20B (segun ID, sin verificar) | no disponible | safetensors originales | no disponible | Modelo base sin cuantizar |

## Limitaciones y advertencias

- La cuantizacion introduce perdida de fidelidad: KL media de 0,0575 y 86,9% de acuerdo Top-1 frente al modelo original, por lo que las respuestas pueden diferir del modelo sin cuantizar.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir del ID del modelo.
- No se documentan idiomas soportados ni capacidades de tool calling o agentes en la informacion disponible; conviene validarlas antes de usarlas en produccion.
- La licencia es Apache 2.0, pero el autor publica ademas USAGE_POLICY y NOTICE que deben revisarse antes de un uso comercial.
- Formato MLX restringido a Apple Silicon: no es directamente ejecutable en GPUs NVIDIA ni en entornos Linux con CUDA.
- La model card cita una version recomendada de mlx-lm (0.32.2); versiones distintas pueden no cargar los pesos correctamente.
- Riesgo de alucinacion y sesgos del modelo base: no disponible en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-8bit
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Variante 3 bits: https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-3bit
- Variante 4 bits: https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-4bit
- Variante 6 bits: https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-6bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/gpt-oss-20b-mlx-8bit/
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-8bit/blob/main/BENCHMARKS.md
- LICENSE: https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-8bit/blob/main/LICENSE
- USAGE_POLICY: https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-8bit/blob/main/USAGE_POLICY
- NOTICE: https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-8bit/blob/main/NOTICE
