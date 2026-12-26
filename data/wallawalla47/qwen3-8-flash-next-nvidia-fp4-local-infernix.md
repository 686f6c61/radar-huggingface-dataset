# wallawalla47/Qwen3.8-Flash-Next-NVIDIA-FP4-Local-Infernix

## Resumen

Qwen3.8-Flash-Next-NVIDIA-FP4-Local-Infernix es un artefacto cuantizado y empaquetado para el motor de inferencia Infernix, desarrollado por el usuario de Hugging Face wallawalla47 a partir del checkpoint NVIDIA Qwen3.8-Flash-Next-FP4-Local. Se trata de una destilación con conciencia de cuantización de Qwen3.8-Flash-Next, un modelo de mezcla de expertos (MoE) multimodal de 48 capas con 512 expertos enrutados por capa, selección top-10 y un drafter MTP integrado, que NVIDIA preparó para ejecutarse en una única GPU RTX 5090 de 32 GB.

El valor diferencial del artefacto es su empaquetado específico: los 24.576 expertos enrutados residen en memoria RAM del host anclada (pinned), una caché en VRAM mantiene los más calientes, la CPU calcula parte de los fallos de cada capa y la tabla PLE de n-gramas de 29 GB se lee desde un NVMe. La conversión es bit-exacta respecto al checkpoint de NVIDIA para los expertos NVFP4, las proyecciones MXFP8 y la tabla de n-gramas, y solo re-cuantiza el drafter MTP.

Es relevante ahora porque demuestra una vía práctica para servir un MoE multimodal de escala muy superior a la VRAM de una GPU de consumo, con decodificación especulativa opcional (DFlash2) y soporte de contexto largo. El propio autor advierte que el trabajo es amateur, generado en gran parte con IA, y que puede no estar completo ni ser del todo preciso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (48 capas, 512 expertos enrutados por capa, top-10) con MTP drafter y visión |
| Parametros totales | no disponible (24.576 expertos enrutados en total) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 262.144 tokens (configurado con `--max-context 262144`) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados y tabla de n-gramas), MXFP8 (proyecciones GDN, atención e indexador, expertos compartidos), BF16 (proyecciones a/b de GDN y atención de visión), FP32 (normas entrenadas), 2-bit (copias del LM head y del proposal head) |
| Idiomas soportados | no disponibles |
| Licencia | nvidia-open-model-agreement (con Qwen Community License 1.0 en LICENSE/NOTICE) |
| Formato de pesos | infernix dividido en 3 partes (00001/00002/00003, 77,4 GB) + volumen `.ngram` (29,1 GB) |

## Arquitectura y entrenamiento

Arquitectura MoE multimodal de 48 capas con 512 expertos enrutados por capa y selección top-10, un drafter MTP y torre de visión. El checkpoint de NVIDIA es una destilación con conciencia de cuantización de Qwen3.8-Flash-Next. El empaquetado para Infernix reubica los 24.576 expertos enrutados en RAM anclada del host, usa una caché en VRAM para los expertos calientes, reparte el cálculo de los fallos en CPU y lee la tabla PLE de n-gramas (320.001.536 filas NVFP4, 29,1 GB) desde un NVMe en bloques aleatorios de 4 KiB.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Sí se documenta la innovación de empaquetado: la conversión es bit-exacta (24.576 expertos, 1.616 tensores y 320.001.536 filas de n-gramas sin discrepancias y sin redondeo), solo se re-cuantiza el drafter MTP (1.556 tensores) y se añaden el proposal head del MTP (`--lm-head-draft`) más copias de 2 bits del LM head y el proposal head (273 MB) para los "screened heads" experimentales de Infernix. Los expertos enrutados usan por defecto activaciones BF16; `--expert-a4-activations` los ejecuta con activaciones de 4 bits a las escalas calibradas por NVIDIA.

## Capacidades

- Generación de texto conversacional multi-turno con contexto muy largo (hasta 262.144 tokens).
- Comprensión de imágenes y texto (pipeline `image-text-to-text`, torre de visión con MLPs NVFP4 y merger).
- Razonamiento y decodificación de código (el drafter DFlash2 reporta 26 % más rápido en código muestreado).
- Decodificación especulativa: drafter MTP propio y drafter externo DFlash2 (`--spec dflash2 --draft-model`).
- Cuantización NVFP4/MXFP8 orientada a GPU Blackwell (RTX 5090).
- Modo "screened heads" experimental para puntuar filas del LM head desde copias de 2 bits.
- Tool calling / function calling y capacidades de agente: no disponibles en la información proporcionada.
- Idiomas adicionales al inglés: no disponibles.

## Casos de uso

