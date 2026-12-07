# wallawalla47/Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-Infernix

## Resumen

Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-Infernix es un artefacto de inferencia empaquetado por el usuario wallawalla47 para Infernix, un motor de inferencia en C++/CUDA. No se trata de un modelo entrenado desde cero, sino de una conversión al formato propietario `.infernix` de la cuantización IQ3_S del modelo Qwen3.8-Flash-Next, publicada originalmente en formato GGUF por ISTA-DASLab bajo la receta GSQ con asignación de bits por tensor de RCO. El resultado conserva todos los tensores del GGUF bit a bit y los ejecuta con activaciones BF16 en aritmética entera exacta.

El modelo subyacente es un transformer de tipo mezcla de expertos (MoE) con 48 capas y 512 expertos enrutados por capa, de los cuales se activan los 10 mejores (top-10). El total de expertos enrutados asciende a 24.576, con un peso de 46,9 GiB en el artefacto. Incorpora además un cabezal de predicción multietapa (MTP) para decodificación especulativa y capacidades de visión, lo que lo sitúa en la categoría multimodal image-text-to-text.

La relevancia de este artefacto es fundamentalmente práctica: demuestra que un modelo MoE de esta escala puede ejecutarse en una única GPU de consumo RTX 5090 de 32 GB, manteniendo los expertos fríos en RAM del host y leyendo la tabla n-gram PLE desde un volumen NVMe. Está pensado para un nicho muy concreto de entusiastas con hardware específico (Blackwell, RTX 5090, 96 GB de RAM) y no como una alternativa de despliegue generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 48 capas, 512 expertos enrutados por capa (top-10), cabezal MTP y visión |
| Parametros totales | no disponible (24.576 expertos enrutados, 46,9 GiB en el artefacto) |
| Parametros activos | 10 de 512 expertos por capa (top-10) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_S (modelo), IQ4_NL (tabla n-gram PLE); volumen n-gram alternativo en FP8, BF16, BF16 P12 y NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (Qwen Community License 1.0), con componentes Apache 2.0 |
| Formato de pesos | `.infernix` (propietario, dos partes), `.ngram` (volumen PLE), GGUF de origen |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer MoE con 48 capas y 512 expertos enrutados por capa, activando los 10 mejores en cada paso (top-10). El artefacto incluye además un cabezal MTP (multi-token prediction) que actúa como borrador para decodificación especulativa, y capacidades de visión que lo habilitan para tareas image-text-to-text. La tabla n-gram PLE (probabilistic lookup embedding) cuenta con 320.001.536 filas y se distribuye como volumen separado, no dentro de los archivos del modelo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO, ya que la model card del artefacto se centra exclusivamente en el proceso de conversión y empaquetado, no en el entrenamiento del modelo original. La innovación técnica destacable de este artefacto es el motor Infernix: mantiene los 24.576 expertos enrutados (46,9 GiB) en RAM del host anclada, usa una caché en VRAM para los expertos calientes, hace que la CPU compute parte de los fallos de cada capa y lee la tabla n-gram PLE desde NVMe. Cada tensor GGUF se conserva bit a bit y se computa con activaciones BF16 en aritmética entera exacta, de modo que cada salida es la suma exacta de los pesos GGUF por las activaciones, redondeada una sola vez, garantizando los mismos bits independientemente de dónde se ejecute el experto (VRAM, PCIe, CPU) y del tamaño de lote. Esto difiere de llama.cpp, que redondea las activaciones a 8 bits y produce logits ligeramente distintos.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline image-text-to-text).
- Procesamiento de imágenes junto con texto (multimodal).
- Razonamiento y decodificación especulativa mediante cabezal MTP propio o el drafter externo DFlash2.
- Decodificación especulativa con DFlash2: 8-11 % más rápida que el MTP propio con `--draft-tokens auto`, y hasta un 26 % en código con muestreo.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.
- Ejecución con aritmética entera exacta sobre pesos GGUF, con resultados deterministas respecto al formato de origen.

## Casos de uso

