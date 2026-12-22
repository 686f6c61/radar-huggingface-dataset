# sparkarena/Muse-Glimmer-1.5-30B-NVFP4-DFlash2-Vision-1M-FLARE

## Resumen

Muse-Glimmer-1.5-30B-NVFP4-DFlash2-Vision-1M-FLARE es un paquete de despliegue y exportación creado por sparkarena para servir el checkpoint cuantizado en NVFP4 de Muse Glimmer 1.5 30B (modelo base meta-models/Muse-Glimmer-1.5-30B) sobre GPUs GB10, es decir, en plataformas NVIDIA DGX Spark. No es un modelo entrenado desde cero, sino una exportación optimizada con cuantización NVFP4, decodificación especulativa DFlash2 y soporte de visión de hasta 1.048.576 tokens de contexto por petición (texto, tokens visuales y salida combinados).

El objetivo es ejecutar un modelo multimodal de 30.000 millones de parámetros en hardware de escritorio con memoria unificada, usando tensor parallelism TP1 (un solo Spark) o TP2 (dos Sparks conectados por RoCE). El repositorio ocupa 45,1 GB e incluye 172 ficheros de núcleo, manifiestos de checksums y un perfil de firma pública para verificar la integridad del despliegue.

Su relevancia actual radica en que demuestra un flujo completo de cuantización NVFP4 junto con decodificación especulativa y visión de contexto largo sobre silicio GB10, con pruebas de calificación sobre 73 tests de imagen y API ejecutados con Flare 0.7.8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la información proporcionada (modelo base multimodal image-text-to-text; el export usa decodificación especulativa DFlash2) |
| Parametros totales | 30B (según el nombre del modelo base Muse-Glimmer-1.5-30B) |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | 1.048.576 tokens por petición (texto + tokens visuales + salida) |
| Tipos de cuantizacion | NVFP4 (formato de punto flotante de 4 bits de NVIDIA) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 45,1 GB; 172 ficheros de núcleo) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base ni sobre su proceso de entrenamiento (número de tokens, composición del dataset, RLHF/DPO) en la documentación proporcionada. Lo que sí se detalla es la capa de inferencia añadida por este export: cuantización NVFP4 del checkpoint original, decodificación especulativa DFlash2 con 15 tokens de borrador por paso, y un pipeline de visión con ventana de características reutilizable de 16.384 tokens por petición de imagen, donde una sola imagen puede aportar hasta 4.096 tokens visuales.

El despliegue usa chunks de prefill de 8.192 tokens para acomodar las imágenes más grandes, 4 slots de imagen que permiten 4 peticiones activas simultáneas, y admite más de cuatro imágenes dentro de una misma petición. El export fija el límite de 1.048.576 tokens por petición. El preprocesamiento de imagen difiere del procesador original de Muse: Flare emplea redimensionado bicúbico y una política de rejilla distinta, lo que altera los valores de píxel y el recuento de tokens visuales (en una imagen de prueba de 91 × 37 redimensionada a 84 × 28, 6.653 de 7.056 valores de canal RGB difirieron, con una diferencia máxima de 16 sobre 255).

## Capacidades

- Generación de texto e inferencia multimodal image-text-to-text: acepta texto e imágenes y devuelve texto.
- Contexto largo de hasta 1.048.576 tokens por petición, incluyendo tokens visuales y salida.
- Procesamiento de múltiples imágenes por petición (más de cuatro imágenes en una misma petición) y hasta cuatro peticiones concurrentes con imagen.
- Tool calling y function calling: la versión Flare 0.7.8 corrige el tool calling cuando el razonamiento está desactivado; las peticiones Anthropic pueden usar herramientas automáticas, obligatorias o con nombre y devolver resultados sin exponer bloques de razonamiento.
- Soporte de API compatible con OpenAI y Anthropic.
- Salida estructurada (structured output), verificado en las pruebas de calificación.
- Cancelación de stream y gestión de historiales con más de 20.000 tokens visuales.
- OCR y ordenación de imágenes, cubiertos por los tests de calificación.
- Decodificación especulativa DFlash2 con 15 tokens de borrador.
- Reutilización de imágenes preparadas en disco tras reinicio limpio, sin necesidad de decodificarlas o prepararlas de nuevo.

