# WaveCut/Muse-Glimmer-1.5-30B-NVFP4-NInfer-all

## Resumen

Muse Glimmer 1.5 30B NVFP4 NInfer-all es una conversión al formato propietario NInfer v4 del modelo Muse Glimmer 1.5 30B de Meta, un modelo denso de 30.000 millones de parámetros con capacidad de lectura de texto, imágenes y vídeo, publicado el 18 de diciembre de 2026 bajo licencia Apache-2.0. La conversión la firma el usuario WaveCut y está empaquetada como un único fichero `.ninfer` de 17,98 GiB que integra el modelo de texto, la torre de visión y el drafter DFlash2 de la release original.

El interés de esta ficha radica en que no se trata de un modelo nuevo, sino de un artefacto de despliegue optimizado para el runtime NInfer-all, con pesos NVFP4 (E2M1 con escalas de bloque E4M3 y multiplicador FP32 en las matrices de texto, MXFP8 en la torre de visión) y decodificación especulativa mediante DFlash2. El modelo base está orientado a tareas image-text-to-text y, según la model card, corre en una única GPU NVIDIA, incluyendo tarjetas de consumo como la RTX 3090 de 24 GB.

Es relevante ahora porque demuestra la viabilidad de servir un modelo multimodal de 30B en cuantización de 4 bits con contexto de 128K tokens en hardware de gama alta para consumidores, con tasas de decodificación que llegan a 208,6 tok/s en una RTX 5090 gracias al drafting.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (texto + visión) con drafter DFlash2 para decodificación especulativa |
| Parámetros totales | 30.000 millones (modelo base Muse Glimmer 1.5 30B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 131.072 tokens en los ejemplos de la model card (contexto probado de 65.536 tokens en benchmarks) |
| Tipos de cuantización | NVFP4 (E2M1 con escalas E4M3 y multiplicador FP32) en matrices de texto; MXFP8 (E8M0) y NVFP4 fc1 en la torre de visión; BF16 en tensores selectos; caché KV en F16 o `sk4v4` |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.ninfer` (NInfer v4), fichero único de 17,98 GiB; el modelo base está en NVFP4 |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 30.000 millones de parámetros con torre de visión integrada, capaz de procesar texto, imágenes y vídeo. La conversión NInfer v4 preserva los pesos NVFP4 originales de Meta tal cual: cada matriz de texto mantiene sus códigos E2M1, sus escalas de bloque E4M3 y su multiplicador FP32, y los MLP conservan sus escalas de entrada calibradas. La torre de visión mantiene sus matrices MXFP8 con escalas E8M0, su fc1 en NVFP4 y sus tensores BF16. La tabla de tokens y la cabeza de salida ganan 64 filas de ceros hasta alcanzar 202.112 entradas. El fichero incluye además el tokenizador y la plantilla de chat de la release original.

La innovación técnica destacable es la integración del drafter DFlash2 dentro del mismo fichero: conserva sus palabras NVFP4 y su convolución y selector en BF16. DFlash2 funciona como modelo asistente para decodificación especulativa, con 4 borradores por ronda y una búsqueda de contexto de 8. Según los datos de la model card, esto casi duplica la tasa de decodificación respecto a la generación sin borradores (por ejemplo, de 117,1 a 208,6 tok/s en una RTX 5090). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto y razonamiento con modo de esfuerzo de razonamiento configurable (`--reasoning-effort`).
- Comprensión de imágenes y vídeo (pipeline image-text-to-text).
- Procesamiento de contexto largo: hasta 131.072 tokens con caché KV en F16 o en formato `sk4v4`.
- Decodificación especulativa integrada mediante el drafter DFlash2, con 4 borradores por ronda.
- Soporte de cuantización NVFP4 para inferencia de bajo consumo de memoria en GPU NVIDIA.
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- **Análisis de documentos extensos con imágenes**: el modelo puede procesar hasta 131.072 tokens de contexto, lo que permite introducir informes, contratos o artículos científicos completos junto con figuras y tablas, y hacer preguntas sobre el conjunto sin fragmentar el documento.
- **Servicio de inferencia multimodal en una sola GPU de consumo**: con 20,5 GiB de pesos (incluyendo torre de visión y drafter), cabe en una RTX 3090 de 24 GB, lo que permite desplegar un asistente multimodal en estaciones de trabajo sin GPU de datacenter.
- **Generación de descripciones y etiquetado de vídeo**: la capacidad image-text-to-text con soporte de vídeo permite generar descripciones, transcripciones de escenas o metadatos para pipelines de catalogación de contenido audiovisual.
- **Chat interactivo de baja latencia**: gracias a DFlash2, la decodificación alcanza 208,6 tok/s en una RTX 5090 y 83,3 tok/s en una RTX 3090 con 4.097 tokens de entrada, lo que hace viable un chatbot multimodal con respuesta casi instantánea.
- **Procesamiento por lotes de alto rendimiento**: con tasas de prompt de 9.800 tok/s en RTX 5090 y 927 tok/s en RTX 3090, el modelo es adecuado para tareas de extracción de información o clasificación sobre grandes volúmenes de documentos e imágenes.
- **Prototipado e investigación en cuantización NVFP4**: al preservar los pesos NVFP4 originales de Meta con sus escalas y multiplicadores, el artefacto sirve como referencia reproducible para estudiar el impacto de la cuantización de 4 bits en modelos multimodales de 30B.
- **Evaluación de decodificación especulativa**: la integración del drafter DFlash2 en el mismo fichero facilita comparar rendimiento con y sin drafting en distintas GPU y longitudes de contexto.

## Benchmarks y rendimiento

La model card proporciona datos de rendimiento medidos con NInfer-all 2026-12-19.6, con una petición greedy de 128 tokens nuevos y contexto de 65.536 tokens:

| GPU | Matrices | Tokens de entrada | Primer token | Prompt tok/s | Decode tok/s | Drafting por defecto, tok/s |
|---|---|---:|---:|---:|---:|---:|
| RTX 5090, 600 W | W4A4 MLPs | 4.097 | 0,42 s | 9.800 | 117,1 | 208,6 |
| RTX 5090, 600 W | W4A4 MLPs | 64.000 | 8,0 s | 7.970 | 109,0 | 175,1 |
| RTX 3090, 390 W | W4A16 | 4.097 | 4,4 s | 927 | 55,8 | 83,3 |
| RTX 3090, 390 W | W4A16 | 64.000 | 74,5 s | 859 | 50,7 | 74,0 |
| Tesla V100-SXM2 32 GB, 300 W | W4A16 | 4.097 | 3,8 s | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: 20,5 GiB de pesos en una RTX 3090 de 24 GB, incluyendo torre de visión y drafter (2,6 GiB corresponden al drafter). Con una secuencia y caché F16 de 131.072 tokens quedan 1,38 GiB libres; con caché `sk4v4` a 131.072 tokens quedan 3,08 GiB.
- **GPU recomendadas**: RTX 5090 (600 W) para máximo rendimiento con matrices W4A4; RTX 3090 (390 W) con matrices W4A16; Tesla V100-SXM2 de 32 GB (300 W) también probada.
- **Cabe en GPU de consumo**: sí, en RTX 3090 de 24 GB y superiores.
- **Opciones de despliegue**: exclusivamente NInfer-all 2026-12-19.6 o posterior, con builds para Linux y Windows o la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: primer token de 0,42 s en RTX 5090 con 4.097 tokens de entrada y 8,0 s con 64.000; decodificación de 117,1 a 208,6 tok/s en RTX 5090 y de 55,8 a 83,3 tok/s en RTX 3090 según uso de drafting.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B NVFP4 NInfer-all | 30B denso | 131.072 tokens | 208,6 tok/s en RTX 5090 con drafting | Apache-2.0 | Solo NInfer-all |
| Muse Glimmer 1.5 30B NVFP4 (original) | 30B denso | No disponible | No disponible | Apache-2.0 | Pesos NVFP4 en Hugging Face |
| Muse Glimmer 1.5 30B Uncensored NVFP4 NInfer-all | 30B denso | No disponible | No disponible | No disponible | NInfer-all |

La información disponible no permite comparar con modelos de otros fabricantes de la misma categoría (30B multimodales) porque no se proporcionan datos de esos modelos. La comparativa se limita a las variantes del propio Muse Glimmer 1.5 30B.

## Limitaciones y advertencias

- **Dependencia de runtime**: el fichero `.ninfer` solo funciona con NInfer-all 2026-12-19.6 o posterior; no es compatible con vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad.
- **Idiomas**: no se especifican los idiomas soportados, por lo que no se puede garantizar el rendimiento en castellano sin evaluación previa.
- **Sesgos**: no se documentan sesgos conocidos en la información disponible.
- **Alucinación**: no hay datos sobre tasas de alucinación; como modelo generativo de 30B, es esperable que pueda producir contenido incorrecto, especialmente en contextos largos.
- **Licencia**: Apache-2.0 permite uso comercial, pero el modelo base es de Meta y la conversión es de un tercero (WaveCut); conviene verificar los términos de la release original.
- **Hardware**: el rendimiento en RTX 3090 con contextos largos es notablemente inferior (74,5 s hasta el primer token con 64.000 tokens de entrada frente a 8,0 s en RTX 5090).
- **Formato propietario**: la conversión no es un formato estándar (safetensors o GGUF), lo que dificulta la inspección y el reempaquetado con herramientas habituales.
- **Soporte**: el proyecto NInfer-all depende de financiación del autor, según indica la propia model card, lo que supone un riesgo de continuidad.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/WaveCut/Muse-Glimmer-1.5-30B-NVFP4-NInfer-all)
- [Pesos originales NVFP4 de Meta](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4)
- [Drafter original](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant)
- [Modelo base Muse Glimmer 1.5 30B](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B)
- [Variante Uncensored en NInfer v4](https://huggingface.co/WaveCut/Muse-Glimmer-1.5-30B-Uncensored-NVFP4-NInfer-all)
- [Repositorio NInfer-all en GitHub](https://github.com/iamwavecut/ninfer-all)
- [Release NInfer-all 2026-12-19.6](https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-19.6)
- [Guía de Muse Glimmer en NInfer-all](https://iamwavecut.github.io/ninfer-all/docs/muse-glimmer.html)
- [Contacto del autor](https://selit.ski/#contact)
