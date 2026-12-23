# YourHighnessLA/L0xRE-Qwen3.8-27B-Mid-QSA

## Resumen

L0xRE-Qwen3.8-27B-Mid-QSA es una cuantización GGUF de tipo "dense QSA" de un modelo base denominado Qwen3.8-27B, publicada por el usuario YourHighnessLA bajo el formato propietario L0xRE-NEXT v0.2.0 RC1. El artefacto principal ocupa 15.543.324.704 bytes (~14,5 GiB) y se complementa con un borrador especulativo DFlash2 en Q4_K_M y un proyector de visión Q8_0, lo que permite inferencia multimodal con ventana de contexto de 256K.

La ficha del repositorio declara una ventana de 256.000 tokens y un cuerpo en GPU de aproximadamente 12,10 GiB, lo que sitúa al modelo en la categoría de 16 GB de VRAM. El autor reporta mediciones en RTX 4090 (102,3 t/s en generación y 2.760,3 t/s en prefill de 10K tokens) y en RTX 5090 (hasta 3.809 t/s en prefill de 90K). Los metadatos del Hub indican 8.509.509.136 parámetros en los pesos completos, aunque la denominación comercial del modelo es "27B", por lo que existe una discrepancia sin aclarar en la información disponible.

La relevancia de esta publicación es limitada: se trata de un repositorio con cero descargas y cero likes, creado y actualizado el mismo día, y depende de un runtime específico (L0xRE-NEXT) que no es estándar en el ecosistema. No se proporciona información sobre el modelo base Qwen3.8-27B, su procedencia, su entrenamiento ni sus resultados de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (según la denominación "dense QSA"); detalles de la arquitectura base no disponibles |
| Parametros totales | 8.509.509.136 (metadatos del Hub); la nomenclatura del repositorio indica 27B, discrepancia no resuelta |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 256.000 tokens (según la etiqueta `256k-context`) |
| Tipos de cuantizacion | GGUF; cuantización propietaria "Mid-QSA" (~12,10 GiB en GPU) más borrador DFlash2 en Q4_K_M y proyector de visión Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`L0xRE-Qwen3.8-27B-Mid-QSA.gguf`, `Qwen3.8-27B-DFlash2-Q4_K_M.gguf`, `mmproj-Qwen3.8-27B-Q8_0.gguf`) |

## Arquitectura y entrenamiento

La model card describe el artefacto como una cuantización densa QSA de Qwen3.8-27B, empaquetada con un borrador especulativo DFlash2 configurado con `n_max=7` y un proyector de visión Q8_0 cargado bajo demanda. El esquema de decodificación especulativa combina el modelo principal con el borrador DFlash2, lo que explica las tasas de generación reportadas. No se detalla en qué consiste QSA, ni si se trata de una variante de cuantización, de un esquema de atención o de un formato de empaquetado.

No hay información sobre el entrenamiento del modelo base: no se indica el número de tokens, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se documenta la arquitectura interna de Qwen3.8-27B (número de capas, dimensiones, tipo de atención o mecanismos de atención lineal). El autor únicamente publica mediciones de rendimiento y una advertencia sobre un issue abierto (`T325`) relativo a la retención de contexto de imágenes recientes en conversaciones multi-turno.

## Capacidades

- Generación de texto conversacional, según la etiqueta `conversational` del repositorio.
- Procesamiento de imágenes mediante el proyector de visión `mmproj-Qwen3.8-27B-Q8_0.gguf`, cargado bajo demanda.
- Ventana de contexto declarada de 256.000 tokens.
- Decodificación especulativa con borrador DFlash2 (`n_max=7`), que acelera la generación.
- Compatibilidad con endpoints, según la etiqueta `endpoints_compatible`.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, agentes, modo de pensamiento ni soporte de audio.

## Casos de uso

