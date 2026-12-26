# Xylolabs/gemma-4-E4B-it-NVFP4

## Resumen

Xylolabs/gemma-4-E4B-it-NVFP4 es una cuantizacion en NVFP4 (formato de punto flotante de 4 bits de NVIDIA) del modelo google/gemma-4-E4B-it, publicado por el proyecto comunitario Xylolabs. Gemma 4 E4B es un modelo multimodal de Google DeepMind que procesa texto, imagenes, video y audio (audio nativo en los tamanos E2B, E4B y 12B) y genera texto. Esta version cuantizada mantiene esa capacidad any-to-any en 8.509 GB de pesos, con un objetivo claro: servir el modelo en vLLM con menor huella de memoria que el BF16 original.

La relevancia de esta ficha esta en la calidad de la cuantizacion: segun la model card, sus pesos NVFP4 logran una divergencia KL de 0.0091 frente al modelo BF16 en las respuestas propias del modelo (97.2 % de coincidencia Top-1), frente a 0.0452 y 0.0454 de las cuantizaciones NVFP4 de axteam con 10.290 GB. Es decir, el archivo de Xylolabs ocupa unos 1.8 GB menos y degrada bastante menos la distribucion de tokens.

El repositorio se publica bajo Apache 2.0 (modificada segun la licencia upstream de Gemma 4), usa la libreria transformers y el formato compressed-tensors, y esta pensado para despliegue en GPU NVIDIA con vLLM 0.35.0 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 4, variante E4B); arquitectura exacta no detallada en la informacion proporcionada |
| Parametros totales | No disponible (la informacion proporcionada indica que el recuento de parametros esta sin verificar; no se debe inferir el tamano de los pesos a partir de el) |
| Parametros activos | No disponible (no se indica si E4B es MoE o denso; la familia incluye densos y MoE) |
| Longitud de contexto | 128K tokens segun la documentacion de Gemma 4 para los modelos pequenos; el ejemplo de despliegue usa `--max-model-len 32768` |
| Tipos de cuantizacion | NVFP4 (punto flotante de 4 bits con escalas de bloque, formato NVIDIA); cuantizacion via compressed-tensors |
| Idiomas soportados | Mas de 140 idiomas segun la model card de Gemma 4; la evaluacion de la cuantizacion cubre ingles y coreano. La lista concreta de idiomas del archivo no se detalla |
| Licencia | Apache 2.0 (matching the upstream release), con la licencia de Gemma 4 de Google asociada al modelo base |
| Formato de pesos | safetensors en formato compressed-tensors (NVFP4); tamano del repositorio 8.5 GB |

## Arquitectura y entrenamiento

El modelo base, google/gemma-4-E4B-it, es un modelo de Google DeepMind de la familia Gemma 4, disenada con variantes densas y de mezcla de expertos (MoE) en cinco tamanos (E2B, E4B, 12B, 26B A4B y 31B). Gemma 4 E4B acepta entrada de texto, imagen con soporte de relacion de aspecto y resolucion variables, video y audio nativo, y produce salida de texto. Introduce soporte nativo del rol `system`, function calling nativo y modos de razonamiento configurables (etiquetas think). La ventana de contexto de los modelos pequenos es de 128K tokens segun la documentacion de la familia.

Xylolabs no reentrena el modelo: aplica una cuantizacion NVFP4 sobre los pesos BF16 de Gemma 4 E4B Instruct mediante su herramienta tensix-bfp-gptq (herramienta de cuantizacion GPTQ orientada a formatos BFP/NVFP4). Las innovaciones y metodos exactos de calibracion (tamano de dataset de calibracion, algoritmo de compensacion de error, granularidad de escalas) no se detallan en la informacion proporcionada, aunque la model card menciona un documento BENCHMARKS.md con el metodo y textos de los demas publicadores. El changelog del 2026-12-26 indica que se publicaron pesos nuevos con la misma medida (8.51 GB) pero con KL propio reducido de 0.0110 a 0.0091.

## Capacidades

