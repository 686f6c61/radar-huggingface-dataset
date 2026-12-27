# Xylolabs/gemma-4-12B-NVFP4

## Resumen

`gemma-4-12B-NVFP4` es una version cuantizada en NVFP4 de `google/gemma-4-12B`, publicada por Xylolabs el 21 de diciembre de 2026. Se trata de un modelo multimodal de tipo image-text-to-text (con soporte nativo de audio y vision segun la model card del modelo base) que conserva la arquitectura `gemma4_unified`, disenada para funcionar sin encoders separados y ejecutarse en dispositivos locales.

El modelo base, Gemma 4 12B, forma parte de la familia Gemma 4 de Google DeepMind, disponible en cinco tamanos (E2B, E4B, 12B, 26B A4B y 31B) con variantes densas y MoE. La familia incorpora ventanas de contexto de hasta 256K tokens, soporte de mas de 140 idiomas, modos de razonamiento configurables, function calling nativo y soporte nativo del rol `system`.

La relevancia de esta publicacion concreta radica en la cuantizacion: pesa 11,7 GB en el repositorio y esta pensada para servirse en vLLM con una unica GPU NVIDIA H200 (o Blackwell en el caso W4A4). Segun las mediciones del autor, la cuantizacion W4A16 mantiene una divergencia KL media de 0,033 frente a la referencia BF16 en un conjunto de prueba propio, con un 93,30% de acuerdo top-1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma4_unified (familia Gemma 4, multimodal, encoder-free) |
| Parametros totales | 12B segun nombre del modelo base; recuento de parametros no disponible en la ficha |
| Parametros activos | no disponible |
| Longitud de contexto | 256K tokens en el modelo base (en el comando de ejemplo de vLLM se sirve con `--max-model-len 32768`) |
| Tipos de cuantizacion | NVFP4, con variantes W4A16 y W4A4 (atención en 4 bits solo en W4A4); etiquetado como 8-bit en los tags |
| Idiomas soportados | mas de 140 idiomas segun la familia Gemma 4; lista concreta no disponible |
| Licencia | Apache-2.0 (coherente con google/gemma-4-12B y la Gemma 4 License) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura subyacente es `gemma4_unified`, la variante de la familia Gemma 4 que integra texto, imagen, video y audio de forma nativa sin encoders externos, lo que reduce el tamano de despliegue. El modelo base soporta imagenes con relacion de aspecto y resolucion variables, y audio nativo en los tamanos E2B, E4B y 12B. La familia emplea disenos densos y MoE, aunque no hay datos disponibles que confirmen cual usa concretamente el 12B ni el numero de parametros activos.

Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. La model card del modelo base menciona modos de razonamiento configurables, mejoras en benchmarks de codigo y function calling nativo. Sobre el proceso de cuantizacion, la informacion indica que el checkpoint corresponde a `google/gemma-4-12B` (revision `1a2c772939`) y se sirve en vLLM con `--quantization modelopt_fp4`, lo que sugiere un pipeline basado en NVIDIA ModelOpt. Se recomienda actualizar `config.json` y `hf_quant_config.json` si se descargo el repositorio antes del 22 de diciembre de 2026, porque vLLM no cargaba el modelo con las versiones antiguas.

## Capacidades

- Generacion de texto y razonamiento con modos de pensamiento configurables (la model card habla de "thinking mode"; las etiquetas think concretas no se detallan).
- Comprension de imagenes con soporte de relacion de aspecto y resolucion variables.
- Entrada de audio y video de forma nativa, sin encoders separados.
- Codigo y agentes: mejoras en benchmarks de programacion y function calling nativo.
- Multiples turnos conversacionales con soporte nativo del rol `system`.
- Soporte multilingue en mas de 140 idiomas segun la familia Gemma 4.
- Integracion directa con vLLM mediante el cargador `modelopt_fp4`.

## Casos de uso

- Atencion al cliente multimodal: con una ventana de hasta 256K tokens, el modelo puede mantener conversaciones largas e incorporar capturas de pantalla o imagenes enviadas por el usuario para resolver incidencias en una sola sesion.
- Analisis de documentos escaneados en local: la entrada de imagen junto con el texto permite extraer informacion de facturas o formularios sin depender de servicios en la nube, algo coherente con el enfoque encoder-free y de despliegue local.
- Asistentes de voz locales: al soportar audio de forma nativa, sirve para transcripcion y respuestas conversacionales en dispositivos de borde (laptops, estaciones de trabajo) con pesos cuantizados de 11,7 GB.
- Agentes de programacion con function calling: para tareas multi-paso en pipelines de CI/CD donde el agente deba llamar a herramientas y examinar capturas o diagramas del error.
- Revision de video en entornos de investigacion: la entrada de video nativa permite catalogar y describir clips sin montar un pipeline separado de deteccion de frames.
- Razonamiento sobre corpus extensos: con 256K tokens de ventana, es util para resumir o consultar codigos legales, papers o informes tecnicos de cientos de paginas.
- Prototipado academico y docente: la licencia Apache-2.0 y el formato safetensors facilitan su uso en aulas y laboratorios de investigacion con una GPU de servidor.

