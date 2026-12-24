# Xylolabs/Qwen4-35B-A3B-Sushi-STQ-3bpw

## Resumen

Qwen4-35B-A3B-Sushi-STQ-3bpw es una cuantizacion de 3 bits por peso (3 bpw) del modelo Qwen4-35B-A3B de Qwen, realizada por Xylolabs mediante su metodo Sushi STQ (cuantizacion estocastica de bajo rango orientada a Apple Silicon). El paquete incluye el tronco de lenguaje, la torre de vision, un drafter MTP (multi-token prediction) y un ngram-00010, y esta pensado para ejecutarse en equipos con 24 GB o mas de memoria unificada en Apple Silicon.

El modelo base Qwen4-35B-A3B es un transformer hibrido MoE (mezcla de expertos) con atencion lineal combinada con atencion dispersa, una ventana de contexto nativa de 1.000.000 de tokens y embeddings n-gram que mejoran la calidad sin coste adicional de computo ni memoria. La cuantizacion reduce el peso en GPU a 14,919 GiB (frente a 18,671 GiB de la variante 4bpw), manteniendo una divergencia KL media de 0,072025 frente a BF16.

Es relevante porque permite desplegar un modelo MoE de 35B parametros totales con vision y contexto de un millon de tokens en hardware de consumo Apple Silicon, algo inviable con los pesos originales en BF16. La licencia es Apache 2.0 y el formato de pesos es safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE con atencion lineal + atencion dispersa y embeddings n-gram |
| Parametros totales | 35B (segun nombre del modelo base; no verificado) |
| Parametros activos | A3B (3B activos, segun nombre del modelo base; no verificado) |
| Longitud de contexto | 1.000.000 tokens (nativa, segun model card del base) |
| Tipos de cuantizacion | STQ 3 bpw (Sushi STQ, PAIR1/SPEC1) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (mas ngram-00000..00009 en safetensors) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura hibrida que combina atencion lineal con atencion dispersa, lo que reduce drasticamente la huella de cache KV y acelera la inferencia en secuencias largas, habilitando una ventana nativa de 1.000.000 de tokens. Ademas incorpora embeddings n-gram (en este paquete, ngram-00010 con los ngram-00000 a ngram-00009 obtenidos del repositorio upstream) que mejoran la calidad del modelo sin incrementar el computo ni la memoria del acelerador. Al ser un modelo MoE, solo una fraccion de los parametros (aproximadamente 3B) se activa por token.

La cuantizacion Sushi STQ 3bpw de Xylolabs convierte los pesos del tronco de lenguaje, la torre de vision y el drafter MTP a 3 bits por peso. El paquete resultante ocupa 14,919 GiB en pesos de GPU y 12,235 GB en shards enrutados, frente a 18,671 GiB y 16,263 GB respectivamente en la variante 4bpw. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Razonamiento y modo de pensamiento (etiquetas think), con niveles de esfuerzo que la model card del base describe como mas concisos y mejor separados.
- Generacion de codigo, incluyendo desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades de vision: el pipeline es image-text-to-text e incluye torre de vision.
- Capacidades agenticas de largo horizonte: la model card del base destaca mejoras en tareas de entrega sostenida y flujos de trabajo de conocimiento.
- Eficiencia de tokens: menos rondas de interaccion y pensamiento mas conciso por ronda.
- Contexto de hasta 1.000.000 de tokens para secuencias largas.
- Decodificacion especulativa mediante drafter MTP incluido en el paquete.

## Casos de uso

- Asistente de programacion local en Mac: con 14,919 GiB de pesos en GPU y un drafter MTP incluido, el modelo puede ejecutarse en Apple Silicon de 24 GB o mas para autocompletado y generacion de codigo en el editor, aprovechando el contexto de 1M tokens para indexar repositorios completos.
- Analisis de documentos largos con vision: el pipeline image-text-to-text y la ventana de 1M tokens permiten procesar contratos, informes o libros escaneados junto con texto extenso en una sola pasada.
- Agentes de largo horizonte en local: la arquitectura MoE con 3B activos y la eficiencia de tokens del base lo hacen adecuado para tareas multi-paso (investigacion, edicion de archivos, ejecucion de herramientas) en entornos sin conexion.
- Desarrollo frontend y 3D asistido: la model card del base menciona mejoras en codigo para entregables visuales y creativos, por lo que puede usarse como copiloto en pipelines de generacion de UI y scripts de modelado.
- Atencion al cliente automatizada: conversaciones multi-turno con contexto muy largo permiten mantener historial completo de cliente sin truncar, en despliegues self-hosted sobre Apple Silicon.
- Prototipado e investigacion con memoria limitada: la variante 3bpw esta explicitamente orientada a equipos con poca memoria; sirve para experimentar con el modelo base sin GPU de datacenter, aceptando una perdida de calidad medida (KL medio 0,072025).
- Procesamiento de imagenes y texto combinados en flujos de accesibilidad: descripcion de imagenes, extraccion de informacion de capturas y generacion de resumenes a partir de contenido visual y textual.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de la cuantizacion frente a BF16 (divergencia KL y acuerdo top-1), no benchmarks de tareas estandar como MMLU o HumanEval.

