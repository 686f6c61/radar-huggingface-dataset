# Sameer0313/uqab-1.0

## Resumen

Uqab 1.0 (عُقاب 1.0) es un modelo de lenguaje bilingüe kashmiri (escritura perso-árabe, `کٲشُر`) e inglés, desarrollado por Sameer0313 mediante ajuste fino supervisado del modelo base Qwen/Qwen3.5-9B, un transformer causal de texto con 8.954B de parámetros y licencia Apache 2.0. El modelo se distribuye como un checkpoint fusionado (LoRA merged) orientado a generación de texto conversacional y a tareas de instrucción en kashmiri, un idioma con recursos limitados y poca cobertura en los modelos generalistas.

La propuesta de valor es doble: por un lado, mejora el vocabulario cotidiano en kashmiri, la traducción literaria y poética, la corrección gramatical y la traducción KS→EN respecto a su predecesor Uqab 0.1 (4B); por otro, conserva intactas las capacidades de matemáticas y programación del modelo base en inglés. El entrenamiento se realizó en dos fases (preentrenamiento continuado con 14.9M de tokens y SFT con 32.117 ejemplos) sobre un corpus auditado que incluye Wikipedia en kashmiri, textos del Corán, material escolar JKBOSE y poesía clásica.

El autor lo presenta explícitamente como un checkpoint de investigación: recomienda verificar hechos importantes y señala que persisten alucinaciones en datos históricos concretos y pequeños deslizamientos de préstamos del urdu, por lo que en producción conviene combinarlo con RAG o alineamiento DPO adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3_5ForCausalLM), con capas Gated DeltaNet y capas de atención |
| Parametros totales | 8.954B (según model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el entrenamiento usó bloques empaquetados de 2.048 tokens) |
| Tipos de cuantizacion | No disponible (el repo contiene safetensors en precisión completa; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | Kashmiri (`ks`, perso-árabe) e inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 17.9 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer causal de 8.954B de parámetros que combina capas Gated DeltaNet con capas de atención clásica. El ajuste se realizó con LoRA de rango 64 y alpha 128 sobre 12 proyecciones lineales de texto (repartidas entre capas Gated DeltaNet y de atención), con pesos maestros en fp32 y autocast bf16, enmascaramiento de pérdida solo sobre tokens del asistente y `enable_thinking=False`. El entrenamiento completo consumió 263,4 minutos en una A100-80GB con un pico de VRAM de 33,64 GB.

La fase 1 (preentrenamiento continuado) empleó 152.146 filas con 3.947.828 palabras limpias de kashmiri (0,618 diacríticos por palabra), equivalentes a 14.941.831 tokens y 7.295 bloques empaquetados de 2.048 tokens, durante 227 pasos con batch efectivo 32 y tasa de aprendizaje 8e-5 con decaimiento coseno; la pérdida bajó de 2,9586 a 1,6769 (perplejidad de 19,3 a 5,3). Las fuentes auditadas incluyen el corpus base de Uqab 0.1 (2,14M palabras), Wikipedia en kashmiri (937K palabras, CC-BY-SA), `kaeshur-quran-data` (616K palabras, MIT), el diccionario DCAD-2000 (141K palabras), `fineweb-2` filtrado, los 12 capítulos de kashmiri de JKBOSE Class 10 y 133 poemas clásicos; se descartó el shard de kashmiri en fuente heredada de `ai4bharat/sangraha` por estar corrupto.

La fase 2 (SFT) usó 32.117 ejemplos de entrenamiento y 1.683 de validación durante 1,5 épocas (1.505 pasos, batch efectivo 32, tasa 4e-5 coseno), con 11 de 11 checkpoints de validación marcados como mejores y una pérdida final de 1,0407. El dataset de SFT incluye 7.385 ejemplos de replay en inglés de `alpaca-cleaned`, 5.600 entradas de diccionario moderno con diacríticos, 1.600 entradas de Grierson, 4.400 pares paralelos del Corán, 900 pares de conversión de escritura, 999 pares de QA de Wikipedia, 916 pares de poesía trilingüe, 868 pares filtrados de `smolsent` y material gramatical y biográfico de JKBOSE-10. Para evitar fugas de evaluación se bloquearon 4.977 cadenas normalizadas provenientes de FLORES+ devtest, FLORES+ dev, `ud-kashmiri-zaan` y sondas gramaticales reservadas, eliminando 52 colisiones en el corpus de preentrenamiento.

## Capacidades

- Generación de texto conversacional en kashmiri e inglés, con saludos y respuestas cotidianas naturales en kashmiri.
- Traducción bidireccional EN↔KS, con especial mejora en KS→EN y en traducción poética y literaria.
- Corrección gramatical en kashmiri, incluida la concordancia de género.
- Explicaciones de ciencia y vocabulario escolar en kashmiri (contenido basado en JKBOSE-10).
- Razonamiento matemático de varios pasos en inglés (el ejemplo de la model card conserva el cálculo `Rs. 3.420`).
- Generación de código en inglés (el ejemplo de la model card produce una función `is_palindrome` correcta).
- Procesamiento de escritura perso-árabe con diacríticos (el corpus de entrenamiento tiene 0,618 diacríticos por palabra).
- Conversión entre sistemas de escritura del kashmiri (900 pares de conversión en el SFT).
- Modo de razonamiento desactivado en el ajuste (`enable_thinking=False`); no se documenta soporte de tool calling, function calling ni uso como agente multi-paso.
- Capacidades de visión y audio: no disponibles (modelo solo de texto).

## Casos de uso

- Atención al cliente en kashmiri: el modelo gestiona conversaciones multi-turno con saludos y respuestas cotidianas naturales en kashmiri, adecuado para servicios públicos o comercios de Cachemira que atienden en lengua local.
- Traducción KS→EN de documentos y noticias: con 55,74 chrF++ y 30,10 BLEU en FLORES+ dev, es útil para pre-traducir contenido kashmiri antes de revisión humana.
- Traducción poética y literaria: la model card documenta traducciones poéticas correctas (por ejemplo, "O gardener, bring forth the glory of spring!"), lo que lo hace apto para proyectos editoriales de poesía clásica kashmiri (Koshur Kalaam).
- Corrección gramatical de textos en kashmiri: corrige concordancia de género y errores de cópula, útil como asistente de edición para profesores y estudiantes.
- Apoyo educativo en kashmiri: explicaciones de ciencia y vocabulario basadas en el currículo JKBOSE-10, aprovechables en plataformas de refuerzo escolar.
- Asistente bilingüe para desarrolladores: conserva matemáticas y programación en inglés del modelo base, por lo que puede usarse como chatbot técnico en inglés con capacidad de responder también en kashmiri.
- Normalización de escritura perso-árabe: los 900 pares de conversión de escritura del SFT permiten tareas de conversión entre variantes ortográficas del kashmiri.

## Benchmarks y rendimiento

Evaluación en FLORES+ dev (n=80, decodificación greedy), comparada con Uqab 0.1 (4.206B):

| Modelo | Base val_loss | Post-CPT val_loss | EN→KS chrF++ (BLEU) | KS→EN chrF++ (BLEU) |
|---|---:|---:|---:|---:|
| Uqab 0.1 (4.206B) | 2,9714 | 1,9491 | 28,39 (4,67) | 54,56 (27,87) |
| Uqab 1.0 (8.954B) | 2,0735 | 1,4822 | 28,22 (4,77) | 55,74 (30,10) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card también reporta una auditoría cualitativa de 25 prompts: fortalezas en saludos, traducción poética, corrección de concordancia de género, explicación científica y matemáticas/código en inglés; debilidades en identidad en kashmiri (fuga de una frase en urdu), cópula en un ejemplo autogenerado, glosas inventadas de pares mínimos con diacríticos y alucinación en el año y lugar de nacimiento de Mahjoor (1926/Sargodha en lugar de 1888/Mitrigom Pulwama).

## Requisitos de hardware

- VRAM estimada para inferencia: el entrenamiento alcanzó un pico de 33,64 GB en A100-80GB con LoRA; en inferencia con pesos bf16 de 8.954B se estima alrededor de 18 GB (cálculo orientativo, no publicado por el autor), y en cuantización de 8 bits o 4 bits bajaría a rangos de 10-12 GB y 6-8 GB respectivamente (estimaciones, no verificadas).
- GPU recomendadas: A100-80GB o H100 para precisión completa y lotes grandes; A100-40GB o L40S para bf16 con batch moderado.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en bf16 con margen amplio para contexto largo; sí cabría en cuantización de 8 bits o 4 bits, aunque el autor no publica versiones cuantizadas.
- Opciones de despliegue: al ser safetensors de un modelo Qwen3.5, es compatible con vLLM y TGI (sujeto a soporte de la arquitectura Qwen3.5 en la versión instalada); para llama.cpp y Ollama sería necesario convertir a GGUF, no publicado por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Uqab 1.0 | 8.954B | No disponible | ks, en | Apache 2.0 | Hugging Face (Sameer0313/uqab-1.0) |
| Uqab 0.1 | 4.206B | No disponible | ks, en | No disponible en la información | Hugging Face (mismo autor) |
| Qwen/Qwen3.5-9B | 8.954B | No disponible | Multilingüe (no detallado) | Apache 2.0 | Hugging Face (modelo base) |
| kashmiri-rotary-it2-1b-en2ks / ks2en | ~1B | No disponible | ks, en | No disponible en la información | Hugging Face (mismo autor; especializados en traducción) |

Frente a Uqab 0.1, Uqab 1.0 duplica parámetros y mejora la pérdida de validación post-CPT (1,4822 frente a 1,9491) y el BLEU KS→EN (30,10 frente a 27,87), aunque el chrF++ EN→KS es ligeramente inferior (28,22 frente a 28,39). Frente al modelo base Qwen3.5-9B, Uqab 1.0 sacrifica cobertura multilingüe general a cambio de especialización en kashmiri. Para traducción pura EN↔KS de máxima precisión, el propio autor recomienda los modelos rotatorios de 1B en2ks y ks2en.

## Limitaciones y advertencias

- Alucinaciones en hechos históricos concretos de Cachemira: la model card documenta un error en el año y lugar de nacimiento de Mahjoor (1926/Sargodha en lugar de 1888/Mitrigom Pulwama); el autor recomienda RAG para datos factuales.
- Fuga de préstamos del urdu y errores de cópula en algunos ejemplos generados (por ejemplo, `تِم چھُ` y `سُہ چھےٚ`), pendientes de alineamiento DPO.
- Glosas inventadas de pares mínimos con diacríticos en tareas de gramática.
- Cobertura limitada a dos idiomas (kashmiri e inglés); no es un modelo multilingüe general.
- Longitud de contexto no documentada; el entrenamiento usó bloques de 2.048 tokens, por lo que contextos muy largos pueden degradar la calidad.
- Licencia Apache 2.0: permite uso comercial, pero el modelo se distribuye como checkpoint de investigación sin garantías de exactitud factual.
- El recuento de parámetros del repo (17,9 GB en safetensors) es coherente con bf16 para 8.954B, pero el autor advierte de que el recuento de parámetros no está verificado.
- No se publican cuantizaciones oficiales ni resultados de benchmarks estándar (MMLU, HumanEval, GSM8K), lo que dificulta comparar con modelos generalistas.
- Riesgo de sesgo derivado del corpus: fuentes religiosas, escolares y de Wikipedia en kashmiri pueden sobrerrepresentar ciertos dominios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sameer0313/uqab-1.0
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelos de traducción especializados del mismo autor:
  - https://huggingface.co/Sameer0313/kashmiri-rotary-it2-1b-en2ks
  - https://huggingface.co/Sameer0313/kashmiri-rotary-it2-1b-ks2en
