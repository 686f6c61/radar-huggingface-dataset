# yaartal/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NEO-CODER-MAX-MTP-GGUF

## Resumen

Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NEO-CODER-MAX-MTP-GGUF es un ajuste fino (fine-tune) multi-etapa del modelo Qwen3.8-27B, publicado por el usuario yaartal a partir del trabajo original de DavidAU. Se distribuye exclusivamente en formato GGUF cuantizado, con variantes "regulares" y "MTP" (multi-token prediction), además de la familia de cuantizaciones propietaria "Turbo Brilliance 50x V2 AGI". El modelo tiene 26.895.998.464 parámetros (~26,9 mil millones) y está etiquetado como image-text-to-text, aunque el pipeline real de uso descrito en la model card es conversacional y de generación de texto.

El modelo se presenta como un ajuste orientado a razonamiento, escritura creativa, rol y código, con un proceso de "abliteration" (eliminación de rechazos) que lo marca como "uncensored" y "heretic". Su propuesta central es reducir drásticamente el consumo de tokens de razonamiento (hasta 1/10 en algunos casos) manteniendo la calidad, mediante los métodos que el autor denomina "Cold Fusion" y "Fable Fusion 711". El autor afirma que supera al Qwen3.8-27B base en siete benchmarks críticos, aunque no se aportan tablas verificables en la información disponible.

La relevancia actual del modelo radica en su enfoque en eficiencia de tokens de pensamiento y en su disponibilidad en cuantizaciones para hardware de consumo. No obstante, conviene tratar con cautela las afirmaciones de rendimiento de la model card, ya que no se acompañan de resultados reproducibles ni de comparaciones formales en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.8-27B); no se detalla en la información disponible |
| Parámetros totales | 26.895.998.464 (~26,9 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF: cuantizaciones regulares, MTP GGUF y "Turbo Brilliance 50x V2 AGI"; se mencionan 4 bit y 8 bit (Q4KS, 8 bit) |
| Idiomas soportados | ar, zh, en, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 492,8 GB con múltiples cuantizaciones) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de indicar que deriva de Qwen3.8-27B y que emplea un esquema de "multi-stage tune" y "multi-state merge". El autor menciona los métodos "Cold Fusion" y "Fable Fusion 711" como base del entrenamiento, así como un proceso de "abliteration" (eliminación de comportamientos de rechazo) que da lugar a las variantes "Heretic" y "Uncensored". También se citan los datasets DavidAU/Polar-STRICT-Datasets y DavidAU/F451-STRICT-Datasets, sin especificar composición ni número de tokens.

El modelo incorpora variantes MTP (multi-token prediction), lo que sugiere decodificación especulativa o predicción de varios tokens por paso para acelerar la inferencia. Las cuantizaciones "Turbo Brilliance 50x V2 AGI" se describen como un sistema para "enfocar y magnificar" el rendimiento del modelo reduciendo el uso de tokens. No se aportan datos sobre RLHF, DPO ni sobre el volumen total de tokens de entrenamiento en la información disponible.

## Capacidades

- Generación de texto conversacional y multi-turno.
- Razonamiento con modo "thinking" (etiquetas think) y reducción de tokens de pensamiento respecto al modelo base.
- Escritura creativa, ficción, narrativa de todos los géneros y roleplaying.
- Generación de código (etiqueta "coder", variante "NEO-CODER").
- Capacidades multilingües en 16 idiomas.
- Soporte declarado de tool calling / function calling (mencionado en la model card como "strongest tool calling performance ever recorded", sin datos verificables).
- Capacidades de imagen-texto según el pipeline declarado (image-text-to-text), aunque no se detallan en la información disponible.
- Uso general ("all use cases") según las etiquetas del autor.

## Casos de uso

- Escritura creativa y narrativa: el ajuste está orientado explícitamente a ficción y rol, por lo que puede emplearse para generar relatos, diálogos y tramas con estilo consistente y sin filtros de contenido.
- Roleplaying y personajes conversacionales: la variante "uncensored" permite mantener personajes con registros y temáticas que los modelos alineados rechazarían.
- Asistencia a guionistas y novelistas: reducción de tokens de pensamiento para iterar rápido sobre borradores sin esperar largas cadenas de razonamiento.
- Generación de código en local: la etiqueta "coder" y las cuantizaciones 4 bit permiten desplegarlo en estaciones de trabajo con GPU de consumo para autocompletado y refactorización.
- Traducción y contenido multilingüe: cobertura de 16 idiomas para localización de textos y atención al cliente en varios idiomas.
- Experimentación en investigación: útil para estudiar efectos de abliteration, eficiencia de tokens de razonamiento y decodificación MTP en un modelo de ~27 B.
- Despliegue en hardware de consumo: las cuantizaciones GGUF permiten ejecución en GPUs de gama alta de consumo y en CPU con llama.cpp.

## Benchmarks y rendimiento

