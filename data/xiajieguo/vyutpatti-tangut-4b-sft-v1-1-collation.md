# XiajieGuo/vyutpatti-tangut-4b-sft-v1.1-collation

## Resumen

Vyutpatti-Tangut-4B-SFT-v1.1-Collation es un ajuste fino continuado de XiajieGuo/vyutpatti-tangut-4b-sft, un Qwen/Qwen3-4B ampliado con 6.176 tokens Unicode atomicos para caracteres tangut (escritura xixia). Lo desarrolla el usuario XiajieGuo y esta orientado a filologia computacional: glosado interlineal de Leipzig, analisis sintactico en Universal Dependencies (CoNLL-U), fonologia GX2024.11 y colacion critica de textos budistas en sanscrito, tibetano clasico, tangut y chino.

El modelo resuelve un problema muy concreto: los LLM generalistas no conocen la escritura tangut ni sus convenciones filologicas, y el tokenizador estandar de Qwen3 fragmenta cada caracter en varios subtokens. Con el vocabulario ampliado a 157.888 entradas y 4.441.898.496 parametros totales (4,574B segun la model card), este checkpoint incorpora una edicion critica verificada de 42 estrofas del *Mahāsahasrapramardanī Ratnagāthā* (Pañcarakṣā) y se entrena en BF16 sobre una unica NVIDIA L4 de 24 GB.

Es relevante ahora porque demuestra que un ajuste fino continuado con LoRA r=32 sobre un modelo de 4B puede mejorar tareas filologicas de bajos recursos con hardware de gama media, manteniendo reenvio estratificado del corpus abierto y pesos derivados de Qwen3 bajo licencia Apache-2.0. Las mejoras se miden en un banco de pruebas propio, Tangut-Bench, de 150 items estrictamente reservados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivado de Qwen3-4B, con vocabulario ampliado (+6.176 tokens tangut, 157.888 totales con padding) |
| Parametros totales | 4.441.898.496 (4,574B segun la model card) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el checkpoint se publica y entrena en BF16) |
| Idiomas soportados | Tangut (txg), chino (zh), tibetano clasico (bo), sanscrito (sa), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B, un transformer decoder-only denso, cuyo vocabulario se amplia con 6.176 tokens Unicode atomicos para caracteres tangut (157.888 entradas totales con padding). El checkpoint de partida ya incluia esta ampliacion; el ajuste v1.1 anade datos de colacion filologica y preserva congelados los embeddings tangut durante la etapa de SFT.

El entrenamiento se ejecuta sobre una unica NVIDIA L4 de 24 GB en BF16 en dos etapas. La etapa A (CPT enfocado) usa 200 documentos: bloques de colacion cuatrilingue, reglas filologicas repetidas 4 veces y reenvio de CPT abierto, empaquetados en 146 bloques (149,5k tokens), con LoRA r=32, lr=4e-5 y cpt_loss final de 2,0331. La etapa B (SFT continuado multitarea) usa 1.569 ejemplos: 123 items de colacion/glosado/QA repetidos 3 veces mas 1.200 ejemplos de SFT abierto estratificado, LoRA r=32 con 66,06M parametros entrenables, lr=3e-5, 3 epocas, sft_train_loss de 0,4154 y sft_eval_loss de 0,3547 en 55,0 minutos. No se menciona RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de texto filologico en tangut, chino, tibetano clasico, sanscrito e ingles.
- Glosado interlineal de Leipzig estricto 1 a 1 sin diccionario (tarea leipzig_gloss).
- Analisis sintactico en formato Universal Dependencies CoNLL-U (tarea ud_parse).
- Transcripcion fonologica conforme a GX2024.11 y al sistema *Wenhai* (tarea phonology_wenhai), con 100% de exactitud reportada en versos no vistos de 14 a 18 caracteres sin indicacion de diccionario.
- Traduccion tangut a chino e ingles.
- Restauracion de manuscritos con lagunas marcadas con □ (tarea cloze_restore).
- Colacion critica de textos budistas y respuesta a preguntas sobre convenciones filologicas.
- Soporte de conversacion multiturno mediante plantilla de chat de Qwen3 con la etiqueta de pensamiento desactivada (enable_thinking=False).
- Soporte de tool calling y function calling: no disponible en la informacion.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Glosado automatizado de manuscritos tangut: procesar transcripciones de versos xixia y obtener segmentacion, transcripcion GX2024.11 y glosa de Leipzig 1 a 1, aprovechando los tokens atomicos para evitar fragmentacion de caracteres.
- Edicion critica digital de textos budistas: alinear testimonios en sanscrito, tibetano, tangut y chino para un texto como la Pañcarakṣā y generar tablas de variantes, tal como se hizo con `Инв.№817` / `Or.12380/2474` / CBETA `T0999`.
- Etiquetado sintactico asistido para corpus historicos: producir salidas CoNLL-U preliminares que un filologo revisa, reduciendo el coste de construir treebanks de lenguas muertas de bajos recursos.
- Restauracion de fragmentos con lagunas: completar secciones danadas de manuscritos marcadas con □ en tareas de transcripcion de archivo.
- Apoyo a investigadores en linguistica historica: consulta en lenguaje natural sobre reglas fonologicas GX2024.11, convenciones de glossing y morfologia tangut, servido como asistente conversacional con `text-generation-inference` o endpoints compatibles.
- Integracion en pipelines de publicacion academica: generar borradores de aparato critico y anotaciones interlineales en formato reutilizable por herramientas de TEI o LaTeX, con revisión humana posterior obligatoria.
- Docencia universitaria de filologia tibeto-birmana: entorno de practica que devuelve segmentacion y glosa de ejemplo, util como primera pasada sobre ejercicios, dado que el modelo consume recursos modestos en una L4 o equivalente de 24 GB.

