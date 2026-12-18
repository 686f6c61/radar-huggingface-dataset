# Xylolabs/NemoChonk-Nano-95B-A7B-Preview-MLX-3bit

## Resumen

NemoChonk-Nano-95B-A7B-Preview-MLX-3bit es una cuantizacion de 3 bits en formato MLX del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por Xylolabs. El modelo base es un transformer de arquitectura Mixture-of-Experts (MoE) desarrollado conjuntamente por Mistral AI y NVIDIA dentro de la Nemotron Coalition, con 95,2B de parametros totales y 6,7B activos por token. Esta orientado a cargas de trabajo de alto volumen que requieren capacidad frontier con un pie de GPU reducido.

La cuantizacion emplea 3 bits afines calibrados (group_size=64) para los expertos MoE enrutados, 8 bits afines para las proyecciones de texto no enrutadas y mantiene los pesos de vision en BF16, lo que reduce el tamano del repositorio a 48,16 GB (3,85 bits por peso) frente a la referencia MXFP4+BF16. El modelo soporta entrada multimodal texto e imagen, ventana de contexto de 1M de tokens y un esfuerzo de razonamiento configurable (low/high/max).

Es relevante porque permite ejecutar un modelo MoE de ~95B en Apple Silicon con memoria unificada, algo inviable con los pesos originales, y porque el repositorio incluye un loader Metal independiente (`mlx_mistral_large5.py`) ante la falta de soporte de `mistral_large5` en `mlx-lm`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | 3-bit affine (group_size=64) en expertos MoE enrutados; 8-bit affine (group_size=64) en proyecciones de texto no enrutadas; BF16 en pesos de vision |
| Idiomas soportados | Aproximadamente 50 idiomas (segun model card del modelo base) |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | MLX safetensors + `tekken.json` (tokenizer) |
| Tamano del repositorio | 48,2 GB (3,85 bits por peso) |
| Tokenizer | n4-v6, vocabulario de ~262k |
| Modalidades | Entrada texto e imagen, salida texto |
| Esfuerzo de razonamiento | Low / High / Max (por defecto: High) |

## Arquitectura y entrenamiento

El modelo base es un transformer Mixture-of-Experts con 95,2B de parametros totales y 6,7B activos, entrenado en precision MXFP4 y disenado para caber en una sola GPU H100 o H200 en FP8. La model card del modelo base indica que fue preentrenado conjuntamente por Mistral AI y NVIDIA a traves de la Nemotron Coalition, siendo el primer modelo resultante de esa colaboracion. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La cuantizacion de Xylolabs aplica una estrategia mixta: los expertos MoE enrutados se cuantizan a 3 bits afines con group_size=64, las proyecciones de texto no enrutadas se mantienen en 8 bits afines con group_size=64 y los pesos de vision permanecen en BF16. Segun la model card, frente a la referencia nativa MXFP4+BF16 se obtiene un KL medio de 0,03744 (WikiText-2: 0,03521; chat Mistral v15: 0,02527; texto held-out: 0,05182) con un top-1 del 92,66% y 7/7 en la comprobacion de respuestas. El repositorio incluye un loader Metal independiente (`mlx_mistral_large5.py`) porque el soporte upstream de `mistral_large5` en `mlx-lm` sigue pendiente.

## Capacidades

- Generacion de texto y razonamiento con esfuerzo configurable (low, high, max) por peticion.
- Entrada multimodal: texto e imagen, con salida de texto.
- Ventana de contexto de 1M de tokens para documentos largos y sesiones agenticas extendidas.
- Capacidades multilingues en aproximadamente 50 idiomas.
- Generacion de codigo y tareas de sintesis y transformacion de texto.
- Workflows agenticos de multiples pasos, segun las guias de prompting de la model card (descomposicion explicita de tareas y definicion de herramientas).
- Soporte de tool calling / function calling: no se detalla explicitamente en la informacion disponible, aunque la model card menciona definir las herramientas que el modelo puede invocar en flujos agenticos.
- Modo de razonamiento con etiquetas think, controlado mediante `reasoning_effort`.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a su ventana de 1M de tokens, manteniendo el historial completo de la interaccion sin truncar y con coste de inferencia bajo por los 6,7B de parametros activos.
- Copilotos de codigo en produccion: con 6,7B activos y esfuerzo de razonamiento ajustable, puede integrarse en pipelines de CI/CD o asistentes de IDE, usando effort low para autocompletado sensible a latencia y effort max para revision de codigo compleja.
- Procesamiento de documentos largos: resumen, extraccion y preguntas sobre contratos, informes o expedientes de cientos de miles de tokens aprovechando la ventana de 1M y la entrada de imagen para documentos escaneados.
- Traduccion multilingue: cobertura de aproximadamente 50 idiomas para localizacion de contenido y traduccion de soporte en produccion.
- Flujos agenticos de multiples pasos: descomposicion de tareas con herramientas definidas y sesiones extendidas que se benefician del contexto de 1M tokens y del modo de razonamiento max.
- Analisis de imagenes en produccion: la entrada texto+imagen permite clasificacion, descripcion y extraccion de informacion de capturas, diagramas o documentos, con los pesos de vision mantenidos en BF16 para preservar calidad.
- Investigacion y fine-tuning local: al ejecutarse en Apple Silicon con MLX, sirve como banco de pruebas para experimentos de ajuste fino y evaluacion sin depender de GPUs de datacenter.

