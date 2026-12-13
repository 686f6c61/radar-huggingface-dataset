# prithivMLmods/SAMTok-v2-2B-GGUF

## Resumen

SAMTok-v2-2B-GGUF es la versión cuantizada en formato GGUF del modelo multimodal SAMTok-v2-2B, desarrollado por el Multimedia Semantic Analytics Lab de la Universidad de Pekín y colaboradores, y publicada en Hugging Face por el usuario prithivMLmods. Se trata de un modelo de visión-lenguaje de aproximadamente 3B parámetros totales (2.406.174.528 parámetros en el checkpoint safetensors, más el codificador visual), afinado a partir de Qwen/Qwen3.5-2B, cuyo objetivo es unificar la segmentación de imágenes a nivel de píxel con la comprensión visual conversacional mediante predicción de siguiente token.

La innovación principal del modelo es que no depende de decodificadores de segmentación externos. En su lugar, se apoya en el SAMTok-v2-Tokenizer, un códec de 0.6B parámetros construido sobre SAM 2.1 Hiera-Large con un libro de códigos de cuantización vectorial residual de 2 x 2.048 entradas, que codifica indicaciones de punto, caja o máscara en dos tokens discretos del vocabulario y decodifica los tokens de máscara generados de vuelta a máscaras de segmentación a nivel de píxel. Esto permite realizar segmentación referida, captioning denso con grounding y comprensión de regiones dentro de un único checkpoint autorregresivo.

El modelo es relevante porque, con solo 2B parámetros, supera a líneas base previas de 4B a 8B en tareas como segmentación referida generalizada (GRES) y captioning denso con grounding (DGC), manteniendo una precisión sólida en VQA general. Se distribuye bajo licencia Apache 2.0 y forma parte de una familia con hermanos de 0.8B, 4B, 9B y 27B. Esta variante GGUF facilita su despliegue en entornos con llama.cpp y llama-cli.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje) basado en Qwen/Qwen3.5-2B, con tokenizador de segmentación SAMTok-v2 basado en SAM 2.1 Hiera-Large |
| Parametros totales | 2.406.174.528 (checkpoint safetensors); ~3B incluyendo el codificador visual |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, IQ3_M, IQ3_S, IQ4_NL, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q4_0, Q4_1, Q4_K_M, Q4_K_S, Q4_K_XL, Q5_0, Q5_1, Q5_K_M, Q5_K_S, Q5_K_XL |
| Idiomas soportados | Inglés (en), chino (zh), multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (también disponible el modelo base en safetensors) |

## Arquitectura y entrenamiento

SAMTok-v2-2B es un modelo multimodal construido sobre Qwen/Qwen3.5-2B que combina un modelo de lenguaje autorregresivo con un codificador visual. La particularidad arquitectónica es su acoplamiento con el SAMTok-v2-Tokenizer, un códec de segmentación de 0.6B parámetros basado en SAM 2.1 Hiera-Large con un libro de códigos de cuantización vectorial residual de 2 x 2.048 entradas. Este códec transforma indicaciones visuales (punto, caja o máscara) en dos tokens discretos del vocabulario, delimitados por etiquetas especiales de tipo think, y permite decodificar los tokens de máscara generados por el modelo de vuelta a máscaras de píxel mediante predicción estándar de siguiente token. De este modo, la segmentación se integra en el espacio de tokens del propio modelo de lenguaje, sin necesidad de decodificadores externos.

El entrenamiento se realizó en varias fases. Primero, un mid-training sobre DenseWorld-v2, un conjunto de 11,2 millones de imágenes de SA-1B con 1.010 millones de máscaras y captions densos con grounding de frase a máscara. Después, una consolidación mediante SFT con arranque en frío y destilación on-policy multi-profesor (MOPD) con Honey-Data-1M. El resultado es un checkpoint que unifica segmentación referida, segmentación generalizada con y sin objetivo, captioning denso con grounding, comprensión de regiones con indicaciones flexibles y VQA general. La model card indica que no emplea decodificación especulativa (MTP).

## Capacidades

- Generación de texto y razonamiento conversacional multimodal.
- Segmentación de imágenes a nivel de píxel mediante predicción de tokens de máscara.
- Segmentación referida (RES): generar la máscara de un objeto descrito por una frase.
- Segmentación referida robusta (Re-RES).
- Segmentación generalizada con objetivo (GRES) y multiobjetivo/sin objetivo (MRRS).
- Captioning denso con grounding (DGC): descripciones con frases ancladas a regiones.
- Comprensión de regiones con indicaciones flexibles (REGC): punto, caja o máscara como prompt visual.
- VQA general sobre imágenes.
- Soporte de indicaciones visuales de punto, caja y máscara.
- Capacidades multilingües en inglés, chino y otros idiomas.
- Compatible con llama.cpp, llama-cli y text-generation-inference.

## Casos de uso

