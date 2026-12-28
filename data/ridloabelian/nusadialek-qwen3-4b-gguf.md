# ridloabelian/nusadialek-qwen3-4b-gguf

## Resumen

NusaDialek-4B v1.0 GGUF es un ajuste fino del modelo Qwen3-4B-Instruct-2507 de Alibaba, desarrollado por Ridlo Abelian, especializado en las lenguas regionales de Indonesia (javanesa, sundanesa, minangkabau, balinesa, buginesa, banjar, banyumasan, betawi y malayo). El modelo se distribuye como GGUF Q4_K_M ya fusionado (standalone) y como adapter LoRA F16 en formato GGUF, listo para usar con Ollama y llama.cpp. Soluciona el problema de la baja cobertura y corrección de las lenguas minoritarias indonesias en los modelos generalistas, con especial énfasis en los registros de cortesía krama inggil (javanés) y lemes (sundanés).

El modelo está construido sobre la arquitectura Qwen3-4B de 4.000 millones de parámetros con una ventana de contexto de hasta 128.000 tokens según las especificaciones de la familia base, e incorpora ajustes LoRA de rango 32 (alpha 64). Es relevante ahora porque, según la propia evaluación del autor sobre un conjunto no visto de 400 ejemplos, la traslación chrF++ mejora de 34,52 a 40,39, el acierto en registros de cortesía pasa del 0 % al 50 %, y la generación estricta de JSON en escenarios de code-switching para PYMES (UMKM) alcanza un 96,7 % suponiendo una mejora desde un 0 % documentado. La distribución `apache-2.0` y el formato GGUF permiten ejecutarlo en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso Qwen3-4B (ajustado con LoRA) |
| Parametros totales | 4.000 millones (modelo base Qwen3-4B-Instruct-2507) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card; heredada de Qwen3-4B-Instruct-2507 |
| Tipos de cuantizacion | GGUF Q4_K_M (standalone); adapter LoRA en F16 GGUF; LoRA original r=32, alpha=64 |
| Idiomas soportados | id (indonesio), jv (javanés), su (sundanés), min (minangkabau), ban (balinés), bbc (batak toba), bug (buginés), bjn (banjar), bew (betawi) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (standalone Q4_K_M y LoRA F16 GGUF) |
| Tamano del repo | 5,3 GB |
| Libreria | gguf (compatible llama.cpp y Ollama) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer denso de 4.000 millones de parámetros con ventana de contexto larga de la familia Qwen3. Sobre esta base se aplicó un ajuste LoRA de rango 32 con alpha 64, orientado a las lenguas regionales de Indonesia y a comportamientos específicos (traducción, registros de cortesía, code-switching y generación estructurada JSON). El autor empaqueta el resultado en dos variantes: un GGUF Q4_K_M fusionado (2,33 GB) que integra los pesos base más el adapter, y un GGUF LoRA F16 (126 MB) para aplicar el ajuste sobre el base original. La conversión se realizó con llama.cpp build 13097.

No se documentan en la model card el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO. Tampoco se detallan innovaciones arquitectónicas propias: el trabajo es un ajuste fino de dominio sobre la arquitectura Qwen3 existente. La evaluación se apoya en el benchmark propio `ridloabelian/nusadialek-bench`, descrito en el informe técnico arXiv:2612.31735 (NusaStack v2.4 y NusaBench 1.0).

## Capacidades

- Generación de texto en indonesio y en nueve lenguas regionales indonesias (id, jv, su, min, ban, bbc, bug, bjn, bew).
- Traducción entre indonesio y las lenguas regionales, con énfasis en la fidelidad de registro.
- Manejo de registros de cortesía: krama inggil para javanés y lemes para sundanés.
- Generación de JSON estricto en escenarios de code-switching indonesio-lengua regional (evaluado en el task UMKM JSON Strict Pass).
- Respuestas con abstención cuando falta contexto (Grounded QA + Abstention, 88,0 % de acierto en el conjunto de evaluación).
- Compatible con el protocolo de chat de Qwen3 (ChatML) a través del `Modelfile` para Ollama.
- No se documentan capacidades multimodales, de audio ni de visión en esta ficha; el pipeline es exclusivamente text-generation.

## Casos de uso

- Atención al cliente en indonesio y lenguas regionales: el modelo puede gestionar conversaciones multi-turno y respetar el registro de cortesía adecuado (krama inggil, lemes), útil para administraciones locales o servicios públicos en Java, Bali y Sunda.
- Traducción asistida para medios o administraciones: aplicar el modelo para traducir contenidos del indonesio estándar a lenguas regionales manteniendo los niveles de cortesía exigidos.
- Generación de fichas de producto o formularios estructurados en JSON: gracias a la capacidad de JSON estricto en contextos de code-switching documentada al 96,7 %, es adecuado en microempresas (UMKM) que operan en varias lenguas a la vez.
- Sistemas de QA con abstención en bases documentales regionales: el modelo responde con citas o se abstiene cuando falta contexto, lo que reducen las alucinaciones en entornos con documentación limitada.
- Educación y promoción de lenguas minoritarias: asistentes que explican gramática, registros de cortesía o traducen textos cortos para estudiantes de lenguas regionales.
- Despliegue local en entornos con poca infraestructura: al distribuirse como GGUF Q4_K_M con 2,33 GB, se puede ejecutar en portátiles y en servicios municipales sin GPU dedicada, reduciendo la dependencia de APIs externas.
- Análisis o generación de reseñas en lenguas regionales: clasificación y generación de texto en los idiomas cubiertos por el conjunto de datos del autor.

