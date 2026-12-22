# Xylolabs/NemoChonk-Nano-95B-A7B-Preview-MLX-4bit

## Resumen

NemoChonk-Nano-95B-A7B-Preview-MLX-4bit es una cuantizacion en 4 bits para MLX del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por Xylolabs. El modelo base es un MoE multimodal (entrada de texto e imagen, salida de texto) desarrollado por Mistral AI en colaboracion con NVIDIA dentro de la Nemotron Coalition, con 95,2B parametros totales y 6,7B activos por token. Esta version cuantizada conserva los expertos enrutados en MXFP4 nativo (group_size=32), aplica cuantizacion afin de 8 bits calibrada (group_size=64) a las proyecciones de texto no enrutadas y mantiene los pesos de vision en BF16.

El interes de esta ficha reside en que ofrece el modelo base en un formato ejecutable sobre Apple Silicon mediante MLX, con un cargador Metal propio (`mlx_mistral_large5.py`) porque el soporte upstream de `mistral_large5` en `mlx-lm` aun estaba pendiente en el momento de la publicacion. El modelo base destaca por su ventana de contexto de 1M tokens, su esfuerzo de razonamiento configurable (low/high/max) y un tamano de pesos cuantizados de 56,62 GB, lo que permite ejecutarlo en equipos con memoria unificada amplia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (familia mistral_large5) |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | MXFP4 en expertos enrutados (group_size=32), 8-bit affine calibrado en proyecciones de texto no enrutadas (group_size=64), BF16 en vision; 4,52 bpw efectivos |
| Idiomas soportados | Aproximadamente 50 (segun la model card del modelo base); lista concreta no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | safetensors para MLX (56,62 GB; repo de 56,7 GB), tokenizador tekken.json |
| Tokenizador | n4-v6, vocabulario de ~262k tokens |
| Modalidades | Texto e imagen como entrada, texto como salida |
| Esfuerzo de razonamiento | Low / High / Max (por defecto High) |
| Libreria | mlx |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts multimodal de la familia `mistral_large5`, con 95,2B parametros totales y 6,7B activos, entrenado conjuntamente por Mistral AI y NVIDIA en el marco de la Nemotron Coalition. La model card del modelo base no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada.

La innovacion principal de esta publicacion es la estrategia de cuantizacion mixta: los expertos enrutados se mantienen bit-exactos en OCP MXFP4 nativo con group_size=32, las proyecciones de texto no enrutadas se cuantizan a 8 bits con calibracion y group_size=64, y los pesos de vision permanecen en BF16. El resultado son 4,52 bits por peso y un tamano de 56,62 GB. La model card reporta una divergencia KL media de 0,00183 frente a la referencia MXFP4 + BF16, con un 98,41% de acuerdo top-1 y 7/7 en comprobaciones de respuesta. El modelo base soporta esfuerzo de razonamiento ajustable por peticion (low, high, max) y decodificacion con tokenizador Tekken de ~262k entradas.

## Capacidades