- Anotación automática de datasets de segmentación: el modelo puede generar máscaras a nivel de píxel a partir de descripciones textuales, lo que acelera la creación de datasets de visión por computador etiquetados.
- Edición de imágenes asistida por lenguaje: dada una instrucción como "selecciona el coche rojo", el modelo produce la máscara correspondiente que puede alimentar un pipeline de edición o inpainting.
- Análisis de imágenes médicas o de satélite: la segmentación referida permite aislar regiones de interés descritas en lenguaje natural, útil en flujos de revisión asistida.
- Generación de captions densos con grounding para accesibilidad: descripciones detalladas que enlazan frases con regiones concretas de la imagen, útiles en sistemas de descripción para personas con discapacidad visual.
- Comprensión de regiones en interfaces de usuario: con indicaciones de punto o caja, el modelo puede razonar sobre un elemento concreto de una captura de pantalla y responder preguntas sobre él.
- Despliegue en entornos con recursos limitados: las cuantizaciones de 3 y 4 bits (1,25-1,6 GB) permiten ejecutar el modelo en portátiles y GPUs de consumo para prototipos de segmentación y VQA.
- Asistente visual conversacional con capacidad de señalar: combinación de VQA general con segmentación para responder preguntas y resaltar las regiones relevantes de la imagen.

## Benchmarks y rendimiento

Los resultados publicados en la model card son los siguientes:

| Benchmark | Resultado |
|---|---|
| RES (segmentación referida) | 77.1 |
| Re-RES (segmentación referida robusta) | 83.9 |
| GRES (segmentación generalizada con objetivo) | 79.3 |
| MRRS (multiobjetivo/sin objetivo) | 80.4 |
| DGC (captioning denso con grounding) | 62.2 |
| REGC (comprensión de regiones) | 60.8 |
| VQA general | 73.0 |

La model card afirma que supera a líneas base previas de 4B a 8B en GRES y DGC, aunque no se proporcionan en la información disponible las cifras concretas de esos modelos comparados.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3-2,3 GB para cuantizaciones de 3 a 5 bits, y unos 4,8 GB para la versión BF16 (solo pesos del modelo de lenguaje; hay que sumar el codificador visual y el tokenizador de segmentación).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para las cuantizaciones pequeñas; A100 o H100 para despliegues de mayor throughput con BF16.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores con las cuantizaciones Q4_K_M o IQ4_XS.
- Opciones de despliegue: llama.cpp, llama-cli, text-generation-inference, Transformers (>=5.6), SGLang y el paquete de inferencia SAMTok-v2.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SAMTok-v2-2B | ~3B (con codificador visual) | No disponible | Apache 2.0 | Hugging Face (GGUF y safetensors) |
| SAMTok-v2-0.8B | ~0.8B | No disponible | Apache 2.0 | Hugging Face |
| SAMTok-v2-4B | ~4B | No disponible | Apache 2.0 | Hugging Face |
| SAMTok-v2-9B | ~9B | No disponible | Apache 2.0 | Hugging Face |
| SAMTok-v2-27B | ~27B | No disponible | Apache 2.0 | Hugging Face |

La model card menciona que SAMTok-v2-2B supera a líneas base previas de 4B a 8B en GRES y DGC, pero no se detallan los nombres ni las cifras de esos modelos en la información disponible.

## Limitaciones y advertencias

- La información disponible no detalla sesgos conocidos del modelo; al entrenarse sobre SA-1B y datasets de captioning, puede heredar sesgos de esos corpus.
- Riesgo de alucinación en tareas de captioning denso y VQA, especialmente con imágenes ambiguas o fuera de distribución.
- La longitud de contexto no está documentada en la información proporcionada.
- El soporte idiomático declarado se centra en inglés y chino; el rendimiento en otros idiomas no está verificado.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones de los datasets de entrenamiento (DenseWorld-v2, Honey-Data-1M) para uso comercial.
- La segmentación depende del SAMTok-v2-Tokenizer; es necesario desplegar también ese componente para obtener máscaras de píxel.
- Las cuantizaciones de 3 bits pueden degradar la calidad de las máscaras generadas; se recomienda Q4_K_M o superior para producción.
- No se han publicado datos de latencia ni throughput en la información disponible.

## Enlaces

- [Hugging Face: prithivMLmods/SAMTok-v2-2B-GGUF](https://huggingface.co/prithivMLmods/SAMTok-v2-2B-GGUF)
- [Modelo base: MSALabPKU/SAMTok-v2-2B](https://huggingface.co/MSALabPKU/SAMTok-v2-2B)
- [Dataset: MSALabPKU/DenseWorld-v2](https://huggingface.co/datasets/MSALabPKU/DenseWorld-v2)
- [Dataset: Open-Bee/Honey-Data-1M](https://huggingface.co/datasets/Open-Bee/Honey-Data-1M)
