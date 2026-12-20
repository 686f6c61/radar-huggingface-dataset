# tablinum/MicroManager-Outlook

## Resumen

MicroManager-Outlook es un modelo experimental de clasificación tabular publicado por tablinum bajo el paraguas del proyecto MicroManager (versión 0.2.0rc3). No es un modelo generativo de lenguaje, sino un clasificador compacto orientado a la revisión de políticas de aprobación en flujos de automatización de oficina, concretamente en el contexto de Outlook y correo electrónico. El modelo recibe evidencia etiquetada sobre aprobaciones (aprobación verificada, solo cotización, aprobación retirada, aprobación no verificada) y decide si procede proponer una acción ("Hold") o pausar para inspección.

Su relevancia radica en que aborda un problema concreto de gobernanza documental: distinguir una aprobación vigente de una cita antigua que ya no tiene validez. Se distribuye en formatos ligeros (LiteRT, TFLite, ONNX, GGUF) para inferencia local en CPU, con 824 parámetros según los metadatos del Hub, lo que lo sitúa en la categoría de modelos ultraligeros para clasificación determinista. Forma parte de un ecosistema MCP (Model Context Protocol) que expone herramientas como `review_policy` e `inspect_office`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (clasificador tabular; no se detalla la arquitectura interna) |
| Parametros totales | 824 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo tabular, no secuencial) |
| Tipos de cuantizacion | No disponible; se distribuye en LiteRT, TFLite, ONNX y GGUF |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | LiteRT, TFLite, ONNX, GGUF |

## Arquitectura y entrenamiento

No se ha publicado información detallada sobre la arquitectura interna del modelo en la documentación disponible. Los metadatos indican que se trata de un modelo de clasificación tabular con 824 parámetros, distribuido en múltiples formatos de inferencia local (LiteRT, TFLite, ONNX y GGUF). El pipeline declarado en el Hub es `tabular-classification`, lo que confirma que no es un transformer generativo sino un clasificador de características estructuradas.

Tampoco se detallan los datos de entrenamiento, el número de tokens, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La documentación menciona que las pruebas se realizaron sobre 96 pedidos sintéticos generados, con etiquetas de evidencia proporcionadas por el llamador, pero no se especifica si esos datos se usaron para entrenamiento o solo para evaluación. El modelo se enmarca en el proyecto MicroManager, que integra el modelo en un servidor MCP local con herramientas de revisión de políticas y análisis de archivos EML.

## Capacidades

- Clasificación tabular de evidencia de aprobación en cuatro escenarios: aprobación verificada vigente, solo cotización, aprobación seguida de retirada y aprobación no verificada.
- Decisión binaria de acción: proponer "Hold" o pausar para inspección ("Inspect").
- Integración con Model Context Protocol (MCP) mediante la herramienta `review_policy`.
- Herramienta auxiliar `inspect_office` para contar partes de correo, adjuntos y avisos de parser en archivos EML locales.
- Ejecución local en CPU sin dependencia de servicios en la nube.
- Soporte de procesamiento por lotes: una batch de 96 decisiones en 5,24 ms frente a 186,99 ms en llamadas individuales (mediana en Windows ARM64, Python 3.12.16, ruta JSON CPU).
- No soporta generación de texto, razonamiento libre, código, matemáticas, visión ni tool calling genérico más allá de las herramientas MCP específicas del proyecto.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Revisión de políticas de aprobación en flujos de compra: el modelo clasifica si una aprobación citada en un correo sigue siendo válida o ha sido retirada, permitiendo que el sistema proponga "Hold" solo cuando existe una aprobación verificada vigente. Es adecuado porque reduce falsos positivos derivados de citas antiguas.
- Automatización de bandejas de entrada en Outlook: integrado vía MCP, el modelo puede procesar lotes de correos y decidir qué pedidos requieren inspección humana frente a los que pueden avanzar automáticamente.
- Auditoría documental de aprobaciones: en entornos donde una retirada posterior invalida una aprobación previa, el modelo aplica la regla de precedencia temporal y evita que una cotización antigua se interprete como permiso vigente.
- Procesamiento por lotes en servidores locales: con 96 decisiones en 5,24 ms en CPU, es viable ejecutar revisiones masivas de correos en entornos sin GPU, como estaciones de trabajo ARM64 o servidores de oficina.
- Integración en pipelines de CI/CD de cumplimiento: el modelo puede ejecutarse como paso de verificación en flujos que validan que las aprobaciones documentadas en correos cumplen las reglas de negocio antes de liberar una orden.
- Análisis previo de archivos EML: mediante `inspect_office`, el modelo y su ecosistema permiten contar partes, adjuntos y avisos de parser antes de aplicar la clasificación de política, útil para diagnosticar correos malformados.
- Prototipado de agentes MCP: sirve como ejemplo de integración de un clasificador tabular ligero en un servidor MCP con herramientas de oficina, útil para desarrolladores que quieran replicar el patrón.

## Benchmarks y rendimiento

Los datos disponibles corresponden a pruebas sintéticas del proyecto, no a benchmarks estándar de la industria (MMLU, HumanEval, GSM8K, etc.).

