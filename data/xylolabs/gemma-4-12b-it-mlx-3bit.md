# Xylolabs/gemma-4-12B-it-MLX-3bit

## Resumen

`Xylolabs/gemma-4-12B-it-MLX-3bit` es una cuantizacion en 3 bits (con pesos en MLX) del modelo instructivo `google/gemma-4-12B-it`, desarrollado por Google DeepMind. Xylolabs, un tercero independiente, ha convertido y cuantizado los pesos originales para su uso con `mlx-lm` en Apple Silicon, aplicando cuantizacion OBS (Optimal Brain Surgeon) sobre el checkpoint BF16. El modelo base pertenece a la familia Gemma 4, que incluye variantes densas y MoE (E2B, E4B, 12B, 26B A4B y 31B) con soporte multimodal de texto, imagen, audio y video, ventana de contexto de hasta 256K tokens (128K en los modelos pequenos) y mas de 140 idiomas.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 12B con capacidad de razonamiento en modo think y soporte multimodal en equipos con memoria limitada, reduciendo el peso de los archivos a 5,071 GB (frente a los 12,652 GB de la version 8-bit). La cuantizacion a 3 bits es agresiva y conlleva una perdida notable de fidelidad respecto al modelo BF16, por lo que es una opcion pensada para entornos donde la memoria es la restriccion principal. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Gemma 4; el modelo base incluye variantes densas y MoE en la familia) |
| Parametros totales | no disponible (el recuento de parametros no esta verificado en la informacion proporcionada) |
| Parametros activos | no disponible (no se indica que esta variante sea MoE) |
| Longitud de contexto | no disponible para esta ficha; el modelo base Gemma 4 12B soporta hasta 256K tokens segun la model card |
| Tipos de cuantizacion | 3-bit (OBS) con mapa de precision mixta: embeddings y lm_head en 4-bit affine (group_size=64), proyecciones de atencion en 3-bit affine (group_size=64), proyecciones MLP en 3-bit affine (group_size=128), RMSNorm y layer_scalar en BF16 |
| Idiomas soportados | no disponible en esta ficha; el modelo base soporta mas de 140 idiomas |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX), tamano del repositorio 5,1 GB |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-12B-it` es un transformer multimodal de Google DeepMind disenado para ejecucion local, con capacidad nativa de procesar texto, imagen, audio y video sin codificadores externos (enfoque encoder-free). La familia Gemma 4 incorpora modos de razonamiento configurables (etiquetas think) y una ventana de contexto de hasta 256K tokens en los modelos medianos. Los detalles concretos de datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada.

Esta ficha concreta es una conversion de pesos realizada por Xylolabs mediante cuantizacion OBS, que asigna precisiones distintas por grupo de capas (4-bit para embeddings, 3-bit para atencion y MLP, BF16 para normalizaciones). No se ha reentrenado el modelo; se trata unicamente de una transformacion de pesos para reducir el tamano en disco y en memoria. El autor reporta mediciones de fidelidad frente a BF16 en WikiText-2, chat y texto reservado, usando `mlx-lm` sobre NVIDIA H200.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento con modos de pensamiento configurables (etiquetas think) heredados del modelo base.
- Capacidades multimodales del modelo base: texto, imagen, audio y video (la model card del modelo base indica soporte nativo en la variante 12B).
- Soporte multilingue de mas de 140 idiomas segun la model card del modelo base.
- Capacidades de codigo y agentes mejoradas en la familia Gemma 4, con soporte nativo de function calling segun la model card del modelo base.
- Ejecucion local en Apple Silicon mediante `mlx-lm`.

## Casos de uso

- Asistente conversacional local en portatiles Apple Silicon: el modelo cabe en memoria unificada moderada gracias a sus 5,071 GB de pesos, permitiendo conversaciones multi-turno sin conexion a servicios en la nube.
- Razonamiento asistido en dispositivos con memoria limitada: los modos think del modelo base permiten resolver problemas de logica o matematicas paso a paso, aunque con la perdida de fidelidad propia de la cuantizacion a 3 bits.
- Prototipado rapido de aplicaciones de IA generativa en macOS: `mlx-lm` ofrece una via directa (`mlx_lm.generate`) para integrar el modelo en scripts y demos sin infraestructura GPU dedicada.
- Analisis de documentos e imagenes en local: al heredar las capacidades multimodales del modelo base, puede procesar entradas de imagen y audio en entornos donde no se desea enviar datos a la nube.
- Generacion de codigo asistida en editores locales: el soporte de function calling del modelo base permite integrarlo en flujos de autocompletado o agentes de codigo, siempre que la precision reducida sea aceptable.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye metricas de KL y top-1 frente a BF16, lo que lo hace util como referencia para decidir entre 3, 4, 6 u 8 bits segun las restricciones de memoria.
- Educacion e investigacion: permite estudiar el impacto de la cuantizacion agresiva (3 bits) en la fidelidad de un modelo de 12B sin necesidad de hardware de servidor.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad frente a BF16 medidas con `mlx-lm` sobre NVIDIA H200 (WikiText-2, chat y texto reservado). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Cuantizacion | Tamano (GB) | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 5,071 | 2,345752 | 46,72% | 1,708824 | 60,41% | 2,014449 | 53,67% | 7/7 |
| Xylolabs MLX 4-bit | 6,896 | 1,145092 | 62,83% | 0,688582 | 76,06% | 0,724360 | 72,08% | 6/7 |
| Xylolabs MLX 6-bit | 9,676 | 0,389066 | 81,03% | 0,194013 | 89,11% | 0,302420 | 85,05% | no disponible |
| Xylolabs MLX 8-bit | 12,652 | 0,291552 | 84,32% | 0,179488 | 89,66% | 0,186692 | 88,50% | no disponible |

La divergencia KL de la version 3-bit es aproximadamente el doble que la de 4-bit en WikiText-2 y el doble en chat, con un acuerdo top-1 de 46,72% frente a 62,83% en WikiText-2. El answer check (7/7) sugiere que en tareas de respuesta corta el modelo aun acierta todas las preguntas de la prueba, aunque la fidelidad general es baja.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 5,1 GB solo para los pesos en 3 bits; con overhead de ejecucion y contexto, se recomienda al menos 8-10 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: el formato MLX esta disenado para Apple Silicon (chips M1/M2/M3/M4 con memoria unificada). El autor reporta mediciones en NVIDIA H200, pero la ejecucion practica con `mlx-lm` es en hardware Apple.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con 8 GB o mas de memoria unificada; en GPUs NVIDIA de consumo requeriria conversion a otro formato (GGUF o safetensors estandar), no disponible en este repositorio.
- Opciones de despliegue: `mlx-lm` (libreria declarada), con el comando `mlx_lm.generate --model Xylolabs/gemma-4-12B-it-MLX-3bit --prompt "Hello"`. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (KL WikiText-2 / top-1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs gemma-4-12B-it-MLX-3bit | no disponible (base 12B) | no disponible (base 256K) | 2,345752 / 46,72% | apache-2.0 | Hugging Face (233 descargas) |
| Xylolabs gemma-4-12B-it-MLX-4bit | no disponible (base 12B) | no disponible (base 256K) | 1,145092 / 62,83% | apache-2.0 | Hugging Face |
| Xylolabs gemma-4-12B-it-MLX-8bit | no disponible (base 12B) | no disponible (base 256K) | 0,291552 / 84,32% | apache-2.0 | Hugging Face |
| google/gemma-4-12B-it (BF16) | no disponible | 256K (segun model card) | referencia | apache-2.0 | Hugging Face |

La comparativa natural es entre las distintas cuantizaciones de Xylolabs del mismo modelo base: la version 3-bit ocupa un 40% menos de espacio que la 4-bit y un 60% menos que la 8-bit, pero con una fidelidad sustancialmente menor. No se dispone de datos de otros modelos de terceros comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 3 bits produce una divergencia KL elevada (2,345752 en WikiText-2) y un acuerdo top-1 de solo 46,72% frente a BF16, lo que implica degradacion notable en generacion libre de texto.
- Riesgo de alucinacion incrementado respecto al modelo base debido a la perdida de precision en los pesos.
- El formato MLX limita el despliegue a Apple Silicon; no es directamente utilizable en GPUs NVIDIA o en servidores Linux sin conversion adicional.
- La licencia Apache 2.0 se declara en el repositorio, pero la model card del modelo base remite a la licencia de Gemma 4 de Google; conviene verificar las condiciones del modelo base antes de uso comercial.
- El recuento de parametros no esta verificado en la informacion proporcionada; no debe inferirse tamano de pesos ni VRAM a partir de el.
- No se dispone de informacion sobre sesgos, idiomas soportados en esta ficha concreta ni datos de entrenamiento del modelo base.
- El repositorio tiene un numero bajo de descargas (233) y cero likes, lo que sugiere poca validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-it-MLX-3bit
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Version 4-bit: https://huggingface.co/Xylolabs/gemma-4-12B-it-MLX-4bit
- Version 6-bit: https://huggingface.co/Xylolabs/gemma-4-12B-it-MLX-6bit
- Version 8-bit: https://huggingface.co/Xylolabs/gemma-4-12B-it-MLX-8bit
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-12b-it-mlx-3bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico: https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de Gemma en Google DeepMind: https://deepmind.google/models/gemma/
