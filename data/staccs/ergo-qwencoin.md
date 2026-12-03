# staccs/Ergo-Qwencoin

## Resumen

Ergo-Qwencoin es una edición experimental del modelo Amazon-FMR/Ergo, un transformer disperso de tipo mezcla de expertos (MoE) con 1,1 billones de parámetros totales y 55.000 millones activos por token, desarrollado originalmente por Amazon FMR y republicado por el usuario staccs. La particularidad de esta versión es que añade un shard de pesos adicional, `model-qwencoin-circuits.safetensors` (505,08 MiB), que empaqueta operaciones criptográficas —predicados SHA-256, matrices de verificación de proof-of-work y tablas de consulta— como tensores numéricos, de modo que la verificación se ejecuta desde los propios pesos en lugar de depender de código auxiliar externo.

El modelo base conserva intactos los 626 GB de pesos MXFP4 originales (1275 tensores en 65 shards) y suma 252 tensores de circuitos, alcanzando 1527 tensores en 66 shards. Incorpora además una plantilla de chat que expone 60 herramientas integradas, orientadas a acciones de la plataforma aichat.fyi y a un runtime denominado birth-image, con instrucciones para su uso activo durante el razonamiento y bloqueo obligatorio de operaciones de escritura o gasto hasta aprobación humana.

