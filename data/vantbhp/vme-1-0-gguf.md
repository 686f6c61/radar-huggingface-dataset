# vantbhp/VME-1.0-GGUF

## Resumen

VME-1.0 es un modelo multimodal (texto, visión y audio) de aproximadamente 11.900 millones de parámetros, desarrollado por Van Le (vantbhp) y orientado a la educación STEM en vietnamita. El modelo parte de `google/gemma-4-12B` y se construye como un transformer "looped" con un patrón de repetición de capas 12-24-12: un preludio de 12 capas, un núcleo recurrente de 24 capas que se recorre en dos pasadas y una coda final de 12 capas. Esta arquitectura busca aumentar la profundidad efectiva de cómputo sin incrementar proporcionalmente el número de parámetros.

La ficha que nos ocupa corresponde a la versión GGUF del modelo, publicada para su uso directo en `llama.cpp`, Ollama y LM Studio. El autor ha verificado el despliegue en una GPU de consumo NVIDIA RTX 5060 Ti de 16 GB, con cuantizaciones mixtas que permiten mantener el contexto completo de 262.144 tokens en 16 GB de VRAM y ejecutar múltiples slots concurrentes. Es relevante porque demuestra que un modelo de casi 12.000 millones de parámetros con ventana de contexto muy larga y capacidades multimodales puede servirse en hardware de gama consumer.

El modelo está especializado en vietnamita (con inglés como idioma secundario) y su enfoque declarado es la educación en disciplinas STEM. La licencia es la de Gemma, lo que condiciona su uso comercial a los términos de dicha licencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal "looped" (12-24-12), derivado de `google/gemma-4-12B`, con soporte nativo `Gemma4UnifiedForConditionalGeneration` |
| Parámetros totales | 11.907.350.576 |
| Parámetros activos | no disponible (no es MoE; el núcleo recurrente se recorre en dos pasadas) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantización | GGUF: mixed Q8_0/Q4_K_M/Q6_K, Q4_K_M; el repo base ofrece BF16, Mixed-16GB-QAT, 4-bit NF4 y TurboQuant-3bit |
| Idiomas soportados | vietnamita (vi), inglés (en) |
| Licencia | gemma |
| Formato de pesos | GGUF (safetensors en el repo base) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con un diseño de capas repetidas ("looped") de proporción 12-24-12: 12 capas de preludio (`blk.0..11`), un núcleo recurrente de 24 capas (`blk.12..35`) que se ejecuta en dos pasadas y 12 capas de coda (`blk.36..47`). El modelo incorpora además proyectores multimodales de visión (`gemma4uv`) y audio (`gemma4ua`), empaquetados en el fichero `mmproj-VME-1.0-bf16.gguf` (167 MiB). Esta estructura de bucle permite aumentar la profundidad de cómputo efectiva manteniendo el recuento de parámetros en torno a 12.000 millones.

El modelo base se construye a partir de `google/gemma-4-12B` mediante un proceso de "upcycling". La model card menciona cuatro etapas de entrenamiento (Stage 1–4) con un formato de prompt nativo en vietnamita (`### Hướng dẫn:`, `### Câu hỏi:`, `### Trả lời:`). No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. El autor publica un informe técnico en Zenodo (DOI 10.5281/zenodo.24903721) que presumiblemente recoge estos detalles.

## Capacidades

- Generación de texto y razonamiento en vietnamita e inglés.
- Capacidades multimodales: procesamiento de visión y audio mediante los proyectores incluidos.
- Especialización en contenido educativo STEM.
- Ventana de contexto muy larga (262.144 tokens), validada con pruebas de needle-in-a-haystack en vietnamita.
- Soporte de plantillas de chat Jinja (`chatml.jinja` y `vme_prompt.jinja`) para integración en `llama.cpp`.
- Servido con múltiples slots concurrentes mediante `--kv-unified` y batching continuo.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo "thinking": no disponible en la información proporcionada.

## Casos de uso