## Benchmarks y rendimiento

La model card del modelo base incluye resultados del Artificial Analysis Intelligence Index v5.0.2:

| Benchmark | Mistral 5 Nano Preview (Max) 95,2B total / 6,7B activos | Inkling 2 Small 594B total / 17B activos | Qwen4 35B A3B (xhigh) 35B total / 3B activos | Qwen3.8-Flash-Next 125B total / 6B activos |
|---|---|---|---|---|
| Intelligence Index total | 35,7 | 30,7 | 24,7 | 28,2 |

La model card se corta tras la primera fila de la tabla, por lo que no hay mas resultados de benchmarks disponibles. Para la cuantizacion MLX-3bit, la model card de Xylolabs reporta metricas de fidelidad frente a la referencia MXFP4+BF16:

| Variante | Tamano | bpw | Mean KL | Wiki KL | Chat KL | Held KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX-3bit (3-bit + 8-bit) | 48,16 GB | 3,85 | 0,03744 | 0,03521 | 0,02527 | 0,05182 | 92,66% | 7/7 |

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 48,2 GB en disco; la inferencia en MLX requiere cargar los pesos cuantizados (48,16 GB) mas overhead de activaciones y KV cache, por lo que se recomienda al menos 64 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: el modelo base esta disenado para 1x H100 o 1x H200 en FP8; esta cuantizacion MLX esta pensada para Apple Silicon con Metal.
- Cabe en GPU consumer: si, en equipos Apple Silicon con 64 GB o mas de memoria unificada (Mac Studio, MacBook Pro M-series con 64/128 GB).
- Opciones de despliegue: MLX (loader incluido `mlx_mistral_large5.py`), con dependencias `mlx`, `mistral-common` y `huggingface-hub`. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Intelligence Index (AA v5.0.2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral 5 Nano Preview (base de esta cuantizacion) | 95,2B / 6,7B | 1M | 35,7 | Mistral 5 Ecosystem Open-Weight License | Hugging Face (mistralai) |
| Inkling 2 Small | 594B / 17B | no disponible | 30,7 | no disponible | no disponible |
| Qwen4 35B A3B (xhigh) | 35B / 3B | no disponible | 24,7 | no disponible | no disponible |
| Qwen3.8-Flash-Next | 125B / 6B | no disponible | 28,2 | no disponible | no disponible |

## Limitaciones y advertencias

- La model card del modelo base indica explicitamente que no esta disenado para diagnostico medico, asesoramiento legal ni otras decisiones de alto riesgo sin revision humana.
- Riesgo de alucinacion: no se documentan tasas especificas en la informacion disponible; como modelo generativo de proposito general, debe validarse en dominios sensibles.
- La cuantizacion a 3 bits introduce degradacion medible: KL medio de 0,03744 y top-1 del 92,66% frente a la referencia MXFP4+BF16; el KL en texto held-out (0,05182) es el mas alto de los corpus evaluados.
- La licencia mistral-5-ecosystem-open-weight-license es de tipo "other" con terminos propios; es necesario revisar `LICENSE.md` antes de uso comercial.
- El soporte upstream de `mistral_large5` en `mlx-lm` esta pendiente, por lo que la integracion depende del loader incluido en el repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica poca validacion comunitaria.
- El recuento de parametros del repositorio no esta verificado; no deben inferirse tamanos de pesos ni VRAM a partir de el.
- Idiomas: la lista exacta de los ~50 idiomas soportados no esta disponible en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-MLX-3bit
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Perfil de Mistral en Hugging Face: https://huggingface.co/mistralai
- Benchmarks de la cuantizacion: BENCHMARKS.md (referenciado en el repositorio, sin URL directa disponible)
- Licencia: LICENSE.md (referenciado en el repositorio, sin URL directa disponible)
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
