# zhaochenyang20/voxt-ios-models

## Resumen

Voxt iOS Models es un repositorio de modelos cuantizados y convertidos a Core ML y Core AI, pensados para ejecutarse en el dispositivo en la aplicación Voxt para iOS. Lo publica el usuario `zhaochenyang20` y agrupa tres modelos derivados de la familia Qwen: Qwen3-ASR 0.6B para reconocimiento de voz, Qwen3.5 0.8B para limpieza de texto y Qwen3 4B Instruct para limpieza de texto de mayor calidad. Todos los pesos derivan de los modelos originales mediante cuantización de 4 a 8 bits, sin reentrenamiento.

El repositorio resuelve la distribución de modelos de reconocimiento automático de voz (ASR) y postprocesado de texto en un entorno iOS, donde el tamaño y el formato de los binarios condicionan la descarga y la ejecución. Para ello empaqueta los artefactos en piezas de como máximo 32 MiB, identificadas por su SHA-256, y un `catalog.json` que describe cada archivo, su tamaño y el orden de concatenación de sus piezas.

Es relevante para desarrolladores de aplicaciones móviles que quieran integrar transcripción y limpieza de texto en local sin depender de la nube, aunque sus descargas y likes son cero y no expone datos de benchmarks ni plantilla de licencia. El tamaño total del repositorio es de 5,5 GB, repartidos en tres carpetas de modelo: `qasr06am` (0,86 GB), `coreai-08b` (0,90 GB) y `coreml-4b-am` (3,25 GB), más un vocabulario de tokenizador GGUF de 6 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; los modelos derivan de Qwen3-ASR-0.6B, Qwen3.5-0.8B-Base y Qwen3-4B-Instruct-2507, convertidos a Core ML y Core AI |
| Parametros totales | 0,6B (ASR), 0,8B (limpieza de texto) y 4B (limpieza de texto) |
| Parametros activos | No aplica; no se indica que sean modelos MoE |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Cuantización de 4 a 8 bits (sin especificar configuración exacta por modelo) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML, Core AI y un vocabulario de tokenizador GGUF de 6 MB (sin pesos) |

## Arquitectura y entrenamiento

El repositorio no incluye detalles de la arquitectura interna más allá de los modelos base de Qwen indicados en la model card. El procedimiento aplicado es una conversión directa de los modelos Qwen a los runtimes de Apple (Core ML y Core AI) seguida de cuantización de 4 a 8 bits. La model card indica explícitamente que la cuantización modifica los pesos y que no se reentrenó ningún modelo.

El modelo `coreai-08b` es una versión modificada de la conversión Core AI disponible en `luokelabs/qwen3.5-0.8b-ane` (licencia Apache-2.0), en la que se cambió el operador de normalización. Los otros modelos se convierten directamente desde los modelos Qwen. No se detallan datos de entrenamiento, número de tokens, composición del dataset ni si hubo ajuste por RLHF o DPO en los modelos base.

## Capacidades

- Reconocimiento automático de voz (ASR) con Qwen3-ASR 0.6B para transcripción en el dispositivo.
- Limpieza de texto con Qwen3.5 0.8B y con Qwen3 4B Instruct, orientada a corregir el texto generado por el ASR.
- Ejecución local en iOS mediante los runtimes Core ML y Core AI de Apple.
- Empaquetado de artefactos en piezas de como máximo 32 MiB con verificación por SHA-256, apto para descargas parciales y reconstrucción verificable.
- Soporte de descarga por catálogo mediante `catalog.json`, con tamaños, hashes y orden de las piezas.
- La model card no declara soporte de tool calling, agentes, razonamiento multi-paso, visión ni audio más allá del ASR indicado.

## Casos de uso