## Benchmarks y rendimiento

Resultados de evaluación sobre conjunto no visto (n = 400) publicados por el autor:

| Metrica | Base (Qwen3-4B-Instruct-2507) | NusaDialek-4B v1.0 | Mejora |
|---|---|---|---|
| Translation chrF++ | 34,52 | 40,39 | +5,87 |
| Jawa Krama Inggil & Sunda Lemes Acc | 0,0 % | 50,0 % | +50,0 pp |
| Code-Switch UMKM JSON Strict Pass | 0,0 % | 96,7 % | +96,7 pp |
| Grounded QA + Abstention | 73,9 % | 88,0 % | +14,1 pp |

No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks generales en la información disponible.

## Requisitos de hardware

- VRAM estimada: el GGUF Q4_K_M de 2,33 GB puede cargarse en tarjetas con 4 GB de VRAM o inferirse en CPU con RAM suficiente.
- GPU recomendadas: RTX 3060/4060/4090, A100, H100 para inferencia con contexto largo o mayor throughput; el modelo cabe en GPU de consumo por debajo de 4 GB de VRAM.
- Opciones de despliegue: Ollama (`ollama run hf.co/ridloabelian/nusadialek-qwen3-4b-gguf:Q4_K_M`), llama.cpp (`llama-cli -hf ... -cnv`); el adapter LoRA F16 se puede aplicar sobre Qwen3-4B original.
- Latencia y throughput: no se han publicado mediciones específicas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Registro de cortesía | Licencia | Distribucion |
|---|---|---|---|---|---|
| NusaDialek-4B v1.0 | 4.000 millones | No disponible (herencia Qwen3) | Si (krama inggil, lemes) | Apache 2.0 | GGUF Q4_K_M, LoRA F16 GGUF |
| Qwen3-4B-Instruct-2507 | 4.000 millones | Larga (según familia Qwen3) | 0 % según evaluación del autor | Apache 2.0 | safetensors originales |
| Modelos generalistas region-agonosticos (Llama 3.1 8B, Mistral) | 7.000-8.000 millones | 32.000-128.000 tokens | No específico | Licencia propia | safetensors, GGUF (en comunidad) |

La ventaja diferencial de NusaDialek-4B frente al Qwen3-4B base es haber sido ajustado específicamente para idiomas minoritarios indonesios y registros de cortesía, con distribución GGUF ya preparada para Ollama y llama.cpp.

## Limitaciones y advertencias

- Sesgos: al estar entrenado sobre un dataset propio de una sola institución (`ridloabelian/nusadialek-bench`), puede reflejar sesgos del corpus; su acierto en registros de cortesía (50 %) aún deja un margen considerable si el uso requiere precisión alta.
- Riesgo de alucinación: como todo modelo 4B, puede inventar contenido en preguntas raras o fuera de las lenguas cubiertas; la evaluación de "Grounded QA + Abstention" alcanza 88 %, pero solo en el conjunto de evaluación del autor.
- Limitaciones de idioma: la ficha solo documenta los nueve códigos indicados; pueden aparecer fallos o mezcla de idiomas fuera de ese conjunto o en dialectos no estándar.
- Licencia: Apache 2.0 permite uso comercial, pero la evaluación de calidad y el rendimiento real en producción no han sido validados por terceros independientes más allá del informe técnico del autor.
- Despliegue: la cuantización Q4_K_M puede degradar ligeramente el rendimiento frente al base en tareas de razonamiento; conviene comparar en la propia aplicación.
- El GGUF-Q4_K_M está fusionado, por lo que si se quiere usar el LoRA F16 hay que aplicar el adapter sobre Qwen3-4B-Instruct-2507 y no sobre el GGUF fusionado.
- La información disponible no detalla tasa de alucinación, seguridad ni trazas de reasoning; cualquier uso crítico debe validarse con pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/nusadialek-qwen3-4b-gguf
- Modelo base en Hugging Face: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio LoRA (referenciado): https://huggingface.co/ridloabelian/nusadialek-qwen3-4b-lora
- Benchmark (referenciado): https://huggingface.co/datasets/ridloabelian/nusadialek-bench
- Informe técnico (NusaStack v2.4 y NusaBench 1.0): https://arxiv.org/abs/2612.31735
- DOI: https://doi.org/10.48550/arXiv.2612.31735
- Google Scholar (autor): https://scholar.google.com/citations?user=wuQPeqoAAAAJ
- ORCID (autor): https://orcid.org/0009-0004-6302-5608