- Generacion de texto y conversacion multi-turno con soporte nativo del rol `system`.
- Razonamiento con modos de pensamiento configurables (etiquetas think).
- Entrada multimodal: texto, imagen (relacion de aspecto y resolucion variables), video y audio nativo en la variante E4B del modelo base.
- Generacion de codigo y matemticas, con mejoras declaradas por Google en benchmarks de codigo para la familia Gemma 4.
- Function calling nativo y capacidades agenticas para razonamiento en varios pasos.
- Capacidades multilingues en mas de 140 idiomas segun la documentacion de Gemma 4.
- Compatible con endpoints (tag `endpoints_compatible`) y pipeline any-to-any.
- Capacidad de ejecucion en vLLM con los pesos NVFP4 tal cual, sin indicar `--quantization`.

## Casos de uso

- Atencion al cliente multimodal: el modelo acepta texto, imagen y audio en el mismo flujo y dispone de una ventana de 128K tokens en el modelo base, lo que permite mantener conversaciones largas con historial extenso e imagenes de tickets o documentos enviados por el usuario.
- Asistentes de accesibilidad: la entrada de audio nativa y la generacion de texto lo hacen adecuado para transcribir y resumir notas de voz, describir imagenes o resumir videos grabados por el usuario en aplicaciones locales de escritorio o movil.
- Generacion de codigo en pipelines de integracion continua: el soporte nativo de function calling permite conectar el modelo a herramientas de revision de codigo, analisis estatico o generacion de parches, y los pesos cuantizados reducen la memoria necesaria para desplegarlo junto a otros servicios en la misma GPU.
- Agentes autonomos de varios pasos: la combinacion de razonamiento configurable, function calling y contexto de 128K permite planificar y ejecutar tareas encadenadas que consultan APIs externas o buscan en documentacion.
- Procesamiento de documentos con imagenes: extraccion de datos de facturas, formularios o capturas de pantalla con salida estructurada, aprovechando la entrada de imagen con relacion de aspecto variable.
- Evaluacion en servidor con vLLM en una unica H200: la model card indica que prompts de 20.000 tokens caben en una NVIDIA H200 con vLLM 0.35.0, escenario util para analisis de documentos largos o contexto de repositorios de codigo.
- Despliegue en entornos con VRAM limitada: con 8.509 GB de pesos, es una alternativa para servir el modelo en GPU de gama alta de consumo o en servidores A100/H100 compartidos entre varios modelos cuantizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card si publica metricas de fidelidad de la cuantizacion frente al modelo BF16:

| Pesos | Tamano (GB) | KL respuestas | KL WikiText-2 | KL held-out | Top-1 respuestas |
|---|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 | 8.509 | 0.0091 | 0.0192 | 0.0197 | 97.2 % |
| tss-deposium NVFP4 | 9.508 | 0.0992 | 0.2007 | 0.1698 | 90.9 % |
| cosmicproc NVFP4 | 10.203 | 0.0992 | 0.2007 | 0.1698 | 90.9 % |
| axteam NVFP4A16 | 10.290 | 0.0454 | 0.0898 | 0.0781 | 93.6 % |
| axteam NVFP4 | 10.290 | 0.0452 | 0.0896 | 0.0758 | 93.7 % |

Valores menores de KL indican mayor cercania al BF16. Las metricas se calculan sobre respuestas en ingles y coreano, WikiText-2 y texto coreano y de codigo reservado. La comparativa global tambien cita una KL de 0.0452 para el archivo de axteam, coherente con la tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos NVFP4 ocupan 8.509 GB; hay que anadir la cache KV y activaciones para el contexto elegido. La model card confirma que prompts de 20.000 tokens caben en una unica NVIDIA H200 con vLLM 0.35.0.
- GPU recomendadas: NVIDIA H200 para contextos largos (20.000 tokens y hasta 32.768 con el ejemplo de despliegue); H100 y A100 son compatibles con vLLM si el kernel NVFP4 esta disponible para la arquitectura; las tarjetas de arquitectura Blackwell soportan NVFP4 de forma nativa.
- GPU de consumo: con 8.509 GB de pesos, el modelo puede caber en GPU de consumo de gama alta con 16 GB o mas (por ejemplo, RTX 4090), dependiendo del margen para cache KV y de si el kernel NVFP4 esta soportado en esa arquitectura; no se han proporcionado pruebas de ejecucion en esas tarjetas.
- Opciones de despliegue: vLLM 0.35.0 (comando documentado: `vllm serve Xylolabs/gemma-4-E4B-it-NVFP4 --max-model-len 32768`, sin especificar `--quantization`). Existen variantes del mismo modelo en GGUF, MLX (8, 6, 4 y 3 bits) y Tenstorrent-Tensix para otros runtime.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano (GB) | KL respuestas | Top-1 respuestas | Licencia | Formato |
|---|---:|---:|---:|---|---|
| Xylolabs gemma-4-E4B-it-NVFP4 | 8.509 | 0.0091 | 97.2 % | Apache 2.0 | safetensors NVFP4 |
| axteam gemma-4-E4B-it-NVFP4 | 10.290 | 0.0452 | 93.7 % | no disponible en la informacion proporcionada | NVFP4 |
| axteam gemma-4-E4B-it-NVFP4A16 | 10.290 | 0.0454 | 93.6 % | no disponible en la informacion proporcionada | NVFP4A16 |
| cosmicproc gemma-4-E4B-it-NVFP4 | 10.203 | 0.0992 | 90.9 % | no disponible en la informacion proporcionada | NVFP4 |
| tss-deposium gemma-4-E4B-text-only-nvfp4 | 9.508 | 0.0992 | 90.9 % | no disponible en la informacion proporcionada | NVFP4 solo texto |