- Asistente conversacional de contexto largo: el modelo admite hasta 262.144 tokens de contexto, lo que permite mantener conversaciones muy extensas o procesar documentos enteros sin truncar; encaja en entornos donde la VRAM es limitada pero se dispone de RAM abundante y un NVMe rápido.
- Análisis de documentos con imágenes: el pipeline `image-text-to-text` permite alimentar capturas, escaneos o gráficos junto con texto para extracción de información o resúmenes, siempre que la torre de visión NVFP4 sea de utilidad suficiente.
- Generación de código asistida con decodificación especulativa: combinando el drafter DFlash2 se obtiene un 8-11 % de velocidad extra (hasta 26 % en código muestreado), útil en asistentes de programación locales sobre una RTX 5090.
- Prototipado e investigación de cuantización: el artefacto ofrece la opción de activaciones de 4 bits en expertos (`--expert-a4-activations`) frente a BF16 por defecto, ideal para comparar fidelidad y rendimiento en estudios de cuantización.
- Experimentos de inferencia single-GPU para MoE de gran escala: sirve como banco de pruebas para evaluar políticas de caché de expertos en VRAM, distribución CPU/GPU y lectura de tablas de n-gramas desde NVMe.
- Servicio local de chat con concurrencia limitada: la línea de arranque recomienda `--max-concurrency 2` y `--kv-dtype int8`, adecuado para un usuario o un pequeño grupo en una máquina de escritorio con RTX 5090.
- Evaluación de "screened heads": los usos experimentales del proposal head y las copias de 2 bits permiten investigar técnicas de poda de vocabulario en la cabeza de salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- GPU: una RTX 5090 de 32 GB (arquitectura Blackwell) es el objetivo declarado; también requiere Infernix compilado desde GitHub `main` en commit `51bdd498` o posterior para ejecutar las MLPs de visión en NVFP4.
- VRAM: el modelo completo no cabe en 32 GB; los expertos se sirven desde RAM anclada del host, con una caché en VRAM para los más calientes. Se recomienda `--kv-dtype int8` y `--max-context 262144`.
- RAM del host: no disponible en cifras exactas, pero debe alojar los 24.576 expertos enrutados anclados.
- Almacenamiento: NVMe para el volumen `.ngram` de 29,1 GB, leído en bloques aleatorios de 4 KiB; los tres ficheros `.infernix` suman 77,4 GB y deben residir en un mismo directorio.
- Despliegue: motor Infernix (`infernix-serve`), con descarga vía `hf download`; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Decodificación especulativa: drafter DFlash2 opcional (776 MB) con `--spec dflash2 --draft-model`, que mejora la velocidad entre un 8 % y un 11 % (26 % en código muestreado).
- Latencia y throughput absolutos: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-Flash-Next-NVIDIA-FP4-Local-Infernix (este) | no disponible (MoE 48 capas, 512 expertos/capa, top-10) | hasta 262.144 | nvidia-open-model-agreement | Hugging Face (repo infernix, 106,8 GB) |
| nvidia/Qwen3.8-Flash-Next-FP4-Local (base) | mismos que el anterior | no disponible | nvidia-open-model-agreement | Hugging Face |
| Huihui-Qwen3.8-Flash-Next-abliterated-FP4-Local-Infernix | no disponible | no disponible | nvidia-open-model-agreement | Hugging Face (variante abliterated del mismo linaje) |
| Qwen3.8-Flash-Next-DFlash2-Infernix (drafter complementario) | 776 MB | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes.

## Limitaciones y advertencias

- El propio autor declara que el artefacto y la receta se hicieron con IA (principalmente Claude Opus 5.5) y que es trabajo amateur, probablemente incompleto y no del todo preciso.
- Uso comercial restringido por la NVIDIA Open Model Agreement y la Qwen Community License 1.0: revisar ambos textos antes de desplegar en producción.
- Dependencia dura del motor Infernix (C++/CUDA) y de una build reciente de `main`; no es portable a otros runners.
- Requiere hardware muy específico (RTX 5090/Blackwell), RAM del host abundante y un NVMe dedicado para la tabla de n-gramas.
- El modo `--expert-a4-activations` altera la salida respecto al comportamiento por defecto en BF16; no es intercambiable sin revalidar.
- Los "screened heads" son experimentales y pueden introducir diferencias frente a la cabeza completa.
- Riesgo de alucinación no evaluado en la información disponible; idiomas soportados no disponibles.
- Tamaño del repositorio grande (106,8 GB) y descarga lenta; conviene comprobar espacio antes de descargar.
- El autor indica que el artefacto se actualizó el 2026-10-24 y requiere commits concretos de Infernix; builds anteriores fallan al ejecutar visión en NVFP4.

## Enlaces

- Hugging Face: https://huggingface.co/wallawalla47/Qwen3.8-Flash-Next-NVIDIA-FP4-Local-Infernix
- Modelo base NVIDIA: https://huggingface.co/nvidia/Qwen3.8-Flash-Next-FP4-Local
- Motor Infernix (GitHub): https://github.com/Wallawalla47/Infernix
- Drafter DFlash2 para Infernix: https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-DFlash2-Infernix
- Drafter DFlash2 (Inco AI): https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2
- Tablas PLE de n-gramas: https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-Dense8-Infernix#ple-n-gram-tables
- Licencia NVIDIA Open Model Agreement: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-agreement/
- Variante abliterated: https://www.orcarouter.ai/de/models/wallawalla47/huihui-qwen3.8-flash-next-abliterated-fp4-local-infernix
