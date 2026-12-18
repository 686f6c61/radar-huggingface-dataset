# Xylolabs/DeepSeek-V4.1-Flash-1214-MLX-4bit

## Resumen

DeepSeek-V4.1-Flash-1214-MLX-4bit es un checkpoint cuantizado en 4 bits del modelo DeepSeek-V4.1-Flash-1214 de DeepSeek AI, empaquetado por Xylolabs en formato oMLX (`omlx_deepseek_v41` v1) para su ejecución en Apple Silicon mediante la librería MLX. El modelo base es un transformer multimodal de tipo image-text-to-text con 129.060.546.354 parámetros totales según los metadatos del Hub, y esta variante reduce el peso del repositorio de 510,30 GB (upstream) a 432,03 GB repartidos en 48 shards.

La relevancia de este checkpoint radica en que ofrece una cuantización de 4 bits que mantiene los expertos enrutados del backbone, las proyecciones densas y los pesos MTP en precisión MXFP4/MXFP8 sin pérdida respecto al original, mientras que las tablas Engram usan cuantización afín de 4 bits con `group_size=32`. Según la evaluación del autor, la fidelidad frente al checkpoint upstream es alta: KL medio de 0,049695 y acuerdo top-1 del 92,72 % en tres conjuntos de evaluación.

Está pensado para desarrolladores que quieran desplegar el modelo en hardware Apple con MLX y soporte de MTP (multi-token prediction), con licencia MIT tanto en los pesos upstream como en el empaquetado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con expertos enrutados (MoE), capas Engram, hiperconexiones y pesos MTP; implementación `omlx_deepseek_v41` v1 |
| Parametros totales | 129.060.546.354 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits: MXFP4/MXFP8 sin pérdida en expertos enrutados, proyecciones densas y MTP; BF16 en `attn.wo_a`, visión y normas; 4-bit affine (`group_size=32`) en tablas Engram |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors en layout oMLX (48 shards, 432,03 GB); librería `mlx` |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 es una evolución de DeepSeek-V4.1-Flash y DeepSeek-V4.1-Flash-1017. La arquitectura combina un backbone transformer con expertos enrutados (MoE), capas Engram, un esquema de hiperconexiones y pesos de multi-token prediction (MTP). El checkpoint aquí descrito no es un entrenamiento nuevo, sino una cuantización del modelo base: los expertos enrutados, las proyecciones densas y los pesos MTP se conservan en la precisión MXFP4/MXFP8 original, mientras que las tablas Engram se cuantizan a 4 bits afines con `group_size=32`.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La model card menciona que la versión 1214 corrige limitaciones de versiones anteriores y que, frente a Flash-1017, mantiene una longitud de salida comparable pero usa llamadas a herramientas en paralelo para reducir los viajes de ida y vuelta y el tiempo total de finalización de tareas.

## Capacidades

- Generación de texto conversacional y multimodal image-text-to-text (pipeline declarado: `image-text-to-text`).
- Razonamiento y matemáticas de nivel investigación: el modelo base reporta 65,7 en THU-ResearchMath, un benchmark privado de 65 problemas de matemáticas de nivel investigación de la Universidad de Tsinghua.
- Agentes de código: evaluado con el harness de Claude Code en Terminal-Bench 4.1 (61,1), Terminal-Bench Science 0.1 (46,5) y SWE-sweep (13,1).
- Uso de ordenador y agentes de escritorio: 83,3 en OSWorld V2.1.
- Llamadas a herramientas en paralelo, que reducen el número de rondas de tool calling y el tiempo de espera end-to-end.
- Modo de razonamiento: la evaluación del checkpoint incluye 40 prompts greedy, de los cuales 7 son de razonamiento, lo que confirma soporte de respuestas con razonamiento explícito.
- Multi-token prediction (MTP) habilitado en tiempo de ejecución con oMLX.
- Capacidades multilingües: no disponible.

## Casos de uso

