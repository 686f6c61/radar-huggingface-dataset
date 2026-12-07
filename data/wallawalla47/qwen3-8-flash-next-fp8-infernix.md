# wallawalla47/Qwen3.8-Flash-Next-FP8-Infernix

## Resumen

Qwen3.8-Flash-Next-FP8-Infernix es un artefacto de inferencia que empaqueta el checkpoint oficial Qwen3.8-Flash-Next-FP8 de Qwen para el motor Infernix, un runtime C++/CUDA desarrollado por wallawalla47. El modelo base es un transformer de tipo mixture-of-experts (MoE) con 48 capas, 512 expertos enrutados por capa (top-10), un drafter MTP integrado y una torre de visión, lo que lo convierte en un modelo multimodal de entrada imagen-texto y salida texto. La conversión preserva los pesos bit a bit respecto al checkpoint original de Qwen: cada experto conserva sus códigos E4M3FN y sus escalas BF16 de 128x128, y los tensores BF16/FP32 mantienen sus valores.

La particularidad del artefacto es que está diseñado para ejecutarse en una única RTX 5090 de 32 GB. Dado que los 24.576 expertos FP8 enrutados ocupan 112,6 GiB, Infernix implementa un sistema de niveles (tiering) que mantiene en RAM fijada los expertos que caben, los lee bajo demanda desde el almacenamiento SSD y cachea en VRAM los más calientes, repartiendo el cálculo entre GPU y CPU. Esto lo convierte en una propuesta orientada a experimentación local seria con hardware de consumo, no a despliegue en centro de datos.

El modelo se publica bajo la licencia Qwen Community License 1.0 y la model card advierte explícitamente que es trabajo de aficionado, generado en buena parte con asistencia de IA, y que puede ser incompleto o inexacto. El repositorio ocupa 324,1 GB e incluye cinco particiones del modelo, dos volúmenes de tabla n-gram PLE y un adaptador de bucle (loop adapter).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (48 capas, 512 expertos enrutados por capa, top-10) con drafter MTP y torre de visión |
| Parametros totales | no disponible (24.576 expertos FP8 enrutados, 112,6 GiB solo en expertos) |
| Parametros activos | no disponible (top-10 de 512 expertos por capa) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 E4M3FN con escalas BF16 128x128 en expertos; BF16/FP32 en el resto; MTP drafter cuantizado adicionalmente; volúmenes n-gram en BF16, BF16 P12 (12,8 bits) y NVFP4 (4,5 bits) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (Qwen Community License 1.0) |
| Formato de pesos | `.infernix` (5 particiones), volúmenes `.ngram`, `config.json` solo informativo |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 48 capas y 512 expertos enrutados por capa, de los cuales se activan los 10 mejores por token (top-10). Incluye un drafter MTP (multi-token prediction) que propone tokens que el modelo completo verifica, y una torre de visión que lo habilita para entrada imagen-texto. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, por lo que esos datos no están disponibles.

La innovación técnica del artefacto reside en el motor Infernix y en el esquema de cuantización bit-exacta: los expertos se calculan con activaciones BF16 en aritmética entera exacta y un único redondeo, de modo que el resultado tiene los mismos bits independientemente de si el experto se ejecuta en VRAM, PCIe, CPU o SSD. Solo el drafter MTP, que propone tokens para verificación, se cuantiza adicionalmente. Además, la tabla n-gram PLE (320.001.536 filas) se distribuye como volumen separado leído en bloques aleatorios de 4 KiB desde NVMe, con cinco formatos de fila disponibles. El artefacto incluye un adaptador de bucle (Looped Qwen3.8-Flash-Next loop adapter) de Jason Titus, basado en alesha-pro y con licencia MIT.

## Capacidades

