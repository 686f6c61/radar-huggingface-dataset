# ryanpavlicek/pyaegean-grc-gemma4-12b-gguf

## Resumen

pyaegean-grc-gemma4-12b-gguf es un ajuste fino de google/gemma-4-12B-it orientado a la traducción filológica de griego antiguo a inglés. Lo desarrolla el autor ryanpavlicek como parte del proyecto pyaegean, una herramienta de análisis y traducción de textos griegos clásicos. El modelo cubre registros que van del verso arcaico y épico (Homero) al ático clásico (drama, historia, filosofía, oratoria), pasando por la Septuaginta y el Nuevo Testamento griego.

Su rasgo diferencial es la ampliación del vocabulario BPE con 8.192 tokens nativos de griego politónico (270.336 tokens totales), lo que reduce la tokenización a 1,17 tokens por palabra en pasajes como Juan 1:1 y permite una reconstrucción Unicode exacta del 100% dentro de llama.cpp. Se distribuye únicamente en formato GGUF con cuatro cuantizaciones (Q4_K_M, Q5_K_M, Q6_K y Q8_0), lo que lo hace desplegable en GPU de consumo desde 8 GB de VRAM.

El entrenamiento combina preentrenamiento continuado sobre 51,18 millones de tokens de griego politónico con replay en inglés, seguido de un SFT multitarea de 62.990 ejemplos anclados en análisis morfosintáctico y glosas léxicas (Autenrieth, Middle Liddell, Dodson). La evaluación en un conjunto de test bloqueado de 13 obras no vistas reporta mejoras de +6,00 chrF++ y +8,04 BLEU sobre el modelo base en Q4_K_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base google/gemma-4-12B-it, ajuste fino) |
| Parametros totales | 11.938.807.856 (aproximadamente 12B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0 (GGUF) |
| Idiomas soportados | grc (griego antiguo politónico), en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 38,5 GB; ficheros individuales de 6,90 a 11,83 GiB) |
| Vocabulario | 270.336 tokens (262.144 base + 8.192 de griego politónico) |
| Tarea (pipeline) | translation |
| Modelo base | google/gemma-4-12B-it |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-12B-it y le añade un vocabulario BPE específico de griego antiguo politónico (NFC, con espíritus, acentos y subíndices iota) mediante merges de Continuing-BPE. Los 8.192 tokens nuevos se incorporaron con embeddings split-tied, de modo que las 262.144 filas originales del vocabulario base permanecen intactas durante el preentrenamiento continuado. Según la model card, esta ampliación añade solo 24,6 MiB al GGUF Q4_K_M y mejora la velocidad de generación un 8% respecto al modelo base sin modificar.

El entrenamiento se estructura en dos fases. La primera es un preentrenamiento continuado con 51,18 millones de tokens de griego antiguo politónico multirregistro más replay en inglés, que reduce la perplejidad de validación en griego de 1.035.154 a 46,20 (factor 22.406x) manteniendo la perplejidad en inglés estable en 23,64. La segunda es un SFT multitarea anclado en análisis con 62.990 ejemplos equilibrados procedentes de 562 obras, con cobertura léxica del 100% mediante glosas de Autenrieth, Middle Liddell y Dodson; cubre traducción directa, análisis morfosintáctico con traducción anclada en glosas (formato grc-joint-v4) y prompts de analizar-y-traducir. La partición de validación (DEV) y el locked_test están separados a nivel de obra de todas las fuentes de CPT y SFT.

## Capacidades