- Generacion de texto y razonamiento con esfuerzo configurable (low, high, max) por peticion.
- Entrada multimodal: texto e imagen, con salida de texto.
- Ventana de contexto de 1M tokens para documentos largos y sesiones agenticas extensas.
- Capacidades multilingues en aproximadamente 50 idiomas segun la model card del modelo base.
- Flujos agenticos y razonamiento multi-paso, con recomendacion explicita de descomponer tareas y definir herramientas.
- Generacion de codigo y resumen/ Traduccion como usos previstos por el autor del modelo base.
- Soporte de tool calling / function calling: no se detalla explicitamente en la informacion disponible, aunque la model card menciona definir las herramientas que el modelo puede invocar en flujos agenticos.
- No se mencionan capacidades de audio ni modo thinking con etiquetas explicitas en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: conversaciones multi-turno con historial extenso gracias a la ventana de 1M tokens, ajustando el esfuerzo de razonamiento a low en consultas simples para reducir latencia.
- Analisis de documentos largos: resumen y extraccion de informacion de contratos, informes o expedientes que superan ampliamente el contexto de modelos de 128k tokens.
- Generacion de codigo en produccion: asistencia de programacion y revision en pipelines de CI/CD, con esfuerzo de razonamiento high o max en tareas complejas y low en autocompletado.
- Copilotos multimodales: interpretacion de capturas de pantalla, diagramas o imagenes junto a texto, aprovechando la entrada image-text-to-text.
- Traduccion y localizacion: cobertura de aproximadamente 50 idiomas segun la model card del modelo base, con coste de inferencia reducido por los 6,7B parametros activos.
- Flujos agenticos de varios pasos: descomposicion de tareas y llamada a herramientas con sesiones largas, donde el contexto de 1M tokens evita perder estado intermedio.
- Investigacion y ajuste fino local: ejecucion en Apple Silicon mediante MLX para experimentacion y fine-tuning sobre un modelo de clase frontera.

## Benchmarks y rendimiento

La model card de esta cuantizacion incluye una tabla de calidad frente a la referencia nativa MXFP4 + BF16 (WikiText-2, Mistral v15 chat y texto reservado, 160x512 tokens):

| Variante | Tamano | bpw | Mean KL | Wiki KL | Chat KL | Held KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX-4bit (MXFP4 + 8-bit) | 56,62 GB | 4,52 | 0,00183 | 0,00170 | 0,00126 | 0,00253 | 98,41% | 7/7 |

La model card del modelo base menciona una seccion de benchmarks ("Artificial Analysis Intelligence I...") que aparece truncada en la informacion proporcionada, por lo que no se dispone de resultados de MMLU, HumanEval, GSM8K u otros. No se han publicado resultados de benchmarks completos en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 56,62 GB de pesos en 4 bits; con overhead de ejecucion se recomienda al menos 64 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: el modelo base requiere 1x H100 o 1x H200 en FP8 segun la model card; esta variante MLX esta pensada para Apple Silicon con Metal.
- Cabe en GPU consumer: si, en equipos Apple Silicon con 64 GB o mas de memoria unificada (por ejemplo, Mac Studio M2/M3 Ultra); no cabe en GPUs consumer de 24 GB.
- Opciones de despliegue: MLX con el cargador incluido `mlx_mistral_large5.py` (soporte upstream de `mistral_large5` en `mlx-lm` pendiente en el momento de la publicacion); no se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada; la model card del modelo base afirma que iguala el rendimiento de otros modelos frontera open source, pero no se incluyen cifras ni nombres concretos. Comparativa: no disponible.

## Limitaciones y advertencias

- La model card del modelo base indica que no esta disenado para diagnostico medico, asesoramiento legal ni decisiones de alto riesgo sin revision humana.
- Riesgo de alucinacion: no se documenta explicitamente; como todo modelo generativo, requiere verificacion en produccion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas: la model card del modelo base indica aproximadamente 50 idiomas, pero no se detalla la lista ni la calidad por idioma.
- Licencia: Mistral 5 Ecosystem Open-Weight License (etiqueta `license: other`), con restricciones especificas en LICENSE.md; revisar antes de uso comercial.
- Soporte upstream de `mistral_large5` en `mlx-lm` pendiente: esta variante depende de un cargador Metal propio incluido en el repositorio.
- El alcance del recuento de parametros no esta verificado; no inferir tamano de pesos ni VRAM a partir de el.
- La cuantizacion introduce una divergencia medible frente a la referencia (Mean KL 0,00183, Top-1 98,41%), aceptable pero no nula.
- La model card del modelo base esta truncada en la informacion disponible, lo que limita la evaluacion de benchmarks.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-MLX-4bit
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- BENCHMARKS.md del repositorio: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-MLX-4bit/blob/main/BENCHMARKS.md
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Perfil de Mistral en Hugging Face: https://huggingface.co/mistralai
