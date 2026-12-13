# servinosmanov/sevil-crh-v4

## Resumen

Ana-Yurt crh-v4 es un ajuste fino completo (*full fine-tune*) del modelo `google/gemma-4-26B-A4B-it` orientado al tártaro de Crimea (código ISO 639-3 `crh`), una lengua túrquica de bajos recursos. Lo desarrolla Servin Osmanov bajo la marca Ana-Yurt, con financiación propia, y se sirve en la plataforma sevil.chat. El repositorio de Hugging Face no distribuye pesos: únicamente contiene la licencia, el aviso legal, esta tarjeta y los hashes SHA-256 de los artefactos con sus pruebas OpenTimestamps, de modo que quedan registrados públicamente la autoría y la fecha del modelo.

El modelo parte de una arquitectura Gemma 4 con 26 000 millones de parámetros totales y 4000 millones activos (variante MoE, según el sufijo A4B del identificador base), e incorpora capacidades de instrucción heredadas del checkpoint `-it`. Cubre el tártaro de Crimea en escritura latina y cirílica, y usa el ruso para traducción. Su relevancia radica en que aborda una lengua con escasísimos recursos digitales, aplicando un ajuste fino completo sobre un modelo base grande en lugar de técnicas de adaptación ligera.

La licencia es Apache-2.0, heredada del modelo base de Google. Al no publicarse los pesos, la evaluación práctica del modelo solo es posible a través del servicio sevil.chat, lo que limita su reproducibilidad y su uso en producción por terceros.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer basado en Gemma 4 (MoE, según el identificador del modelo base) |
| Parámetros totales | 26 000 millones (26B) |
| Parámetros activos | 4000 millones (4B), según el sufijo A4B del modelo base |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF Q5_K_M y Q6_K (mencionados en los hashes de artefactos) |
| Idiomas soportados | Tártaro de Crimea (crh) en escritura latina y cirílica; ruso para traducción |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (checkpoints stage-2) y GGUF; no distribuidos en el repositorio |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de `google/gemma-4-26B-A4B-it`, un transformer de tipo mezcla de expertos (MoE) con 26 000 millones de parámetros totales y 4000 millones activos por token. No se detalla en la información disponible la composición exacta de la arquitectura interna, la longitud de contexto nativa ni si se aplicaron etapas de RLHF o DPO adicionales durante el ajuste.

El entrenamiento se realizó sobre un corpus específico de tártaro de Crimea compuesto por fuentes con permiso explícito o licencia publicada: emisiones de Radio Free Europe/Radio Liberty (ktat.krymr.com, Qırım.Aqiqat), historias orales de tamirlar.com, materiales de Kesertki (qirimtatartili.app) y UDTTMR (Karadeniz), y los conjuntos QIRIM de Hugging Face (`QIRIM/crh_web`, `QIRIM/crh_monocorpus`, `QIRIM/crh-parallel-corpora`, CC BY 4.0). El número de tokens de entrenamiento no está disponible. El proyecto mantiene un registro detallado de fuentes en su repositorio interno (`docs/crh_dataset_sources.md`).

## Capacidades

- Generación de texto en tártaro de Crimea en escritura latina y cirílica.
- Traducción entre tártaro de Crimea y ruso.
- Comprensión y generación de instrucciones, heredadas del checkpoint `-it` de Gemma 4.
- Razonamiento y generación de código y matemáticas (capacidades heredadas del modelo base, no verificadas específicamente para crh).
- Soporte de *tool calling* / *function calling* (heredado del modelo base; no confirmado en la información disponible).
- Capacidades de agente y razonamiento multi-paso (heredadas del modelo base; no confirmado).
- Capacidades multilingües adicionales al tártaro de Crimea, presumiblemente las del modelo base, aunque no documentadas.

## Casos de uso

