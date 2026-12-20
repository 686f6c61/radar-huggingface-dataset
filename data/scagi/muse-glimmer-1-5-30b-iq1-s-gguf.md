# ScAGI/Muse-Glimmer-1.5-30B-IQ1-S-GGUF

## Resumen

Muse-Glimmer-1.5-30B-IQ1-S-GGUF es una cuantización experimental de tipo post-entrenamiento del modelo Meta Muse Glimmer 1.5 30B, publicada por el usuario ScAGI en Hugging Face. No se trata de un fine-tune ni de una publicación oficial de Meta, sino de una conversión a formato GGUF con cuantización IQ1_S mixta generada con llama.cpp b13468, pensada para ejecutar el modelo en equipos con recursos muy limitados.

El repositorio contiene únicamente el GGUF de texto, sin proyector de visión ni draft de decodificación especulativa. El archivo pesa 6.526.440.256 bytes (aproximadamente 6,5 GB) y emplea 1,8706 bits por peso en el payload de tensores, lo que permite cargar un modelo de unos 27.854.794.240 parámetros en memoria muy reducida a costa de una degradación de calidad que el autor no cuantifica.

La relevancia de esta ficha radica en que documenta una cuantización de muy baja precisión (por debajo de 2 bits por peso) de un modelo de 30B, útil para pruebas de concepto, validación de pipelines de llama.cpp y experimentación con imatrix, pero no recomendada como sustituto del modelo base en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: meta-models/Muse-Glimmer-1.5-30B) |
| Parametros totales | 27.854.794.240 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S mixta, 1,8706 bits por peso en el payload de tensores |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 (731 tensores, 6.526.440.256 bytes) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Meta Muse Glimmer 1.5 30B (tipo de transformer, número de capas, atención, etc.). Lo que sí se especifica es el proceso de cuantización: se parte del GGUF en BF16 publicado por Unsloth, se aplica una importance matrix de bartowski como calibración y se cuantiza con llama.cpp b13468 en precisión mixta IQ1_S. El resultado son 731 tensores en un GGUF v3 con un hash SHA-256 verificable (282f8ae8ef7371100b49526ab2cb2ae975990a5bd9b985b916a9c3f03c4c2d25).

No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni si el modelo base empleó RLHF o DPO. Tampoco se documentan innovaciones técnicas del modelo base. El autor indica explícitamente que no se trata de un fine-tune ni de una release oficial de Meta, y que la política de uso y limitaciones del modelo base deben consultarse en su model card.

## Capacidades

- Generación de texto en modo conversacional (el tag `conversational` está presente en el repositorio).
- Finalización de texto cruda (raw completion): el autor reporta que las pruebas mínimas de smoke test en CPU y en LM Studio produjeron la respuesta aritmética esperada.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documenta soporte de tool calling, function calling ni agentes.
- No se documenta soporte multilingüe ni idiomas concretos.
- No incluye visión: el repositorio contiene solo el GGUF de texto, sin proyector visual.
- No incluye draft de decodificación especulativa.
- El autor no reclama ninguna capacidad general, de tool-use, visión o velocidad más allá del smoke test mencionado.

## Casos de uso

- Pruebas de concepto en CPU: el archivo de 6,5 GB permite cargar un modelo de ~27,8B parámetros en equipos sin GPU dedicada, útil para validar que un pipeline de llama.cpp funciona de extremo a extremo antes de invertir en cuantizaciones mayores.
- Evaluación de cuantizaciones IQ1_S: investigadores que estudian el impacto de precisiones sub-2-bit pueden usar este repositorio como referencia reproducible (hash SHA-256, versión exacta de llama.cpp, imatrix de bartowski).
- Experimentación con importance matrix: permite comparar el efecto de la imatrix de bartowski frente a otras calibraciones en un modelo de 30B con presupuesto de memoria mínimo.
- Despliegue en entornos con RAM muy restringida: para demos internas o prototipos donde el requisito principal es que el modelo quepa en memoria, no la calidad de salida.
- Integración en LM Studio o runtimes compatibles con GGUF: el autor señala que LM Studio 0.4.31 puede rechazar la plantilla Jinja embebida; en ese caso se recomienda usar un runtime compatible o un override de prompt solo texto con herramientas desactivadas.
- Validación de infraestructura de inferencia: útil para comprobar carga de GGUF v3 con 731 tensores en servidores de endpoints compatibles antes de desplegar versiones de mayor precisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no reclama ningún benchmark de capacidad general, tool-use, visión o velocidad, y solo menciona un smoke test aritmético mínimo en CPU y LM Studio.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 6,5 GB solo para los pesos (tamaño del archivo GGUF); hay que añadir el overhead del runtime y la caché KV, cuyo tamaño depende de la longitud de contexto, no disponible.
- GPU recomendadas: no disponible; el autor solo reporta smoke tests en CPU.
- Cabe en GPU de consumo: sí, en principio cualquier GPU con 8 GB o más de VRAM podría alojar los pesos, aunque no hay datos de rendimiento publicados.
- Opciones de despliegue: llama.cpp (versión b13468 o compatible), LM Studio (con la advertencia sobre la plantilla Jinja en 0.4.31), y runtimes con soporte GGUF v3 y endpoints compatibles.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ScAGI/Muse-Glimmer-1.5-30B-IQ1-S-GGUF | 27.854.794.240 | no disponible | IQ1_S (1,8706 bpw) | Apache 2.0 | Hugging Face (924 descargas) |
| unsloth/Muse-Glimmer-1.5-30B-GGUF | no disponible | no disponible | BF16 (fuente) | Apache 2.0 (según base) | Hugging Face |
| bartowski/Muse-Glimmer-1.5-30B-GGUF | no disponible | no disponible | varias (imatrix) | Apache 2.0 (según base) | Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B | no disponible | no disponible | pesos originales | Apache 2.0 (según repo) | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base citadas en la model card; no hay datos de rendimiento ni de contexto para establecer diferencias cuantitativas entre ellas.

## Limitaciones y advertencias

- Cuantización extrema: 1,8706 bits por peso implica una degradación de calidad significativa frente al BF16 original; el autor no cuantifica esa pérdida.
- No es una release oficial de Meta ni un fine-tune: es una cuantización experimental de terceros.
- Solo texto: no incluye proyector de visión ni draft de decodificación especulativa.
- Plantilla de chat: LM Studio 0.4.31 puede rechazar la plantilla Jinja embebida; se recomienda runtime compatible o override de prompt solo texto con herramientas desactivadas.
- Sin benchmarks: no hay evidencia publicada de capacidad general, tool-use, visión o velocidad más allá de un smoke test aritmético.
- Idiomas no documentados: no se especifica qué idiomas soporta el modelo.
- Contexto no documentado: se desconoce la longitud de contexto efectiva.
- Sesgos y alucinaciones: no hay información específica; deben consultarse las limitaciones del modelo base en su model card.
- Licencia Apache 2.0: permite uso comercial, pero el autor remite a la política de uso y limitaciones del modelo base de Meta.
- Repositorio con 0 likes y 924 descargas: adopción limitada, sin validación comunitaria extensa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ScAGI/Muse-Glimmer-1.5-30B-IQ1-S-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- GGUF BF16 de origen (Unsloth): https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- GGUF con imatrix de calibración (bartowski): https://huggingface.co/bartowski/Muse-Glimmer-1.5-30B-GGUF