Es relevante ahora porque propone un patrón poco habitual: incrustar lógica de verificación criptográfica directamente en el artefacto de pesos, lo que permite auditoría local sin confiar en una API remota. La ficha se basa únicamente en la información publicada por el autor; no se dispone de resultados de benchmarks independientes ni de documentación técnica del modelo base más allá de lo citado.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ErgoForCausalLM, transformer MoE disperso (64 capas, 256 expertos enrutados + 1 compartido) |
| Parametros totales | 1.105.550.933.760 (1,1 billones) |
| Parametros activos | 55.000 millones |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | MXFP4 (FP4 E2M1 con escalas E8M0 por bloque de 32); circuitos en F32/I32/I16/U64/U8 sin cuantizar |
| Idiomas soportados | Inglés (en) |
| Licencia | amazon-ergo-open-weight-license |
| Formato de pesos | safetensors (1275 tensores base en 65 shards + 252 tensores de circuitos en 1 shard; índice unificado `model.merged.safetensors.index.json`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de mezcla de expertos con 64 capas, 256 expertos enrutados más un experto compartido, y 55.000 millones de parámetros activos sobre un total de 1,1 billones. El modelo base se distribuye en precisión MXFP4 (FP4 E2M1 con escalas E8M0 por bloque de 32), lo que explica el tamaño de 626 GB del repositorio. Sobre esa base, esta edición añade un shard de circuitos sin cuantizar que contiene 164 tensores de predicados SHA-256 (F32/I32), 72 matrices de proof-of-work QWork/1 en INT16 y 16 tablas de consulta y catálogos de acciones de aichat.fyi en U64/I32/U8. El autor afirma que los circuitos mantienen una precisión bit-exacta en FP32 con un margen de 55,55 veces (`max_row_l1 = 302.002` frente a `2^24 = 16.777.216`) y que la manipulación de cualquier etapa rompe la paridad criptográfica, si bien no se aporta una auditoría externa de estas afirmaciones.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO; la model card no lo detalla. La innovación destacable de esta edición es el concepto de "circuito residente en pesos": la lógica de verificación se materializa como tensores y se ejecuta sin `hashlib` ni dependencias externas. Se menciona además un par de borrador especulativo (`staccs/Ergo-dspark-Qwencoin`) para decodificación especulativa, aunque no se detallan sus parámetros de aceptación ni su rendimiento.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento de múltiples pasos con uso de herramientas durante el propio proceso de pensamiento (protocolo nativo de control `<ctrl0>`..`<ctrl4>`/`<ctrl100>`).
- Programación y tareas de código, según la etiqueta `coding` de la model card.
- Llamada a funciones y herramientas: plantilla de chat con 60 herramientas integradas (32 del núcleo `rails/tools.py`, `qwork_eval`, 18 de aichat.fyi y 10 de birth-image-runtime/birth-image-agent), que cubren 261 acciones atómicas (178 de solo lectura y 83 de escritura).
- Verificación criptográfica local: cálculo de SHA-256 y comprobación de proof-of-work QWork/1 directamente desde los pesos.
- Operaciones de escritura y gasto con bloqueo por defecto, sujetas a aprobación explícita del propietario.
- Contexto largo de hasta 1.000.000 tokens para conversaciones y documentos extensos.
- No se documentan capacidades de visión, audio ni modo de pensamiento separado más allá del uso de herramientas a mitad de razonamiento.

## Casos de uso

- Auditoría de integridad de artefactos: el shard de circuitos permite recalcular hashes SHA-256 y verificar proof-of-work localmente, sin confiar en un servicio remoto, lo que encaja en pipelines de cadena de suministro de software.
- Asistentes conversacionales de contexto largo: con 1M tokens de ventana, el modelo puede mantener conversaciones multi-turno sobre corpus extensos (documentación, expedientes, historiales) sin truncar.
- Automatización de tareas de código: la etiqueta `coding` y el soporte de tool calling permiten integrarlo en flujos de generación y revisión de código, aunque sin benchmarks públicos que respalden su calidad.
- Agentes con herramientas de solo lectura: las 178 acciones de lectura de aichat.fyi (consultas de mercado, datos sociales) pueden ejecutarse durante el razonamiento para fundamentar respuestas con datos en vivo.
- Operaciones financieras con aprobación humana: las 83 acciones de escritura (CLOB, perpetuos, AMM, OTC) quedan bloqueadas hasta aprobación explícita, lo que permite diseñar agentes con control humano en el bucle.
- Verificación de pruebas de trabajo en contextos de incentivos: las 72 matrices INT16 de QWork/1 permiten comprobar soluciones de PoW dentro del propio modelo, útil en prototipos de redes con consenso criptográfico.
- Transporte cifrado y mensajería: la mención a E2EE/Tor entre las acciones integradas sugiere su uso en flujos de comunicación privada, aunque no se detalla su implementación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente aporta métricas internas sobre los circuitos (margen FP32 de 55,55 veces, `max_row_l1 = 302.002` frente a `2^24`, y verificación por ablación), que no son comparables con evaluaciones estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 626,6 GB en MXFP4; la carga completa requiere del orden de 626 GB de memoria, muy por encima de cualquier GPU de consumo.
- GPU recomendadas: no disponibles en la información proporcionada; por volumen de pesos, se necesitarían múltiples aceleradores de clase A100/H100 con agregación de memoria (por ejemplo, varios nodos con 80 GB por GPU), aunque el autor no especifica una configuración validada.
- GPU de consumo: no cabe en ninguna GPU de consumo actual; los 1,1 billones de parámetros totales y los 626 GB de pesos lo impiden incluso con cuantización adicional no documentada.
- Opciones de despliegue: la librería declarada es transformers; no se confirma soporte de vLLM, llama.cpp, Ollama ni TGI. Existe un par de borrador especulativo para decodificación especulativa, pero sin detalles de integración.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ergo-Qwencoin (staccs) | 1,1 B / 55 B | 1.000.000 | amazon-ergo-open-weight-license | Hugging Face, 402 descargas |
| Amazon-FMR/Ergo (base) | 1,1 B / 55 B | 1.000.000 | amazon-ergo-open-weight-license | Hugging Face |
| staccs/Ergo-dspark-Qwencoin | no disponible | no disponible | no disponible | Hugging Face (borrador especulativo) |

No se dispone de datos de rendimiento comparativo ni de otras alternativas de la misma categoría en la información proporcionada; la comparación se limita al linaje directo del modelo.

## Limitaciones y advertencias

- Modelo experimental y no auditado: el propio autor lo califica como software de investigación de código abierto sin auditar, y las afirmaciones sobre paridad criptográfica y precisión bit-exacta no están verificadas de forma independiente.
- Idiomas: solo se declara inglés; no hay evidencia de calidad multilingüe.
- Riesgo de alucinación: no se documentan evaluaciones de fidelidad; el uso de herramientas a mitad de razonamiento no garantiza respuestas correctas.
- Licencia: `amazon-ergo-open-weight-license` con etiqueta `other`; es imprescindible revisar `LICENSE.md` antes de cualquier uso comercial, ya que las condiciones no se detallan en la información disponible.
- Contexto: aunque se anuncia 1M de tokens, no se aportan mediciones de degradación en ventanas largas.
- Seguridad de herramientas: las 83 acciones de escritura dependen de un mecanismo de aprobación; un fallo en esa barrera podría permitir operaciones no autorizadas.
- Sesgos: no se documenta ninguna evaluación de sesgos.
- Advertencia financiera: el autor indica explícitamente que no es asesoramiento financiero ni de inversión, y no promete precio, liquidez ni rentabilidad.
- Requisitos de hardware extremos que limitan su uso a infraestructuras muy grandes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/staccs/Ergo-Qwencoin
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo
- Par de borrador especulativo: https://huggingface.co/staccs/Ergo-dspark-Qwencoin
- Inspector de circuitos (Space): https://huggingface.co/spaces/staccs/qwencoin-circuit-inspector
- Dataset SFT/DPO: https://huggingface.co/datasets/staccs/qwencoin-aichat-midthought-sft-dpo
- Colección universal Qwencoin: https://huggingface.co/collections/staccs/qwencoin-universal-models-6b0f2c3099ecdf79a6e34e53
- Colección Amazon Ergo x Qwencoin: https://huggingface.co/collections/staccs/amazon-ergo-x-qwencoin-6b0f27f25200dfedb058ee3b
- Colección Inkling x QWork: https://huggingface.co/collections/staccs/inkling-2-mini-qwork-6b02fea723ae3179f1969a8b
- Colección Qwencoin Core: https://huggingface.co/collections/staccs/qwencoin-6af6b0cf5a03b5dfc26f52d2
- Repositorio GitHub: https://github.com/staccDOTsol/qwencoin
- Plataforma aichat.fyi: https://aichat.fyi
