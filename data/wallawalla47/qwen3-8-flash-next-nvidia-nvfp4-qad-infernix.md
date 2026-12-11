# wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-QAD-Infernix

## Resumen

Qwen3.8-Flash-Next-NVIDIA-NVFP4-QAD-Infernix es un artefacto de inferencia publicado por wallawalla47 que empaqueta el checkpoint de cuantización y destilación con conciencia de cuantización (QAD) de NVIDIA, `nvidia/Qwen3.8-Flash-Next-NVFP4-QAD`, en el formato propietario del motor Infernix. El modelo subyacente es un transformer de tipo mezcla de expertos (MoE) multimodal de la familia Qwen3.8-Flash-Next, con 48 capas, 512 expertos enrutados por capa (top 10) y un experto compartido en NVFP4 por capa, además de un drafter MTP y capacidad de visión.

La relevancia del artefacto es práctica: demuestra que un modelo de 24.576 expertos enrutados (63,3 GiB) puede ejecutarse en una única GPU de consumo, una RTX 5090 de 32 GB, repartiendo los expertos entre una caché en VRAM, RAM del host fijada (pinned) y una tabla n-gram PLE de 52 GB leída desde NVMe. El motor Infernix es un runtime C++/CUDA desarrollado por el mismo autor, y el empaquetado es bit-exacto respecto al checkpoint de NVIDIA: los expertos NVFP4, las proyecciones MXFP8, los pesos BF16 y la tabla n-gram FP8 se conservan tal cual los almacena el checkpoint.

Se trata de trabajo de aficionado, tal como declara el propio autor, con soporte limitado a una versión concreta del motor (commit `eac2b3d8` de `main` o releases de Windows posteriores a `windows-2026.11.07`). No es un modelo para producción generalista, sino una pieza de infraestructura para quien quiera evaluar despliegues NVFP4 de gran escala en hardware Blackwell de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con 48 capas, 512 expertos enrutados por capa (top 10), experto compartido NVFP4 por capa, drafter MTP y torre de visión |
| Parametros totales | no disponible (el repositorio ocupa 78,0 GB; los expertos enrutados suman 63,3 GiB) |
| Parametros activos | no disponible (top 10 de 512 expertos enrutados por capa) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados y compartidos), MXFP8 (proyecciones GDN, atención e indexer), BF16 (mezcladores de hiperconexión, proyecciones PLE, mezclador final y `lm_head`), FP8 (tabla n-gram PLE) |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Open Model License (con aviso de atribución de la Qwen Community License 1.0) |
| Formato de pesos | `.infernix` (tres partes: 32 GB + 32 GB + 13,7 GB), más volumen n-gram externo de 52 GB en FP8 |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 48 capas con 512 expertos enrutados por capa y activación top 10, complementado por un experto compartido por capa y un drafter MTP (multi-token prediction). Incorpora además una torre de visión, lo que lo sitúa en la categoría image-text-to-text. La variante QAD de NVIDIA se obtuvo mediante 100 actualizaciones de optimizador de destilación con conciencia de cuantización a partir de un profesor BF16 congelado, y cuantiza más componentes que la release NVFP4 original: los expertos compartidos pasan de BF16 a NVFP4 y las proyecciones GDN, de atención y del indexer pasan a MXFP8 (el indexer queda congelado). La tabla n-gram PLE, el drafter MTP, la visión, los routers y el `lm_head` se mantienen congelados desde la release NVFP4.

La conversión a Infernix es bit-exacta: no se recuantiza nada, se reempaqueta el checkpoint de NVIDIA conservando su aritmética de 4 bits para los expertos. El motor ejecuta el experto compartido NVFP4 como un registro de experto adicional por capa, residente en VRAM, reutilizando la aritmética de 4 bits y las escalas de activación de los expertos enrutados. Los 24.576 expertos enrutados se reparten entre una caché en VRAM (los calientes) y RAM del host fijada (el resto), y la CPU calcula parte de los fallos de caché de cada capa. La tabla PLE n-gram de 52 GB se lee desde un SSD NVMe. El repositorio incluye además un adaptador de bucle Looped Qwen3.8-Flash-Next (MIT, de Jason Titus) y material de ablación.

## Capacidades

- Generación de texto conversacional multi-turno.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text, torre de visión integrada).
- Razonamiento y decodificación con drafter MTP: el modelo completo verifica cada borrador, de modo que el drafting solo afecta a la velocidad, no a la calidad.
- Mezcla de expertos con enrutamiento top 10 sobre 512 expertos por capa, lo que permite especialización por dominio a costa de un coste de memoria elevado.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Evaluación de despliegues NVFP4 a gran escala en hardware de consumo: el artefacto permite ejecutar un MoE de 24.576 expertos en una RTX 5090, lo que sirve para medir el comportamiento real de la aritmética NVFP4 y del reparto VRAM/RAM/NVMe antes de invertir en hardware de centro de datos.
- Investigación sobre cuantización con conciencia de cuantización: al conservar bit-exacto el checkpoint QAD de NVIDIA, permite comparar la calidad (perplejidad 3,4422 reportada por el autor) frente a la release NVFP4 sin QAD y frente a la variante Dense8, aislando el efecto de la receta de cuantización.
- Procesamiento de documentos con imagen y texto: la torre de visión y el pipeline image-text-to-text permiten extraer y razonar sobre contenido de capturas, formularios o diagramas en un flujo conversacional.
- Prototipado de asistentes conversacionales con contexto largo: el modelo base está pensado para conversación multi-turno; la longitud de contexto concreta no está disponible, por lo que debe validarse empíricamente antes de usarlo en producción.
- Benchmarking de motores de inferencia: Infernix frente a vLLM sobre GB300 (la validación oficial de NVIDIA) permite comparar latencias y throughput en configuraciones muy distintas (254,0-269,4 tok/s en la variante Dense8 según el autor).
- Estudio de decodificación especulativa con MTP: el drafter MTP incluido y la verificación completa por parte del modelo permiten medir la ganancia de velocidad del drafting sin riesgo de degradar la salida.
- Reproducción de recetas de empaquetado: el archivo `conversion.json` documenta fuentes, métodos y formatos por objeto, lo que facilita replicar el pipeline para otros checkpoints NVFP4.