La model card afirma superar al Qwen3.8-27B base en siete benchmarks críticos, con valores citados de ARC-C de 735 en 8 bit y 719 en 4 bit, y ARC-E superior a 880. Sin embargo, no se presentan tablas formales, metodología ni resultados reproducibles en la información disponible.

| Benchmark | Valor citado | Notas |
|---|---|---|
| ARC-C (8 bit) | 735 | Afirmación del autor, sin metodología |
| ARC-C (4 bit) | 719 | Afirmación del autor, sin metodología |
| ARC-E | >880 | Afirmación del autor, sin metodología |

No se han publicado resultados verificables de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; para ~27 B en 4 bit se estiman en torno a 15-18 GB y en 8 bit en torno a 28-30 GB, según cuantización.
- GPU recomendadas: no especificadas por el autor; por tamaño, una RTX 4090 (24 GB) podría ejecutar cuantizaciones 4 bit, y A100/H100 para 8 bit o precisión completa.
- GPU de consumo: sí, previsiblemente en cuantizaciones 4 bit en GPUs con 16-24 GB de VRAM.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF; el autor menciona compatibilidad con endpoints.
- Latencia y throughput: no disponibles; el autor afirma reducción de tokens de pensamiento de 1/2 a 1/10, lo que implicaría menor latencia efectiva, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (yaartal) | ~26,9 B | no disponible | apache-2.0 | GGUF | Fine-tune "uncensored" con MTP y cuantizaciones Turbo Brilliance |
| Qwen3.8-27B (base) | ~27 B | no disponible | no disponible | no disponible | Modelo base citado por el autor |
| Qwen3.6-35B-A3B | 35 B (MoE) | no disponible | no disponible | no disponible | Citado como referencia superada en benchmarks por el autor |
| Qwen3.6-27B / Qwen3.5-27B | ~27 B | no disponible | no disponible | no disponible | Citados como referencia superada por el autor |

Los datos de los modelos comparables provienen únicamente de las afirmaciones de la model card; no se dispone de especificaciones verificadas en la información proporcionada.

## Limitaciones y advertencias

- Las afirmaciones de rendimiento (ARC-C 735, superación de siete benchmarks) no van acompañadas de metodología ni resultados reproducibles; deben tratarse como no verificadas.
- El proceso de abliteration y la etiqueta "uncensored" implican ausencia de filtros de seguridad, con riesgo de generar contenido ofensivo, ilegal o dañino; no es adecuado para aplicaciones públicas sin moderación adicional.
- Riesgo de alucinación inherente a los modelos de lenguaje; la reducción de tokens de pensamiento puede agravar errores en tareas que requieren razonamiento profundo.
- La licencia apache-2.0 se declara en el repo, pero el modelo base y los datasets de terceros pueden imponer condiciones adicionales que conviene revisar antes de uso comercial.
- El pipeline declarado es image-text-to-text, pero no se documentan capacidades de visión ni su calidad; no debe asumirse multimodalidad funcional.
- Longitud de contexto no documentada; no se debe asumir una ventana larga sin verificación.
- El repo es muy grande (492,8 GB) por acumulación de cuantizaciones; la descarga completa es poco práctica y conviene seleccionar un único archivo GGUF.
- Modelo de nicho con 0 likes y autor no verificado; soporte y mantenimiento no garantizados.

## Enlaces

- Hugging Face: https://huggingface.co/yaartal/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NEO-CODER-MAX-MTP-GGUF
- Modelo base: https://huggingface.co/DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU
- Perfil del autor original: https://huggingface.co/DavidAU
- Colecciones de DavidAU: https://huggingface.co/DavidAU/collections
- Modelos en tendencia de DavidAU: https://huggingface.co/models?sort=trending&search=DavidAU
- FAQs de DavidAU: https://huggingface.co/DavidAU/support
- Variante 27B Heretic v2 Turbo Brilliance: https://huggingface.co/DavidAU/Qwen3.8-27B-Ultimate-Heretic-Uncensored-Turbo-Brilliance-50x-AGI-NEO-GGUF
- Variante 27B no-Heretic v1: https://huggingface.co/DavidAU/Qwen3.8-27B-Turbo-Brilliance-50X-Reasoning-Instruct-NEO-MAX-MTP-GGUF
- Variante 180B QNext Heretic v1: https://huggingface.co/DavidAU/Qwen3.8-Flash-Next-Abliterated-Uncensored-Turbo-Brilliance-50x-Reasoning-Instruct-GSQ-RCO-GGUF
- Variante 180B QNext no-Heretic v1: https://huggingface.co/DavidAU/Qwen3.8-Flash-Next-Turbo-Brilliance-50x-Reasoning-Instruct-GSQ-RCO-GGUF
- Colección Turbo Brilliance: https://huggingface.co/collections/DavidAU/turbo-brilliance-ai-constructs-50x-reasoning-instruct