- Procesamiento de documentos largos: la ventana de 256.000 tokens permite introducir contratos, informes o bases de código extensas en una sola pasada sin troceado, siempre que se use el runtime L0xRE-NEXT y se disponga de la VRAM necesaria.
- Análisis de imágenes con contexto textual: el proyector Q8_0 permite combinar capturas de pantalla o diagramas con preguntas de seguimiento, aunque el issue `T325` advierte de problemas de retención de imágenes en conversaciones multi-turno.
- Evaluación de técnicas de decodificación especulativa: el parche DFlash2 con `n_max=7` sirve como banco de pruebas para medir ganancias de throughput frente a decodificación autoregresiva estándar.
- Pruebas de cuantización en entornos de 16 GB de VRAM: el cuerpo de ~12,10 GiB deja margen para el contexto KV en GPUs como RTX 4090 o RTX 5080.
- Generación de texto en local con privacidad de datos: al ejecutarse sobre GGUF en hardware propio, el modelo puede usarse en escenarios donde no se permite enviar datos a APIs externas.
- Investigación sobre formatos GGUF no estándar: el repositorio documenta un formato propietario (L0xRE-NEXT v0.2.0 RC1) útil para estudiar compatibilidad con llama.cpp y otras herramientas.

## Benchmarks y rendimiento

El autor publica mediciones de velocidad de inferencia, no de calidad. No hay resultados de MMLU, HumanEval, GSM8K ni similares en la información disponible.

| Medicion | RTX 4090 (300 W) | RTX 5090 |
|---|---|---|
| Generacion (16 semillas, temp=1.0) | 102,3 / 183,6 t/s | No disponible |
| Prefill 10K tokens (`bench.sh`) | 2.760,3 t/s (+14,7% vs R7) | No disponible |
| Prefill 90K tokens (`bench.sh`) | 2.738,3 t/s (−10,2% vs R7) | 3.809 t/s (+44,4% vs 2.639 t/s previo) |
| VRAM pico | 15.856 MiB | No disponible |

Configuración declarada para las mediciones en RTX 4090: `HOT=256, SPLIT=2048, GROUPS=1`.

## Requisitos de hardware

- VRAM estimada para inferencia: ~12,10 GiB para cuerpo y cabeza, con pico medido de 15.856 MiB en RTX 4090 incluyendo contexto, borrador DFlash2 y proyector de visión.
- GPU recomendadas: RTX 4090 (mediciones publicadas), RTX 5090 (mediciones publicadas). Cualquier GPU con 16 GB o más de VRAM debería ser suficiente en teoría, aunque no hay mediciones en otras tarjetas.
- GPU de consumo: cabe en RTX 4090 y RTX 5090; no se garantiza en tarjetas de 12 GB o menos.
- Opciones de despliegue: requiere L0xRE-NEXT v0.2.0 RC1 o superior, un runtime propietario. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 102,3 t/s en generación y 2.760,3 t/s en prefill de 10K tokens en RTX 4090; 3.809 t/s en prefill de 90K en RTX 5090.

## Comparativa con modelos similares

No se dispone de información sobre el modelo base Qwen3.8-27B ni de sus resultados, por lo que no es posible establecer una comparativa fiable con alternativas de la misma categoría. Los datos publicados se limitan a mediciones internas frente a una versión anterior del propio runtime (R7), sin referencias externas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| L0xRE-Qwen3.8-27B-Mid-QSA | 8.509.509.136 (metadatos) / 27B (nombre) | 256K | Apache 2.0 | GGUF en Hugging Face, requiere L0xRE-NEXT |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Dependencia de un runtime propietario (L0xRE-NEXT v0.2.0 RC1 o superior): no se documenta compatibilidad con llama.cpp, Ollama, vLLM ni TGI, lo que limita su integración en pipelines estándar.
- Issue abierto `T325`: retención de contexto de imágenes recientes en conversaciones multi-turno sobre Qwen3.8, lo que afecta a casos de uso multimodales conversacionales.
- Discrepancia entre el nombre del modelo (27B) y los parámetros declarados en los metadatos del Hub (8.509.509.136), sin explicación en la model card.
- No se documentan datos de entrenamiento, alineación ni evaluación de calidad; no hay benchmarks de MMLU, HumanEval o GSM8K.
- Idiomas soportados no disponibles; no se puede asumir cobertura multilingüe.
- Repositorio sin descargas ni likes, creado y actualizado el mismo día: no hay evidencia de uso en producción ni de validación por la comunidad.
- Licencia Apache 2.0 permite uso comercial, pero el runtime requerido puede tener sus propias condiciones, no especificadas.
- Riesgo de alucinación no evaluado; al no haber benchmarks ni documentación del modelo base, no es posible estimar su fiabilidad.
- El tamaño del repositorio (17,3 GB) incluye los tres artefactos GGUF más el archivo `SHA256SUMS`; conviene verificar los digests antes de usar los pesos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/YourHighnessLA/L0xRE-Qwen3.8-27B-Mid-QSA
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
