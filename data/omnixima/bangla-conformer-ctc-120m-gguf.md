# omnixima/bangla-conformer-ctc-120m-gguf

## Resumen

Bangla Conformer CTC 120M (GGUF) es una conversión al formato GGUF del modelo `kazalbrur/bangla-asr-conformer-120m-dialects`, un sistema de reconocimiento automático del habla (ASR) basado en arquitectura NeMo Conformer CTC con 121,5 millones de parámetros, entrenado para bengalí (bn) incluyendo dialectos regionales. Lo publica el usuario `omnixima` como parte de su ecosistema de herramientas offline para dictado en bengalí: el motor `transcribe.cpp` y la aplicación de escritorio Kothon.

El modelo resuelve la transcripción de voz a texto en bengalí en entornos sin conexión, con un peso reducido (un único archivo GGUF cuantizado a Q8_0 de aproximadamente 0,2 GB en el repositorio). Su relevancia radica en que permite ejecutar ASR bengalí en hardware modesto y en dispositivos locales, algo poco habitual para un idioma con recursos limitados como el bengalí.

La conversión se realizó mediante la ruta Parakeet CTC de `transcribe.cpp` (rama `kothon-striding`), que soporta el pre-encoder con factor de "striding" 4x del modelo original. El modelo no genera puntuación; Kothon la añade mediante un modelo auxiliar (`omnixima/bangla-punctuation-muril6`).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | NeMo Conformer CTC (encoder Conformer con pre-encoder de striding 4x) |
| Parámetros totales | 121.519.745 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0 |
| Idiomas soportados | bengalí (bn), incluyendo dialectos regionales |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es un Conformer CTC de NeMo de 120M de parámetros, una arquitectura híbrida que combina bloques de auto-atención con convoluciones, diseñada específicamente para tareas de reconocimiento de voz. El pre-encoder aplica un factor de "striding" de 4x, lo que reduce la secuencia temporal antes de la atención y disminuye el coste computacional. La cabeza de salida es CTC (Connectionist Temporal Classification), lo que permite alineamiento sin necesidad de transcripciones forzadas por fotograma.

Los datos concretos de entrenamiento del modelo original (número de horas de audio, composición del dataset, uso de aumentación o fine-tuning) no están disponibles en la información proporcionada. La conversión a GGUF se realizó con la ruta Parakeet CTC de `transcribe.cpp` en la rama `kothon-striding`, seguida de cuantización a Q8_0. Todo el crédito del entrenamiento corresponde al autor original, `kazalbrur`.

## Capacidades

- Reconocimiento automático del habla en bengalí (transcripción de audio a texto).
- Cobertura de dialectos regionales del bengalí, según el modelo base.
- Funcionamiento offline mediante `transcribe.cpp` y la aplicación Kothon.
- Salida sin puntuación: el texto transcrito no incluye signos de puntuación; Kothon los añade con un modelo separado.
- No dispone de tool calling, capacidades de agente, visión, audio generativo ni modo de razonamiento.
- No es un modelo de lenguaje generativo: no produce texto libre, solo transcripciones alineadas con el audio de entrada.

## Casos de uso