- Traducción de griego antiguo politónico a inglés en múltiples registros: verso épico y arcaico, ático clásico (drama, historia, filosofía, oratoria), Septuaginta y Nuevo Testamento.
- Análisis morfosintáctico (parse) del texto griego con glosas léxicas ancladas (Autenrieth, Middle Liddell, Dodson).
- Flujo de dos pasos "analizar y luego traducir" mediante prompts específicos.
- Tokenización nativa de griego politónico con round-trip Unicode exacto del 100% en llama.cpp.
- Conversación multi-turno (tag conversational en el Hub).
- Compatible con endpoints (tag endpoints_compatible).
- No se documentan capacidades de tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Traducción filológica de pasajes homéricos: el modelo está ajustado sobre verso épico y alcanza 46,43 chrF++ / 21,29 BLEU en el registro epic_verse del test bloqueado, frente a 34,52 / 9,34 del Gemma 4 base, lo que lo hace adecuado para edición asistida de la Ilíada y la Odisea.
- Análisis de la Septuaginta en investigación bíblica: en el registro lxx_koine la mejora es de +14,05 chrF++ y +19,55 BLEU sobre el modelo base, útil para alinear traducciones y detectar variantes textuales.
- Procesamiento del Nuevo Testamento griego: el registro koine_nt alcanza 68,01 chrF++ / 49,26 BLEU en Q4_K_M, adecuado para pipelines de corpus neotestamentario a escala.
- Edición digital de textos áticos: con 1,50 tokens por palabra en prosa ática, el modelo permite indexar y traducir corpus de Sófocles, Platón o Jenofonte en un servidor local con llama.cpp.
- Herramientas de aprendizaje de griego clásico: integrado en pyaegean, puede generar análisis morfosintáctico y glosa léxica junto a la traducción, útil en plataformas docentes de filología.
- Despliegue en estaciones de trabajo de humanidades: la cuantización Q4_K_M (6,90 GiB) cabe en GPU de 8 GB de VRAM o en equipos con 16 GB de memoria unificada, lo que permite inferencia local sin infraestructura de servidor.
- Evaluación de corpus con requisitos de reproducibilidad: el modelo se distribuye con hashes SHA-256 por fichero y evaluación con decodificación greedy y thinking desactivado, lo que facilita auditorías de resultados.

## Benchmarks y rendimiento

Evaluación en un conjunto locked_test de 270 pasajes (45 por registro, 6 registros) procedentes de 13 obras no vistas, con llama-server --jinja, decodificación greedy (temperature=0, max_tokens=640) y thinking desactivado. Los resultados proceden de la model card del autor.

| Modelo (GGUF) | Condición | chrF++ | chrF | BLEU | Grammar Probes | Velocidad (L4) |
|---|---|---:|---:|---:|---:|---:|
| Stock gemma-4-12B-it Q4_K_M | raw | 39,93 | 41,62 | 12,08 | 93,4% | 66,0 tok/s |
| Stock gemma-4-12B-it Q4_K_M | grounded | 40,32 | 42,05 | 12,36 | 90,1% | 52,1 tok/s |
| pyaegean Q4_K_M | raw | 45,93 | 47,00 | 20,12 | 89,0% | 71,3 tok/s |
| pyaegean Q4_K_M | grounded | 46,31 | 47,35 | 20,45 | 92,3% | 56,2 tok/s |
| pyaegean Q5_K_M | raw | 46,24 | 47,32 | 20,66 | 89,0% | 65,0 tok/s |
| pyaegean Q5_K_M | grounded | 46,74 | 47,82 | 20,86 | 89,0% | 52,3 tok/s |
| pyaegean Q8_0 | raw | 46,44 | 47,56 | 20,57 | 89,0% | 50,3 tok/s |
| pyaegean Q8_0 | grounded | 46,64 | 47,73 | 21,02 | 92,3% | 42,6 tok/s |

Desglose por registro en locked_test (grounded, chrF++ / BLEU):

| Registro | Stock Q4_K_M | pyaegean Q4_K_M | pyaegean Q5_K_M | pyaegean Q8_0 | Mejor ganancia |
|---|---:|---:|---:|---:|---|
| Septuaginta (lxx_koine) | 46,78 / 22,89 | 58,96 / 39,11 | 60,38 / 41,96 | 60,83 / 42,44 | +14,05 chrF++ / +19,55 BLEU |
| Verso épico (epic_verse) | 34,52 / 9,34 | 45,45 / 19,94 | 45,49 / 20,05 | 46,43 / 21,29 | +11,91 chrF++ / +11,95 BLEU |
| Nuevo Testamento (koine_nt) | 58,05 / 32,78 | 66,20 / 49,26 | 68,01 / 49,26 (truncado en la fuente) | no disponible | no disponible |