## Casos de uso

- Procesamiento documental y OCR a escala: el modelo acepta imágenes y texto con hasta 4.096 tokens visuales por imagen y 1.048.576 tokens de contexto total, lo que permite alimentar lotes de páginas escaneadas en una sola petición y extraer texto estructurado mediante salida estructurada.
- Asistentes multimodales de contexto largo: con 1M de tokens de ventana, se pueden mantener conversaciones multi-turno que acumulan historiales extensos con imágenes intercaladas (el export está probado con historiales de más de 20.000 tokens visuales).
- Agentes con tool calling sobre API Anthropic u OpenAI: el soporte de herramientas automáticas, obligatorias y con nombre, junto con la corrección del tool calling con razonamiento desactivado, permite integrar el modelo en flujos de agentes que invocan funciones externas.
- Despliegue en clúster de dos DGX Spark (TP2): para equipos que necesitan mayor capacidad de cómputo o memoria, el export incluye una configuración TP2 con tensor parallelism sobre RoCE, manteniendo 4 peticiones activas y 8.192 tokens de chunk de prefill.
- Inferencia local en un solo DGX Spark (TP1): la configuración TP1 permite servir el modelo de 30B en NVFP4 en una única máquina GB10 con 4 peticiones concurrentes, útil para prototipado y desarrollo sin infraestructura de centro de datos.
- Evaluación y benchmarking de pipelines de visión: al incluir un manifiesto de checksums de 172 ficheros y un perfil de firma pública, el repositorio sirve para reproducir despliegues verificables en entornos de investigación.
- Generación de código y razonamiento con modo thinking: el export mantiene el comportamiento de razonamiento por defecto y permite desactivarlo, con tool calling operativo en ambos modos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las pruebas no ejercitaron un prompt de longitud completa ni midieron la precisión en BF16 ni la calidad visual global. Los únicos datos de calificación disponibles son cualitativos: 73 tests de imagen y API superados en Flare 0.7.8, tanto en los exports fuente como en el candidato firmado descargado del Hub, cubriendo OCR, ordenación de imágenes, historiales de más de 20.000 tokens visuales, peticiones concurrentes, cancelación de stream, salida estructurada y tool calls vía API OpenAI y Anthropic.

## Requisitos de hardware

- GPU objetivo: NVIDIA GB10 (DGX Spark). El export está diseñado específicamente para esta plataforma.
- Configuración TP1: un solo DGX Spark, 4 peticiones activas, chunk de prefill de 8.192 tokens, 4 slots de imagen, 15 tokens de borrador.
- Configuración TP2: dos DGX Spark conectados por RoCE, con los mismos parámetros de concurrencia y prefill.
- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 45,1 GB en disco y los pesos están en NVFP4, por lo que la huella en memoria es coherente con un modelo de 30B cuantizado a 4 bits, pero no se publica una cifra de VRAM.
- Cabe en GPU consumer: no disponible; el export está orientado a GB10 y no se menciona compatibilidad con RTX 4090 u otras GPUs consumer.
- Opciones de despliegue: Flare 0.7.8 (build oficial Linux ARM64) y el gestor sparkrun (sparkrun.dev, parte de Spark Arena) con las recetas `@official/muse-glimmer-1.5-30b-nvfp4-tp1-flare` y `@official/muse-glimmer-1.5-30b-nvfp4-tp2-flare`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La decodificación especulativa DFlash2 con 15 tokens de borrador está habilitada, pero no se publican cifras de rendimiento.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de alternativas comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa. A modo de referencia estructural, el export se posiciona frente a otras distribuciones del mismo modelo base:

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-NVFP4-DFlash2-Vision-1M-FLARE (este) | 30B | 1.048.576 | NVFP4 | Apache 2.0 | GB10 (DGX Spark), TP1/TP2 |
| Muse-Glimmer-1.5-30B-NVFP4 (checkpoint base citado) | 30B | No disponible | NVFP4 | Apache 2.0 | No disponible |
| Muse-Glimmer-1.5-30B-NVFP4-assistant (borrador DFlash2) | No disponible | No disponible | NVFP4 | Apache 2.0 | No disponible |