Todas las alternativas son cuantizaciones de la misma familia Gemma 4 E4B; la diferencia esta en el metodo de cuantizacion y en el tamano de los pesos. Frente al BF16 original de google/gemma-4-E4B-it no se dispone de tamano ni numeros de benchmark en la informacion proporcionada.

## Limitaciones y advertencias

- Al ser una cuantizacion de 4 bits, introduce degradacion respecto al BF16: la KL de 0.0091 y el 97.2 % de coincidencia Top-1 indican que no es identica al original, especialmente en tareas sensibles a tokens raros.
- Las metricas de fidelidad se evaluaron solo en ingles, coreano, WikiText-2 y codigo reservado; no hay evidencia de calidad para el resto de los mas de 140 idiomas declarados en la familia.
- La cuantizacion NVFP4 requiere kernels especificos (vLLM 0.35.0 con soporte NVFP4); no es un archivo util en runtimes sin soporte como llama.cpp u Ollama, que deberian usar la variante GGUF publicada por el mismo autor.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no mitigado por la cuantizacion; conviene validar la salida en tareas de extraccion de datos o agentes que ejecuten herramientas.
- Sesgos: no se documentan en la informacion proporcionada; el modelo base Gemma 4 hereda los sesgos de sus datos de entrenamiento y no se han publicado evaluaciones de sesgo para esta cuantizacion.
- Licencia Apache 2.0 con las condiciones de la licencia de Gemma 4 de Google para el modelo base; es necesario revisar las restricciones de uso aceptable del upstream antes de uso comercial.
- El autor declara ser un proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; las marcas mencionadas pertenecen a sus titulares.
- El recuento de parametros del repositorio esta sin verificar segun la propia informacion; no se deben estimar requisitos de memoria a partir de el y si de los 8.509 GB de pesos.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Xylolabs/gemma-4-E4B-it-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Variante GGUF de Xylolabs: https://huggingface.co/Xylolabs/gemma-4-E4B-it-GGUF
- Variantes MLX de Xylolabs: https://huggingface.co/models?search=Xylolabs/gemma-4-E4B-it-MLX
- Variante Tenstorrent-Tensix: https://huggingface.co/Xylolabs/gemma-4-E4B-it-Tenstorrent-Tensix
- Repositorio de la herramienta de cuantizacion tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documento de benchmarks del autor: https://huggingface.co/Xylolabs/gemma-4-E4B-it-NVFP4/blob/main/BENCHMARKS.md
- Alternativa axteam NVFP4: https://huggingface.co/axteam/gemma-4-E4B-it-NVFP4
- Alternativa axteam NVFP4A16: https://huggingface.co/axteam/gemma-4-E4B-it-NVFP4A16
- Alternativa cosmicproc NVFP4: https://huggingface.co/cosmicproc/gemma-4-E4B-it-NVFP4
- Alternativa tss-deposium NVFP4: https://huggingface.co/tss-deposium/gemma-4-E4B-text-only-nvfp4
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion de Gemma: https://ai.google.dev/gemma/docs/core
- Informe tecnico de Gemma 4 (arXiv): https://arxiv.org/abs/2607.02770
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de Gemma en Google DeepMind: https://deepmind.google/models/gemma/
