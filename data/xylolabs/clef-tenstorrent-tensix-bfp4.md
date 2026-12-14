# Xylolabs/clef-Tenstorrent-Tensix-BFP4

## Resumen

Clef para Tenstorrent Tensix es una versión cuantizada del modelo Cloudflare/clef, un modelo de decisión y clasificación de texto orientado a responder preguntas estructuradas sobre un estado (por ejemplo, un JSON con datos de facturación) mediante un esquema conjunto de preguntas con opciones cerradas. La publicación corre a cargo de Xylolabs, que adapta los pesos originales para su ejecución en NPUs de Tenstorrent (arquitecturas Wormhole y Blackhole) usando el formato de bloque flotante propietario de TT-NN (bfloat4_b y bfloat8_b).

El interés de esta ficha no reside en un nuevo modelo de propósito general, sino en el proceso de cuantización: se aplica bfloat4_b a las proyecciones MLP y bfloat8_b a la atención y a las capas DeltaNet, manteniendo el resto en bf16. El resultado es un paquete de 23,59 GB (frente a los 55,0 GB del repositorio completo) con una divergencia media de KL de 0,0094 respecto a BF16 en un conjunto de 44 registros y 55 preguntas.

El modelo base emplea una arquitectura híbrida con atención y capas DeltaNet, y está pensado para cargas de clasificación y toma de decisiones con contexto de hasta 16.384 tokens. Esta versión es relevante para quienes despliegan inferencia en hardware Tenstorrent y necesitan un modelo de decisión compacto sin renunciar a la fidelidad numérica del original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención y capas DeltaNet (según nombres de capas del repo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 16.384 tokens (los registros de evaluación llegan a esa longitud) |
| Tipos de cuantizacion | bfloat4_b (MLP), bfloat8_b (atención y DeltaNet), bf16 (resto); empaquetado BFP4 y opción BFP8 |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con índice de pesos y metadatos quant4.json) |

## Arquitectura y entrenamiento

El modelo base Cloudflare/clef es un modelo de decisión y clasificación de texto que recibe un registro estructurado (un estado y un conjunto de preguntas con opciones) y devuelve logits por pregunta sobre las opciones permitidas. La model card de esta versión cuantizada no detalla el proceso de entrenamiento del modelo original (número de tokens, composición del dataset, RLHF/DPO); esa información no está disponible en la documentación proporcionada.

La innovación técnica de esta publicación es la cuantización para Tensix: las proyecciones MLP se almacenan en bfloat4_b, mientras que atención y DeltaNet usan bfloat8_b, y el resto de pesos permanece en bf16. El paquete incluye scripts `pack_tensix.py` y `verify_grid.py` (de tensix-bfp-gptq v0.1.0) para empaquetar y verificar los valores en el dispositivo, además de utilidades para cargar el modelo en CUDA con Transformers 5.23.0. La evaluación de fidelidad se hace con divergencia KL media sobre las distribuciones de opciones permitidas en 44 registros, 55 preguntas y 40 preguntas etiquetadas, con longitudes de 152 a 16.384 tokens.

## Capacidades

- Clasificación de texto y toma de decisiones sobre esquemas estructurados: responde preguntas de tipo elección (`choice`) y de sí/no (`noul`) sobre un estado dado.
- Generación de distribuciones de probabilidad por opción, útil para umbrales de confianza y abstención.
- Manejo de contexto largo: registros de hasta 16.384 tokens.
- Soporte multilingüe limitado a inglés y coreano.
- Ejecución en NPUs Tenstorrent Tensix (Wormhole, Blackhole) mediante TT-NN, además de inferencia en CUDA con PyTorch.
- No se documentan capacidades de tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Clasificación de documentos financieros: dado un estado con datos de factura (proveedor, importe, moneda, estado), el modelo responde preguntas cerradas como el estado de la factura o si el importe supera un umbral, gracias a su formato de preguntas con opciones.
- Enrutamiento de tickets de soporte: se codifica el ticket como estado y se formulan preguntas de elección para asignar categoría y prioridad, aprovechando la salida probabilística para decidir cuándo escalar a un humano.
- Validación de formularios y extracción estructurada: comprobar si campos obligatorios están presentes o si los valores cumplen criterios, con contexto suficiente para formularios largos de hasta 16.384 tokens.
- Moderación y etiquetado por reglas: plantear preguntas de sí/no sobre el contenido para aplicar políticas de forma auditable, con probabilidades por opción en lugar de texto libre.
- Despliegue en hardware Tenstorrent: inferencia en NPUs Wormhole o Blackhole usando los pesos BFP4/BFP8 empaquetados con TT-NN, reduciendo el espacio en DRAM frente a bf16.
- Evaluación de fidelidad de cuantización: usar los scripts de verificación para comparar el comportamiento BFP4 con BF16 en pipelines de CI antes de promover un modelo a producción.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Divergencia KL media a BF16 (BFP4) | 0,0093908380 |
| Registros evaluados | 44 |
| Preguntas evaluadas | 55 |
| Preguntas etiquetadas | 40 |
| Rango de longitud de contexto evaluado | 152 a 16.384 tokens |
| Tamano empaquetado BFP4 | 23,59 GB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable; el paquete BFP4 ocupa 23,59 GB empaquetado, por lo que la inferencia en CUDA requiere al menos esa cantidad más overhead.
- GPU recomendadas: no especificadas; el ejemplo de la model card usa CUDA con PyTorch, lo que sugiere GPUs de datacenter (A100, H100) por el tamaño del modelo.
- Cabe en GPU de consumo: no disponible; 23,59 GB excede la VRAM de la mayoría de GPUs consumer de 24 GB una vez añadido el overhead.
- Opciones de despliegue: Transformers 5.23.0 con PyTorch/CUDA; TT-NN para NPUs Tenstorrent Tensix (Wormhole, Blackhole); scripts `pack_tensix.py` y `verify_grid.py`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/clef-Tenstorrent-Tensix-BFP4 | no disponible | 16.384 tokens | safetensors BFP4/BFP8 | Apache 2.0 | Hugging Face |
| Cloudflare/clef (base) | no disponible | no disponible | safetensors bf16 | Apache 2.0 | Hugging Face |
| Alternativas de clasificación de texto de propósito general | no disponible | no disponible | varios | varias | no disponible |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce una divergencia media de KL de 0,0094 frente a BF16; en dominios sensibles conviene validar con el conjunto propio antes de producción.
- Idiomas limitados a inglés y coreano; el rendimiento en castellano no está documentado.
- El modelo está diseñado para preguntas con opciones cerradas sobre un estado estructurado, no para generación de texto libre ni razonamiento abierto.
- Riesgo de alucinación no evaluado en la información disponible; la salida probabilística por opción permite aplicar umbrales de confianza.
- Sesgos conocidos: no documentados.
- Requiere Transformers 5.23.0 y código personalizado (`joint_schema_model`), lo que añade complejidad de integración.
- El uso comercial está permitido por Apache 2.0, pero deben conservarse los avisos de licencia y el NOTICE de cambios.
- La ejecución en Tensix requiere hardware Tenstorrent y TT-NN; no es un despliegue estándar en GPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/clef-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Cloudflare/clef
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Herramientas v0.1.0: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0/tools
- BENCHMARKS.md: https://huggingface.co/Xylolabs/clef-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