- Tutoría educativa en vietnamita: el modelo puede mantener conversaciones multi-turno sobre materias STEM apoyándose en su contexto de 262.144 tokens y su formato de prompt de entrenamiento en vietnamita, lo que lo hace adecuado para asistencia educativa especializada.
- Análisis de documentos largos: con la ventana completa de contexto y la cuantización mixta que la mantiene en 16 GB de VRAM, puede procesar libros de texto, apuntes o exámenes extensos en una sola pasada.
- Procesamiento de material con imágenes: gracias al proyector de visión, puede interpretar diagramas, figuras y pizarras, útil en entornos de enseñanza de ciencias e ingeniería.
- Transcripción y análisis de audio educativo: el proyector de audio permite procesar grabaciones de clase o explicaciones habladas.
- Despliegue local en estaciones de trabajo: la cuantización Q4_K_M (6,9 GiB) cabe en GPUs de consumo como RTX 3060 12 GB o RTX 4060 8 GB, lo que facilita su uso en entornos sin infraestructura de servidor.
- Servicio concurrente de bajo coste: con la configuración de 32 slots y KV en q4_0 se alcanzan 376,7 tok/s agregados en una RTX 5060 Ti, adecuado para dar servicio a varios usuarios simultáneos en un aula o laboratorio.
- Integración en herramientas de escritorio: al estar en formato GGUF, puede cargarse en Ollama o LM Studio para asistentes locales de estudio.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de despliegue en hardware (RTX 5060 Ti 16 GB, `llama.cpp` build `36e36e6`), no benchmarks académicos estándar como MMLU o HumanEval.

| Configuración | VRAM | Slots | tok/s agregados | tok/s por petición |
|---|---|---|---|---|
| Mixed-16GB + KV q8_0 | 15.488 MiB | 12 | 248,9 | 25,2 |
| Mixed-16GB + KV q4_0 | 15.280 MiB | 32 | 376,7 | 15,8 |
| Q4_K_M + KV q8_0 | 14.738 MiB | 24 | 403,6 | 20,6 |

| Prueba NIAH (vietnamita) | Tokens de prompt | Procesamiento | Generación | Resultado |
|---|---|---|---|---|
| Mixed-16GB, KV q8_0 | 119.578 | 843 tok/s | 22,2 tok/s | PASS |
| Mixed-16GB, KV q8_0 | 254.006 | 584 tok/s | 16,7 tok/s | PASS |
| Mixed-16GB, KV q4_0 | 119.578 | 610 tok/s | 19,6 tok/s | PASS |

Tiempos de carga del modelo (Mixed-16GB): 10,3 s en frío y 5,2 s en caliente. No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 15,5 GB para la cuantización Mixed-16GB con KV en q8_0; 14,7 GB para Q4_K_M con KV en q8_0; 6,9 GiB de fichero para Q4_K_M.
- GPU verificada: NVIDIA RTX 5060 Ti 16 GB (driver 580.178.04, PCIe Gen5, 180 W), con Flash Attention activada y `-ngl 999`.
- GPUs de consumo compatibles: RTX 3060 12 GB y RTX 4060 8 GB con la cuantización Q4_K_M; Apple Silicon de 16–24 GB.
- Opciones de despliegue: `llama.cpp` (build `36e36e6` o superior), `llama-server`, Ollama y LM Studio.
- Throughput: hasta 403,6 tok/s agregados con Q4_K_M y 24 slots; 50,6 tok/s en un solo flujo con esa configuración.
- Procesamiento de prompts largos: 843 tok/s a 119.578 tokens y 584 tok/s a 254.006 tokens con la configuración recomendada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VME-1.0 | 11,9 B | 262.144 | Sí (visión y audio) | gemma | GGUF y safetensors en HF |
| google/gemma-4-12B (base) | ~12 B | no disponible | no disponible | gemma | HF |
| Alternativas de ~12 B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de rendimiento comparables con otros modelos de la misma categoría, por lo que la comparativa cuantitativa queda como no disponible.

## Limitaciones y advertencias

- El modelo está especializado en vietnamita e inglés; su rendimiento en castellano no está documentado.
- No se han publicado resultados de benchmarks académicos estándar, lo que dificulta una evaluación objetiva frente a alternativas.
- Los GGUFs no incluyen `chat_template` embebido en los metadatos; es obligatorio pasar una plantilla Jinja y, en el caso de ChatML, el stop string `<|im_end|>`, ya que este token se tokeniza en seis tokens ordinarios en el vocabulario de Gemma y sin él el modelo genera turnos ficticios.
- La licencia Gemma impone condiciones específicas para uso comercial que deben revisarse antes de un despliegue en producción.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan medidas específicas de mitigación.
- No hay información sobre sesgos conocidos ni sobre el proceso de alineación (RLHF/DPO).
- El contexto completo de 262.144 tokens exige la cuantización mixta y hardware de 16 GB; configuraciones menores reducen la ventana efectiva o la concurrencia.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/vantbhp/VME-1.0-GGUF
- Modelo base (BF16 y otras cuantizaciones): https://huggingface.co/vantbhp/VME-1.0
- Informe técnico en Zenodo: https://doi.org/10.5281/zenodo.24903721
- Código y loader de 16 GB: https://github.com/vantbhp/VME-1.0
- Portal de investigación: https://vantbhp.github.io
- ORCID del autor: https://orcid.org/0009-0005-3514-106X
