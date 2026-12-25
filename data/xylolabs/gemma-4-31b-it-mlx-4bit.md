# Xylolabs/gemma-4-31B-it-MLX-4bit

## Resumen

Xylolabs/gemma-4-31B-it-MLX-4bit es una cuantizacion en 4 bits, en formato MLX y unicamente de texto, de google/gemma-4-31B-it, el modelo multimodal de 31.000 millones de parametros de Google DeepMind. La publica el usuario Xylolabs (vinculado a la iniciativa tensix-bfp-gptq) para su uso con la libreria ml-explore/mlx-lm sobre Apple Silicon, y pesa 17,974 GB en safetensors. Hereda la arquitectura y el entrenamiento del modelo base, pero elimina el procesado de imagen para reducir el peso y optimizar la ejecucion en memoria unificada.

El modelo base pertenece a la familia Gemma 4, compuesta por variantes densas y MoE (E2B, E4B, 12B, 26B A4B y 31B), con ventana de contexto de hasta 256K tokens en los tamanos medios y soporte de mas de 140 idiomas. Esta release es relevante porque permite ejecutar un modelo de 31B en un Mac Studio con 36-48 GB de memoria unificada, algo inviable con los pesos BF16 originales (que pesarian en torno a 62 GB), a cambio de una perdida de fidelidad medida de 0,0615 de divergencia KL respecto a BF16 y un 92,135 % de acuerdo top-1.

La cuantizacion esta pensada para desarrolladores que ya trabajan con mlx-lm y quieren inferencia local rapida en Apple Silicon sin depender de CUDA. No es un modelo nuevo: su calidad depende integramente del Gemma 4 31B-it de Google, y los datos disponibles sobre benchmarks del base no estan incluidos en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso heredado de Gemma 4 31B (arquitectura exacta no detallada en la model card; el base pertenece a la familia Gemma 4 con variantes densas y MoE) |
| Parametros totales | 31B (etiqueta del modelo base; la cifra exacta de parametros activos del checkpoint MLX no se especifica) |
| Parametros activos | No aplica (variante densa de 31B; el checkpoint no documenta parametros activos) |
| Longitud de contexto | 256K tokens en el modelo base; en esta cuantizacion 73K con 36 GB unificados y 181K con 48 GB (segun la tabla de la model card) |
| Tipos de cuantizacion | 4-bit MLX (17,974 GB); la misma serie ofrece 3-bit, 6-bit y 8-bit |
| Idiomas soportados | Mas de 140 idiomas segun el modelo base; no listados en la model card de la cuantizacion |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); libreria mlx-lm, version recomendada 0.32.2 |

## Arquitectura y entrenamiento

Este repositorio no reentrena el modelo: toma los pesos de google/gemma-4-31B-it (revision 842da3794eaa) y los convierte y cuantiza a MLX con precision de 4 bits. La model card del base indica que Gemma 4 usa arquitecturas densas y Mixture-of-Experts segun el tamano, soporta razonamiento con modos de pensamiento configurables, multimodalidad extendida (texto, imagen con aspecto y resolucion variables, video y audio en los modelos pequenos) y contexto de 256K tokens en los modelos medios. El checkpoint de Xylolabs es text-only: no incluye el procesado de imagen aunque el pipeline tag del repo figure como image-text-to-text, y en la model card se describe explicitamente como "Text-only MLX weights ... for mlx-lm".

No se ha publicado informacion sobre el dataset de entrenamiento, el numero de tokens, el uso de RLHF/DPO ni las innovaciones de entrenamiento en los materiales disponibles. La cuantizacion de Xylolabs fue validada frente a BF16 en NVIDIA H200 con mlx-lm sobre WikiText-2, conversacion y texto reservado, midiendo divergencia KL y acuerdo top-1.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline conversational).
- Razonamiento con modos de pensamiento configurables heredados de Gemma 4 (la model card menciona "configurable thinking modes" para el base).
- Capacidades de codigo y agenticas mejoradas en la familia Gemma 4; se mencionan en la model card del base como "enhanced coding & agentic capabilities".
- Multilingue en mas de 140 idiomas segun el modelo base.
- No procesa imagenes: aunque el pipeline tag del repo es image-text-to-text, la model card aclara que son pesos unicamente de texto.
- Integracion directa con mlx_lm.generate y mlx_lm.chat (mlx-lm 0.32.2).

## Casos de uso