- Inferencia local de un MoE multimodal en una única RTX 5090: el artefacto está diseñado explícitamente para ejecutarse en 32 GB de VRAM con los expertos fríos en RAM del host, lo que permite probar un modelo de escala grande en hardware de consumo.
- Investigación sobre cuantización y fidelidad numérica: al conservar los tensores bit a bit y computar en aritmética entera exacta, sirve para comparar logits frente a llama.cpp y estudiar el impacto del redondeo de activaciones a 8 bits.
- Evaluación de decodificación especulativa: permite comparar el cabezal MTP integrado con el drafter DFlash2 externo en términos de velocidad de decodificación (8-11 % de mejora, 26 % en código muestreado).
- Despliegue de un asistente conversacional multimodal con contexto de imágenes: el pipeline image-text-to-text habilita diálogos que combinan texto e imagen en un entorno local.
- Pruebas de motores de inferencia alternativos: Infernix compite con llama.cpp, vLLM y otros; este artefacto permite medir latencia, throughput y uso de memoria de un motor C++/CUDA orientado a MoE con offload a host.
- Experimentación con tablas n-gram PLE: el volumen `.ngram` separado permite probar distintas precisiones (FP8, BF16, BF16 P12, NVFP4, IQ4_NL) y medir su efecto en calidad y velocidad, con lectura en bloques aleatorios de 4 KiB desde NVMe.
- Reproducción de un pipeline de conversión GGUF a formato propietario: el archivo `conversion.json` documenta fuentes, métodos y formatos por objeto, útil para quien quiera replicar el proceso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM: 32 GB en una RTX 5090; los 24.576 expertos enrutados (46,9 GiB) residen en RAM del host anclada, con una caché en VRAM para los expertos calientes.
- RAM del host: se mencionan 96 GB para mantener en memoria la tabla n-gram IQ4_NL de 29 GB; sin ella, la tabla se lee desde NVMe.
- Almacenamiento: se recomienda NVMe para el volumen n-gram (lectura en bloques aleatorios de 4 KiB).
- GPU recomendadas: RTX 5090 (32 GB, arquitectura Blackwell) es el objetivo declarado; otras GPU no se mencionan.
- ¿Cabe en GPU de consumo? Sí, en RTX 5090 según el autor; no se indica compatibilidad con otras GPU de consumo.
- Opciones de despliegue: Infernix (motor C++/CUDA propietario, `infernix-serve`); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: no disponibles de forma absoluta; solo se indica la mejora relativa del drafter DFlash2 (8-11 % y 26 % en código muestreado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-Infernix (este) | MoE 48 capas, 512 expertos/capa, top-10 | no disponible | sin benchmarks publicados | qwen-community-1.0 | Hugging Face, formato `.infernix` |
| ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF (origen) | mismos pesos, cuantización IQ3_S | no disponible | sin benchmarks publicados | Apache 2.0 (según NOTICE) | Hugging Face, GGUF |
| Qwen3.8-Flash-Next-NVIDIA-NVFP4-Infernix | mismos pesos, cuantización NVFP4 | no disponible | sin benchmarks publicados | qwen-community-1.0 | Hugging Face, `.infernix` |
| Qwen3.8-Flash-Next-DFlash2-Infernix (drafter) | 776 MB, drafter especulativo | no disponible | 8-11 % más rápido que MTP | no disponible | Hugging Face, `.infernix` |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estas variantes.

## Limitaciones y advertencias

- El propio autor advierte que el artefacto, la receta de conversión, el motor y buena parte de la model card fueron generados con IA (mayoritariamente Claude Opus 5.5) y que es trabajo de aficionado, probablemente incompleto o inexacto.
- La licencia Qwen Community License 1.0 impone restricciones para uso comercial; conviene revisar el texto completo antes de cualquier despliegue en producción.
- El formato `.infernix` es propietario y solo lo lee el motor Infernix; no es portable a llama.cpp, vLLM ni Ollama.
- Requiere hardware muy específico: RTX 5090 (Blackwell), 96 GB de RAM para mantener la tabla n-gram en memoria y NVMe para el volumen n-gram.
- El artefacto está dividido en dos partes que deben mantenerse en el mismo directorio; se pasa la parte 1 al motor.
- La tabla n-gram PLE no está incluida en los archivos del modelo y debe descargarse por separado; la recomendada es la FP8 (52,4 GB).
- No se dispone de información sobre sesgos, riesgo de alucinación, limitaciones de contexto o idioma del modelo subyacente.
- El rendimiento relativo del drafter DFlash2 se mide frente al MTP propio, no frente a otros motores.
- La fecha de creación (2026-10-18) y actualización (2026-12-07) son posteriores a la fecha actual, lo que sugiere posibles inconsistencias en los metadatos del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wallawalla47/Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-Infernix
- Modelo base GGUF: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Motor Infernix: https://github.com/Wallawalla47/Infernix
- Drafter DFlash2 para Infernix: https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-DFlash2-Infernix
- Drafter DFlash2 original (Inco AI): https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2
- Volumen n-gram FP8 recomendado: https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-Infernix/blob/main/Qwen3.8-Flash-Next-NVIDIA-NVFP4-Infernix.ngram
- Volumen n-gram BF16: https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-FP8-Infernix/blob/main/Qwen3.8-Flash-Next-BF16.ngram
- Volumen n-gram NVFP4: https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-NVIDIA-FP4-Local-Infernix/blob/main/Qwen3.8-Flash-Next-NVIDIA-FP4-Local-Infernix.ngram