- Traducción de documentación y materiales divulgativos al tártaro de Crimea: el modelo puede traducir desde el ruso contenido institucional o educativo, aprovechando su especialización en la lengua y su base multilingüe.
- Atención al ciudadano en tártaro de Crimea: integrado en un servicio conversacional como sevil.chat, puede gestionar consultas en escritura latina o cirílica, adaptándose a la variante que use el usuario.
- Preservación y digitalización de patrimonio oral: transcripción, resumen y reformulación de historias orales (como las de tamirlar.com) para su publicación en formato textual.
- Generación de contenido educativo: creación de ejercicios, textos de lectura y material didáctico en tártaro de Crimea para escuelas y cursos de lengua.
- Localización de interfaces y software: traducción de cadenas de texto y documentación técnica al tártaro de Crimea, con soporte para ambas escrituras.
- Investigación lingüística: análisis y generación de texto para estudios sobre morfología y sintaxis del tártaro de Crimea, aprovechando el ajuste específico sobre un corpus curado.
- Moderación y clasificación de contenido en tártaro de Crimea: etiquetado y filtrado de textos en esta lengua en plataformas comunitarias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; para un modelo MoE de 26B totales y 4B activos, la cuantización Q5_K_M o Q6_K en GGUF requiere cargar todos los parámetros, lo que implica del orden de 18-22 GB en Q5_K_M y 22-26 GB en Q6_K, estimación orientativa no confirmada por el autor.
- GPU recomendadas: no disponible. Por tamaño, serían necesarias GPU con 24 GB o más de VRAM (RTX 3090/4090, A100, H100) para las cuantizaciones mencionadas.
- Cabe en GPU de consumo: probablemente en RTX 3090/4090 con cuantización Q5_K_M, aunque no está confirmado por el autor.
- Opciones de despliegue: llama.cpp u Ollama para los GGUF; vLLM o TGI para los safetensors, si se dispusiera de ellos (no distribuidos).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Pesos disponibles |
|---|---|---|---|---|---|
| Ana-Yurt crh-v4 | 26B totales / 4B activos | no disponible | crh, ru | Apache-2.0 | No |
| google/gemma-4-26B-A4B-it | 26B totales / 4B activos | no disponible | multilingüe (base) | Apache-2.0 | Sí |
| Otros modelos específicos de tártaro de Crimea | no disponible | no disponible | crh | no disponible | no disponible |

No se dispone de información sobre modelos comparables especializados en tártaro de Crimea en la documentación proporcionada.

## Limitaciones y advertencias

- Los pesos no se distribuyen: el repositorio solo contiene licencia, aviso, tarjeta y hashes. No es posible ejecutar el modelo localmente ni auditarlo sin acceso al servicio sevil.chat.
- Riesgo de alucinación inherente a los modelos de lenguaje, potencialmente mayor en una lengua de bajos recursos con corpus de entrenamiento limitado.
- La cobertura lingüística se restringe al tártaro de Crimea y al ruso para traducción; no se documentan otras lenguas.
- El corpus de entrenamiento procede de fuentes concretas con permisos específicos; su tamaño y diversidad no se detallan, lo que puede limitar la generalización a registros no representados.
- La licencia Apache-2.0 permite uso comercial, pero al no publicarse los pesos, el uso comercial por terceros queda de facto limitado al servicio ofrecido por el autor.
- No se han publicado evaluaciones cuantitativas (benchmarks) que permitan verificar la calidad del ajuste frente al modelo base.
- El modelo base es Gemma 4, sujeto a los términos de uso de Google además de la licencia Apache-2.0.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/servinosmanov/sevil-crh-v4
- Servicio del modelo: https://sevil.chat
- DOI: https://doi.org/10.57967/hf/11690
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- OpenTimestamps: https://opentimestamps.org
- Corpus QIRIM en Hugging Face: https://huggingface.co/QIRIM
- Radio Free Europe/Radio Liberty (tártaro de Crimea): https://ktat.krymr.com
- Historias orales tamirlar.com: https://tamirlar.com
- Kesertki: https://qirimtatartili.app
