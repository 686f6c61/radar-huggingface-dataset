# sagarsishir51/Nep-CLIP

## Resumen

Nep-CLIP es un modelo vision-lenguaje que adapta CLIP al nepalí sustituyendo su codificador de texto por un encoder entrenado específicamente para ese idioma. Lo desarrolla sagarsishir51 como tesis de máster en el Thapathali Campus de la Universidad de Tribhuvan (Nepal), y emplea el codificador de imagen original de `openai/clip-vit-base-patch32` sin modificar, junto a un encoder de texto nepalí (RoBERTa o NepaliBERT) seguido de una proyección lineal de 768 a 512 dimensiones.

El problema que resuelve es concreto: CLIP original no puede procesar nepalí, y ante texto en ese idioma obtiene puntuaciones cercanas a cero en todas las tareas. Nep-CLIP se entrena mediante destilación de conocimiento entre idiomas, haciendo que el embedding del texto nepalí coincida con el del texto inglés equivalente en el espacio latente de CLIP, de modo que ambos codificadores quedan alineados sin necesidad de entrenar con imágenes.

Es relevante porque permite recuperación imagen-texto y clasificación zero-shot directamente en nepalí, sin traducir a inglés, con una mejora sustancial frente a los mejores modelos multilingües disponibles (NLLB-CLIP, M-CLIP). El repositorio ocupa 2,8 GB e incluye dos variantes de checkpoint.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CLIP (codificador de imagen ViT-B/32 congelado + codificador de texto nepalí + proyección lineal 768→512) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 77 tokens (límite de CLIP para texto) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | nepalí (ne) |
| Licencia | nep-clip-educational-use (educational use) |
| Formato de pesos | PyTorch (`.pt`, checkpoints con `student_state_dict` y `projection_state_dict`); el codificador de imagen usa safetensors de `openai/clip-vit-base-patch32` |

## Arquitectura y entrenamiento

La arquitectura es un CLIP híbrido: el codificador de imagen es el ViT-B/32 original de OpenAI, congelado y sin cambios, mientras que el lado textual se sustituye por un transformer nepalí (IRIISNEPAL/RoBERTa_Nepali_110M o Shushant/nepaliBERT) más una capa lineal que proyecta de 768 a 512 dimensiones para encajar en el espacio de CLIP. El entrenamiento es una destilación de conocimiento entre idiomas: el profesor es el codificador de texto de CLIP congelado, que embebe una caption en inglés, y el estudiante es el encoder nepalí más la proyección, que embebe la traducción al nepalí de la misma caption. La pérdida es el error cuadrático medio (MSE) entre ambos embeddings, de forma que el estudiante aprende a situar el texto nepalí en el mismo punto del espacio que su equivalente en inglés.

Los datos de entrenamiento son traducciones al nepalí de captions de CC3M y MS-COCO, con preprocesado. Se usó el optimizador Adam con tasa de aprendizaje 5e-5, 1.000 pasos de warmup, batch size 64, 4 épocas y checkpoint en el paso 150.000. La longitud máxima de texto es de 77 tokens, el límite de CLIP. Solo se entrenan el encoder nepalí y la proyección; CLIP permanece congelado. La pérdida final (MSE) es de 0,0139 para la variante RoBERTa y 0,0163 para la variante BERT.

## Capacidades

- Recuperación imagen-texto en nepalí: dado un texto en nepalí, ordenar imágenes por similitud coseno con sus embeddings de imagen de CLIP.
- Recuperación texto-imagen en nepalí: dada una imagen, recuperar las captions nepalíes más relevantes.
- Clasificación de imágenes zero-shot con etiquetas en nepalí: el modelo asigna probabilidades a etiquetas textuales nepalíes sin entrenamiento específico.
- Generación de embeddings de texto nepalí alineados con el espacio latente de CLIP.
- Integración directa con el codificador de imagen original de CLIP ViT-B/32.
- No dispone de tool calling, function calling, capacidades de agente, modo de razonamiento ni visión generativa; es un modelo de representación, no de generación de texto.

## Casos de uso

- Búsqueda de imágenes por texto en nepalí: un motor de búsqueda puede indexar un catálogo de imágenes con embeddings de CLIP y, ante una consulta en nepalí, codificarla con el encoder nepalí y recuperar las imágenes más similares por similitud coseno, sin pasar por traducción a inglés.
- Etiquetado automático de imágenes con etiquetas nepalíes: en flujos de catalogación o archivado, el modelo asigna la etiqueta nepalí más probable a cada imagen mediante clasificación zero-shot, útil para conjuntos donde no existe un clasificador entrenado.
- Moderación o filtrado de contenido en nepalí: dado un conjunto de etiquetas de contenido sensible en nepalí, el modelo puntúa imágenes y permite filtrar automáticamente las que superan un umbral de probabilidad.
- Accesibilidad y búsqueda para usuarios nepalíes: en aplicaciones de galería o biblioteca de medios, el usuario escribe una descripción en nepalí y el sistema devuelve las imágenes coincidentes; el modelo evita la latencia y los errores de una traducción intermedia.
- Investigación en visión-lenguaje de bajos recursos: el checkpoint sirve como base para experimentos de alineación cross-lingual, evaluación de modelos multilingües o destilación adicional con nuevos idiomas o dominios.
- Recuperación de imágenes en bases de datos patrimoniales o locales de Nepal: para archivos con descripciones en nepalí, el modelo permite consultas directas sobre el contenido visual sin depender de metadatos en inglés.
- Prototipado de sistemas de recomendación visual: combinando el embedding de imagen de CLIP con el embedding de texto nepalí, se pueden construir recomendaciones basadas en descripciones textuales del usuario.