## Benchmarks y rendimiento

| Metrica | Este artefacto | Dense8 (variante del mismo autor) |
|---|---|---|
| Perplejidad | 3,4422 | 3,4385 |
| Throughput (tok/s), ejecución 1 | 249,4 | 254,0 |
| Throughput (tok/s), ejecución 2 | 250,8 | 269,4 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. NVIDIA reporta que no hay una ganancia de precisión estadísticamente establecida del QAD frente a la misma receta sin QAD, y no evaluó MTP sobre estos pesos. La validación oficial de NVIDIA se hizo en GB300 con vLLM y MTP desactivado.

## Requisitos de hardware

- VRAM: 32 GB en una RTX 5090, insuficiente para los 78 GB del repositorio; el motor reparte los 63,3 GiB de expertos enrutados entre caché VRAM y RAM del host fijada.
- RAM del host: necesaria para alojar los expertos no residentes en VRAM; la cantidad exacta no está disponible.
- Almacenamiento: SSD NVMe obligatorio para el volumen n-gram PLE de 52 GB en FP8, que se pasa con `--ngram-volume`.
- GPU recomendadas: RTX 5090 (32 GB, arquitectura Blackwell) es el objetivo declarado; otras GPU Blackwell con soporte NVFP4 no están validadas en la información disponible.
- Cabe en GPU de consumo: sí, en RTX 5090, con el reparto descrito.
- Opciones de despliegue: exclusivamente el motor Infernix (C++/CUDA), compilado desde `main` en el commit `eac2b3d8` o posterior, o una release de Windows posterior a `windows-2026.11.07`. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 249,4-250,8 tok/s en las dos ejecuciones reportadas por el autor para este artefacto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Despliegue |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-NVIDIA-NVFP4-QAD-Infernix (este) | no disponible (78 GB en disco) | no disponible | NVFP4 + MXFP8 + BF16 + FP8 | NVIDIA Open Model License | Solo Infernix, RTX 5090 |
| Qwen3.8-Flash-Next-NVIDIA-NVFP4-QAD (NVIDIA) | no disponible | no disponible | NVFP4 + BF16 + FP8 | NVIDIA Open Model License | vLLM en GB300 |
| Qwen3.8-Flash-Next-NVIDIA-NVFP4-QAD-Dense8-Infernix | no disponible | no disponible | NVFP4 + MXFP8 + 8 bits + FP8 | NVIDIA Open Model License | Solo Infernix, RTX 5090 |
| Qwen3.8-Flash-Next-NVFP4 (NVIDIA, sin QAD) | no disponible | no disponible | NVFP4 + BF16 | NVIDIA Open Model License | vLLM |

La comparativa se limita a variantes del mismo modelo base porque la información disponible no incluye datos de modelos de otras familias con los que contrastar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Trabajo de aficionado: el propio autor advierte que el artefacto, la receta de conversión, el motor y buena parte de la model card se generaron con IA y probablemente no estén completos ni sean del todo exactos.
- Dependencia estricta del motor: solo funciona con Infernix en versiones concretas; compilaciones anteriores fallan al arrancar con el error "missing logical parameter text/layers/0/moe/shared/gate".
- Requiere un volumen n-gram externo de 52 GB que no está en el repositorio; sin él el modelo no es funcional.
- Licencia NVIDIA Open Model License: no es una licencia de código abierto permisiva; deben revisarse las condiciones de uso comercial y la atribución de la Qwen Community License 1.0 antes de cualquier despliegue productivo.
- Idiomas soportados no documentados: no hay garantía de cobertura multilingüe.
- Longitud de contexto no documentada: no debe asumirse una ventana concreta sin validación empírica.
- Riesgo de alucinación: no evaluado en la información disponible; el modelo base es un modelo de lenguaje generativo y presenta los riesgos habituales.
- Sesgos: no documentados en la información disponible.
- NVIDIA no reporta ganancia de precisión estadísticamente establecida del QAD, y no evaluó MTP sobre estos pesos; las cifras de throughput son del autor, no de un tercero independiente.
- El rendimiento depende críticamente del almacenamiento NVMe y de la cantidad de RAM del host; configuraciones inferiores degradarán el throughput de forma no cuantificada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-QAD-Infernix
- Modelo base: https://huggingface.co/nvidia/Qwen3.8-Flash-Next-NVFP4-QAD
- Release NVFP4 sin QAD: https://huggingface.co/nvidia/Qwen3.8-Flash-Next-NVFP4
- Variante Dense8: https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-QAD-Dense8-Infernix
- Volumen n-gram PLE: https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-Infernix/blob/main/Qwen3.8-Flash-Next-NVIDIA-NVFP4-Infernix.ngram
- Motor Infernix: https://github.com/Wallawalla47/Infernix
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Documentación del volumen n-gram: `NGRAM-VOLUME.md` en el repositorio
