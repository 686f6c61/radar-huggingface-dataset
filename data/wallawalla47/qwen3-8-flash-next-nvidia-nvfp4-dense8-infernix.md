# wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-Dense8-Infernix

## Resumen

Qwen3.8-Flash-Next-NVIDIA-NVFP4-Dense8-Infernix es un artefacto de empaquetado del modelo multimodal Qwen3.8-Flash-Next de NVIDIA, originalmente publicado en formato NVFP4, convertido para su ejecución en Infernix, un motor de inferencia en C++/CUDA desarrollado por wallawalla47. El modelo base es una arquitectura MoE multimodal (image-text-to-text) con 48 capas, 512 expertos enrutados por capa (top-10), un drafter MTP integrado y torre de visión. La conversión "Dense8" mantiene los expertos NVFP4 y la tabla n-gram FP8 bit-exactos, pero comprime las proyecciones densas BF16 y el `lm_head` a 8 bits para reducir el ancho de banda de memoria por token.

El interés principal de este artefacto no es el modelo en sí, sino la receta de despliegue: consigue ejecutar un MoE de 24.576 expertos enrutados (63 GiB) en una única RTX 5090 de 32 GB, colocando los expertos en RAM de host fijada, manteniendo una caché VRAM de los expertos calientes, computando parte de los fallos de capa en CPU y leyendo una tabla PLE n-gram de 52 GB desde un NVMe. Es, por tanto, un experimento de ingeniería de sistemas orientado a hardware de consumo Blackwell.

El autor advierte explícitamente que se trata de trabajo hobby generado en gran parte con asistencia de IA, probablemente incompleto o con imprecisiones. Existe una conversión alternativa bit-exacta (sin comprimir las proyecciones densas) que decodifica un 18 % más lenta pero preserva los pesos de NVIDIA sin cambios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con 48 capas, 512 expertos enrutados por capa (top-10), drafter MTP y torre de visión |
| Parametros totales | no disponible (24.576 expertos enrutados, 63 GiB) |
| Parametros activos | top-10 de 512 expertos por capa |
| Longitud de contexto | evaluado hasta 250K tokens en las pruebas del autor; máximo oficial no disponible |
| Tipos de cuantizacion | NVFP4 (expertos), FP8 (tabla n-gram PLE), 8 bits (proyecciones densas y `lm_head`, variante Dense8), BF16 (referencia bit-exacta) |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Open Model License (con Qwen Community License 1.0 en el NOTICE) |
| Formato de pesos | `.infernix` (3 partes), `.ngram` (volumen PLE), `.conversion.json` |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next emplea una arquitectura MoE con 48 capas y 512 expertos enrutados por capa, activando los 10 mejores por token. Incorpora un drafter MTP (multi-token prediction) para decodificación especulativa y una torre de visión que lo habilita como modelo image-text-to-text. Además, utiliza una tabla PLE (probablemente "positional language embedding" o similar) de n-gramas con 320.001.536 filas, que en el artefacto original de NVIDIA se distribuye como volumen separado de 52 GB en FP8.

El artefacto de Infernix no reentrena ni modifica la calidad del modelo: es una conversión de formato. Los expertos NVFP4 y la tabla n-gram FP8 se conservan bit-exactos; las proyecciones densas BF16 y el `lm_head` se almacenan en 8 bits, lo que reduce la lectura de pesos densos por token de ~8,6 GB a ~5,1 GB. El autor reporta perplejidad de 4,654 para esta variante frente a 4,666 de la versión bit-exacta, diferencia prácticamente despreciable. No se dispone de información sobre el dataset de entrenamiento, número de tokens, ni si hubo RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `conversational`).
- Procesamiento multimodal image-text-to-text mediante torre de visión integrada.
- Razonamiento multi-paso y decodificación especulativa vía drafter MTP propio o DFlash2 externo.
- Soporte de decodificación especulativa con DFlash2 (776 MB), que decodifica un 8-11 % más rápido que el MTP propio (26 % en código muestreado).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.
- Sidecar opcional de ablación de rechazos (`refusal-cut-v2-q38-flash-next-qad`) con gate para `--dynamic-ablation on`.
- Adaptador de bucle Looped Qwen3.8-Flash-Next (MIT, de Jason Titus) incluido en `loop-adapter/`.

## Casos de uso

- Inferencia local de un MoE de gran escala en hardware de consumo: el artefacto permite ejecutar un modelo con 24.576 expertos enrutados en una sola RTX 5090 (32 GB) apoyándose en RAM de host y NVMe, lo que habilita experimentación con modelos de clase frontier sin clúster.
- Investigación en sistemas de inferencia: sirve como banco de pruebas para estudiar cachés de expertos en VRAM, offloading a CPU y lectura aleatoria de tablas n-gram desde NVMe, con métricas de throughput reportadas (136-160 tok/s de 8K a 250K tokens).
- Evaluación de cuantización NVFP4 en Blackwell: permite medir el impacto de mantener expertos NVFP4 bit-exactos frente a comprimir proyecciones densas a 8 bits, con perplejidad comparable (4,654 vs 4,666).
- Despliegue multimodal con contexto largo: la ventana evaluada hasta 250K tokens y la torre de visión lo hacen adecuado para tareas de análisis de documentos extensos con imágenes, aunque el rendimiento decae con la longitud.
- Decodificación especulativa en producción: la integración con DFlash2 y `--draft-tokens auto` permite acelerar la generación en pipelines de código, donde el autor reporta un 26 % de mejora.
- Experimentación con adaptadores de bucle: el `loop-adapter/` incluido permite probar técnicas de looping sobre el modelo sin modificar los pesos base.
- Pruebas de alineación y rechazo: el sidecar de ablación de rechazos permite estudiar el comportamiento de negativa del modelo con un gate dinámico.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la información disponible son mediciones del autor sobre su propia máquina y build:

