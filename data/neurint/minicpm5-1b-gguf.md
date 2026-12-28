# Neurint/MiniCPM5-1B-GGUF

## Resumen

MiniCPM5-1B-GGUF es una cuantización con matriz de importancia (imatrix) del modelo MiniCPM5-1B de OpenBMB, publicada por el usuario Neurint. El modelo base es un transformer de 1.080.632.832 parámetros (aproximadamente 1,08 mil millones), orientado a generación de texto conversacional y pensado para ejecutarse en dispositivos pequeños como teléfonos Android. La versión publicada aquí no ha sido reentrenada: se obtiene a partir del archivo Q8_0 oficial mediante `llama-quantize` y una matriz de importancia calculada sobre texto inglés.

El interés de esta ficha radica en que ofrece una alternativa de cuantización Q4_K_M con mejor relación calidad/tamaño que la Q4_K_M oficial de OpenBMB en la evaluación realizada por el autor: mismo tamaño (0,69 GB), perplejidad relativa de 1,053 frente a 1,084, divergencia KL de 0,083 frente a 0,091 y una tasa de coincidencia top-1 del 84,3 % frente al 83,5 %. El modelo conserva la licencia Apache 2.0 del original y los idiomas declarados (inglés y chino).

Es relevante porque facilita el despliegue local en Android y en equipos con poca memoria mediante llama.cpp y aplicaciones derivadas, con un formato GGUF estándar y un tamaño de repositorio de 0,7 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla en la información disponible) |
| Parametros totales | 1.080.632.832 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M con matriz de importancia (imatrix); procede de Q8_0 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base MiniCPM5-1B, desarrollado por OpenBMB, es un modelo de generación de texto de aproximadamente 1,08 mil millones de parámetros. La información disponible no detalla la arquitectura interna (número de capas, atención, dimensiones) ni el proceso de entrenamiento del modelo original. Esta variante concreta no ha sido entrenada de nuevo: es una cuantización del archivo `MiniCPM5-1B-Q8_0.gguf` de OpenBMB realizada con `llama-quantize` y una matriz de importancia generada a partir de 120 fragmentos de 512 tokens de prosa, código y documentación en inglés.

La innovación técnica de esta publicación es el uso de la matriz de importancia para conservar mejor la calidad original a igual tamaño. El archivo resultante se llama `MiniCPM5-1B-imatrix-Q4_K_M.gguf` y tiene SHA-256 `7e58690799fd29411065fade222cbbd62751abfb1ebe48820848b12075c7f524`. No consta información sobre RLHF, DPO ni decodificación especulativa.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Ejecución local en dispositivos pequeños y teléfonos Android mediante llama.cpp y aplicaciones basadas en él.
- Integración con la aplicación Android de código abierto "Nobody Asked" de NeurintAI.
- Compatibilidad con el formato GGUF de llama.cpp.
- Capacidad de diálogo multi-turno: el modelo base está etiquetado como "conversational", aunque la longitud de contexto no está disponible.
- Generación de código y documentación: la matriz de importancia incluyó texto de código y documentación, aunque no se documentan capacidades específicas de programación.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Visión o audio: no disponible.

## Casos de uso

- Asistente conversacional en Android: el modelo cabe en 0,69 GB y puede integrado mediante llama.cpp en aplicaciones móviles para responder preguntas en inglés o chino sin conexión a la nube, aprovechando el formato GGUF estándar y la integración existente con Nobody Asked.
- Autocompletado y generación de texto en editores móviles: con 1,08 mil millones de parámetros y 0,69 GB, es viable ejecutarlo en teléfonos de gama media para sugerencias de texto corto.
- Generación de documentación y fragmentos de código en entornos con pocos recursos: la matriz de importancia se calculó sobre prosa, código y documentación en inglés, lo que orienta la cuantización hacia ese tipo de contenido.
- Prototipado rápido de aplicaciones de IA generativa en本地 (local) sin GPU dedicada: el formato GGUF permite ejecutarlo con llama.cpp en CPU en equipos de escritorio modestos.
- Chatbots de soporte en inglés y chino en dispositivos sin conexión: el modelo es conversacional y soporta los dos idiomas declarados, lo que sirve para escenarios de privacidad donde los datos no deben salir del dispositivo.
- Evaluación y experimentación en investigación: útil como referencia de cuantización para estudiar el efecto de las matrices de importancia en modelos de ~1B parámetros.
- Integración en pipelines de llama.cpp para pruebas de regresión de calidad de cuantizaciones: el autor proporciona métricas de perplejidad, divergencia KL y coincidencia top-1 que pueden reproducirse.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor únicamente publica una evaluación interna de calidad de cuantización sobre 32 fragmentos de 512 tokens de prosa, código y documentación:

| Archivo | Tamaño | Perplejidad (relativa) | Divergencia KL | Coincidencia top-1 |
|---|---|---|---|---|
| Q4_K_M de OpenBMB | 0,69 GB | x1,084 | 0,091 | 83,5 % |
| Este archivo (imatrix) | 0,69 GB | x1,053 | 0,083 | 84,3 % |

El propio autor advierte de que es una evaluación pequeña que no cubre otros idiomas, contextos largos ni uso de herramientas.

## Requisitos de hardware

- VRAM estimada: alrededor de 0,7 GB para el archivo Q4_K_M en memoria; el uso real de RAM/VRAM añade margen para el contexto y el runtime de llama.cpp.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; también funciona en CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer relativamente moderna (por ejemplo, GTX 1050 o superiores con 4 GB o más), y en teléfonos Android con memoria suficiente.
- Opciones de despliegue: llama.cpp (cliente `llama-cli -hf Neurint/MiniCPM5-1B-GGUF:Q4_K_M`) y aplicaciones basadas en llama.cpp como Nobody Asked en Android.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Neurint/MiniCPM5-1B-GGUF (imatrix Q4_K_M) | 1,08 B | no disponible | GGUF Q4_K_M | Apache 2.0 | Mejora de calidad frente a Q4_K_M oficial (perplejidad x1,053 vs x1,084) |
| OpenBMB MiniCPM5-1B Q4_K_M | 1,08 B | no disponible | GGUF Q4_K_M | Apache 2.0 | Referencia oficial, 83,5 % coincidencia top-1 |
| OpenBMB MiniCPM5-1B Q8_0 | 1,08 B | no disponible | GGUF Q8_0 | Apache 2.0 | Mayor tamaño y mayor fidelidad al original; usado como fuente de esta cuantización |

No se dispone de información en la búsqueda sobre otros modelos comparables de ~1B parámetros en formato GGUF para móviles.

## Limitaciones y advertencias

- La evaluación de calidad es pequeña (32 fragmentos de 512 tokens) y no cubre idiomas distintos del inglés, contextos largos ni uso de herramientas.
- El modelo solo soporta inglés y chino según los metadatos; no se garantiza un rendimiento adecuado en castellano.
- La longitud de contexto es desconocida, lo que impide planificar tareas con ventanas largas.
- Puede presentar alucinaciones, sesgos y errores habituales en modelos de 1B parámetros; no hay datos específicos de sesgo.
- Al ser una cuantización Q4_K_M, existe una pérdida de calidad respecto al original, aunque medida y documentada por el autor.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribución y avisos habituales.
- Es un proyecto independiente de Neurint, no oficial de OpenBMB; no está respaldado por OpenBMB.
- El repositorio presenta 0 descargas y 0 likes en el momento de la consulta, lo que implica una adopción todavía limitada y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Neurint/MiniCPM5-1B-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Aplicación Android Nobody Asked: https://github.com/NeurintAI/Nobody-Asked