- Transcripción en el dispositivo: usar `qasr06am` (Qwen3-ASR 0.6B, 0.86 GB) para convertir audio en texto en apps de notas de voz, reduciendo el tamaño de descarga frente al modelo de 4B y sin salida a servidores.
- Limpieza de transcripciones en dispositivos con espacio limitado: aplicar `coreai-08b` (Qwen3.5 0.8B, 0.90 GB) para corregir puntuación, muletillas y errores del ASR, con un footprint de menos de 1 GB.
- Limpieza de transcripciones de mayor calidad: emplear `coreml-4b-am` (Qwen3 4B, 3,25 GB) en dispositivos con capacidad de almacenamiento suficiente para obtener un postprocesado de texto más preciso.
- Distribución desde un backend propio: servir los binarios por piezas de hasta 32 MiB validadas con `catalog.json` y SHA-256, de modo que la app descargue y reconstruya cada modelo verificando su integridad.
- Actualización controlada de modelos en producción: fijar una revisión del repositorio para que la app use exactamente el `catalog.json` con el que se compiló.
- Integración de vocabulario de tokenizador: usar `q4b.gguf` (6 MB, sin pesos) para operaciones de tokenización asociadas al modelo de 4B.
- Evaluación de conversiones Core ML/Core AI: reutilizar el repositorio como referencia de empaquetado por piezas y cambios de operadores sobre conversiones Qwen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Dispositivos iOS con soporte de Core ML y Core AI; el repositorio no especifica requisitos mínimos de versión de iOS ni de Neural Engine.
- Tamaño en disco por modelo: `qasr06am` 0,86 GB; `coreai-08b` 0,90 GB; `coreml-4b-am` 3,25 GB; `q4b.gguf` 6 MB (vocabulario, sin pesos). El repositorio ocupa 5,5 GB en total.
- Memoria RAM en inferencia: no disponible; no se indica el consumo de memoria por modelo ni si cabe en dispositivos concretos.
- GPU recomendadas: no disponible; el destino declarado es iOS con Core ML y Core AI.
- Opciones de despliegue: Core ML y Core AI en iOS; la model card no menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; no se publican cifras estimadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Voxt iOS (`qasr06am`, Qwen3-ASR 0.6B) | 0,6B | No disponible | Core ML | Apache-2.0 | Hugging Face, 0 descargas |
| Voxt iOS (`coreai-08b`, Qwen3.5 0.8B) | 0,8B | No disponible | Core AI | Apache-2.0 | Hugging Face, 0 descargas |
| Voxt iOS (`coreml-4b-am`, Qwen3 4B) | 4B | No disponible | Core ML | Apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3-ASR-0.6B | 0,6B | No disponible | No disponible | No disponible | Modelo base en Qwen |
| Qwen/Qwen3.5-0.8B-Base | 0,8B | No disponible | No disponible | No disponible | Modelo base en Qwen |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | No disponible | No disponible | No disponible | Modelo base en Qwen |

La comparación con alternativas de la misma categoría (conversiones Core ML para iOS) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La cuantización de 4 a 8 bits altera los pesos y puede degradar la calidad respecto a los modelos Qwen originales; la model card no publica mediciones de esa pérdida.
- Los modelos no se reentrenaron: no hay evidencia en el repositorio de ajuste específico para transcripción de voz en español ni para otros idiomas.
- No se proporcionan resultados de benchmarks ni datos de idiomas soportados.
- Riesgo de alucinación en la fase de limpieza de texto inherente a los modelos de lenguaje; la model card no incluye controles ni evaluaciones al respecto.
- El repositorio tiene 0 descargas y 0 likes, y fue creado el 23 de diciembre de 2026: no hay historial de uso ni validación por terceros.
- La app exige exactamente el `catalog.json` con el que se compiló; se recomienda fijar revisión al descargar, lo que obliga a gestionar versionado en producción.
- La licencia Apache-2.0 se aplica a los tres modelos; `coreai-08b` deriva además de `luokelabs/qwen3.5-0.8b-ane`, también bajo Apache-2.0, con cambio del operador de normalización. Deben conservarse los avisos de `LICENSE` y `NOTICE`.
- La app descarga los archivos por piezas de hasta 32 MiB, lo que implica lógica de descarga parcial y verificación de SHA-256 en el cliente.
- La licencia de los modelos Qwen base no está detallada en la información disponible; solo consta Apache-2.0 en el repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zhaochenyang20/voxt-ios-models
- Modelo base Qwen3-ASR-0.6B: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Modelo base Qwen3.5-0.8B-Base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Modelo base Qwen3-4B-Instruct-2507: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Conversión Core AI de referencia: https://github.com/luokelabs/qwen3.5-0.8b-ane