## Benchmarks y rendimiento

La model card del autor publica una comparativa de divergencia KL frente a BF16 de `google/gemma-4-12B`, medida en una GPU H200 sobre 80 fragmentos de WikiText-2, 39 fragmentos sinteticos de chat y 40 fragmentos de prosa reservados, a 512 tokens.

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | KL medio | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 11,71 GB | 0,03792 | 0,02317 | 0,03841 | 0,03317 | 93,30% |
| Xylolabs NVFP4 (W4A4) | 11,71 GB | 0,09286 | 0,06175 | 0,10161 | 0,08541 | 89,78% |

Ademas, con vLLM 0.35.0 en una H200, la perplejidad medida es 9,6 en WikiText-2 (BF16: 9,4) y 9,7 en texto reservado (BF16: 9,6). No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 11,7 GB solo de pesos; el espacio total para inferencia (KV cache y buffers) depende de la longitud de contexto. Con `--max-model-len 32768` conviene reservar margen adicional.
- GPU recomendadas: los datos del autor se obtienen en una unica NVIDIA H200 para W4A16. La variante W4A4 requiere una GPU Blackwell (medida en PyTorch, no wara en vLLM).
- Encaje en GPU de consumo: no hay datos de pruebas en GPU de consumo; el formato NVFP4 requiere normalmente hardware Blackwell (RTX 50xx o equivalentes) para las operaciones de 4 bits.
- Despliegue: vLLM 0.35.0 con `--quantization modelopt_fp4 --max-model-len 32768 --max-num-batched-tokens 4096`. Otros servidores (TGI, llama.cpp, Ollama) no estan documentados para este checkpoint.
- Latencia y throughput: no disponibles; la model card no proporciona cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-12B-NVFP4 | 12B (base) | 256K (32K en ejemplo vLLM) | KL medio 0,033 (W4A16); perplejidad 9,6 en WikiText-2 | Apache-2.0 | Hugging Face |
| google/gemma-4-12B (BF16) | 12B | 256K | referencia BF16 (perplejidad 9,4 en WikiText-2) | Apache-2.0 | Hugging Face |
| Google Gemma 4 E4B | no disponible | 128K segun la model card | no disponible | Apache-2.0 | Hugging Face |
| Google Gemma 4 31B | 31B | 256K (modelos medianos) | no disponible | Apache-2.0 | Hugging Face |

La comparativa detallada con cuantizaciones alternativas (AWQ, GPTQ, FP8) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce divergencia respecto al modelo BF16: la variante W4A16 mantiene un 93,30% de acuerdo top-1 y la W4A4 baja al 89,78%, lo que conviene tener en cuenta en tareas sensibles a la precision.
- W4A4 solo se ha medido en PyTorch y no en vLLM, y requiere GPU Blackwell.
- El comando documentado sirve el modelo con contexto de 32K, aunque la familia declare hasta 256K; no esta claro si el nuevo `config.json` permite exprimir la ventana completa.
- Si se descargo el repositorio antes del 22 de diciembre de 2026, es necesario actualizar `config.json` y `hf_quant_config.json`.
- Sesgos concretos del modelo no documentados; los modelos de la familia Gemma suelen heredar sesgos de los datos web y del proceso de ajuste.
- Riesgo de alucinacion habitual en modelos generativos, particularmente en tareas de extraccion de datos y agentes multi-paso.
- La lista de idiomas y el comportamiento real fuera de los idiomas mas representados no estan detallados en la ficha.
- Aunque la licencia es Apache-2.0, la model card del modelo base enlaza a la Gemma 4 License; conviene revisar los terminos al pie de la letra antes de un uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-12B
- Coleccion Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- Documentacion oficial: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv 2607.02770): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de Google DeepMind Gemma: https://deepmind.google/models/gemma/
- Benchmarks del autor: https://huggingface.co/Xylolabs/gemma-4-12B-NVFP4/resolve/main/BENCHMARKS.md
- CSV de precision: https://huggingface.co/Xylolabs/gemma-4-12B-NVFP4/resolve/main/accuracy-by-size.csv
- Repositorio TensorIX: https://github.com/XylolabsInc/tensix-bfp-gptq
