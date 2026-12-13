# prithivMLmods/SAMTok-v2-0.8B-GGUF

## Resumen

SAMTok-v2-0.8B es el miembro compacto de la familia multimodal SAMTok-v2, desarrollada por el Multimedia Semantic Analytics Lab de la Universidad de Pekín junto a investigadores colaboradores, y publicada en diciembre de 2026. Se trata de un modelo visión-lenguaje de aproximadamente 1.014 millones de parámetros (etiquetado comercialmente como 0.8B) afinado a partir de Qwen/Qwen3.5-0.8B, cuyo rasgo distintivo es que realiza segmentación de imágenes a nivel de píxel sin depender de decodificadores externos: un tokenizador específico (SAMTok-v2-Tokenizer, códec de 0.6B construido sobre SAM 2.1 Hiera-Large con cuantización vectorial residual de 2 × 2.048) convierte indicaciones de punto, caja o máscara en dos tokens discretos del vocabulario, y el modelo genera las máscaras mediante predicción estándar del siguiente token.

El modelo unifica en un único checkpoint tareas que habitualmente requieren pipelines separados: segmentación referida (referring segmentation), segmentación generalizada con y sin objetivo, captioning denso con grounding, captioning de región con indicaciones flexibles y VQA general. Según la model card, supera a líneas base previas de 4B a 8B en GRES y DGC pese a su escala inferior a 1B, lo que lo convierte en una opción relevante para despliegues con recursos limitados.

Esta ficha corresponde a la cuantización GGUF publicada por prithivMLmods, que ofrece desde BF16 (2,04 GB) hasta IQ4_XS (650 MB), lo que permite ejecutarlo en hardware de consumo mediante llama.cpp y llama-cli. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visión-lenguaje) basado en Qwen/Qwen3.5-0.8B, con tokenizador SAMTok-v2 (SAM 2.1 Hiera-Large + RVQ 2 × 2.048) |
| Parámetros totales | 1.014.567.744 (aproximadamente 1,01B; etiquetado como 0.8B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | BF16, IQ4_NL, IQ4_XS, Q4_0, Q4_1, Q4_K_M, Q4_K_S, Q4_K_XL, Q5_0, Q5_1, Q5_K_M, Q5_K_S, Q5_K_XL, Q6_K, Q6_K_XL, Q8_0, Q8_K_XL |
| Idiomas soportados | Inglés (en), chino (zh), multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de cuantizaciones); el modelo base se distribuye para Transformers |

## Arquitectura y entrenamiento

SAMTok-v2-0.8B es un transformer multimodal de tipo visión-lenguaje construido sobre Qwen/Qwen3.5-0.8B. Su innovación principal es la eliminación del decodificador de segmentación externo: el SAMTok-v2-Tokenizer, un códec de 0.6B basado en SAM 2.1 Hiera-Large con cuantización vectorial residual de 2 × 2.048, codifica indicaciones visuales (punto, caja o máscara) en dos tokens discretos del vocabulario con el formato `<|mt_start|><|mt_XXXX|><|mt_YYYY|><|mt_end|>`. El modelo genera estos tokens de máscara mediante predicción del siguiente token estándar, y el tokenizador los decodifica de vuelta a máscaras de segmentación a nivel de píxel. Esto integra la segmentación en el mismo bucle autorregresivo que la generación de texto.

El entrenamiento consta de una fase de mid-training sobre DenseWorld-v2, un conjunto de 11,2 millones de imágenes SA-1B con captions densos que enlazan frases con máscaras (phrase-to-mask grounded captions), seguida de una consolidación mediante Multi-Expert Reinforcement Learning y On-Policy Distillation (MOPD) con Honey-Data-1M. La model card no especifica el número total de tokens de entrenamiento ni detalles sobre RLHF/DPO más allá de MOPD. El modelo no emplea decodificación especulativa (MTP: no).

## Capacidades

- Segmentación referida (referring segmentation): genera máscaras a nivel de píxel a partir de descripciones textuales.
- Segmentación generalizada multi-objetivo y sin objetivo (GRES, MRRS).
- Captioning denso con grounding (DGC): descripciones densas enlazadas a regiones de la imagen.
- Captioning de región con indicaciones flexibles (REGC): punto, caja o máscara como prompt visual.
- VQA general (preguntas y respuestas sobre imágenes).
- Generación de texto conversacional multi-turno.
- Soporte multilingüe en inglés, chino y otros idiomas (etiqueta multilingual).
- Integración con Transformers (>=5.6), SGLang y el paquete de inferencia SAMTok-v2.
- Ejecución local vía llama.cpp y llama-cli en formato GGUF.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking, audio: no disponible en la información proporcionada.

## Casos de uso

