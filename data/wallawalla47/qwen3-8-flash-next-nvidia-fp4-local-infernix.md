# wallawalla47/Qwen3.8-Flash-Next-NVIDIA-FP4-Local-Infernix

## Resumen

Qwen3.8-Flash-Next NVIDIA FP4-Local para Infernix es un artefacto de inferencia empaquetado por wallawalla47 a partir del checkpoint oficial `nvidia/Qwen3.8-Flash-Next-FP4-Local`, una destilación con cuantización consciente de Qwen3.8-Flash-Next. Se trata de un modelo de mezcla de expertos (MoE) multimodal con 48 capas, 512 expertos enrutados por capa y selección top-10, lo que suma 24.576 expertos enrutados, además de un drafter MTP y una torre de visión. El paquete está pensado para ejecutarse en una única GPU de consumo RTX 5090 con 32 GB mediante el motor C++/CUDA Infernix, que mantiene los expertos en RAM del host, cachea en VRAM los más activos y lee la tabla n-gram PLE de 29 GB desde un NVMe.

La relevancia del artefacto es fundamentalmente de ingeniería: demuestra que un MoE de escala grande cuantizado en NVFP4 y MXFP8 puede servirse en hardware de gama consumer combinando caché de expertos, cómputo parcial en CPU y decodificación especulativa. La conversión es bit-exacta respecto al checkpoint de NVIDIA para los expertos NVFP4, las proyecciones MXFP8 y la tabla n-gram; solo el drafter MTP se recuantiza y se añaden cabezas de propuesta para el modo experimental de cabezas cribadas.

El modelo está publicado bajo el NVIDIA Open Model Agreement y el Qwen Community License 1.0, con fecha de creación en octubre de 2026 y actualización en diciembre de 2026. La model card advierte explícitamente de que el artefacto, la receta de conversión y el motor fueron creados con asistencia de IA y que se trata de trabajo amateur, por lo que conviene tratarlo como experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con drafter MTP y tabla n-gram PLE; 48 capas, 512 expertos enrutados por capa, top-10 |
| Parametros totales | no disponible (24.576 expertos enrutados; repo de 106,8 GB) |
| Parametros activos | no disponible (top-10 de 512 expertos por capa) |
| Longitud de contexto | hasta 262.144 tokens segun el comando de ejemplo (`--max-context 262144`) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados, MLPs de vision, merger, tabla n-gram), MXFP8 (proyecciones GDN, atencion, indexer y expertos compartidos), BF16 (activaciones por defecto, proyecciones a/b de GDN y atencion de vision), FP32 (normas entrenadas), 2 bits (copias del LM head y cabeza de propuesta para cabezas cribadas) |
| Idiomas soportados | no disponible |
| Licencia | nvidia-open-model-agreement; el repo incluye LICENSE y NOTICE con Qwen Community License 1.0 |
| Formato de pesos | `.infernix` (tres partes: 32 GB + 32 GB + 13,37 GB) y `.ngram` (29,13 GB); no hay safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es una destilación con cuantización consciente de Qwen3.8-Flash-Next, con arquitectura MoE de 48 capas y 512 expertos enrutados por capa con enrutamiento top-10, lo que da 24.576 expertos en total. Incorpora un drafter MTP (multi-token prediction) para decodificación especulativa, una torre de visión para entrada image-text-to-text y una tabla n-gram PLE de 29 GB almacenada en NVFP4 que se lee en bloques aleatorios de 4 KiB desde disco. Las proyecciones GDN, de atención (incluido el indexer) y de expertos compartidos están en MXFP8; los expertos enrutados, los MLPs de visión y el merger en NVFP4.

La conversión con la receta `qwen3_8_flash_next_fp4_local` fue verificada con `python -m tools.flash_next.verify_artifact`: 24.576 expertos, 1.616 tensores y 320.001.536 filas n-gram sin discrepancias y sin tensores redondeados. Los expertos enrutados conservan los códigos NVFP4, las escalas de bloque (restauradas de una codificación comprimida sin pérdida del checkpoint), los multiplicadores FP32 y las escalas de activación; por defecto se ejecutan con activaciones BF16, y la opción `--expert-a4-activations` permite activaciones de 4 bits con las escalas calibradas de NVIDIA, alterando la salida. Solo el drafter MTP se recuantiza (1.556 tensores) y se añaden la cabeza de propuesta del drafter y copias de 2 bits del LM head y de la cabeza de propuesta (273 MB) para el modo experimental de cabezas cribadas. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de RLHF/DPO del modelo base.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 262.144 tokens.
- Entrada multimodal image-text-to-text: procesa imágenes mediante la torre de visión y los MLPs en NVFP4.
- Razonamiento de múltiples pasos y decodificación especulativa mediante drafter MTP propio o el drafter externo DFlash2 (776 MB), que decodifica entre un 8 y un 11 % más rápido que el MTP con `--draft-tokens auto` (26 % en código con muestreo).
- Tabla n-gram PLE para recuperación de secuencias largas y patrones repetidos, leída desde NVMe.
- Soporte de cabezas cribadas experimentales (`--screen-heads`) que puntúan todas las filas desde una copia de 2 bits y calculan exactamente solo las mejores.
- Concurrencia configurable (`--max-concurrency`) y caché KV en int8 (`--kv-dtype int8`).
- No se documenta soporte explícito de tool calling, function calling ni agentes en la información disponible.