## Benchmarks y rendimiento

Resultados declarados en Tangut-Bench, 150 items estrictamente reservados:

| Tarea | Qwen/Qwen3-4B stock | v1.0-sft | v1.0-rlvr | v1.1-collation | Delta vs. v1.0-sft |
|---|---:|---:|---:|---:|---:|
| leipzig_gloss (Zero-Lexicon) | 0,00% | 43,05% | 43,05% | 47,07% | +4,02 pts |
| ud_parse (CoNLL-U) | 0,00% | 24,09% | 24,43% | 25,64% | +1,55 pts |
| phonology_wenhai (GX2024.11 y Wenhai) | 0,00% | 84,67% | 82,33% | 75,33% | -9,34 pts |
| translation (tangut a zh/en) | 3,92% | 55,38% | 55,68% | 52,44% | -2,94 pts |
| cloze_restore (manuscrito □) | 6,00% | 12,33% | 12,33% | 10,50% | -1,83 pts |
| Media macro de 5 tareas | 1,98% | 43,90% | 43,57% | 42,20% | -1,70 pts |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor recomienda v1.1-collation para glosado de Leipzig y parsing UD, y v1.0-sft para recuperacion de diccionario GX2024.11 / Wenhai.

## Requisitos de hardware

- VRAM estimatoria para inferencia en BF16: en torno a 9 GB solo para pesos, mas KV cache y activaciones; con seguridad por encima de 12 GB en practica.
- GPU recomendadas: NVIDIA L4 (24 GB), A10G, RTX 4090 o A100/H100; la model card confirma entrenamiento en una unica L4 de 24 GB.
- En tarjetas consumer: encaja en RTX 4090 (24 GB) en BF16; en GPUs de 16 GB o menos seria necesario cuantizar a 8 o 4 bits, dato no verificado por el autor.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (metodo documentado), `text-generation-inference` (tag del repositorio), endpoints compatibles; soporte GGUF/Ollama/llama.cpp no disponible en la informacion.
- Latencia y throughput: no disponibles. Como referencia, el SFT de 3 epocas sobre 1.569 ejemplos con LoRA r=32 en L4 tardo 55,0 minutos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Leipzing gloss | UD parse | Fonologia | Licencia |
|---|---|---|---|---|---|---|
| vyutpatti-tangut-4b-sft-v1.1-collation | 4,44B | No disponible | 47,07% | 25,64% | 75,33% | Apache-2.0 |
| vyutpatti-tangut-4b-sft (v1.0) | 4,44B | No disponible | 43,05% | 24,09% | 84,67% | Apache-2.0 |
| Qwen/Qwen3-4B stock | 4,02B aprox. | No disponible en la informacion | 0,00% | 0,00% | 0,00% | Apache-2.0 |

No se han identificado en la informacion disponible otros modelos publicos especializados en tangut o filologia xixia para comparar.

## Limitaciones y advertencias

- El rendimiento absoluto en tareas filologicas es bajo en terminos de precision: UD parse del 25,64% y glosado del 47,07% sobre 150 items. Los resultados deben tratarse como asistencia, no como sustituto de revision experta.
- Regresion respecto a v1.0-sft en fonologia Wenhai (-9,34 pts), traduccion (-2,94 pts) y restauracion de lagunas (-1,83 pts); la media macro de 5 tareas baja 1,70 pts.
- Riesgo de alucinacion en contenido historico y traduccion cerrada (closed-book) de textos sanscritos y tibetanos; el autor recomienda emparejar con corpus filologicos recuperados.
- El banco de evaluacion (Tangut-Bench) es propio del autor y pequeno (150 items), lo que limita la comparabilidad con evaluaciones independientes.
- Longitud de contexto y tokenizador exacto no detallados en la model card; requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio.
- El vocabulario ampliado con 6.176 caracteres tangut incrementa la matriz de embeddings y el tamano del repositorio a 8,9 GB, encareciendo el despliegue frente a un Qwen3-4B estandar.
- Licencia Apache-2.0 permite uso comercial, pero los datos de entrenamiento incluyen corpus abiertos y de dominio publico segun el autor; no hay auditoria independiente de dicha afirmacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/XiajieGuo/vyutpatti-tangut-4b-sft-v1.1-collation
- Modelo base: https://huggingface.co/XiajieGuo/vyutpatti-tangut-4b-sft
- Qwen3-4B de referencia: https://huggingface.co/Qwen/Qwen3-4B
