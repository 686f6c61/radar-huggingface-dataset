# wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-Dense8-Infernix

## Resumen

Qwen3.8-Flash-Next-NVIDIA-NVFP4-Dense8-Infernix es una conversión empaquetada del modelo multimodal Qwen3.8-Flash-Next en formato NVFP4, publicada originalmente por NVIDIA, adaptada para ejecutarse con Infernix, un motor de inferencia en C++/CUDA desarrollado por wallawalla47. El objetivo del artefacto es hacer viable la ejecución de un modelo de mezcla de expertos (MoE) de gran tamaño en una única GPU de consumo, concretamente una RTX 5090 con 32 GB de VRAM, mediante una combinación de caché en VRAM, cómputo parcial en CPU y lectura de tablas desde NVMe.

El modelo base emplea una arquitectura de 48 capas con 512 expertos enrutados por capa y top-10 de activación, lo que suma 24.576 expertos enrutados, además de un cabezal de predicción multietapa (MTP) para decodificación especulativa y una torre de visión que lo convierte en un modelo image-text-to-text. La conversión mantiene los expertos NVFP4 y la tabla n-gram FP8 bit a bit respecto a NVIDIA, mientras que las proyecciones densas y el `lm_head` en BF16 se almacenan en 8 bits, de ahí el sufijo Dense8.

La relevancia de esta ficha radica en que documenta una técnica de despliegue poco habitual: el modelo completo no cabe en VRAM, de modo que los 63 GiB de expertos residen en RAM del host fijada (pinned), una caché en VRAM mantiene los expertos calientes, la CPU calcula parte de los fallos de caché y una tabla PLE n-gram de 52 GB se lee desde un disco NVMe en bloques aleatorios de 4 KiB. El resultado declarado por el autor es de 136-160 tok/s entre 8K y 250K tokens de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (48 capas, 512 expertos enrutados por capa, top-10), con cabezal MTP y torre de vision |
| Parametros totales | no disponible (24.576 expertos enrutados; 63 GiB en expertos) |
| Parametros activos | top-10 de 512 expertos por capa (numero exacto de parametros activos no disponible) |
| Longitud de contexto | hasta 250K tokens probados por el autor (maximo nativo no disponible) |
| Tipos de cuantizacion | NVFP4 (expertos), FP8 (tabla n-gram), 8 bits (proyecciones densas y `lm_head`); variante bit-exact con BF16 denso disponible |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Open Model License (con aviso de atribucion de NVIDIA y Qwen Community License 1.0 en el repositorio) |
| Formato de pesos | `.infernix` (tres partes de 32 GB, 32 GB y 12,87 GB); tabla n-gram en `.ngram` (52,43 GB) |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer de mezcla de expertos con 48 capas, 512 expertos enrutados por capa y enrutamiento top-10, lo que da 24.576 expertos en total. Incorpora un cabezal MTP (multi-token prediction) que actúa como borrador para decodificación especulativa, y una torre de visión que habilita la modalidad image-text-to-text. El modelo también utiliza tablas PLE n-gram de 320.001.536 filas, que en esta conversión se separan en un volumen independiente leído desde NVMe.

Sobre el entrenamiento no se proporciona información en la documentación disponible: no se detallan el número de tokens, la composición del dataset ni si hubo RLHF o DPO. La conversión de wallawalla47 no reentrena el modelo: preserva los expertos NVFP4 y la tabla n-gram FP8 de NVIDIA de forma bit-exacta, y únicamente recuantiza a 8 bits las proyecciones densas y el `lm_head` (de ahí Dense8). El autor declara una perplejidad de 4,654 para esta variante frente a 4,666 de la conversión bit-exacta, diferencia mínima que respalda la fidelidad de la recuantización. La innovación técnica destacable no está en el modelo sino en el motor: caché de expertos en VRAM, cómputo parcial en CPU de los fallos de caché y lectura aleatoria de la tabla n-gram desde NVMe.

## Capacidades

- Generación de texto conversacional multimodal (pipeline image-text-to-text): acepta imágenes y texto como entrada.
- Razonamiento y generación de código, incluyendo decodificación especulativa con el borrador DFlash2 (776 MB) que acelera la generación entre un 8 y un 11 % frente al MTP propio, y hasta un 26 % en código con muestreo.
- Procesamiento de contexto largo: el autor reporta funcionamiento estable hasta 250K tokens de contexto.
- Decodificación especulativa integrada mediante el cabezal MTP del propio modelo o mediante el borrador externo DFlash2 (`--spec dflash2 --draft-model`).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada (la model card no menciona etiquetas think).

## Casos de uso

- Despliegue de un MoE multimodal de gran tamaño en una única RTX 5090: el artefacto está diseñado específicamente para que los 24.576 expertos (63 GiB) residan en RAM del host y una caché en VRAM mantenga los calientes, permitiendo servir el modelo en hardware de consumo con un solo motor Infernix.
- Asistentes conversacionales con contexto muy largo: con funcionamiento declarado hasta 250K tokens, es adecuado para conversaciones multi-turno extensas, análisis de documentos largos o resúmenes de repositorios completos sin truncar.
- Procesamiento de documentos con imágenes: al ser image-text-to-text, puede extraer información de capturas, diagramas o páginas escaneadas combinadas con instrucciones textuales.
- Generación de código asistida con baja latencia: la decodificación especulativa con DFlash2 acelera la generación de código hasta un 26 % en modo muestreado, lo que lo hace útil en entornos interactivos de programación.
- Investigación sobre motores de inferencia y cuantización: sirve como banco de pruebas para estudiar el equilibrio entre caché de expertos en VRAM, cómputo en CPU y lectura de tablas n-gram desde NVMe, comparando la variante Dense8 con la bit-exacta.
- Evaluación de fidelidad de cuantización: la comparación de perplejidad (4,654 frente a 4,666) permite estudiar el impacto de recuantizar proyecciones densas y `lm_head` a 8 bits manteniendo expertos NVFP4 intactos.
- Prototipado de pipelines multimodales en local: al no requerir clústeres multi-GPU, facilita experimentación con modelos MoE multimodales en estaciones de trabajo con una GPU Blackwell y almacenamiento NVMe rápido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí reporta métricas de rendimiento de inferencia y de calidad:

| Metrica | Dense8 (este artefacto) | Bit-exact (NVFP4-Infernix) |
|---|---|---|
| Throughput (8K-250K contexto) | 136-160 tok/s | 108-131 tok/s |
| Perplejidad | 4,654 | 4,666 |
| Peso denso leido por token | ~5,1 GB | ~8,6 GB |
| Aceleracion con DFlash2 | 8-11 % (26 % en codigo muestreado) | no disponible |

## Requisitos de hardware

- VRAM: 32 GB (RTX 5090) es el objetivo de diseño; el modelo completo no cabe en VRAM, ya que los expertos (63 GiB) residen en RAM del host y la tabla n-gram (52,43 GB) en NVMe.
- RAM del host: debe alojar los 63 GiB de expertos enrutados en memoria fijada (pinned); se recomienda al menos 96-128 GB de RAM del sistema.
- Almacenamiento: disco NVMe para la tabla n-gram de 52,43 GB, leída en bloques aleatorios de 4 KiB; el rendimiento del disco afecta directamente a la latencia.
- GPU recomendadas: RTX 5090 (32 GB, arquitectura Blackwell) es el objetivo declarado; otras GPU Blackwell con suficiente VRAM podrían funcionar, aunque no se documentan.
- Cabe en GPU de consumo: sí, en RTX 5090, gracias al esquema de offload a RAM y NVMe.
- Opciones de despliegue: exclusivamente el motor Infernix (C++/CUDA); no hay soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 136-160 tok/s de decodificación entre 8K y 250K tokens de contexto; el primer token llega entre un 6 y un 8 % antes que en la variante bit-exacta a 8K. Con DFlash2 se obtiene un 8-11 % adicional (26 % en código muestreado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Throughput | Licencia | Formato |
|---|---|---|---|---|---|
| Dense8-Infernix (este) | MoE 48 capas, 512 expertos/capa, top-10 | hasta 250K probados | 136-160 tok/s | NVIDIA Open Model License | `.infernix` |
| NVFP4-Infernix (bit-exact) | mismos | hasta 250K probados | 108-131 tok/s | NVIDIA Open Model License | `.infernix` |
| Qwen3.8-Flash-Next-NVFP4 (NVIDIA) | mismos | no disponible | no disponible | NVIDIA Open Model License | NVFP4 (formato original) |

No se dispone de datos de benchmarks estándar ni de comparaciones con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- El propio autor advierte que el artefacto, la receta de conversión, el motor y buena parte de la model card fueron generados con IA (mayoritariamente Claude Opus 5.5), y que es trabajo amateur probablemente incompleto o inexacto.
- La licencia NVIDIA Open Model License impone condiciones específicas para uso comercial; además se incluye la Qwen Community License 1.0, por lo que es necesario revisar ambas antes de un despliegue en producción.
- El modelo depende de un motor propietario (Infernix) y de un formato de pesos no estándar (`.infernix`), lo que limita la portabilidad y obliga a usar el ecosistema del autor.
- El rendimiento depende críticamente del hardware: RAM suficiente para los 63 GiB de expertos y un NVMe rápido para la tabla n-gram; un disco lento degradará la latencia de forma notable.
- La tabla n-gram es un volumen externo obligatorio (52,43 GB) que debe pasarse con `--ngram-volume`; sin ella el modelo no funciona correctamente.
- Existen cinco volúmenes n-gram distintos (FP8, BF16, BF16 P12, NVFP4, IQ4_NL); mezclar formatos incorrectos puede afectar a la calidad, y el autor recomienda el FP8.
- No hay información sobre sesgos, riesgo de alucinación, idiomas soportados ni comportamiento en dominios sensibles.
- La recuantización a 8 bits de proyecciones densas y `lm_head` introduce una pérdida mínima de calidad (perplejidad 4,654 frente a 4,666), aceptable según el autor pero no idéntica al modelo original.
- El uso de decodificación especulativa con DFlash2 requiere una compilación de Infernix con soporte de `--draft-model` (builds desde 2026-10-31).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-Dense8-Infernix
- Modelo base en NVIDIA: https://huggingface.co/nvidia/Qwen3.8-Flash-Next-NVFP4
- Variante bit-exact: https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-Infernix
- Borrador DFlash2 para Infernix: https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-DFlash2-Infernix
- Borrador DFlash2 original (Inco AI): https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2
- Motor Infernix: https://github.com/Wallawalla47/Infernix
- Volumen n-gram BF16: https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-FP8-Infernix/blob/main/Qwen3.8-Flash-Next-BF16.ngram
- Volumen n-gram NVFP4: https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-NVIDIA-FP4-Local-Infernix/blob/main/Qwen3.8-Flash-Next-NVIDIA-FP4-Local-Infernix.ngram
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