## Casos de uso

- Asistente conversacional multimodal local: el modelo acepta imágenes y texto y mantiene contexto de hasta 262.144 tokens, adecuado para sesiones largas en una estación de trabajo con una RTX 5090 y NVMe rápido.
- Análisis de documentos extensos con imágenes intercaladas: informes técnicos, capturas o diagramas que requieren correlacionar texto e imagen en una sola ventana de contexto.
- Generación de código con decodificación especulativa: el drafter DFlash2 ofrece hasta un 26 % más de velocidad en muestreo de código, útil en asistentes de programación interactivos.
- Prototipado de investigación en cuantización: el artefacto permite comparar activaciones BF16 frente a 4 bits (`--expert-a4-activations`) y medir el impacto en la salida sobre un checkpoint bit-exacto.
- Inferencia soberana o air-gapped: al ejecutarse íntegramente en local con Infernix, encaja en entornos sin acceso a la nube donde no se pueden enviar datos a APIs externas.
- Evaluación de motores de inferencia: sirve como banco de pruebas para medir caché de expertos en VRAM, cómputo parcial en CPU y lectura de n-gram desde disco en hardware consumer.
- Despliegue de bajo volumen con concurrencia limitada: con `--max-concurrency 2` y presupuesto de VRAM ajustado, puede atender un pequeño equipo de usuarios internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta datos de velocidad relativa del drafter DFlash2 frente al MTP: entre un 8 y un 11 % más rápido con `--draft-tokens auto` y un 26 % en muestreo de código.

## Requisitos de hardware

- VRAM: 32 GB en una RTX 5090 según la model card; el resto del modelo reside en RAM del host (expertos enrutados) y en NVMe (tabla n-gram de 29,13 GB).
- GPU recomendadas: RTX 5090 (Blackwell, 32 GB) es el objetivo declarado; no se documentan otros perfiles.
- Cabe en GPU consumer: sí, en RTX 5090; requiere NVMe para la tabla n-gram y RAM del host suficiente para los 24.576 expertos (no se especifica la cantidad exacta).
- Motor de despliegue: exclusivamente Infernix (C++/CUDA), build de GitHub `main` en commit `51bdd498` o posterior; no hay soporte de vLLM, llama.cpp, Ollama ni TGI.
- Opciones relevantes: `--kv-dtype int8`, `--max-context 262144`, `--max-concurrency 2`, `--spec dflash2 --draft-model`, `--draft-tokens auto`, `--lm-head-draft`, `--vram-past-budget` (Windows).
- Latencia y throughput: no disponibles; solo se conocen las mejoras relativas del drafter DFlash2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next NVIDIA FP4-Local (Infernix) | MoE 48 capas, 512 expertos/capa, top-10 | 262.144 | NVFP4, MXFP8, BF16, 2 bits | NVIDIA Open Model Agreement + Qwen Community License 1.0 | Hugging Face, motor Infernix |
| nvidia/Qwen3.8-Flash-Next-FP4-Local | mismo modelo base | no disponible | NVFP4/MXFP8 | NVIDIA Open Model Agreement | Hugging Face |
| Qwen3.8-Flash-Next-DFlash2-Infernix | drafter de 776 MB | no aplica | empaquetado Infernix | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La model card declara que el artefacto, la receta y el motor fueron creados con asistencia de IA y que es trabajo amateur, probablemente incompleto o no del todo exacto.
- Dependencia total de Infernix: no hay pesos en safetensors ni GGUF, por lo que no se puede usar con ecosistemas estándar.
- Requiere hardware específico (RTX 5090, NVMe, RAM del host amplia) y una build concreta del motor; versiones anteriores fallan con los MLPs de visión en NVFP4.
- La opción `--expert-a4-activations` altera la salida respecto al checkpoint de NVIDIA; no es bit-exacta.
- Solo el drafter MTP se recuantiza; el resto se conserva, pero la verificación cubre tensores y filas n-gram, no la calidad final en tareas.
- Licencia sujeta al NVIDIA Open Model Agreement y a la Qwen Community License 1.0: es necesario revisar ambas antes de uso comercial.
- Idiomas soportados no documentados; riesgo de comportamiento degradado fuera de los idiomas principales del modelo base.
- Riesgo de alucinación no cuantificado; no hay benchmarks publicados que permitan estimarlo.
- Concurrencia limitada en el ejemplo (`--max-concurrency 2`); no apto para despliegues de alto tráfico sin escalado horizontal.

## Enlaces

- [Hugging Face: wallawalla47/Qwen3.8-Flash-Next-NVIDIA-FP4-Local-Infernix](https://huggingface.co/wallawalla47/Qwen3.8-Flash-Next-NVIDIA-FP4-Local-Infernix)
- [Modelo base: nvidia/Qwen3.8-Flash-Next-FP4-Local](https://huggingface.co/nvidia/Qwen3.8-Flash-Next-FP4-Local)
- [Drafter DFlash2 para Infernix](https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-DFlash2-Infernix)
- [DFlash2 original de Inco AI](https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2)
- [Tablas n-gram alternativas](https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-Dense8-Infernix#ple-n-gram-tables)
- [Motor Infernix (GitHub)](https://github.com/Wallawalla47/Infernix)
- [NVIDIA Open Model Agreement](https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-agreement/)
