# wallawalla47/Qwen4-35B-A3B-NVIDIA-NVFP4-Infernix

## Resumen

Qwen4-35B-A3B-NVIDIA-NVFP4-Infernix es un empaquetado del modelo multimodal Qwen4-35B-A3B (desarrollado por Qwen/Alibaba) en la cuantización NVFP4 publicada por NVIDIA, adaptado por el usuario wallawalla47 para su motor de inferencia propio, Infernix, escrito en C++/CUDA. El objetivo del artefacto es ejecutar el modelo completo en una única GPU de consumo NVIDIA RTX 5090 (32 GB de VRAM), manteniendo todos los expertos enrutados residentes en memoria de vídeo.

Se trata de un modelo de arquitectura MoE (Mixture of Experts) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, según la nomenclatura A3B. La conversión es bit-exacta respecto al checkpoint NVFP4 de NVIDIA: los pesos del modelo principal y de la torre de visión se almacenan sin cambios, y solo los drafters (MTP y DFlash2) se recuantizan. El repositorio ocupa 26,0 GB e incluye en un único archivo el modelo de texto, el drafter MTP de Qwen, el drafter DFlash2 de RadixArk, la torre de visión, una cabeza de propuesta para decodificación especulativa y copias de 2 bits de las cabezas.

La relevancia del artefacto radica en que demuestra la viabilidad de servir un MoE multimodal de 35B en hardware de consumo mediante cuantización NVFP4 (formato de 4 bits nativo de las GPU Blackwell) combinada con decodificación especulativa y tablas de embeddings n-gram (PLE) en volúmenes externos. El autor advierte explícitamente de que es trabajo amateur generado en gran parte con asistencia de IA y que puede contener errores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con embeddings por capa (PLE) y torre de visión; incluye drafters MTP y DFlash2 para decodificación especulativa |
| Parametros totales | 35B (según nomenclatura Qwen4-35B-A3B) |
| Parametros activos | ~3B (según nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (pesos principales y torre de visión); drafters recuantizados; cabezas en 2 bits; tabla n-gram en FP8 o BF16 P12 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.infernix` (formato propietario del motor Infernix, 25.975.725.312 bytes) + volumen `.ngram` externo |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture of Experts con 35B parámetros totales y unos 3B activos por token, complementada con una torre de visión para entrada imagen-texto y con embeddings por capa (PLE, per-layer embeddings) que consultan una tabla n-gram de 160.003.584 filas. Esta tabla n-gram no está incluida en el repositorio: el motor Infernix la lee de un volumen externo (`.ngram`) mediante el parámetro `--ngram-volume`, y puede mantenerla residente en RAM con `--ngram-residency`. El autor recomienda alojarla en una unidad NVMe.

El checkpoint de NVIDIA almacena la tabla n-gram en FP8 con una escala compartida de 0.005126953125 entre sus 128 fragmentos. El autor verificó (2026-12-15) que esa tabla es byte a byte idéntica a la tabla FP8 de RadixArk ya publicada como `Qwen4-35B-A3B-NVFP4-Infernix.ngram`, y que coincide exactamente con la tabla BF16 de Qwen cuantizada por tensor (escala = magnitud máxima / 448, división en FP32, redondeo al más cercano). El artefacto incluye además decodificación especulativa mediante dos drafters: el MTP drafter republicado por Qwen y el drafter DFlash2 de RadixArk, más una cabeza de propuesta para `--lm-head-draft`. No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional en modo multimodal imagen-texto (pipeline `image-text-to-text`).
- Razonamiento y generación de código, heredados del modelo base Qwen4-35B-A3B (capacidades específicas no detalladas en la información disponible).
- Comprensión de imágenes mediante la torre de visión incluida en el artefacto.
- Decodificación especulativa con dos drafters (MTP y DFlash2) para acelerar la generación.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de pensamiento (thinking): no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en una RTX 5090: el artefacto está diseñado y ajustado para ejecutar el modelo completo en una única GPU Blackwell de 32 GB, con todos los expertos enrutados residentes en VRAM, lo que permite desplegar un MoE de 35B en un equipo de escritorio sin necesidad de clúster.
- Asistente multimodal de escritorio: con la torre de visión integrada, el modelo puede procesar consultas sobre imágenes (capturas de pantalla, documentos escaneados, fotografías) y responder en conversación multi-turno, todo dentro de una sola máquina.
- Aceleración de generación mediante decodificación especulativa: los drafters MTP y DFlash2 incluidos en el artefacto permiten aumentar el throughput en prompts donde se aceptan borradores, útil para aplicaciones interactivas sensibles a la latencia.
- Evaluación de cuantización NVFP4: investigadores interesados en el impacto de NVFP4 sobre modelos MoE pueden usar este artefacto como referencia bit-exacta frente al checkpoint de NVIDIA, con métricas de divergencia KL publicadas por el autor (KL +1,8 % respecto al modelo oficial de Qwen).
- Experimentación con tablas PLE n-gram: el diseño con volumen externo permite probar distintas tablas (FP8 de NVIDIA/RadixArk, BF16 P12 sin pérdida o FP8 de Qwen) sin modificar el artefacto principal, útil para estudiar el efecto de la cuantización de embeddings en la calidad.
- Desarrollo de motores de inferencia CUDA: el repositorio incluye el informe de conversión por tensor (`conversion.json`) y el código del motor en GitHub, sirviendo como caso de estudio para implementar kernels NVFP4 y decodificación especulativa en C++/CUDA.
- Prototipado de pipelines de visión-lenguaje en local: para desarrolladores que quieren validar ideas de aplicaciones imagen-texto sin depender de API externas ni de GPUs de centro de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica mediciones propias de rendimiento y calidad:

| Metrica | Valor |
|---|---|
| Velocidad de decodificación plana (sin draft) | 235 tok/s en RTX 5090 |
| Velocidad con decodificación especulativa | variable según la tasa de aceptación de borradores por prompt |
| Divergencia KL respecto a Qwen4-35B-A3B oficial | +1,8 % (expertos NVFP4 de NVIDIA frente a los de RadixArk, cálculo exacto) |
| Alternativa Dense8 (comparativa del autor) | 340 tok/s planos a cambio de 3-6 % más de KL y 2,0 GB menos de tamaño |

## Requisitos de hardware

- VRAM estimada: 26,0 GB para el artefacto `.infernix`; el volumen n-gram FP8 añade 20.480.462.848 bytes (unos 19,1 GiB) que pueden residir en disco NVMe o en RAM con `--ngram-residency`.
- GPU objetivo: NVIDIA RTX 5090 (Blackwell, 32 GB), plataforma sobre la que el autor compiló y ajustó el motor.
- Compatibilidad con otras GPU: requiere soporte NVFP4, por lo que en principio queda restringido a la generación Blackwell (RTX 5090 y GPU de centro de datos Blackwell); no se indica compatibilidad con Ampere, Ada ni Hopper.
- Cabe en GPU de consumo: sí, específicamente en RTX 5090 con todos los expertos residentes en VRAM.
- Opciones de despliegue: motor Infernix (C++/CUDA, repositorio en GitHub del autor), compilado en la rama `main` en el commit `755e91aa7` (2026-12-15). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 235 tok/s en decodificación plana sobre RTX 5090; el throughput con draft depende de la aceptación de borradores. No se proporcionan datos de latencia por petición.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVIDIA-NVFP4-Infernix (este) | 35B totales / ~3B activos | no disponible | 235 tok/s planos en RTX 5090; KL +1,8 % vs Qwen oficial | Apache 2.0 | Hugging Face, formato `.infernix` |
| Qwen4-35B-A3B-NVIDIA-NVFP4-Dense8-Infernix | 35B totales / ~3B activos | no disponible | 340 tok/s planos; KL +3-6 % | Apache 2.0 | Hugging Face, formato `.infernix` (2,0 GB más pequeño) |
| nvidia/Qwen4-35B-NVFP4 | 35B totales / ~3B activos | no disponible | no disponible | no disponible en la información proporcionada | Hugging Face (checkpoint base de NVIDIA) |
| Qwen/Qwen4-35B-A3B | 35B totales / ~3B activos | no disponible | referencia oficial (BF16) | no disponible en la información proporcionada | Hugging Face |

## Limitaciones y advertencias

- El autor declara explícitamente que el artefacto, la receta de conversión, el motor y la mayor parte de la model card fueron creados con asistencia de IA (principalmente Claude Opus 5.5), que es trabajo amateur y que probablemente no esté completo ni sea totalmente preciso.
- El artefacto no es autónomo: requiere un volumen n-gram externo (`.ngram`) que no está en este repositorio; sin él, el motor no puede ejecutar el modelo.
- La cuantización NVFP4 introduce divergencia respecto al modelo oficial de Qwen (KL +1,8 % medido por el autor), lo que puede afectar a tareas sensibles a la precisión.
- Los drafters se recuantizan en la conversión; aunque el autor indica que no cambian la salida de una petición individual, su efecto en decodificación especulativa depende de la tasa de aceptación.
- La tabla n-gram FP8 de NVIDIA difiere de la tabla BF16 original de Qwen en los valores cuantizados; el autor ofrece una versión BF16 P12 sin pérdida para quienes necesiten los valores originales.
- Restricción de hardware: requiere GPU con soporte NVFP4 (Blackwell); no hay indicios de que funcione en GPU anteriores.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre el artefacto.
- Sesgos conocidos, riesgo de alucinación y limitaciones de idioma: no disponibles en la información proporcionada.
- La fecha de creación del repositorio (2026-12-15) y el modelo base (Qwen4) indican que se trata de un artefacto muy reciente, con 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wallawalla47/Qwen4-35B-A3B-NVIDIA-NVFP4-Infernix
- Modelo base NVIDIA: https://huggingface.co/nvidia/Qwen4-35B-NVFP4
- Modelo Qwen original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Infernix: https://github.com/Wallawalla47/Infernix
- Drafter DFlash2 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Alternativa Dense8: https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-NVIDIA-NVFP4-Dense8-Infernix
- Volumen n-gram BF16 P12: https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-NVFP4-Infernix/blob/main/Qwen4-35B-A3B-BF16-P12.ngram
- Volumen n-gram FP8 de Qwen: https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-FP8-Infernix/blob/main/Qwen4-35B-A3B-FP8-Infernix.ngram
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