- Segmentación interactiva en herramientas de edición de imagen: el usuario dibuja una caja o marca un punto sobre un objeto y el modelo devuelve la máscara de píxeles correspondiente gracias al tokenizador SAMTok-v2, sin necesidad de un decodificador separado.
- Anotación automática de datasets de visión: generar captions densos con grounding (DGC) sobre imágenes nuevas para preetiquetar pares frase-máscara, reduciendo el coste de anotación manual en proyectos de detección y segmentación.
- Segmentación guiada por lenguaje en pipelines de análisis médico o industrial: dada una frase como "la grieta en la superficie metálica", el modelo produce la máscara de la región descrita, útil en inspección visual automatizada.
- Asistencia a personas con discapacidad visual: combinar VQA y captioning de región para describir qué hay en una zona concreta de la imagen indicada por el usuario.
- Procesamiento en el borde (edge) y dispositivos de consumo: con cuantizaciones de 650-683 MB (IQ4_XS, Q4_K_M), puede ejecutarse en portátiles sin GPU dedicada mediante llama.cpp, habilitando aplicaciones de segmentación offline.
- Moderación y análisis de contenido visual: localizar y describir regiones concretas de imágenes para revisión de contenido, aprovechando la segmentación sin objetivo (no-target) para detectar objetos no esperados.
- Prototipado rápido de investigación en visión-lenguaje: al ser un checkpoint de 1B con licencia Apache 2.0, sirve como base para fine-tuning en tareas específicas de segmentación referida con recursos modestos.

## Benchmarks y rendimiento

Resultados reportados en la model card (sin comparación numérica directa con alternativas en la información disponible):

| Benchmark | Resultado |
|---|---|
| RES (referring segmentation) | 75,2 |
| Re-RES | 82,2 |
| GRES (generalized referring segmentation) | 74,4 |
| MRRS | 78,2 |
| DGC (dense grounded captioning) | 59,7 |
| REGC (region captioning) | 59,2 |
| VQA general | 63,9 |

La model card afirma que supera a líneas base previas de 4B-8B en GRES y DGC, pero no se proporcionan los valores numéricos de esos modelos comparados.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7-1,1 GB con cuantizaciones de 4-8 bits; 2,04 GB en BF16. El tokenizador SAMTok-v2 (0.6B) añade requisitos adicionales no cuantificados en esta ficha.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para las cuantizaciones pequeñas; A100/H100 no son necesarias para este tamaño, pero permiten mayor throughput en lote.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 e incluso en CPU mediante llama.cpp con las cuantizaciones IQ4_XS o Q4_K_M.
- Opciones de despliegue: llama.cpp, llama-cli, Transformers (>=5.6), SGLang y el paquete de inferencia SAMTok-v2. Compatible con text-generation-inference según etiquetas.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Segmentación sin decodificador | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SAMTok-v2-0.8B | ~1,01B | No disponible | Sí (tokenizador SAMTok-v2) | Apache 2.0 | GGUF + Transformers |
| SAMTok-v2-4B | 4B | No disponible | Sí | Apache 2.0 | Según model card |
| SAMTok-v2-9B | 9B | No disponible | Sí | Apache 2.0 | Según model card |
| SAMTok-v2-27B | 27B | No disponible | Sí | Apache 2.0 | Según model card |

Los modelos de la misma familia (4B, 9B, 27B) se mencionan en la model card como alternativas de mayor escala con la misma licencia. No se dispone de datos de benchmarks comparativos numéricos entre ellos ni con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información proporcionada; al entrenarse sobre SA-1B y datasets de captions, puede heredar sesgos de representación de esos corpus.
- Riesgo de alucinación: presente en las tareas generativas (captioning denso, VQA), donde el modelo puede describir objetos o regiones inexistentes.
- Limitaciones de contexto o idioma: la longitud de contexto no está especificada; el soporte lingüístico declarado se centra en inglés y chino, con cobertura multilingüe no detallada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los datasets de entrenamiento (DenseWorld-v2, Honey-Data-1M) y del modelo base Qwen3.5.
- La segmentación depende del tokenizador SAMTok-v2 externo; el despliegue completo requiere integrar tanto el modelo GGUF como el códec, lo que añade complejidad frente a un pipeline de texto puro.
- El rendimiento en tareas de segmentación puede degradarse con cuantizaciones agresivas (Q4_0, IQ4_XS) en comparación con BF16, especialmente en la precisión de las máscaras.
- No se especifican detalles sobre tool calling ni capacidades de agente, por lo que no debe asumirse su disponibilidad en producción.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/prithivMLmods/SAMTok-v2-0.8B-GGUF
- Modelo base: https://huggingface.co/MSALabPKU/SAMTok-v2-0.8B
- Dataset DenseWorld-v2: https://huggingface.co/datasets/MSALabPKU/DenseWorld-v2
- Dataset Honey-Data-1M: https://huggingface.co/datasets/Open-Bee/Honey-Data-1M
- Modelo base de lenguaje: https://huggingface.co/Qwen/Qwen3.5-0.8B