- Agentes de programación autónomos: el modelo puede integrarse en un harness tipo Claude Code para resolver tareas de terminal y parches de código, con resultados de 61,1 en Terminal-Bench 4.1 y 13,1 en SWE-sweep, y con llamadas a herramientas en paralelo que acortan el tiempo de finalización.
- Automatización de escritorio y agentes de ordenador: su puntuación de 83,3 en OSWorld V2.1 lo hace adecuado para tareas que requieren interactuar con interfaces gráficas y ejecutar acciones multi-paso sobre un entorno de escritorio.
- Asistencia a la investigación matemática: con 65,7 en THU-ResearchMath, puede emplearse como apoyo en la resolución y verificación de problemas matemáticos de nivel avanzado, siempre con revisión humana.
- Análisis de documentos e imágenes: al ser un modelo image-text-to-text, permite extraer información de capturas, diagramas y documentos escaneados dentro de flujos conversacionales.
- Despliegue local en Apple Silicon: el formato oMLX con MTP permite ejecutar el modelo en equipos Mac con memoria unificada suficiente, útil para prototipado y entornos con requisitos de privacidad donde no se quiere enviar datos a la nube.
- Evaluación de cuantizaciones y pipelines de inferencia: el checkpoint incluye métricas de fidelidad (KL, acuerdo top-1, perplejidad) frente al upstream, lo que lo convierte en una referencia práctica para comparar configuraciones de cuantización en MLX.
- Chat conversacional multi-turno: el pipeline declarado es conversacional; la evaluación en el split Chat muestra una perplejidad de 6,4191 frente a 6,4227 del upstream, lo que indica una degradación mínima en diálogo.

## Benchmarks y rendimiento

Fidelidad del checkpoint cuantizado frente al modelo upstream (medido en 2x NVIDIA H200, PyTorch 2.15.0+cu132, implementación de referencia de DeepSeek-V4.1; 8.176 tokens por split; 40 prompts greedy: 33 directos y 7 de razonamiento):

| Split | KL vs upstream | Acuerdo top-1 | Perplejidad | Perplejidad upstream |
|---|---:|---:|---:|---:|
| WikiText-2 | 0,065227 | 92,41 % | 3,1926 | 3,1291 |
| Chat | 0,032442 | 93,71 % | 6,4191 | 6,4227 |
| Held-out | 0,051416 | 92,04 % | 8,1653 | 8,1447 |
| **Media** | **0,049695** | **92,72 %** | - | - |

Verificación de respuestas greedy: 40/40.

Rendimiento del modelo base DeepSeek-V4.1-Flash-1214 frente a alternativas (según la model card del upstream):

| Benchmark | DS-V4.1-Flash-1214 | DS-V4.1-Flash-1017 | Minimax M4 | Kimi K3.1 Pro | GPT 6.2 Sol | Claude Opus 5.5 |
|---|---:|---:|---:|---:|---:|---:|
| Terminal-Bench 4.1 | 61,1 | 39,2 | 56,6 | 68,2 | 61,5 | 66,4 |
| Terminal-Bench Science 0.1 | 46,5 | 11,3 | 42,9 | 38,1 | 67,1 | 63,3 |
| SWE-sweep | 13,1 | 4,9 | 3,9 | 2,9 | 11,6 | 10,1 |
| OSWorld V2.1 | 83,3 | 74,9 | 80,0 | 79,6 | 75,5 | 87,2 |
| THU-ResearchMath | 65,7 | 42,7 | 44,3 | 53,9 | 86,2 | 81,3 |

