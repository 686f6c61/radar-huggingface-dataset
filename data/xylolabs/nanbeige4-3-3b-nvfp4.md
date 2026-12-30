# Xylolabs/Nanbeige4.3-3B-NVFP4

## Resumen

Nanbeige4.3-3B-NVFP4 es una cuantizacion en NVFP4 (FP4 E2M1 en grupos de 16, generada con NVIDIA ModelOpt) del modelo Nanbeige4.3-3B, publicada por Xylolabs. El modelo base lo desarrolla el equipo Nanbeige y es un modelo compacto de 3.000 millones de parametros no-embedding orientado a tareas agenticas, construido sobre Nanbeige4.2-3B con una arquitectura Looped Transformer.

La cuantizacion reduce el repositorio a 3,81 GB de pesos, lo que permite servir el modelo en una GPU con 12 GB de VRAM para contextos de 32.000 tokens, con una perdida de calidad reducida (KL media de 0,103 frente a BF16 en WikiText-2, chat y texto reservado). El modelo base admite hasta 524.288 tokens de contexto, aunque esa longitud completa requiere unos 88 GiB de cache KV.

Su relevancia actual reside en que ofrece una via de despliegue eficiente en vLLM (cuantizacion `modelopt_fp4`) de un modelo de agentes de solo 3B, y en la disponibilidad de formatos alternativos (GGUF, MLX de 8, 6 y 4 bits) publicados por el mismo autor. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped Transformer (arquitectura deNanbeige4.3-3B) |
| Parametros totales | 3B no-embedding (modelo base); recuento sin verificar |
| Parametros activos | no disponible |
| Longitud de contexto | 524.288 tokens (base); 32.768 configurado en el ejemplo de vLLM |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1, grupos de 16, ModelOpt); versiones W4A16 y W4A4; GGUF, MLX 8/6/4 bits como formatos alternativos publicados aparte |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (NVFP4, `modelopt_fp4` en vLLM); GGUF y MLX en repositorios separados |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B emplea una arquitectura Looped Transformer con 3B de parametros no-embedding, construida sobre Nanbeige4.2-3B. Segun la model card, para alcanzar su rendimiento a escala 3B se aplica On-Policy Distillation (OPD) desde Nanbeige4.3-33B entre las fases de SFT y RL. El modelo esta orientado a codigo, uso de herramientas, trabajo de oficina, investigacion profunda y razonamiento, y dispone de un modo no-thinking rapido para flujos locales.

La cuantizacion la realiza Xylolabs sobre la revision upstream `3c941ac5` de Nanbeige4.3-3B (pesos, tokenizador y config identicos byte a byte a la revision `e46ac262` usada para la calibracion). Se modifican los pesos a NVFP4 mediante ModelOpt, con dos variantes: W4A16 (solo pesos en 4 bits) y W4A4 (activaciones tambien en 4 bits). El repositorio incluye los dos archivos Python con el codigo del modelo de Nanbeige (presentes desde el 2026-12-22) y requiere `--trust-remote-code`.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`).
- Razonamiento y resolucion de tareas complejas, con modo thinking y un modo no-thinking rapido.
- Generacion de codigo y uso profesional en entornos de oficina.
- Uso de herramientas (tool use) y comportamiento agentico; la model card indica que generaliza entre distintos harnesses de agentes.
- Investigacion profunda (deep research) y tareas multi-paso.
- Soporte multilingue: no disponible (idiomas no declarados en el repositorio).
- Vision y audio: no disponibles.

## Casos de uso

- Atencion al cliente automatizada: un modelo de 3B con hasta 524.288 tokens de contexto (32K en un despliegue con 12 GB de VRAM) permite mantener conversaciones multi-turno extensas con historial largo en una GPU pequena.
- Agentes de codigo integrados en CI/CD: el modelo soporta tool use y se sirve con `vllm serve`, lo que facilita su integracion como backend de un agente de codigo que ejecuta tareas y llamadas a herramientas.
- Asistentes locales en portatil o estacion de trabajo: con 3,8 GB de pesos para 32K de contexto y un consumo estimado de 12 GB, cabe en GPU de gama consumer y en hardware como NVIDIA DGX Spark.
- Investigacion documental y deep research: la ventana larga permite resumir y consultar corpus extensos con un cableado de agente que encadena busquedas y lecturas.
- Automatizacion de tareas de oficina: redaccion y manipulacion de documentos en flujos conversacionales internos donde una GPU compartida es suficiente.
- Evaluacion de calidad frente a BF16: el repositorio publica pipelines de comparacion (WikiText-2, chat, texto reservado) que permiten medir el impacto de la cuantizacion antes de adoptar NVFP4 en produccion.
- Despliegue en entornos Apple: mediante los formatos MLX de 8, 6 y 4 bits publicados por Xylolabs para macOS.

## Benchmarks y rendimiento

Degradacion frente a BF16 medida en NVIDIA H200 (PyTorch CUDA, des-cuantizacion NVFP4 empaquetada):

| Variante | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | KL media |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 3,81 GB | 0,111586 | 87,23 % | 0,078547 | 89,70 % | 0,119722 | 86,32 % | 0,103285 |
| Xylolabs NVFP4 (W4A4) | 3,81 GB | 0,259470 | 79,30 % | 0,185738 | 83,24 % | 0,339559 | 76,32 % | 0,261589 |

Perplejidad servida en vLLM:

| Servido en vLLM | Redondeo | Perplejidad WikiText-2 | Perplejidad held-out |
|---|---|---:|---:|
| Xylolabs NVFP4, NVIDIA H200 | solo pesos | 64,3 | 18,1 |
| BF16, NVIDIA H200 | - | 63,4 | 18,0 |
| Xylolabs NVFP4, NVIDIA DGX Spark | solo pesos | 64,24 | 18,06 |
| BF16, NVIDIA DGX Spark | - | 63,37 | 18,05 |

La model card del base afirma que Nanbeige4.3-3B supera a todos los baselines de 4B o menos y lidera frente a modelos de 9B-15B, aunque no se aportan cifras detalladas de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 3,8 GB de pesos mas 3,0 GB de cache KV para 32K; planificar 12 GB de GPU contando buffers de vLLM. La longitud completa de 524.288 tokens exige unos 88 GiB de cache KV.
- GPU recomendadas: NVIDIA H200 (validada con vLLM 0.35.0), NVIDIA DGX Spark (medido), GPUs NVIDIA con soporte NVFP4 de 12 GB o mas.
- GPU consumer: cabe en GPUs de 12 GB o superiores; no se especifican modelos concretos.
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4 --trust-remote-code --max-model-len 32768`; formatos GGUF (llama.cpp/Ollama) y MLX (Apple Silicon) en repositorios separados.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Xylolabs/Nanbeige4.3-3B-NVFP4 | 3B no-embedding | hasta 524.288 (base) | Apache 2.0 | disponible |
| Nanbeige/Nanbeige4.3-3B (BF16) | 3B no-embedding | hasta 524.288 | Apache 2.0 | disponible |
| Xylolabs/Nanbeige4.3-3B-GGUF | 3B no-embedding | analogo al base | no disponible | disponible |
| Xylolabs/Nanbeige4.3-3B-MLX (8/6/4 bits) | 3B no-embedding | analogo al base | no disponible | disponible |
| Nanbeige4.3-33B (modelo profesor) | 33B | no disponible | no disponible | disponible |