- Asistente conversacional local en Mac: chat multi-turno con 73K-181K tokens de contexto segun la memoria unificada disponible, sin salir del equipo ni enviar datos a terceros.
- Generacion de codigo en portatiles Apple Silicon: uso con mlx-lm en un Mac Studio M5 Max (36-48 GB) para asistencia de codigo con 17,97 GB de pesos y contexto amplio.
- Procesado de documentos largos: resumen o extraccion sobre textos de hasta 256K tokens (o 73K/181K segun memoria) usando la ventana de contexto del base.
- Pipelines de agentes en local: la model card incluye un flujo "Quickstart with agents" que delega la ejecucion del modelo a un agente de codigo en mlx-lm.
- Evaluacion comparativa de cuantizaciones: al disponer de variantes 3/4/6/8-bit de la misma serie, permite medir el compromiso calidad-memoria con datos KL y top-1 publicados.
- Prototipado offline de aplicaciones multilingues: mas de 140 idiomas segun el base en un equipo de sobremesa sin GPU CUDA.

## Benchmarks y rendimiento

La model card publica metricas frente al modelo BF16 de referencia (medido en NVIDIA H200 con mlx-lm sobre WikiText-2, chat y texto reservado):

| Cuantizacion | Tamano | Divergencia KL | Acuerdo top-1 |
|---|---:|---:|---:|
| Xylolabs MLX 4-bit (esta release) | 17,974 GB | 0,061549 | 92,135 % |
| Xylolabs MLX 6-bit | 24,943389 GB | 0,007726 | 97,676 % |
| Xylolabs MLX 8-bit | 32,617392 GB | 0,003032 | 98,360 % |
| Xylolabs MLX 3-bit | 14,726064 GB | 0,215754 | 84,779 % |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) ni del modelo base ni de esta cuantizacion.

## Requisitos de hardware

- VRAM (memoria unificada): 17,974 GB de pesos. En la tabla de la model card: Mac Studio M5 Max 32-core con 36 GB -> contexto 73K; Mac Studio M5 Max 40-core con 48 GB -> contexto 181K.
- La variante 8-bit (32,617 GB) requiere 64 GB para 149K de contexto y 96 GB o mas para 256K (Mac Studio M5 Ultra de 96/256/512 GB).
- Solo Apple Silicon: es un checkpoint MLX, no ejecutable con CUDA ni llama.cpp. No cabe en GPU consumer NVIDIA de 24 GB como la RTX 4090.
- Opciones de despliegue: mlx-lm 0.32.2 via mlx_lm.generate y mlx_lm.chat; no se menciona soporte de vLLM, TGI u Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano pesos | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Xylolabs/gemma-4-31B-it-MLX-4bit | 31B | 256K base (73K-181K en 36-48 GB) | 17,974 GB | Apache 2.0 | MLX, solo Apple Silicon |
| google/gemma-4-31B-it (BF16 base) | 31B | 256K | No disponible (en torno a 62 GB por 31B en BF16, estimacion no confirmada) | Apache 2.0 | Original, multimodal |
| Xylolabs/gemma-4-31B-it-MLX-8bit | 31B | 256K (depende de memoria) | 32,617 GB | Apache 2.0 | MLX, requirere 64-512 GB |
| Xylolabs/gemma-4-31B-it-MLX-3bit | 31B | Depende de memoria | 14,726 GB | Apache 2.0 | MLX, menor fidelidad (84,8 % top-1) |

## Limitaciones y advertencias

- Perdida medible de fidelidad: divergencia KL de 0,0615 y acuerdo top-1 del 92,135 % respecto a BF16; alrededor del 1 % de tokens generados difieren en la prediccion top-1, con riesgo de degradacion en tareas sensibles.
- Restriccion de plataforma: solo funciona en Apple Silicon con mlx-lm; no es portable a CUDA, ROCm ni CPU convencional.
- Solo texto: no procesa imagen, video ni audio, aunque el pipeline tag del repositorio sea image-text-to-text.
- Riesgo de alucinacion: no se documenta en la model card; asumible para un LLM de entrenamiento no especificado.
- Sesgos: no disponibles; no hay informacion de evaluaciones de sesgo ni de seguridad.
- Idiomas: el cartel del base cita mas de 140 idiomas, pero no se listan ni se evalua el rendimiento por idioma en esta cuantizacion.
- Licencia Apache 2.0 atribuida: verificar el NOTICE y la licencia original de Google para gemma-4-31B-it antes de uso comercial.
- El checkpoint 4-bit fue reemplazado el 2026-12-02; las metricas corresponden a la version vigente.
- La tabla de hardware solo cubre Mac Studio M5; no hay datos de rendimiento en otros equipos.
- El alcance del recuento de parametros no esta verificado; el tamano del repo (18,0 GB) es el dato fiable de peso.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Revision del base: https://huggingface.co/google/gemma-4-31B-it/blob/842da3794eaa0b77d5f08bae87a17459d91ff475/README.md
- Variante 8-bit: https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-6bit
- Variante 3-bit: https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-3bit
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-31b-it-mlx-4bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Informe tecnico (arXiv 2607.02770): https://arxiv.org/abs/2607.02770
- Repositorio del proyecto: https://github.com/XylolabsInc/tensix-bfp-gptq
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Google DeepMind Gemma: https://deepmind.google/models/gemma/