## Benchmarks y rendimiento

Los resultados publicados comparan la mejor variante de Nep-CLIP con el mejor baseline multilingüe (NLLB-CLIP o M-CLIP) y con el límite superior de CLIP en inglés:

| Tarea | Benchmark | Métrica | Nep-CLIP (mejor) | Mejor baseline | CLIP-English (entrada en inglés) |
|---|---|---|---|---|---|
| Recuperación imagen → texto | Flickr30k | R@1 | 74,80 (RoBERTa) | 59,20 (M-CLIP) | 79,50 |
| Recuperación texto → imagen | Flickr30k | R@1 | 52,78 (RoBERTa) | 47,22 (NLLB-CLIP) | 58,76 |
| Recuperación imagen → texto | XTD10 | R@1 | 55,60 (RoBERTa) | 44,20 (NLLB-CLIP) | 56,00 |
| Clasificación zero-shot | Babel-ImageNet nepalí | Top-1 | 52,13 (RoBERTa) | 39,87 (M-CLIP) | 84,72 |
| Clasificación zero-shot | CIFAR-10 | Top-1 | 89,93 (BERT) | 82,50 (NLLB-CLIP) | 89,49 |
| Clasificación zero-shot | CIFAR-100 | Top-1 | 39,10 (BERT) | 30,29 (NLLB-CLIP) | 49,53 |
| Clasificación zero-shot | Dataset nepalí local | Top-1 | 33,40 (RoBERTa) | 26,20 (NLLB-CLIP) | 55,40 |

CLIP en inglés con entrada en nepalí obtiene menos del 3 % de Top-1/R@1 en todos los benchmarks excepto CIFAR-10 (11,98 %). En el benchmark local, Nep-CLIP (RoBERTa) alcanza 53,20 Top-1 en conceptos globales pero solo 13,60 en conceptos específicos de Nepal. Los resultados completos por modelo y métrica están en el repositorio de GitHub.

## Requisitos de hardware

- VRAM estimada para inferencia: el codificador de imagen ViT-B/32 y el encoder de texto nepalí (≈110M parámetros) más la proyección 768→512 caben holgadamente en GPUs de consumo; el repo pesa 2,8 GB, pero la inferencia en fp32 ronda los 1-2 GB de VRAM según el lote.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente para inferencia en fp32; para procesar lotes grandes se recomienda una RTX 3090/4090 o superiores (A100, H100) por throughput.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4070 o superiores; incluso en CPU es viable para consultas individuales.
- Opciones de despliegue: el modelo se carga con PyTorch y `transformers` (versión 5.x, probado con 5.12.1; el tokenizador RoBERTa nepalí no carga con versiones anteriores como 4.38). No hay integración directa documentada con vLLM, llama.cpp, Ollama ni TGI, ya que el checkpoint es un `.pt` personalizado que requiere cargar los state dicts manualmente.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (Flickr30k R@1 img→txt) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nep-CLIP (RoBERTa) | no disponible (encoder ≈110M + ViT-B/32) | 77 tokens | 74,80 | nep-clip-educational-use | Hugging Face |
| Nep-CLIP (BERT) | no disponible (encoder NepaliBERT + ViT-B/32) | 77 tokens | no disponible en la tabla (mejor en CIFAR-10: 89,93) | nep-clip-educational-use | Hugging Face |
| NLLB-CLIP | no disponible | 77 tokens | 47,22 (texto→imagen) | no disponible | no disponible |
| M-CLIP | no disponible | 77 tokens | 59,20 | no disponible | no disponible |
| CLIP-English (referencia) | no disponible | 77 tokens | 79,50 | no disponible | Hugging Face (openai/clip-vit-base-patch32) |

## Limitaciones y advertencias

- Los conceptos específicos de Nepal son difíciles: en el benchmark local, Nep-CLIP (RoBERTa) obtiene 53,20 Top-1 en conceptos globales pero solo 13,60 en conceptos específicos de Nepal.
- El modelo no genera texto ni responde preguntas; solo produce embeddings para recuperación y clasificación.
- La longitud de texto está limitada a 77 tokens, el límite de CLIP, lo que restringe consultas largas.
- La licencia `nep-clip-educational-use` restringe el uso comercial; hay que revisar los términos en el enlace de licencia del repositorio antes de desplegar en producción.
- Requiere `transformers` 5.x (probado con 5.12.1); versiones anteriores como 4.38 no cargan el tokenizador RoBERTa nepalí.
- El checkpoint se distribuye como `.pt` con state dicts separados, no como safetensors estándar, lo que complica la integración con herramientas de despliegue habituales.
- No hay datos publicados sobre sesgos, tasas de alucinación (no aplica, al no generar texto) ni comportamiento fuera del dominio nepalí.
- El rendimiento en clasificación zero-shot con etiquetas nepalíes está por debajo del límite superior de CLIP en inglés (por ejemplo, 52,13 frente a 84,72 en Babel-ImageNet nepalí), por lo que la brecha con el inglés no está cerrada.

## Enlaces

- Hugging Face: https://huggingface.co/sagarsishir51/Nep-CLIP
- Repositorio GitHub (código, evaluación y demo): https://github.com/sagarsishir51/Nep-CLIP
- Licencia: https://github.com/sagarsishir51/Nep-CLIP#-license
- CLIP original: https://huggingface.co/openai/clip-vit-base-patch32
- Encoder RoBERTa nepalí: https://huggingface.co/IRIISNEPAL/RoBERTa_Nepali_110M
- Encoder NepaliBERT: https://huggingface.co/Shushant/nepaliBERT
- Thapathali Campus: https://tcioe.edu.np/
- Universidad de Tribhuvan: https://tu.edu.np/