| Metrica | Dense8 (este artefacto) | Bit-exacto (alternativa) |
|---|---|---|
| Throughput (8K-250K contexto) | 136-160 tok/s | 108-131 tok/s |
| Throughput relativo | referencia | ~18 % más lento |
| Time-to-first-token a 8K | referencia | 6-8 % más tarde |
| Perplejidad | 4,654 | 4,666 |
| Lectura de pesos densos por token | ~5,1 GB | ~8,6 GB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM: 32 GB (RTX 5090) es el objetivo de diseño; los expertos enrutados (63 GiB) residen en RAM de host fijada y la tabla PLE de 52 GB se lee desde NVMe.
- GPU recomendadas: RTX 5090 (Blackwell, 32 GB) como plataforma objetivo; otras GPU Blackwell con NVFP4 nativo podrían funcionar, pero no se documentan.
- No cabe en GPU de consumo de 24 GB o menos sin ajustes no documentados.
- Almacenamiento: se requiere un NVMe para el volumen n-gram (52 GB) y espacio para las tres partes del modelo (~77 GB) más el drafter DFlash2 opcional (776 MB).
- Opciones de despliegue: exclusivamente el motor Infernix (`infernix-serve`), con flags `--ngram-volume`, `--spec dflash2`, `--draft-model`, `--draft-tokens auto` y `--dynamic-ablation on`. No compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 136-160 tok/s de 8K a 250K tokens de contexto con Dense8; el drafter DFlash2 añade un 8-11 % (26 % en código muestreado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / motor | Notas |
|---|---|---|---|---|---|
| Este artefacto (Dense8) | MoE 48 capas, 512 expertos top-10 | hasta 250K evaluado | NVIDIA Open Model License | `.infernix` / Infernix | 136-160 tok/s en RTX 5090 |
| Qwen3.8-Flash-Next-NVIDIA-NVFP4-Infernix (bit-exacto) | idénticos | idéntico | NVIDIA Open Model License | `.infernix` / Infernix | ~18 % más lento, perplejidad 4,666 |
| nvidia/Qwen3.8-Flash-Next-NVFP4 (base) | idénticos | no disponible | NVIDIA Open Model License | NVFP4 (formato NVIDIA) | Requiere hardware/stack NVIDIA compatible |
| Qwen3.8-Flash-Next-DFlash2-Infernix (drafter) | 776 MB | no aplica | no disponible | `.infernix` | Drafter especulativo, no modelo completo |

No se dispone de comparación con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- El autor declara que el artefacto, la receta de conversión, el motor y la mayor parte de la model card fueron generados con IA (mayoritariamente Claude Opus 5.5) y que es trabajo hobby, probablemente incompleto o inexacto.
- La licencia NVIDIA Open Model License impone restricciones de uso comercial; debe revisarse antes de cualquier despliegue en producción. El NOTICE incluye además la Qwen Community License 1.0.
- El modelo solo se ejecuta en Infernix, un motor de un único desarrollador; no hay soporte de vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad y el soporte.
- El rendimiento depende críticamente del hardware: RAM de host fijada, VRAM de 32 GB y NVMe rápido. Sin estos componentes, el throughput se degrada sustancialmente.
- La ventana de contexto evaluada llega a 250K tokens, pero el máximo oficial no está documentado y el rendimiento decae con la longitud.
- Idiomas soportados no documentados; no se puede garantizar calidad multilingüe.
- No se han publicado benchmarks estándar de calidad (MMLU, HumanEval, GSM8K), solo perplejidad y throughput del autor.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.
- El sidecar de ablación de rechazos modifica el comportamiento de negativa del modelo y no debe usarse en producción sin evaluación previa.
- La tabla n-gram PLE debe residir en NVMe; leerla desde disco lento degrada gravemente la latencia.

## Enlaces

- Hugging Face (este artefacto): https://huggingface.co/wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-Dense8-Infernix
- Modelo base NVIDIA: https://huggingface.co/nvidia/Qwen3.8-Flash-Next-NVFP4
- Conversión bit-exacta alternativa: https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-Infernix
- Drafter DFlash2 para Infernix: https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-DFlash2-Infernix
- Drafter DFlash2 original (Inco AI): https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2
- Conversión FP8 de referencia: https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-FP8-Infernix
- Conversión NVIDIA FP4-Local: https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-NVIDIA-FP4-Local-Infernix
- Motor Infernix (GitHub): https://github.com/Wallawalla47/Infernix
- Licencia NVIDIA Open Model: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