Los benchmarks de agentes de código se evaluaron con el harness de Claude Code. THU-ResearchMath es un benchmark privado de la Universidad de Tsinghua con 65 problemas de matemáticas de nivel investigación.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el repositorio ocupa 432,03 GB en 48 shards (frente a 510,30 GB del upstream). En MLX la memoria se asigna desde la memoria unificada del equipo, por lo que se necesita un Mac con memoria unificada holgada por encima del tamaño de los pesos más el overhead de contexto y activaciones.
- GPU recomendadas: el formato es MLX, orientado a Apple Silicon (chips de la serie M). Para la evaluación de fidelidad el autor usó 2x NVIDIA H200, pero esa configuración corresponde a la implementación de referencia en PyTorch, no al runtime MLX.
- ¿Cabe en GPU de consumo? No se dispone de datos específicos; con 432 GB de pesos no cabe en GPUs de consumo convencionales.
- Opciones de despliegue: oMLX 0.8.6rc2+ (o HEAD con soporte `deepseek_v41` y MTP habilitado). No es compatible con `mlx-lm` estándar (carece de capas Engram) ni con `mlx-vlm` (layout de hiperconexión distinto). Existen otras variantes de Xylolabs en GGUF, NVFP4 y MLX-3bit para otros runtimes.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-MLX-4bit (este) | 129.060.546.354 | no disponible | MIT | oMLX safetensors 4-bit | Hugging Face, 498 descargas |
| DeepSeek-V4.1-Flash-1214 (upstream) | no disponible (checkpoint de 510,30 GB) | no disponible | MIT | PyTorch/safetensors | Hugging Face |
| DeepSeek-V4.1-Flash-1214-GGUF | no disponible | no disponible | MIT | GGUF | Hugging Face (Xylolabs) |
| DeepSeek-V4.1-Flash-1214-NVFP4 | no disponible | no disponible | MIT | NVFP4 | Hugging Face (Xylolabs) |
| DeepSeek-V4.1-Flash-1214-MLX-3bit | no disponible | no disponible | MIT | oMLX safetensors 3-bit | Hugging Face (Xylolabs) |

En benchmarks del modelo base, DeepSeek-V4.1-Flash-1214 se sitúa por delante de Minimax M4 en Terminal-Bench 4.1 (61,1 frente a 56,6), SWE-sweep (13,1 frente a 3,9) y OSWorld V2.1 (83,3 frente a 80,0), y por detrás de Kimi K3.1 Pro en Terminal-Bench 4.1 (68,2) y de los modelos propietarios en THU-ResearchMath.

## Limitaciones y advertencias

- El modelo base reconoce en su model card que todavía queda por detrás de los modelos propietarios líderes, pese a estar a la par de modelos open source varias veces mayores.
- Riesgo de alucinación: no se han publicado tasas específicas en la información disponible; como modelo generativo aplica la advertencia habitual y requiere verificación en tareas matemáticas y de código.
- Compatibilidad de runtime restringida: el layout oMLX no funciona con `mlx-lm` estándar ni con `mlx-vlm`; hay que usar oMLX 0.8.6rc2+ o HEAD.
- Requisitos de memoria muy elevados: 432,03 GB de pesos implican hardware Apple de gama alta con memoria unificada amplia; no es desplegable en equipos de consumo convencionales.
- Idiomas soportados no especificados en la información disponible; no se puede garantizar cobertura multilingüe concreta.
- La cuantización introduce degradación medible aunque pequeña: KL medio de 0,049695 y acuerdo top-1 del 92,72 % frente al upstream, con perplejidad ligeramente superior en WikiText-2 (3,1926 frente a 3,1291).
- Licencia MIT: permite uso comercial, pero conviene revisar los archivos `LICENSE` y `NOTICE` del repositorio, ya que el empaquetado cuantizado tiene copyright de Jiyong Youn (hletrd) y Xylolabs Inc. además de los pesos upstream.
- Longitud de contexto no disponible: no se puede asumir una ventana concreta para casos de uso con documentos largos sin consultar el repositorio upstream.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-MLX-4bit
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Versión anterior del base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- DeepSeek-V4.1-Flash: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Variante GGUF: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-GGUF
- Variante NVFP4: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-NVFP4
- Variante MLX-3bit: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-MLX-3bit
- Repositorio de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Organización DeepSeek AI en Hugging Face: https://huggingface.co/deepseek-ai
- Web de DeepSeek: https://www.deepseek.com/
- Chat de DeepSeek: https://chat.deepseek.com/
- Twitter de DeepSeek AI: https://twitter.com/deepseek_ai