## Limitaciones y advertencias

- El preprocesamiento de imagen de Flare difiere del procesador original de Muse (redimensionado bicúbico y política de rejilla distinta), lo que cambia valores de píxel y el número de tokens visuales; las aplicaciones que dependen del preprocesamiento exacto de Muse deben evaluar imágenes representativas antes de migrar.
- No se ha medido la precisión en BF16 ni la calidad visual global del export; las pruebas de calificación son funcionales, no de calidad.
- No se ejercitó un prompt de longitud completa de 1.048.576 tokens, por lo que el comportamiento en el límite de contexto no está validado empíricamente.
- Flare 0.7.7 solo pasó inspección de firma y metadatos; la generación con 0.7.7 no se probó para esta release.
- El modelo está orientado exclusivamente a GB10; no se documenta soporte para otras GPUs ni para frameworks de inferencia alternativos.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgos de alucinación del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero existe una política de uso adicional (USAGE_POLICY.md) que debe revisarse antes de desplegar en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopción aún no contrastada por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sparkarena/Muse-Glimmer-1.5-30B-NVFP4-DFlash2-Vision-1M-FLARE
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Checkpoint NVFP4 de referencia: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4/tree/10be8b0abc62ea899ac715f7d9ad29517b203604
- Modelo asistente DFlash2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant/tree/29586efd3008f8df8f0c6fd573ec283e3cd85e43
- Flare 0.7.8: https://github.com/NVIDIA/hyperflare-inference/releases/tag/v0.7.8
- sparkrun: https://sparkrun.dev
- Spark Arena: https://spark-arena.com
- Despliegue TP1: https://huggingface.co/sparkarena/Muse-Glimmer-1.5-30B-NVFP4-DFlash2-Vision-1M-FLARE/tree/gb10/deployments/gb10-tp1
- Despliegue TP2: https://huggingface.co/sparkarena/Muse-Glimmer-1.5-30B-NVFP4-DFlash2-Vision-1M-FLARE/tree/gb10/deployments/gb10-tp2-cluster
- Candidato firmado: https://huggingface.co/sparkarena/Muse-Glimmer-1.5-30B-NVFP4-DFlash2-Vision-1M-FLARE/tree/18b3b7d298d6fa69c6c35a9a074a788f508ddaee
- Guía de lanzamiento (QUICKSTART.md): https://huggingface.co/sparkarena/Muse-Glimmer-1.5-30B-NVFP4-DFlash2-Vision-1M-FLARE/blob/gb10/QUICKSTART.md
- Perfil de firma pública (publisher.json): https://huggingface.co/sparkarena/Muse-Glimmer-1.5-30B-NVFP4-DFlash2-Vision-1M-FLARE/blob/gb10/publisher.json
- Manifiesto de checksums: https://huggingface.co/sparkarena/Muse-Glimmer-1.5-30B-NVFP4-DFlash2-Vision-1M-FLARE/blob/gb10/gb10-checksums.json
- Resultados de tests y ajustes de export (qualification.json): https://huggingface.co/sparkarena/Muse-Glimmer-1.5-30B-NVFP4-DFlash2-Vision-1M-FLARE/blob/gb10/qualification.json
- Licencia del checkpoint: https://huggingface.co/sparkarena/Muse-Glimmer-1.5-30B-NVFP4-DFlash2-Vision-1M-FLARE/blob/gb10/LICENSE
- Política de uso: https://huggingface.co/sparkarena/Muse-Glimmer-1.5-30B-NVFP4-DFlash2-Vision-1M-FLARE/blob/gb10/USAGE_POLICY.md
