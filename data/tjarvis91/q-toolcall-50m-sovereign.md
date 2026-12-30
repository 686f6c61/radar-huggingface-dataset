# tjarvis91/Q-ToolCall-50M-Sovereign

## Resumen

Q-ToolCall-50M-Sovereign es un checkpoint de investigación archivado de aproximadamente 50 millones de parámetros, desarrollado por tjarvis91 (Thomas D. Jarvis / JE Horizon LLC) como parte de la suite de especialistas estrechos Q-50M Sovereign. Su tarea prevista es el borrador de llamadas a herramientas: generar nombres de herramienta y argumentos en un formato de texto estructurado a partir de una entrada textual.

Se trata de un decodificador personalizado de 12 capas, anchura 512 y vocabulario de 32.000 tokens, afinado a partir del checkpoint base tjarvis91/qovaryx-50m-scratch-base. El autor lo clasifica explícitamente como artefacto exploratorio archivado que no se ejecuta en ningún instalador de escritorio en producción, y advierte de que la puntuación publicada procede de un fixture interno de tan solo 60 filas.

Su relevancia es limitada y de carácter metodológico: ilustra el enfoque de especialistas compactos de dominio estrecho para formateo estructurado en inferencia local, pero no constituye una base para uso en producción ni para integración en pipelines reales de tool calling.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador personalizado (decoder-only), 12 capas, anchura 512 |
| Parametros totales | Aproximadamente 50M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`pytorch_model.pt`), con `config.json` y `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo emplea un decodificador personalizado, no un transformer estándar de Hugging Face, con anchura 512, 12 capas y vocabulario de 32.000 tokens. El cargador histórico importa las clases `FinanceDecoder` y `DecoderConfig` del paquete `bleeding_edge.model.decoder`, que no se distribuye en el repositorio; el runtime compilado de Q-Office-Suite no sustituye a esa instalación del paquete fuente. Por tanto, no es un release estándar de `AutoModel` de Transformers.

El checkpoint deriva por afinado (finetune) del modelo base `tjarvis91/qovaryx-50m-scratch-base`, un artefacto separado con inicialización aleatoria cuya terminología y pesos no son intercambiables con este release. No se documenta el número de tokens de entrenamiento, la composición del dataset, ni el uso de RLHF, DPO u otras técnicas de alineación. Tampoco se describe ninguna innovación técnica de inferencia (decodificación especulativa, atención lineal u otras).

## Capacidades

- Generación de texto orientada a una única tarea estrecha: borrador de nombre de herramienta y argumentos en formato de texto estructurado.
- Formateo de esquema determinista según el fixture interno del autor.
- No se documenta soporte de tool calling real ni ejecución de herramientas: el autor indica que una salida del modelo no autoriza a ejecutar ninguna herramienta.
- No se documenta soporte de razonamiento multi-paso ni de agentes.
- No se documentan capacidades multilingües más allá del inglés.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Prototipado de borradores de llamadas a herramientas en entornos locales de investigación: el modelo puede generar una propuesta de nombre y argumentos en texto estructurado que después se valida contra un esquema antes de cualquier uso.
- Generación de datos sintéticos de entrenamiento para formateo de tool calls: se pueden producir pares entrada-salida de esquema para ampliar datasets de afinado, siempre con validación posterior.
- Experimentación académica con especialistas compactos: sirve para estudiar el compromiso entre tamaño (50M) y seguimiento de formato estructurado en tareas de dominio muy acotado.
- Evaluación de metodología de benchmarking: el caso ilustra cómo interpretar intervalos de confianza exactos (Clopper-Pearson) en fixtures pequeños y por qué no deben citarse cotas degeneradas de bootstrap.
- Estudio de portabilidad de checkpoints personalizados: permite analizar los requisitos de reproducibilidad cuando el cargador depende de un paquete fuente no incluido en el repositorio.
- Docencia sobre limitaciones de los especialistas estrechos: ejemplo práctico de por qué una puntuación alta en un fixture de 60 filas no implica generalización a esquemas o documentos no vistos.

## Benchmarks y rendimiento

| Evaluación | Resultado | Alcance |
|---|---|---|
| Fixture interno de retención, métrica `json_content` | 60 / 60 (media = 1.000) | n = 60 filas, fixture interno del autor |
| Intervalo de confianza binomial exacto (95%, Clopper-Pearson) | [0,940, 1,000] | Mismo fixture de n = 60 |
| Bootstrap de varianza cero | `ci_lower = 1.0` (degenerado; no debe citarse) | Mismo fixture de n = 60 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor advierte de que un fixture de 60 filas no establece rendimiento en entradas arbitrarias, documentos desconocidos, esquemas distintos ni flujos desplegados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con aproximadamente 50M de parámetros en pesos PyTorch de precisión completa, el checkpoint ocupa del orden de 0,2 GB (tamaño del repositorio), por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer (por ejemplo, RTX 3060 o superiores) sería suficiente en términos de memoria.
- Cabe en GPU consumer: sí, por el tamaño del checkpoint (0,2 GB de repositorio).
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI. El cargador histórico requiere el paquete fuente `bleeding_edge.model.decoder`, no incluido en el repositorio; no es un release estándar de `AutoModel`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Q-ToolCall-50M-Sovereign | ~50M | No disponible | Apache-2.0 | Hugging Face (archivado) | Especialista estrecho en borrador de tool calls; cargador personalizado no incluido |
| Qovaryx-50m-scratch-base | ~50M | No disponible | No disponible | Hugging Face | Modelo base aleatorio, pesos y vocabulario no intercambiables |
| Otros especialistas Q-50M Sovereign (Q-RAG, Q-Coder, etc.) | ~50M | No disponible | No disponible | Hugging Face | Misma familia; tareas distintas (RAG, código, extracción) |

No se dispone de comparativas con modelos de tool calling de propósito general en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación archivado: el autor indica que no se ejecuta en ningún instalador de escritorio en producción y que no hay declaración de preparación para producción ni de precisión general.
- Evaluación muy limitada: el resultado de 60/60 procede de un fixture interno de n = 60 filas; el intervalo exacto de Clopper-Pearson al 95% es [0,940, 1,000] y el `ci_lower = 1.0` del bootstrap es degenerado y no debe citarse como cota.
- Riesgo de alucinación y de formato inválido: el autor pide validar esquema y permisos antes de usar cualquier salida; una salida del modelo no autoriza la ejecución de una herramienta.
- Dependencias no incluidas: el cargador requiere `FinanceDecoder` y `DecoderConfig` de `bleeding_edge.model.decoder`, paquete fuente ausente en el repositorio; el runtime compilado de Q-Office-Suite no lo sustituye.
- Intercambiabilidad: el modelo base `qovaryx-50m-scratch-base` es un artefacto aleatorio separado y no intercambiable en pesos ni vocabulario.
- Idiomas: solo inglés (en).
- Sesgos conocidos: no se documentan sesgos en la información disponible.
- Licencia: Apache-2.0 según los metadatos; el autor advierte de que esto no certifica la procedencia ni la licencia de todos los ejemplos históricos de entrenamiento, componentes de runtime o dependencias aguas abajo.
- Advertencia financiera: el autor recalca que "clasificación no es señal de trading"; las puntuaciones de fixtures de tarea no implican capacidad de predicción financiera ni ventaja operativa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tjarvis91/Q-ToolCall-50M-Sovereign
- Revisión archivada `5f1c8bb9765b`: https://huggingface.co/tjarvis91/Q-ToolCall-50M-Sovereign/tree/5f1c8bb9765b91028e3742d2120516c8d022bf6e
- Modelo base: https://huggingface.co/tjarvis91/qovaryx-50m-scratch-base
- Colección de investigación JE Horizon: https://huggingface.co/collections/Qovaryx/je-horizon-research-6b1c996092de2f0b69077b48
- Artículos de investigación JE Horizon: https://jehorizon.com/research/
- Resúmenes y citas en GitHub: https://github.com/jarvist0254/research
- Notas públicas de investigación: https://github.com/thron-j/qovaryx-ai-research
- Registro de autoridad y superficies canónicas: https://jehorizon.com/status/
- Aplicación Qovaryx en Microsoft Store: https://jehorizon.com/qovaryx/
- Metodología del rebalanceador ETF: https://jehorizon.com/qovaryx/methodology/
- Información corporativa: https://jehorizon.com/llms.txt