- Dictado offline en bengalí: integrado en Kothon, el modelo transcribe voz a texto localmente sin enviar audio a la nube, adecuado para usuarios que necesitan privacidad o trabajan sin conexión.
- Subtitulado de grabaciones en bengalí: procesar audio pregrabado (entrevistas, clases, podcasts) para obtener transcripciones en texto plano, combinándolo con el modelo de puntuación para mejorar la legibilidad.
- Atención al cliente en bengalí: transcripción de llamadas o mensajes de voz para su posterior análisis o indexación, aprovechando el soporte de dialectos regionales.
- Accesibilidad: conversión de voz a texto para personas con discapacidad auditiva en contextos donde el bengalí es la lengua principal.
- Investigación lingüística y sociolingüística: transcripción de corpus orales con variación dialectal para estudios de dialectología bengalí.
- Integración en pipelines de datos: uso como componente ASR en procesos por lotes sobre grandes volúmenes de audio, al ser un modelo ligero (121M) y cuantizado, con bajo requisito de memoria.
- Aplicaciones móviles o embebidas: el tamaño reducido del GGUF Q8_0 permite desplegarlo en dispositivos con recursos limitados para dictado o notas de voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo indica cualitativamente que el modelo "puntúa bien en habla leída" y que en dictado cotidiano funciona mejor con audio muy claro, sin ofrecer cifras de WER, CER ni comparaciones numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 121,5M de parámetros en Q8_0 (aproximadamente 1 byte por parámetro más metadatos), el archivo ronda los 120-130 MB, por lo que la huella de memoria es muy baja (del orden de unos pocos cientos de MB incluyendo buffers de inferencia).
- GPU recomendadas: no disponible; por su tamaño, cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4090) es sobrada, y también debería funcionar en CPU.
- Cabe en GPU consumer: sí, con amplio margen, dado el tamaño del modelo.
- Opciones de despliegue: `transcribe.cpp` (rama `kothon-striding`), la aplicación Kothon; no se mencionan vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a modelos de lenguaje, no a ASR CTC).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| omnixima/bangla-conformer-ctc-120m-gguf | 121,5M | no disponible | no disponible (sin benchmarks) | Apache-2.0 | GGUF, transcribe.cpp |
| omnixima/bangla-fastconformer-ctc-116m-gguf | 116M (según nombre) | no disponible | no disponible; la model card lo recomienda como modelo rápido | no disponible | GGUF |
| kazalbrur/bangla-asr-conformer-120m-dialects | 120M (modelo base) | no disponible | no disponible | Apache-2.0 | formato original NeMo |

El modelo comparativo más directo es su propio modelo base (`kazalbrur/bangla-asr-conformer-120m-dialects`), del que esta ficha es una conversión cuantizada a GGUF para `transcribe.cpp`. La model card recomienda `omnixima/bangla-fastconformer-ctc-116m-gguf` como modelo rápido para dictado cotidiano, lo que sugiere que el Conformer CTC 120M es más adecuado para habla leída y audio claro.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al estar entrenado con dialectos regionales del bengalí, el rendimiento puede variar según el dialecto y el acento del hablante.
- Riesgo de alucinación: al ser un modelo CTC, no genera texto libre, pero puede producir transcripciones erróneas o fragmentos incorrectos ante audio ruidoso o poco claro.
- Limitaciones de contexto o idioma: solo soporta bengalí (bn); no hay soporte multilingüe. La longitud máxima de audio procesable no está documentada.
- Puntuación: el modelo no genera signos de puntuación; es necesario un modelo adicional (como `omnixima/bangla-punctuation-muril6`) si se requiere texto puntuado.
- Restricciones de licencia: Apache-2.0, permisiva para uso comercial, con atribución al autor original del entrenamiento (`kazalbrur`).
- Caveats para producción: la model card advierte que en dictado cotidiano funciona mejor con audio muy claro; para ese caso recomienda el modelo FastConformer 116M. La conversión depende de la rama `kothon-striding` de `transcribe.cpp`, por lo que el soporte en la rama principal puede no estar disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/omnixima/bangla-conformer-ctc-120m-gguf
- Modelo base: https://huggingface.co/kazalbrur/bangla-asr-conformer-120m-dialects
- transcribe.cpp (rama kothon-striding): https://github.com/Omnixima/transcribe.cpp/tree/kothon-striding
- Kothon (app de dictado offline en bengalí): https://github.com/Omnixima/kothon
- Modelo rápido recomendado: https://huggingface.co/omnixima/bangla-fastconformer-ctc-116m-gguf
- Modelo de puntuación: https://huggingface.co/omnixima/bangla-punctuation-muril6
