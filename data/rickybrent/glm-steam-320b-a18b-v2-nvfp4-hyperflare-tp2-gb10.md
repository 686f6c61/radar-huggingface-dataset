# rickybrent/GLM-Steam-320B-A18B-v2-NVFP4-HYPERFLARE-TP2-gb10

## Resumen

GLM-Steam 320B A18B v2 en formato NVFP4 es un paquete de runtime Hyperflare preparado por el publicador `rickybrent` para servir el finetune TheDrummer GLM-Steam-320B-A18B-v2 sobre dos nodos DGX Spark (GB10 / SM121, 121 GiB de memoria unificada cada uno). No se trata de un modelo nuevo, sino de una conversión y validación de los pesos upstream a FP4 (NVFP4) empaquetados en el formato de payload v2 de Hyperflare, con paralelismo tensorial TP2 sobre RoCE ConnectX-7 y vision en MXFP8. El paquete incorpora decodificación especulativa MTP con hasta 5 borradores y una ventana de contexto de 1.048.576 tokens por petición.

El modelo subyacente es un Mixture of Experts de 320B de parámetros totales con 18B activos por token (de ahí la nomenclatura A18B), orientado a tareas de razonamiento, generación de código y comprensión de imagen y texto. La relevancia de este repositorio concreto es operativa: demuestra que un MoE de ese tamaño puede servirse en hardware de consumo profesional de gama alta (dos DGX Spark) con cuantización de 4 bits, manteniendo contexto de un millón de tokens y capacidades multimodales, algo que tradicionalmente requería clústeres de GPUs de datacenter.

El paquete ocupa 168,08 GiB en disco (180,48 GB) repartidos en 101 ficheros, con 92,00 GiB cargados por rango (84,1 GiB de pesos) y una caché KV de 2.831.872 tokens a la carga. Está pensado exclusivamente para el runtime Hyperflare v0.5.1 sobre hosts GB10, por lo que no es directamente utilizable en vLLM, llama.cpp ni Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) transformer, base GLM-5.3 / GLM-Steam; vision encoder MXFP8 |
| Parametros totales | 320B |
| Parametros activos | 18B |
| Longitud de contexto | 1.048.576 tokens por peticion |
| Tipos de cuantizacion | NVFP4 (FP4) para pesos; vision en MXFP8; donante FP32 para correcciones |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Payload format v2 (directorio `model.safetensors/`), contrato de modelo preparado 3; no GGUF ni safetensors estándar |
| Hardware objetivo | 2 × DGX Spark (GB10 / SM121, 121 GiB unificados), TP2, un rango por host |
| Interconexion | ConnectX-7 RoCE, 2 railes directos por peer, ABI 14 |
| Speculation | MTP, anchos [1..6], capacidad 128 tokens, 5 borradores |
| Vision | 4 slots de features, 4 imagenes, capacidades de patch 64..32768 |
| KV cache a la carga | 2.831.872 tokens, 11.062 paginas, 219 slots de snapshot, 19,1 GiB/rango |
| Carga por rango | 92,00 GiB (84,1 GiB de pesos) |
| Tamano del paquete | 168,08 GiB (180,48 GB), 101 ficheros |
| Concurrencia | 16 peticiones simultaneas, chunk de prefill de 8192 tokens |
| Runtime requerido | Hyperflare v0.5.1 (`1fbcc3c9`) + PR #668 para preparacion multi-host |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer con arquitectura Mixture of Experts de 320B parámetros totales y 18B activos por token, derivado de la familia GLM-5.3 y afinado por TheDrummer como GLM-Steam v2. La model card del paquete no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO; esa información no está disponible en la documentación proporcionada y correspondería a la model card del checkpoint upstream.

