# Xylolabs/NemoChonk-Nano-95B-A7B-Preview-MLX-4bit

## Resumen

NemoChonk-Nano-95B-A7B-Preview-MLX-4bit es una cuantizacion en 4 bits para MLX (Apple Silicon) del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, tambien denominado Mistral 5 Nano Preview en la documentacion upstream. Se trata de un modelo de mezcla de expertos (MoE) con 95,2B parametros totales y 6,7B activos, desarrollado por Mistral AI en preentrenamiento conjunto con NVIDIA a traves de la Nemotron Coalition. El repositorio de cuantizacion lo publica Xylolabs y esta pensado para ejecucion local en hardware Apple con Metal.

El modelo resuelve el problema de servir capacidades frontier con huella de GPU reducida: segun la model card, cabe en una unica H100 o H200 en FP8 y ofrece una ventana de contexto de 1M tokens, entrada multimodal (texto e imagen) y esfuerzo de razonamiento configurable (low, high, max). La cuantizacion de Xylolabs reduce el peso del repositorio a 56,62 GB (4,52 bits por peso) manteniendo los expertos enrutados en MXFP4 nativo, las proyecciones de texto no enrutadas en 8 bits afines calibrados y los pesos de vision en BF16.

Es relevante ahora porque combina un coste de inferencia bajo (6,7B parametros activos) con contexto de un millon de tokens y soporte de agentes, y porque la cuantizacion MLX permite probar el modelo en Mac con Apple Silicon. La licencia es la Mistral 5 Ecosystem Open-Weight License, que no es una licencia permisiva estandar y debe revisarse antes de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, familia mistral_large5; vision en BF16 |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | 4 bits MLX (MXFP4 para expertos enrutados, group_size=32; 8 bits afines calibrados para proyecciones de texto no enrutadas, group_size=64; vision en BF16) |
| Idiomas soportados | Aproximadamente 50 idiomas segun la model card upstream; lista concreta no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (license_name: mistral-5-ecosystem-open-weight-license) |
| Formato de pesos | safetensors (MLX), con tokenizer tekken.json; repositorio de 56,62 GB |
| Precisión de referencia upstream | MXFP4 (requiere 1x H100 o 1x H200 en FP8) |
| Tokenizer | n4-v6, vocabulario de aproximadamente 262k |
| Modalidades | Entrada de texto e imagen, salida de texto |
| Esfuerzo de razonamiento | Low / High / Max (por defecto High) |

## Arquitectura y entrenamiento

La arquitectura es una mezcla de expertos de la familia mistral_large5, con 95,2B parametros totales y 6,7B activos por token, lo que separa la capacidad total del coste de inferencia. La model card indica que Mistral 5 Nano Preview es el primer modelo preentrenado conjuntamente con NVIDIA mediante la Nemotron Coalition; no se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La innovacion destacable de esta cuantizacion concreta es el esquema mixto de precision: los expertos enrutados se mantienen bit-exactos en MXFP4 nativo (OCP MXFP4, group_size=32), las proyecciones de texto no enrutadas usan 8 bits afines calibrados (group_size=64) y los pesos de vision permanecen en BF16. Segun la model card, frente a la referencia nativa MXFP4 + BF16 la variante MLX-4bit obtiene una KL media de 0,00183 (WikiText-2 0,00170, chat Mistral v15 0,00126, texto retenido 0,00253) y un Top-1 del 98,41%, con 7/7 en la comprobacion de respuestas. Ademas, el repositorio incluye un cargador Metal independiente (mlx_mistral_large5.py) porque el soporte upstream de mistral_large5 en mlx-lm sigue pendiente.

## Capacidades

- Generacion de texto y razonamiento con esfuerzo configurable por peticion (low, high, max; por defecto high).
- Entrada multimodal: texto e imagen de entrada, salida de texto (pipeline image-text-to-text).
- Contexto de 1M tokens, adecuado para documentos largos y sesiones agenticas extendidas.
- Soporte multilingue en aproximadamente 50 idiomas segun la model card upstream.
- Capacidad de agentes y razonamiento multi-paso: la model card recomienda descomponer tareas en pasos explicitos y definir las herramientas que el modelo puede invocar, lo que implica soporte de tool calling.
- Modo de razonamiento ajustable para equilibrar latencia y precision.
- Generacion de codigo, resumen y traduccion citados entre los usos previstos.

## Casos de uso