| Pack | GPU weights | Routed shards | Mean KL | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 |
|---|---:|---:|---:|---|---|---|
| Xylolabs 4bpw | 18,671 GiB | 16,263 GB | 0,044292 | 0,053673 / 90,27% | 0,025427 / 92,50% | 0,053775 / 88,80% |
| Xylolabs 3bpw | 14,919 GiB | 12,235 GB | 0,072025 | 0,089854 / 87,72% | 0,042563 / 90,48% | 0,083656 / 86,00% |
| Xylolabs 2.25bpw | 12,106 GiB | 9,215 GB | 0,130726 | 0,161252 / 83,91% | 0,084552 / 87,54% | 0,146374 / 80,66% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 14,919 GiB en pesos de GPU mas overhead de cache KV y runtime; el autor indica un objetivo de 24 GB o mas de memoria unificada en Apple Silicon.
- GPU recomendadas: Apple Silicon con 24 GB o mas de memoria unificada (serie M con configuracion de 24 GB+). No se indica soporte para GPU NVIDIA en esta cuantizacion.
- Cabe en GPU de consumo: si, en Apple Silicon de 24 GB o superior; no se documenta compatibilidad con RTX 4090 u otras GPU consumer NVIDIA para este paquete STQ.
- Opciones de despliegue: `sushi` (beamivalice/sushi, Qwen4 STQ PAIR1/SPEC1) con `sushi serve`; el modelo base es compatible con Hugging Face Transformers, vLLM, SGLang y TokenSpeed, pero esta cuantizacion STQ requiere el runtime sushi.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen4-35B-A3B-Sushi-STQ-3bpw | 35B totales / 3B activos (segun nombre) | 1.000.000 tokens | STQ 3 bpw, safetensors, 14,919 GiB GPU | apache-2.0 | Hugging Face (277 descargas) |
| Xylolabs/Qwen4-35B-A3B-Sushi-STQ-4bpw | 35B totales / 3B activos (segun nombre) | 1.000.000 tokens | STQ 4 bpw, safetensors, 18,671 GiB GPU | apache-2.0 | Hugging Face |
| Xylolabs/Qwen4-35B-A3B-Sushi-STQ-2.25bpw | 35B totales / 3B activos (segun nombre) | 1.000.000 tokens | STQ 2,25 bpw, safetensors, 12,106 GiB GPU | apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos (segun nombre) | 1.000.000 tokens | BF16, safetensors | apache-2.0 | Hugging Face, vLLM, SGLang, TokenSpeed |

No se dispone de comparativas frente a modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 3 bpw introduce perdida de calidad medible: KL medio de 0,072025 y acuerdo top-1 de 86,00% en held-out, inferior a la variante 4bpw (KL 0,044292, top-1 88,80%).
- El autor advierte que las variantes por debajo de 4,5 bpw estan pensadas para entornos con memoria limitada, no como reemplazo general del modelo en BF16.
- Requiere el runtime `sushi` en Apple Silicon; no es un paquete directamente desplegable en vLLM o SGLang sin conversion.
- Es necesario descargar manualmente los ngram-00000 a ngram-00009 del repositorio upstream y verificar su SHA-256; sin ellos el paquete esta incompleto.
- El alcance del recuento de parametros no esta verificado; los datos de 35B y 3B activos provienen del nombre del modelo base.
- Riesgo de alucinacion: no disponible en la informacion proporcionada.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible; no se puede garantizar cobertura multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen4-35B-A3B.
- El modelo base se distribuye en 33 shards; el procedimiento de descarga parcial descrito en la model card debe seguirse con cuidado para evitar archivos incompletos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Sushi-STQ-3bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio sushi: https://github.com/beamivalice/sushi
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/qwen4-35b-a3b-sushi-stq-3bpw/
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Variante 4bpw: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Sushi-STQ-4bpw
- Variante 2.25bpw: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Sushi-STQ-2.25bpw
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud: https://www.qwencloud.com
- Qwen4-35B-A3B en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
