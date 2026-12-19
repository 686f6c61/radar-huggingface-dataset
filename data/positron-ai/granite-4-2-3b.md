# positron-ai/granite-4.2-3b

## Resumen

`positron-ai/granite-4.2-3b` es un espejo (mirror) literal del modelo `ibm-granite/granite-4.2-3b` de IBM, republicado por Positron AI en la revisión `4e9c275e232f10211ec88644d106a1f6a1b60e06`. El propósito del repositorio es exclusivamente servir como fuente de descarga fijada (pinned) y anónima para pipelines de integración continua (CI), aislando estos flujos de cambios, restricciones de acceso o límites de tasa del repositorio original.

El modelo subyacente pertenece a la familia Granite 4.2 de IBM, con 3.659.737.600 parámetros totales según los metadatos del Hub y un tamaño de repositorio de 7,3 GB. La única modificación respecto al original es el `README.md`; el resto de archivos son idénticos byte a byte al upstream, verificado mediante SHA-256 (LFS) y SHA-1 (git blob).

Es relevante porque los metadatos del Hub confirman el linaje (`base_model: ibm-granite/granite-4.2-3b`) y la licencia Apache 2.0, pero el repositorio no aporta información técnica propia: la model card original se conserva como `README.upstream.md` y no se publican resultados de evaluación atribuibles a este espejo.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: `ibm-granite/granite-4.2-3b`) |
| Parametros totales | 3.659.737.600 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; sin GGUF ni cuantizaciones publicadas en este repo) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (dos shards: `model-00001-of-00002.safetensors` de 5.358.533.712 bytes y `model-00002-of-00002.safetensors` de 1.960.983.408 bytes) |

## Arquitectura y entrenamiento

No hay información técnica sobre arquitectura, datos de entrenamiento, número de tokens ni técnicas de alineación (RLHF, DPO) en la información disponible de este repositorio. El espejo declara explícitamente que no reporta resultados de evaluación y que no debe usarse como canal de adquisición para procesamiento de pesos ni como `bf16_source`.

Los únicos elementos verificables a partir de los archivos listados son: tokenizador BPE con `vocab.json`, `merges.txt` y `tokenizer.json`; plantilla de chat en `chat_template.jinja` (9.013 bytes); un parser específico `granite_thinking_parser.py` (4.649 bytes), lo que sugiere soporte de un modo de razonamiento con etiquetas think; y `model.sig` (10.791 bytes) para verificación de integridad.

## Capacidades

- Generación de texto: no disponible en detalle; el modelo base Granite 4.2 es un modelo de lenguaje, pero la ficha del espejo no describe capacidades concretas.
- Razonamiento con etiquetas think: inferido de la presencia de `granite_thinking_parser.py` y de la plantilla de chat.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (el campo de idiomas del Hub está vacío).
- Capacidades especiales (visión, audio): no disponible.

## Casos de uso

- Pipelines de CI/CD con descarga reproducible: fijar la revisión `4e9c275e232f10211ec88644d106a1f6a1b60e06` y descargar los pesos desde este espejo para evitar que un cambio upstream rompa builds o tests; la verificación de OIDs permite comprobar integridad en cada ejecución.
- Entornos con acceso anónimo restringido: usar el espejo cuando el repositorio upstream aplique gating o límites de tasa que bloqueen descargas automatizadas no autenticadas.
- Auditoría de cadena de suministro: comparar los SHA-256 de los shards safetensors y los SHA-1 de los archivos de configuración contra el upstream para validar que no hay manipulación.
- Evaluación offline reproducible: servir el modelo desde una caché local fijada por revisión para experimentos que requieran pesos inmutables a lo largo del tiempo.
- Réplica interna en infraestructura propia: alojar el espejo en un registro interno y distribuirlo a clústeres de entrenamiento o inferencia sin depender de la disponibilidad de Hugging Face.
- Referencia de tokenizador y plantilla de chat: reutilizar `tokenizer.json`, `chat_template.jinja` y `granite_thinking_parser.py` en pruebas de integración de pipelines de inferencia que necesiten el formato exacto de Granite 4.2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del espejo indica explícitamente que no reporta resultados de evaluación y que ninguno debe atribuirse a este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,3 GB solo para pesos (3,66 mil millones de parámetros × 2 bytes), más overhead de activaciones y caché KV; con 8 GB de VRAM no es viable en bf16 para contextos largos.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2 GB, aunque este repositorio no publica artefactos cuantizados.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cabría en GPUs consumer de 12-16 GB o superiores en bf16, y en GPUs de 8 GB solo con cuantización.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060 12 GB, RTX 4070, RTX 4080 y RTX 4090 en bf16; en GPUs de 8 GB requeriría cuantización no publicada aquí.
- Opciones de despliegue: no disponible en la información del repositorio; los formatos publicados son safetensors, compatibles con frameworks estándar de Hugging Face, pero no se incluyen GGUF ni artefactos para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `positron-ai/granite-4.2-3b` (este espejo) | 3.659.737.600 | no disponible | apache-2.0 | Hugging Face, 0 descargas, 0 likes | Espejo CI; sin evaluación propia |
| `ibm-granite/granite-4.2-3b` (upstream) | 3.659.737.600 | no disponible | apache-2.0 | Hugging Face (canónico) | Fuente canónica; model card original en `README.upstream.md` |
| Alternativas de ~3B | no disponible | no disponible | no disponible | no disponible | No se proporcionan datos de otros modelos en la información disponible |

## Limitaciones y advertencias

- Este repositorio no es la fuente canónica: el sujeto canónico es `ibm-granite/granite-4.2-3b`; cualquier evaluación o cita debe referirse al upstream.
- No debe usarse como `bf16_source` ni como canal de adquisición para procesamiento de pesos, según la propia model card del espejo.
- No se publican resultados de benchmarks ni evaluación en este repositorio; cualquier cifra atribuida a él sería incorrecta.
- Los campos de idiomas y pipeline están vacíos en el Hub; no hay confirmación de cobertura multilingüe desde esta ficha.
- No se publican cuantizaciones (GGUF, AWQ, GPTQ) en este repositorio, lo que limita el despliegue en GPUs de gama baja sin trabajo adicional.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar la model card upstream (`README.upstream.md`) por si impone condiciones adicionales de uso responsable.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- El repositorio tiene 0 descargas y 0 likes y fue creado el 2026-12-19; su mantenimiento y vigencia dependen de Positron AI, no de IBM.

## Enlaces

- Repositorio del espejo: https://huggingface.co/positron-ai/granite-4.2-3b
- Repositorio upstream canónico: https://huggingface.co/ibm-granite/granite-4.2-3b
- Revisión fijada del upstream: `4e9c275e232f10211ec88644d106a1f6a1b60e06`
- Model card original preservada: `README.upstream.md` dentro del repositorio del espejo
