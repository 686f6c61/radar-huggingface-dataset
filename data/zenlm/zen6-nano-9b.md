# zenlm/zen6-nano-9b

## Resumen

Zen 6 Nano 9B es un modelo multimodal de tipo image-text-to-text desarrollado por Zen LM (Hanzo AI, Inc., San Francisco) en colaboracion con Zoo Labs Foundation. Se distribuye en formato GGUF con una cuantizacion ternaria propietaria denominada PTQ1_0 a 1,75 bits por peso (bpw), lo que reduce el modelo de lenguaje a aproximadamente 2 GB en disco. El repositorio incluye ademas dos proyectores de vision (mmproj en BF16 y Q8_0) y un borrador especulativo DFlash2 en Q8_0.

El modelo esta orientado a cargas de trabajo agenticas: la model card destaca soporte de MCP (Model Context Protocol), tool calling y razonamiento multimodal. Su relevancia actual radica en la combinacion de un tamano reducido (los metadatos del Hub declaran 1.470.621.184 parametros de pesos completos, pese al "9B" del nombre) con cuantizacion extrema de 1,75 bpw, lo que permite desplegarlo en hardware de consumo con un coste de memoria muy bajo.

La licencia es Apache-2.0, lo que facilita el uso comercial, aunque la model card advierte de que la certificacion de formatos emparejados permanece sin verificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 1.470.621.184 (metadatos del Hub); el nombre comercial indica "9B" |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | PTQ1_0 (ternaria, 1,75 bpw) para el LM; Q8_0 y BF16 para proyectores de vision; Q8_0 para el drafter DFlash2; paquete MLX 4-bit separado |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (libreria gguf); paquete MLX 4-bit en repo separado |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de que se trata de un modelo multimodal de tipo image-text-to-text con un modelo de lenguaje principal y proyectores de vision separados. El LM almacena 202 de sus 427 tensores en formato PTQ1_0 (ternario) y los 225 restantes en FP32, una mezcla inusual que sugiere que solo parte de las capas se cuantiza de forma agresiva. El runtime debe soportar explicitamente PTQ1_0 para cargar el archivo principal.

El repositorio incluye un borrador especulativo DFlash2 en Q8_0 (1.574.234.112 bytes), lo que indica que el modelo esta disenado para decodificacion especulativa como tecnica de aceleracion de inferencia. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona un informe de evaluacion (`eval_report.json`) incluido en el repositorio, pero su contenido no esta disponible en la informacion proporcionada.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline image-text-to-text, tag conversational).
- Procesamiento de imagenes mediante proyectores de vision alternativos (mmproj BF16 y Q8_0).
- Tool calling y function calling, con etiqueta explicita en los tags del modelo.
- Soporte de MCP (Model Context Protocol) para integracion con herramientas externas.
- Capacidades agenticas y razonamiento multi-paso (tag agentic).
- Decodificacion especulativa mediante el drafter DFlash2 incluido.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Agentes de automatizacion con herramientas: el soporte de MCP y tool calling permite conectar el modelo a servidores de herramientas estandar y ejecutar flujos multi-paso en entornos de desarrollo.
- Asistentes de vision en el borde: con un LM de ~2 GB y un proyector de vision de ~0,6-0,9 GB, el modelo cabe en GPUs de consumo y puede desplegarse para descripcion de imagenes o extraccion de informacion de capturas.
- Pipelines de CI/CD con analisis de imagenes: el modelo puede revisar capturas de pantalla de fallos, diagramas o artefactos visuales dentro de un flujo automatizado gracias a su naturaleza image-text-to-text.
- Chat de soporte tecnico con contexto visual: conversaciones multi-turno donde el usuario adjunta imagenes (errores, interfaces) y el modelo responde con llamadas a herramientas para consultar sistemas.
- Prototipado rapido de agentes en local: la cuantizacion ternaria a 1,75 bpw permite ejecutar el modelo en portatiles o estaciones sin GPU dedicada de gran memoria, util para iterar sobre disenos de agentes antes de escalar.
- Evaluacion de tecnicas de cuantizacion extrema: el modelo sirve como banco de pruebas para medir la degradacion de calidad de PTQ1_0 frente a FP32 en tareas de razonamiento y vision.
- Despliegue en entornos con restricciones de memoria: aplicaciones embebidas o contenedores con limites estrictos de RAM/VRAM donde un modelo de 9B en FP16 seria inviable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card referencia un archivo `eval_report.json` en el repositorio, pero sus cifras no se incluyen en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: el LM PTQ1_0 ocupa 1.997.487.200 bytes (~2 GB); con el proyector de vision Q8_0 (~0,62 GB) el total ronda los 2,6 GB, mas overhead de contexto y KV cache. Con el proyector BF16 (~0,92 GB) el total sube a ~2,9 GB.
- El drafter DFlash2 Q8_0 anade 1.574.234.112 bytes (~1,57 GB) si se usa decodificacion especulativa.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, el modelo cabe en GPUs de consumo con 6-8 GB de VRAM (por ejemplo, RTX 3060, RTX 4060, RTX 4070) usando el LM PTQ1_0 y un proyector de vision.
- Cabe en consumer GPU: si, siempre que el runtime soporte PTQ1_0.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio) si implementan PTQ1_0; el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo API. Para el paquete MLX 4-bit existe un repositorio separado (`zenlm/zen6-nano-9b-mlx`) orientado a Apple Silicon.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. La comparativa se limita a caracteristicas objetivas conocidas:

| Modelo | Parametros | Contexto | Cuantizacion destacada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zen 6 Nano 9B | 1.470.621.184 (metadatos) | no disponible | PTQ1_0 ternaria 1,75 bpw + Q8_0/BF16 | Apache-2.0 | Hugging Face (GGUF y MLX) |
| Alternativas de ~1-9B multimodales | no disponible | no disponible | no disponible | no disponible | no disponible |

No se identifican en la informacion proporcionada modelos directamente comparables con cuantizacion ternaria PTQ1_0 y soporte MCP integrado.

## Limitaciones y advertencias

- La cuantizacion ternaria a 1,75 bpw implica una perdida de precision potencialmente significativa frente a FP16/BF16; no hay datos publicados de degradacion en benchmarks.
- El runtime debe soportar PTQ1_0 de forma explicita; muchos motores de inferencia (vLLM, TGI) pueden no reconocer este formato.
- La model card advierte de que "paired-format certification remains unverified", lo que introduce incertidumbre sobre la consistencia entre formatos.
- El nombre "9B" no coincide con los 1.470.621.184 parametros declarados en los metadatos del Hub; conviene verificar el tamano real antes de planificar recursos.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion medido.
- El informe de evaluacion (`eval_report.json`) esta incluido en el repositorio pero no se ha podido consultar su contenido en la informacion disponible.
- Licencia Apache-2.0 permite uso comercial, pero deben respetarse las atribuciones del archivo NOTICE.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zenlm/zen6-nano-9b
- Paquete MLX 4-bit: https://huggingface.co/zenlm/zen6-nano-9b-mlx
- Lista de checksums: https://huggingface.co/zenlm/zen6-nano-9b/raw/main/SHA256SUMS
- Licencia: https://huggingface.co/zenlm/zen6-nano-9b/raw/main/LICENSE
- Atribuciones: https://huggingface.co/zenlm/zen6-nano-9b/raw/main/NOTICE
- Sitio de Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