## Requisitos de hardware

- Q4_K_M (6,90 GiB): GPU con 8 GB de VRAM o 16 GB de memoria unificada; opción más rápida (71,3 tok/s en L4, condición raw).
- Q5_K_M (7,98 GiB): GPU con 10-12 GB de VRAM o 16 GB de memoria unificada; según el autor, mejor equilibrio calidad/tamaño (52,3 tok/s en L4, grounded).
- Q6_K (9,14 GiB): GPU con 12-16 GB de VRAM o 24 GB de memoria unificada.
- Q8_0 (11,83 GiB): GPU con 16-24 GB de VRAM o 32 GB o más de memoria unificada; referencia casi sin pérdida (42,6 tok/s en L4, grounded).
- Cabe en GPU de consumo: sí, desde el Q4_K_M en tarjetas de 8 GB.
- Opciones de despliegue: llama.cpp y llama-server (validado con --jinja y enable_thinking=false); GGUF compatible con el ecosistema llama.cpp (Ollama, LM Studio y similares no se mencionan explícitamente en la información disponible).
- Latencia y throughput: medidos en NVIDIA L4, entre 42,6 y 71,3 tok/s según cuantización y condición (raw frente a grounded).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | chrF++ (locked_test, raw) | BLEU (raw) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| google/gemma-4-12B-it (Q4_K_M) | ~12B | no disponible | 39,93 | 12,08 | no disponible en la fuente | Hugging Face |
| pyaegean-grc-gemma4-12b (Q4_K_M) | ~12B | no disponible | 45,93 | 20,12 | apache-2.0 | Hugging Face (GGUF) |
| pyaegean-grc-gemma4-12b (Q5_K_M) | ~12B | no disponible | 46,24 | 20,66 | apache-2.0 | Hugging Face (GGUF) |
| pyaegean-grc-gemma4-12b (Q8_0) | ~12B | no disponible | 46,44 | 20,57 | apache-2.0 | Hugging Face (GGUF) |

No se han identificado en la información disponible otros modelos de traducción de griego antiguo comparables fuera de la familia Gemma 4.

## Limitaciones y advertencias

- El modelo está especializado únicamente en la dirección griego antiguo a inglés; no se documenta traducción inversa ni a otros idiomas.
- La evaluación se limita a 270 pasajes de 13 obras; el rendimiento fuera de los registros cubiertos (por ejemplo, griego bizantino o papiros) no está medido.
- Los datos de benchmarks provienen del propio autor y no de una evaluación independiente.
- El modelo base google/gemma-4-12B-it tiene sus propias condiciones de uso; la model card declara licencia apache-2.0 para el ajuste, pero conviene verificar la compatibilidad con la licencia del modelo base antes de uso comercial.
- El autor afirma que no se usaron datos de entrenamiento con licencia NonCommercial, pero no se detalla la composición completa del corpus.
- Riesgo de alucinación en pasajes corruptos o fragmentarios: no se documentan mecanismos de abstención ni de detección de texto dañado.
- El contexto máximo no está especificado en la información disponible, lo que impide planificar tareas de documentos largos.
- El repositorio presenta 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria del rendimiento reportado.
- La fila de koine_nt en el desglose por registro aparece truncada en la fuente para Q5_K_M y Q8_0, por lo que esos valores no son verificables.

## Enlaces

- Hugging Face: https://huggingface.co/ryanpavlicek/pyaegean-grc-gemma4-12b-gguf
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Repositorio pyaegean: https://github.com/ryanpavlicek/pyaegean