- Atencion al cliente automatizada: con 1M tokens de contexto el modelo puede mantener conversaciones multi-turno largas con historial extenso y documentacion de producto adjunta, y el esfuerzo low reduce latencia en consultas simples.
- Copilotos de codigo en produccion: los 6,7B parametros activos mantienen bajo el coste por token en alto volumen, y el soporte de tool calling permite integrarlo en pipelines de CI/CD para generar parches, explicar errores o invocar herramientas de build.
- Analisis de documentos largos: informes, contratos o expedientes de cientos de miles de tokens caben en la ventana de 1M, con resumen y extraccion estructurada mediante few-shot.
- Flujos agenticos multi-paso: la combinacion de contexto largo, esfuerzo max y llamada a herramientas permite orquestar tareas descompuestas en pasos explicitos con estado persistente.
- Procesamiento de imagenes con texto asociado: capturas de pantalla, diagramas o documentos escaneados junto a preguntas en texto, gracias a la entrada image-text-to-text con pesos de vision en BF16.
- Traduccion y localizacion multilingue: aproximadamente 50 idiomas soportados, util para traduccion de soporte o contenido con control de formato mediante ejemplos few-shot.
- Evaluacion e investigacion local en Apple Silicon: la cuantizacion MLX permite ejecutar y experimentar con un modelo frontier en Mac con Metal sin depender de GPU NVIDIA.
- Clasificacion y extraccion a gran escala: el bajo numero de parametros activos hace viable procesar volumenes altos de peticiones con coste controlado.

## Benchmarks y rendimiento

La model card incluye resultados del Artificial Analysis Intelligence Index v5.0.2 para el modelo upstream (no especificos de la cuantizacion MLX):

| Benchmark | Mistral 5 Nano Preview (Max), 95,2B total / 6,7B activos | Inkling 2 Small, 594B total / 17B activos | Qwen4 35B A3B (xhigh), 35B total / 3B activos | Qwen3.8-Flash-Next, 125B total / 6B activos |
|---|---:|---:|---:|---:|
| Intelligence Index total | 35,7 | 30,7 | 24,7 | 28,2 |

Metricas de fidelidad de la cuantizacion MLX-4bit frente a la referencia MXFP4 + BF16 (160x512 tokens):

| Variante | Tamano | bpw | KL media | KL Wiki | KL chat | KL retenido | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX-4bit (MXFP4 + 8-bit) | 56,62 GB | 4,52 | 0,00183 | 0,00170 | 0,00126 | 0,00253 | 98,41% | 7/7 |

No se han publicado en la informacion disponible resultados de benchmarks clasicos como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- El repositorio pesa 56,62 GB en safetensors MLX 4-bit; la VRAM o memoria unificada necesaria para inferencia sera del orden de la huella del modelo mas el overhead de contexto, aunque no se proporciona una cifra oficial.
- Upstream (MXFP4/FP8) indica 1x H100 o 1x H200 como hardware requerido; esta cuantizacion esta pensada para Apple Silicon con Metal mediante MLX.
- No cabe en GPU consumer NVIDIA en el formato MLX; en Apple Silicon requiere un Mac con memoria unificada suficiente para alojar mas de 56 GB de pesos, lo que excluye configuraciones de 64 GB con margen escaso.
- Despliegue: MLX (con el cargador incluido mlx_mistral_large5.py, ya que mlx-lm aun no soporta mistral_large5); para el modelo upstream se usarian stacks de servidor GPU como vLLM o TGI, aunque no se detallan en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Intelligence Index v5.0.2 | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| Mistral 5 Nano Preview (NemoChonk Nano 95B A7B) | 95,2B | 6,7B | 1M | 35,7 (Max) | Mistral 5 Ecosystem Open-Weight License | Hugging Face (upstream y cuantizacion MLX) |
| Inkling 2 Small | 594B | 17B | no disponible | 30,7 | no disponible | no disponible |
| Qwen4 35B A3B | 35B | 3B | no disponible | 24,7 (xhigh) | no disponible | no disponible |
| Qwen3.8-Flash-Next | 125B | 6B | no disponible | 28,2 | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia Mistral 5 Ecosystem Open-Weight License no es una licencia permisiva estandar; deben revisarse sus condiciones (incluido el archivo LICENSE.md del repositorio) antes de cualquier uso comercial.
- La model card upstream advierte de que el modelo no esta disenado para diagnostico medico, asesoramiento legal ni otras decisiones de alto riesgo sin revision humana.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan tasas concretas en la informacion disponible.
- El soporte de mistral_large5 en mlx-lm esta pendiente, por lo que la ejecucion depende del cargador Metal incluido en el repositorio y puede requerir ajustes.
- La cuantizacion introduce una perdida pequena pero medible (KL media 0,00183, Top-1 98,41% frente a la referencia); en tareas sensibles conviene validar contra el modelo upstream.
- El tamano de 56,62 GB limita el despliegue a equipos con memoria unificada amplia en Apple Silicon; no es viable en Mac de gama media.
- No se dispone de lista concreta de sesgos ni de evaluaciones de seguridad en la informacion proporcionada.
- El repositorio tiene 0 descargas y 0 likes y fue creado en diciembre de 2026; es una publicacion reciente y de terceros (Xylolabs), no oficial de Mistral AI.

## Enlaces

- Repositorio de la cuantizacion: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-MLX-4bit
- Modelo base upstream: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Organizacion Mistral AI en Hugging Face: https://huggingface.co/mistralai
- Repositorio de Xylolabs referenciado en la model card: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados de la cuantizacion: BENCHMARKS.md dentro del repositorio de Hugging Face
- Licencia: LICENSE.md dentro del repositorio de Hugging Face
