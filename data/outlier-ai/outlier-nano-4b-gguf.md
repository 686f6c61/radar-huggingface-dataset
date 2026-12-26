# Outlier-Ai/Outlier-Nano-4B-GGUF

## Resumen

Outlier-Nano-4B-GGUF es un repositorio de cuantización GGUF que empaqueta un único fichero `Qwen3.5-4B-Q4_K_M.gguf`, copiado byte a byte de la cuantización Q4_K_M de Unsloth del modelo base Qwen/Qwen3.5-4B (licencia Apache-2.0). Lo publica Outlier-Ai (Matthew Kerr, Kerr & Company LLC) como dependencia fija de su aplicación Outlier para Windows y macOS, que ejecuta el modelo en local mediante llama.cpp.

No se trata de un entrenamiento nuevo ni de un fine-tuning: es una redistribución verificable por SHA256 de unos pesos ajenos. Su relevancia práctica es operativa: garantiza que la aplicación no dependa de un repositorio de terceros que pueda cambiar o desaparecer, fijando una revisión concreta (`e87f176...`) y validando la integridad del fichero antes de cargarlo.

El modelo subyacente es Qwen3.5-4B, con 4.205.751.296 parámetros según los metadatos del Hub y una cuantización Q4_K_M de 2.740.937.888 bytes (unos 2,7 GB), lo que permite ejecución en portátiles consumer con 8 GB de RAM o GPU modesta. El repositorio acumula 469 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (según modelo base Qwen/Qwen3.5-4B; detalles concretos no disponibles en la información proporcionada) |
| Parametros totales | 4.205.751.296 (metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (fichero único `Qwen3.5-4B-Q4_K_M.gguf`) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

La ficha describe únicamente el artefacto de cuantización: un solo fichero GGUF de 2.740.937.888 bytes con SHA256 `00fe7986ff5f6b463e62455821146049db6f9313603938a70800d1fb69ef11a4`, copiado literalmente de `unsloth/Qwen3.5-4B-GGUF` en la revisión `e87f176479d0855a907a41277aca2f8ee7a09523`. La cuantización Q4_K_M la realiza Unsloth; el modelo base es Qwen/Qwen3.5-4B, con arquitectura y proceso de entrenamiento no detallados en la información disponible.

No hay datos sobre número de tokens de entrenamiento, composición del dataset, etapas de RLHF/DPO ni innovaciones técnicas (atención, decodificación especulativa, etc.) del modelo base. La etiqueta `imatrix` aparece en los tags del Hub, lo que sugiere que la cuantización Q4_K_M se generó con calibración por importance matrix, aunque la model card no lo detalla.

## Capacidades

- Generación de texto conversacional (tag `conversational` en el Hub).
- Ejecución local en Windows y macOS dentro de la aplicación Outlier, sobre llama.cpp.
- Compatible con endpoints estándar tipo OpenAI (`endpoints_compatible` según tags del Hub).
- Capacidades de razonamiento, código, matemáticas, tool calling, agentes o multimodalidad: no disponibles en la información proporcionada (dependen del modelo base Qwen3.5-4B, cuyas capacidades no se documentan aquí).
- Soporte multilingüe: no disponible.

## Casos de uso

- Asistente local en escritorio Windows: la aplicación Outlier carga el GGUF con llama.cpp y expone un chat conversacional sin conexión a la nube, validando el SHA256 antes de ejecutar.
- Distribución reproducible para equipos de desarrollo: al fijar una revisión y un hash concretos, se elimina el riesgo de que el repositorio upstream cambie el fichero entre despliegues.
- Prototipado rápido en portátiles: el tamaño de 2,7 GB en Q4_K_M permite cargar el modelo en equipos con 8 GB de RAM sin GPU dedicada.
- Integración en pipelines con API compatible OpenAI: usando llama.cpp server o bindings compatibles, el fichero puede servirse como endpoint local para pruebas de aplicaciones de chat.
- Evaluación comparativa de cuantizaciones: útil como referencia Q4_K_M frente a otros niveles (Q5_K_M, Q8_0) del mismo modelo base en pruebas de calidad y latencia.
- Empaquetado en imágenes o instaladores: al ser un único fichero, se integra como recurso en instaladores de escritorio o contenedores sin resolver dependencias adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño del fichero: 2,7 GB; la carga completa en memoria requiere alrededor de 3-3,5 GB sumando overhead de contexto y runtime de llama.cpp (estimación basada en el tamaño del GGUF).
- Cabe en equipos consumer con 8 GB de RAM; en GPU consumer, encaja en tarjetas con 4-6 GB de VRAM o más (GTX 1660, RTX 3060, RTX 4060, RTX 4090), sin cifras oficiales de rendimiento.
- Despliegue con llama.cpp (motor declarado en la model card); también es utilizable desde cualquier runtime compatible con GGUF (Ollama, LM Studio, llama-cpp-python) aunque el autor solo menciona llama.cpp.
- La etiqueta `windows` del Hub indica soporte explícito dentro de la app Outlier para Windows; la model card menciona también macOS mediante Homebrew.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / cuantizacion | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Outlier-Nano-4B-GGUF | 4.205.751.296 | GGUF Q4_K_M | No disponible | Apache-2.0 | Hub: Outlier-Ai/Outlier-Nano-4B-GGUF |
| unsloth/Qwen3.5-4B-GGUF | Iguales (mismo modelo base) | GGUF, múltiples cuantizaciones | No disponible | Apache-2.0 | Hub: unsloth/Qwen3.5-4B-GGUF |
| Qwen/Qwen3.5-4B | Iguales | Pesos originales (formato no detallado) | No disponible | Apache-2.0 | Hub: Qwen/Qwen3.5-4B |

Al ser una copia byte a byte, las diferencias con la fuente de Unsloth son únicamente de gobernanza (revisión fijada, hash publicado, mantenimiento propio) y de alcance (un solo fichero Q4_K_M frente al catálogo completo de cuantizaciones).

## Limitaciones y advertencias

- No es un modelo nuevo: cualquier limitación o sesgo de Qwen3.5-4B se hereda íntegramente; no se documentan sesgos en la información disponible.
- No hay datos publicados de benchmarks, contexto efectivo ni idiomas soportados.
- Licencia Apache-2.0 permite uso comercial con atribución y cumplimiento de sus términos; el autor mantiene esta licencia igual que el modelo base.
- La cuantización Q4_K_M introduce pérdida de calidad frente a pesos en BF16/FP16, especialmente en tareas sensibles a precisión (código, matemáticas).
- La model card incluye texto promocional de la aplicación Outlier (descuentos, precio, enlace de afiliación) que no forma parte de las especificaciones técnicas del modelo.
- La referencia `base_model:Qwen/Qwen3.5-4B` aparece también como `base_model:quantized:Qwen/Qwen3.5-4B` en los tags del Hub; la única cuantización publicada es Q4_K_M.
- Al estar ligado a una aplicación de terceros, el soporte y mantenimiento dependen de Kerr & Company LLC; si se abandona, el fichero sigue siendo reutilizable por ser GGUF estándar.

## Enlaces

- Hugging Face: https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Cuantización de origen: https://huggingface.co/unsloth/Qwen3.5-4B-GGUF
- Aplicación Outlier: https://outlier.host/
- Instalación macOS (Homebrew cask): `brew install --cask outlier-host/tap/outlier`
- Resultados de búsqueda web relevantes: https://outlier.ai/, https://app.outlier.ai/expert/login, https://app.outlier.ai/opportunities, https://playoutlier.com/, https://www.outlier.org/ (todos ellos corresponden a entidades distintas del autor de este repositorio; se listan por aparecer en la búsqueda).
