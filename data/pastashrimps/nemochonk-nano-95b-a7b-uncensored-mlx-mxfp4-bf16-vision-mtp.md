# pastashrimps/NemoChonk-Nano-95B-A7B-Uncensored-MLX-MXFP4-BF16-Vision-MTP

## Resumen

NemoChonk-Nano-95B-A7B-Uncensored-MLX-MXFP4-BF16-Vision-MTP es una conversión al formato MLX de Apple Silicon del modelo OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored, un modelo de mezcla de expertos (MoE) de 95,2B de parámetros totales con 6,7B activos por token, derivado a su vez de Mistral 5 Nano Preview (pretrain conjunto de Mistral y NVIDIA). El paquete integra en una sola carpeta visión (codificador Pixtral de 30 capas con proyector multimodal) y predicción multi-token nativa (MTP), además de una edición de reducción de rechazos ya aplicada en los pesos, sin necesidad de adaptadores ni modelos borrador separados.

La conversión no aplica cuantización adicional: los expertos enrutados se mantienen en MXFP4 nativo y los pesos BF16 se conservan o se amplían exactamente a FP32, con 14 shards MLX y un tamaño de checkpoint de 63,27 GB (58,92 GiB). El contexto configurado alcanza 1.048.576 tokens, aunque el autor solo ha probado prompts cortos. Es relevante ahora porque permite ejecutar un MoE multimodal de casi 100B con decodificación especulativa nativa en hardware Apple Silicon, algo poco habitual en el ecosistema MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) con codificador de visión Pixtral de 30 capas y proyector multimodal; predicción multi-token (MTP) nativa; etiqueta de arquitectura `mistral_large5` |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B por token |
| Longitud de contexto | 1.048.576 tokens configurados (solo se han probado prompts cortos) |
| Tipos de cuantizacion | MXFP4 nativo en expertos enrutados; BF16 (o FP32 ampliado exactamente); sin cuantización adicional en la conversión |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | MLX safetensors (14 shards) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE con 95,2B de parámetros totales y 6,7B activos por token. Los expertos enrutados se almacenan en precisión MXFP4 nativa, mientras que el resto de pesos mantiene BF16 o se amplía exactamente a FP32. Incorpora un codificador de visión Pixtral de 30 capas con proyector multimodal para tareas image-text-to-text, y predicción multi-token (MTP) nativa que permite decodificación especulativa con profundidad fija (el autor recomienda profundidad 3).

El modelo base es OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored, que modifica Mistral 5 Nano Preview, pretrain conjunto de Mistral y NVIDIA. La edición de reducción de rechazos ya está aplicada en los pesos. La conversión a MLX preserva los 60.861 registros de tensores del origen (incluidas 112 escalas de proyección) y permite recuperar byte a byte el checkpoint original mediante un archivo de recuperación de 17,96 MiB. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Comprensión de imágenes (pipeline image-text-to-text) mediante codificador Pixtral y proyector multimodal.
- Predicción multi-token (MTP) nativa para decodificación especulativa.
- Formato de tool calling / function calling (verificado en las pruebas cortas del autor, sin ejecución real de herramientas).
- Configuración de razonamiento ajustable (reasoning settings comprobados en pruebas).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo "uncensored": edición de reducción de rechazos integrada en los pesos.

## Casos de uso

- Atención al cliente multimodal en local: el modelo puede gestionar conversaciones multi-turno con imágenes adjuntas (capturas, documentos) gracias al codificador Pixtral y a su ventana configurada de 1.048.576 tokens, aunque el rendimiento en contexto largo no está medido.
- Asistente de escritorio para Apple Silicon: con un checkpoint de 58,92 GiB y picos de 60,25 GiB en MLX, encaja en Macs de gama alta (M5 Ultra) para uso offline sin depender de la nube.
- Análisis de documentos con imágenes: extracción de información de capturas o páginas escaneadas combinando visión y generación de texto en una sola pasada.
- Agentes con tool calling: el formato de llamadas a herramientas está soportado y verificado, lo que permite integrarlo en flujos de agentes multi-paso, con revisión humana de las acciones antes de ejecutarlas.
- Decodificación especulativa acelerada: activando MTP a profundidad fija 3 se reduce la latencia de generación a costa de mayor memoria (68,02 GiB frente a 60,25 GiB), útil en aplicaciones interactivas.
- Investigación sobre modelos sin censura: la edición de reducción de rechazos permite estudiar comportamiento de modelos alineados frente a no alineados, con la advertencia de mayor riesgo de salidas inseguras.
- Prototipado de pipelines multimodales en MLX: la conversión preserva el checkpoint original byte a byte, lo que facilita reproducibilidad y auditoría en experimentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El autor solo reporta mediciones de memoria en Apple M5 Ultra con cargas cortas y en frío:

| MTP nativo | Memoria pico MLX | Comprobaciones cortas superadas |
|---|---:|---:|
| Desactivado | 60,25 GiB | 10/10 |
| Profundidad fija 3 | 68,02 GiB | 10/10 |

Las comprobaciones cubrieron respuestas de texto, orden de imágenes, ajustes de razonamiento y formato de tool calling (sin ejecución de herramientas). La paridad de respuestas, el throughput y el rendimiento en contexto completo no están medidos.

## Requisitos de hardware

- VRAM/memoria unificada estimada: pico medido de 60,25 GiB con MTP desactivado y 68,02 GiB con MTP a profundidad 3 en Apple M5 Ultra; el checkpoint ocupa 58,92 GiB.
- GPU recomendadas: Apple Silicon de gama alta (M5 Ultra probado); no hay datos para GPUs NVIDIA (A100, H100, RTX 4090) porque el formato es MLX.
- Cabe en GPU consumer: no en GPUs consumer convencionales por el tamaño; en Apple Silicon solo en configuraciones con memoria unificada suficiente (por encima de 64 GB, con margen para macOS y caché).
- Opciones de despliegue: oMLX con loader `mistral_large5` integrado (probado en el commit `a41aff67bce7` sobre Metal); la versión 0.8.6rc2 no incluye ese loader. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor indica que el throughput no está medido.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Visión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Uncensored (MLX) | 95,2B totales / 6,7B activos | 1.048.576 configurados | Sí (Pixtral 30 capas) | mistral-5-ecosystem-open-weight-license | Hugging Face, formato MLX |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | 95,2B totales / 6,7B activos | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Mistral 5 Nano Preview | 95,2B totales / 6,7B activos (según el modelo derivado) | no disponible | no disponible | no disponible | Hugging Face (modelo original) |

No se dispone de datos de rendimiento comparativo entre estas variantes.

## Limitaciones y advertencias

- La reducción de rechazos puede aumentar salidas inseguras o inexactas; revisar las acciones generadas antes de ejecutarlas.
- El contexto de 1.048.576 tokens está configurado pero solo se han probado prompts cortos; el rendimiento en contexto largo no está medido.
- El redimensionado de imágenes, el manejo de transparencia y la aritmética de atención pueden diferir entre runtimes.
- La paridad de respuestas y el throughput no están medidos.
- Licencia `mistral-5-ecosystem-open-weight-license` con restricciones específicas del ecosistema Mistral 5; revisar LICENSE.md antes de uso comercial.
- Requiere una build de oMLX con el loader `mistral_large5`; versiones anteriores no cargan el modelo.
- Solo disponible en formato MLX para Apple Silicon; no hay pesos GGUF ni safetensors estándar para otras plataformas.
- Idiomas soportados no documentados.
- El recuento de parámetros no está verificado según la información de Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/pastashrimps/NemoChonk-Nano-95B-A7B-Uncensored-MLX-MXFP4-BF16-Vision-MTP
- Modelo base: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored/tree/ebe02149e9b716be26b00563031bbeed35c69ba2
- Mistral 5 Nano Preview: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/tree/734979ee6f2e51b194a223139ce58b00f7a6dde2
- PR del loader en oMLX: https://github.com/jundot/omlx/pull/6567
- Commit probado de oMLX: https://github.com/jundot/omlx/commit/a41aff67bce7b21948aa2daace8d5d0ed3e8f07a
- Guía de verificación (en el repo): ./VERIFICATION.md
- Registro de conversión (en el repo): ./CONVERSION.json
- Licencia (en el repo): ./LICENSE.md
- Licencia de oMLX (en el repo): ./LICENSE-omlx.txt