| Escenario | Pedidos | Acción esperada |
|---|---:|---|
| Aprobación verificada vigente | 24 | Proponer Hold |
| Solo cotización | 24 | Inspeccionar |
| Aprobación seguida de retirada | 24 | Inspeccionar |
| Aprobación no verificada | 24 | Inspeccionar |

Resultados de latencia medidos en el proyecto:

| Medición | Valor |
|---|---|
| 96 llamadas individuales (mediana) | 186,99 ms |
| Una batch de 96 (mediana) | 5,24 ms |
| 96 llamadas individuales (ejecución grabada) | 397,6 ms |
| Una batch de 96 (ejecución grabada) | 13,1 ms |
| Aciertos en las 96 decisiones | 96/96 |

Las mediciones se realizaron en Windows ARM64 con Python 3.12.16 y la ruta JSON CPU, sobre servidores locales en caliente. No se midió el uso de tokens del modelo ni el tiempo extremo a extremo de la aplicación.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo se ejecuta en CPU con 824 parámetros y formatos LiteRT, TFLite, ONNX y GGUF.
- GPU recomendadas: no se requieren GPU; el proyecto está diseñado para inferencia local en CPU.
- Cabe en cualquier equipo consumer, incluidos dispositivos ARM64 (las mediciones se hicieron en Windows ARM64).
- Opciones de despliegue: servidor MCP local de MicroManager (v0.2.0rc3), ejecución vía `uvx` con el wheel de GitHub, y carga offline del ZIP con `MICROMANAGER_HOME` y `HF_HUB_OFFLINE=1`.
- Latencia y throughput: 5,24 ms para una batch de 96 decisiones y 186,99 ms para 96 llamadas individuales (medianas en CPU local). El ahorro de batching fue de 95 llamadas MCP.

## Comparativa con modelos similares

No se han identificado modelos comparables en la información disponible. Se trata de un clasificador tabular experimental de 824 parámetros integrado en un ecosistema MCP específico, sin alternativas directas documentadas en la ficha.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MicroManager-Outlook | 824 | No aplica (tabular) | MIT | Hugging Face, GitHub |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo experimental (preview 0.2.0rc3); no se recomienda su uso en producción sin validación adicional.
- No puede leer un buzón de correo, autenticar remitentes ni decidir si el cuerpo de un mensaje constituye permiso; esas funciones quedan fuera del alcance del pack.
- Solo soporta inglés.
- Las proporciones del conjunto de prueba (24/24/24/24) son de un conjunto diseñado y no estiman la frecuencia real de estos casos en un negocio.
- No se han publicado detalles de arquitectura, datos de entrenamiento ni sesgos conocidos.
- La release estable solo de PowerPoint no incluye revisión de políticas; es necesario usar la versión preview.
- El modelo no genera texto ni razona libremente; su uso está restringido a la clasificación tabular de evidencia de aprobación.
- Riesgo de alucinación no aplica en el sentido generativo, pero la clasificación depende de que las etiquetas de evidencia proporcionadas por el llamador sean correctas.
- Licencia MIT: permite uso comercial, pero el carácter experimental y la falta de documentación de entrenamiento aconsejan cautela.

## Enlaces

- Hugging Face: https://huggingface.co/tablinum/MicroManager-Outlook
- ZIP de inicio: https://huggingface.co/tablinum/MicroManager-Outlook/resolve/main/MicroManager-Outlook.zip?download=true
- Instalación MCP (release v0.2.0rc3): https://github.com/chadstthomas-svg/MicroManager/releases/tag/v0.2.0rc3
- Cookbook de Office: https://github.com/chadstthomas-svg/MicroManager/blob/main/docs/cookbook.md
- Gráficas de Office: https://chadstthomas-svg.github.io/MicroManager/office.html#charts
- Grabaciones: https://chadstthomas-svg.github.io/MicroManager/watch.html
- Grabación Outlook (MP4): https://huggingface.co/tablinum/MicroManager-Outlook/resolve/main/recordings/Outlook.mp4?download=true
- Mediciones: https://huggingface.co/tablinum/MicroManager-Outlook/resolve/main/recordings/Outlook.json
- Resultados brutos: https://huggingface.co/tablinum/MicroManager-Outlook/blob/main/Results.json
- Reproducción del test: https://github.com/chadstthomas-svg/MicroManager/blob/v0.2.0rc3/benchmarks/policy_cards.py
- Reproducción de la comparativa: https://github.com/chadstthomas-svg/MicroManager/tree/main/benchmarks/recordings
- Ejemplo JSON: https://huggingface.co/tablinum/MicroManager-Outlook/resolve/main/example.json
- Configuración Codex: https://github.com/chadstthomas-svg/MicroManager/blob/main/configs/preview.toml
- Configuración JSON y ZCode: https://github.com/chadstthomas-svg/MicroManager/blob/main/configs/preview.json
- Ejemplos de peticiones: https://github.com/chadstthomas-svg/MicroManager/blob/main/docs/cookbook.md#verify-one-app-at-a-time