La innovación técnica de este repositorio es el empaquetado: los pesos se convierten a NVFP4 (4 bits de coma flotante con escalas por bloque), se combinan con un donante FP32 del checkpoint FP8 de TheDrummer para corregir capas sensibles (por ejemplo el `conv1d.weight` en F32 que habilita row-sharded prefill) y se compilan 7.513 kernels en 87 grafos CUDA con `--autotune-effort default`. El runtime aplica paralelismo tensorial TP2 con row-sharding activo tanto en prefill como en atención, decodificación especulativa MTP con verificación adaptativa (alpha 0,75) y hasta 5 borradores, y un encoder de visión en MXFP8 con 4 slots de features. El prefill se procesa en chunks de 8192 tokens y la caché KV se pagina en 11.062 páginas.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo thinking activado por defecto (`reasoning_effort: "high"`).
- Generación de código y matemáticas, heredadas del modelo base GLM-5.3 afinado.
- Comprensión de imagen y texto (pipeline `image-text-to-text`), con hasta 4 imágenes por petición y vision encoder MXFP8.
- Contexto largo de 1.048.576 tokens por petición, adecuado para documentos extensos, repositorios completos o conversaciones muy prolongadas.
- Decodificación especulativa MTP con 5 borradores y verificación adaptativa para reducir latencia en generación.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling y function calling: no confirmado explícitamente en la model card; el template Drummer y el servidor compatible con la API de OpenAI sugieren soporte, pero no se detalla.
- Modo thinking controlable mediante `reasoning_effort: "low"` o `thinking_token_budget: 1`; la plantilla abre etiquetas think de forma incondicional e ignora `enable_thinking: false`.
- Servicio concurrente de hasta 16 peticiones simultáneas.

## Casos de uso

- Análisis de repositorios completos: con 1.048.576 tokens de contexto, el modelo puede ingerir un monorepo entero o una base de código extensa en una sola petición y responder preguntas de arquitectura, dependencias o refactorizaciones sin trocear el contexto.
- Asistentes de documentación técnica con imágenes: la capacidad image-text-to-text permite procesar diagramas de arquitectura, capturas de pantalla de errores o esquemas junto al texto, generando explicaciones contextualizadas en una misma conversación.
- Procesamiento de contratos y expedientes legales: la ventana de un millón de tokens y el modo thinking de alta intensidad permiten resumir, comparar cláusulas y detectar contradicciones en corpus documentales largos, con la caché KV de 2,8M tokens facilitando sesiones prolongadas.
- Generación de código en pipelines internos: el modelo puede integrarse detrás de un endpoint compatible con la API de OpenAI (`http://FIRST_SPARK:8000/v1`) para autocompletado, revisión de PRs o generación de tests, aprovechando la decodificación especulativa para reducir latencia en respuestas cortas.
- Investigación y análisis de literatura científica: ingestión de múltiples papers con figuras en una sola petición para extraer metodologías, comparar resultados y generar síntesis, usando los 4 slots de imagen para figuras y tablas.
- Despliegue en laboratorios con hardware de gama alta: dos DGX Spark con 121 GiB cada una permiten servir un MoE de 320B en local sin depender de la nube, útil para entornos con requisitos de soberanía de datos o para experimentación con modelos de gran escala.
- Atención al cliente especializada multi-turno: la concurrencia de 16 peticiones y el contexto largo permiten mantener historiales de conversación extensos con documentación de producto adjunta, aunque el throughput medido limita este caso a volúmenes moderados.

## Benchmarks y rendimiento

La model card incluye informes de benchmark medidos sobre dos DGX Sparks con `flare@v0.5.1`, `--roce-ring`, concurrencia máxima 16 y MTP con 5 borradores. Los informes completos están enlazados en el repositorio (`bench/bench-gb10-tp2.json`, `bench/bench-gb10-tp2-default.json`, `bench/bench-gb10-tp2-concurrency.json`, `bench/bench-gb10-tp2-concurrency-default.json`), pero los valores numéricos de throughput y latencia no se reproducen en el texto de la model card proporcionado, por lo que no se presentan aquí.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los datos de rendimiento del paquete son exclusivamente de serving: 92,00 GiB cargados por rango, 19,1 GiB de KV por rango, 7.513 kernels compilados en 87 grafos CUDA, chunk de prefill de 8192 tokens y capacidad de 16 peticiones concurrentes.

## Requisitos de hardware