Rendimiento comparado con alternativas de igual tamano: no disponible; la model card solo declara victoria frente a baselines de 4B o menos sin cifras detalladas.

## Limitaciones y advertencias

- Sesgos: no disponibles; no se documenta analisis de sesgo en la model card.
- Alucinacion: riesgo no evaluado en la informacion disponible; se trata de un modelo de 3B, con la tasa de error propia de esa escala.
- Contexto e idioma: aunque el contexto base es de 524.288 tokens, en la configuracion de 12 GB solo caben unos 32.768; los idiomas soportados no se declaran.
- Licencia: Apache 2.0, sin restriccion conocida para uso comercial; revisar LICENSE y NOTICE del repositorio.
- Produccion: el modelo tiene `custom_code` y requiere `--trust-remote-code`; los archivos Python del modelo proceden de Nanbeige y se incluyen en el repo desde el 2026-12-22.
- Se recomienda la variante W4A16 sobre W4A4 si la calidad prioriza (KL media 0,103 frente a 0,262).
- El recuento de parametros del repositorio no esta verificado; no inferir tamano de pesos ni VRAM a partir de el.

## Enlaces

- [Xylolabs/Nanbeige4.3-3B-NVFP4](https://huggingface.co/Xylolabs/Nanbeige4.3-3B-NVFP4)
- [Nanbeige/Nanbeige4.3-3B (modelo base)](https://huggingface.co/Nanbeige/Nanbeige4.3-3B)
- [Nanbeige4.3-33B (modelo profesor)](https://huggingface.co/Nanbeige/Nanbeige4.3-33B)
- [Xylolabs/Nanbeige4.3-3B-GGUF](https://huggingface.co/Xylolabs/Nanbeige4.3-3B-GGUF)
- [Xylolabs/Nanbeige4.3-3B-MLX-8bit](https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-8bit)
- [Xylolabs/Nanbeige4.3-3B-MLX-6bit](https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-6bit)
- [Xylolabs/Nanbeige4.3-3B-MLX-4bit](https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-4bit)
- [Model Zoo run guide](https://modelzoo.xylolabs.com/m/nanbeige4.3-3b-nvfp4/)
- [vllm-project/vllm](https://github.com/vllm-project/vllm)
- [Revision upstream 3c941ac5](https://huggingface.co/Nanbeige/Nanbeige4.3-3B/tree/3c941ac514081ebd081626c3cdb8b5c8b89eb6ac)
- [Organizacion Nanbeige en GitHub](https://github.com/Nanbeige/)
- [BENCHMARKS.md](https://huggingface.co/Xylolabs/Nanbeige4.3-3B-NVFP4/blob/main/BENCHMARKS.md)