- Generación de texto conversacional multi-turno.
- Procesamiento de entrada imagen-texto (pipeline `image-text-to-text`) mediante torre de visión.
- Razonamiento y decodificación especulativa con drafter MTP propio y con el drafter externo DFlash2 (8-11 % más rápido que MTP, 26 % en código muestreado).
- Capacidades de código implícitas en el modelo base (la model card menciona decodificación sobre código muestreado).
- Soporte de tabla n-gram PLE para memorización léxica y de secuencias.
- Soporte de adaptador de bucle para reutilización de capas.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Experimentación local con MoE de gran escala: un investigador puede ejecutar un modelo de 48 capas y 512 expertos por capa en una sola RTX 5090, aprovechando el tiering SSD-RAM-VRAM de Infernix para estudiar el comportamiento del enrutamiento de expertos sin acceso a un clúster.
- Inferencia multimodal en estación de trabajo: gracias a la torre de visión y al pipeline image-text-to-text, se pueden procesar imágenes junto con texto en local para tareas de descripción, extracción de información o preguntas sobre documentos escaneados.
- Evaluación de decodificación especulativa: el artefacto permite comparar el drafter MTP integrado con el drafter DFlash2 externo usando `--draft-tokens auto`, útil para medir ganancias de throughput en distintos tipos de prompt.
- Investigación sobre cuantización bit-exacta: al preservar los códigos E4M3FN y las escalas BF16 de Qwen, sirve como referencia para validar que otras conversiones (4-bit, NVFP4) no degradan la calidad respecto al original.
- Prototipado de asistentes conversacionales con memoria léxica: la tabla n-gram PLE de 320 millones de filas permite experimentar con memorización de secuencias largas y recuperación de patrones sin entrenamiento adicional.
- Docencia y formación en sistemas de inferencia: el stack Infernix (C++/CUDA, tiering SSD, caché VRAM) es un caso práctico para explicar el reparto de cómputo entre GPU y CPU en modelos que exceden la VRAM disponible.
- Pruebas de adaptación por bucle: el loop adapter incluido permite estudiar la reutilización de capas y su efecto en calidad y latencia sobre un modelo MoE real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta datos de rendimiento relativo del drafter DFlash2 frente al MTP: 8-11 % más rápido con `--draft-tokens auto` y 26 % en código muestreado. Asimismo, indica que esta conversión FP8 es la más precisa para Infernix pero también la más lenta, y que las conversiones a 4 bits decodifican varias veces más rápido.

## Requisitos de hardware

- VRAM estimada: 32 GB en una RTX 5090; los expertos enrutados (112,6 GiB en FP8) exceden cualquier GPU de consumo y se reparten entre VRAM, RAM fijada, CPU y SSD.
- GPU recomendadas: RTX 5090 (32 GB, arquitectura Blackwell, requisito explícito del artefacto); no se documentan otras GPU compatibles.
- Cabe en GPU de consumo: sí, en RTX 5090, con el esquema de tiering de Infernix.
- Almacenamiento: los cinco ficheros del modelo suman unos 132,7 GB; los volúmenes n-gram van desde 29,1 GB (NVFP4) hasta 109,2 GB (BF16). Se recomienda NVMe para el volumen n-gram.
- Opciones de despliegue: exclusivamente el motor Infernix (`infernix-serve`), con builds que soporten `--draft-model` para el drafter DFlash2. No hay soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se conoce la mejora relativa del drafter DFlash2 frente al MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-FP8-Infernix | MoE 48 capas, 512 expertos top-10 (totales no disponibles) | no disponible | Referencia bit-exacta; más lento que conversiones 4-bit | qwen-community-1.0 | Hugging Face, solo motor Infernix |
| Qwen/Qwen3.8-Flash-Next-FP8 (original) | mismos que el artefacto | no disponible | Checkpoint de referencia de Qwen | qwen-community-1.0 | Hugging Face, formatos estándar |
| Qwen3.8-Flash-Next-NVIDIA-NVFP4-Infernix | mismos que el artefacto, cuantizado NVFP4 | no disponible | Decodifica varias veces más rápido que FP8 según la model card | qwen-community-1.0 | Hugging Face, motor Infernix |
| Qwen3.8-Flash-Next-DFlash2-Infernix | drafter de 776 MB | no disponible | 8-11 % más rápido que MTP (26 % en código) | no disponible | Hugging Face, motor Infernix |

## Limitaciones y advertencias

- La model card advierte que el artefacto, la receta de conversión, el motor y buena parte de la documentación se hicieron con IA y que es trabajo de aficionado, potencialmente incompleto o inexacto.
- Solo funciona con el motor Infernix; no es compatible con ecosistemas estándar como transformers, vLLM, llama.cpp u Ollama.
- Requiere una RTX 5090 (Blackwell) y almacenamiento NVMe para el volumen n-gram; el rendimiento depende críticamente de la velocidad del SSD y de la RAM disponible.
- Es la variante más lenta del conjunto Infernix; las conversiones a 4 bits decodifican varias veces más rápido.
- El drafter MTP está cuantizado adicionalmente, por lo que no es bit-exacto respecto al original.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información proporcionada.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia Qwen Community License 1.0: es necesario revisar sus términos antes de cualquier uso comercial; la model card no aclara restricciones específicas.
- El repositorio incluye un `config.json` solo para que el Hub cuente descargas; Infernix no lo lee, lo que puede confundir a herramientas estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wallawalla47/Qwen3.8-Flash-Next-FP8-Infernix
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8
- Motor Infernix: https://github.com/Wallawalla47/Infernix
- Drafter DFlash2 para Infernix: https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-DFlash2-Infernix
- Drafter DFlash2 original (Inco AI): https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2
- Volumen n-gram NVFP4: https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-Infernix
- Volumen n-gram NVFP4 (copia en Dense8): https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-Dense8-Infernix
- Volumen n-gram FP4-Local: https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-NVIDIA-FP4-Local-Infernix