- VRAM/memoria: 92,00 GiB por rango (84,1 GiB de pesos + overhead), más 19,1 GiB de caché KV a la carga; el paquete completo ocupa 168,08 GiB en disco.
- GPU recomendadas: exclusivamente 2 × DGX Spark (GB10 / SM121) con 121 GiB de memoria unificada cada una, un rango por host, conectadas por ConnectX-7 RoCE con 2 raíles directos por peer.
- No cabe en GPUs de consumo convencionales (RTX 4090, 5090) ni en una única DGX Spark; requiere el par TP2.
- Opciones de despliegue: solo Hyperflare v0.5.1 (`flare run` o `flare orbit run`) con el agente `flare agent` instalado en ambos Sparks. No es compatible con vLLM, llama.cpp, Ollama ni TGI en el formato empaquetado.
- Latencia y throughput: los informes de benchmark están enlazados en el repositorio pero sus cifras no se detallan en la información proporcionada; no disponibles.
- Requiere aceptar la licencia del modelo y el publicador `rickybrent` en el primer uso.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Hardware | Formato |
|---|---|---|---|---|---|---|
| GLM-Steam 320B A18B v2 NVFP4 (este paquete) | 320B | 18B | 1.048.576 | MIT | 2 × DGX Spark, TP2 | Payload Hyperflare v2 |
| TheDrummer/GLM-Steam-320B-A18B-v2-FP8 | 320B | 18B | no disponible | no disponible | GPUs con soporte FP8 | safetensors FP8 |
| cgg507/GLM-Steam-320B-A18B-v2a-NVFP4 | 320B | 18B | no disponible | no disponible | no disponible | NVFP4 |

La comparativa se limita a los checkpoints upstream citados en la model card, ya que no se dispone de datos de rendimiento de alternativas de la misma categoría en la información proporcionada. La diferencia principal de este paquete frente a los upstream es el empaquetado para Hyperflare con TP2, la corrección F32 del `conv1d.weight` para row-sharded prefill y la inclusión de visión MXFP8 y MTP-5.

## Limitaciones y advertencias

- Dependencia estricta del runtime Hyperflare v0.5.1 y del hardware GB10; no es portable a otros stacks de inferencia ni a GPUs convencionales.
- La plantilla Drummer abre etiquetas think de forma incondicional e ignora `enable_thinking: false`; para limitar el razonamiento hay que usar `reasoning_effort: "low"` o `thinking_token_budget: 1`.
- El paquete no declara autoría del modelo, finetune, cuantización ni kernels; es un trabajo de empaquetado y validación sobre upstream, con créditos a TheDrummer, cgg507 y NVIDIA.
- Idiomas soportados no disponibles: no se puede confirmar cobertura multilingüe ni calidad por idioma.
- No hay benchmarks de calidad publicados en la información disponible; el riesgo de alucinación y los sesgos del modelo base no están documentados en esta model card.
- La licencia es MIT según las etiquetas, pero el primer uso exige aceptar la licencia del modelo y del publicador; conviene verificar las condiciones del checkpoint upstream antes de uso comercial.
- El contexto de un millón de tokens y la concurrencia de 16 peticiones están limitados por la caché KV de 2,8M tokens precargada; sesiones muy largas o muy concurrentes pueden agotar los slots de snapshot.
- El uso de `--roce-ring` activa una etiqueta experimental de relay por CPU; sin él, los dos raíles directos por peer siguen funcionando.
- La revisión `main` solo contiene metadatos e informes; los pesos compilados están en la revisión `gb10`, que Hyperflare selecciona automáticamente en hosts DGX Spark.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rickybrent/GLM-Steam-320B-A18B-v2-NVFP4-HYPERFLARE-TP2-gb10
- Modelo base FP8: https://huggingface.co/TheDrummer/GLM-Steam-320B-A18B-v2-FP8
- Modelo base NVFP4: https://huggingface.co/cgg507/GLM-Steam-320B-A18B-v2a-NVFP4
- Runtime Hyperflare: https://github.com/NVIDIA/hyperflare-inference
- Recetas Hyperflare: https://github.com/local-inference-lab/hyperflare-recipes
- Informe de benchmark TP2: https://huggingface.co/rickybrent/GLM-Steam-320B-A18B-v2-NVFP4-HYPERFLARE-TP2-gb10/blob/main/bench/bench-gb10-tp2.json
- Informe de benchmark TP2 default: https://huggingface.co/rickybrent/GLM-Steam-320B-A18B-v2-NVFP4-HYPERFLARE-TP2-gb10/blob/main/bench/bench-gb10-tp2-default.json
- Informe de concurrencia: https://huggingface.co/rickybrent/GLM-Steam-320B-A18B-v2-NVFP4-HYPERFLARE-TP2-gb10/blob/main/bench/bench-gb10-tp2-concurrency.json
- Informe de concurrencia default: https://huggingface.co/rickybrent/GLM-Steam-320B-A18B-v2-NVFP4-HYPERFLARE-TP2-gb10/blob/main/bench/bench-gb10-tp2-concurrency-default.json
