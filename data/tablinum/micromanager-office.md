# tablinum/MicroManager-Office

## Resumen

MicroManager-Office es un paquete experimental de Tablinum (versión 0.2.0rc1) que implementa un clasificador tabular para revisión de políticas de aprobación entre cuatro aplicaciones de Office: Excel, Word, PowerPoint y Outlook. No es un modelo de lenguaje generativo, sino un clasificador ridge (regresión logística regularizada) sobre indicadores de palabras y frases, con un vector de características de 206 dimensiones que produce cuatro puntuaciones de estado (una por aplicación) según el orden definido en `Router.json`.

El modelo se entrenó con 104 ejemplos sintéticos en inglés de comparadores y se distribuye en múltiples formatos de inferencia local (ONNX, LiteRT/TFLite y GGUF personalizado) junto con un perfil de política que restringe qué estados y fuentes de reglas son admisibles. Su relevancia radica en que permite ejecutar una revisión determinista y offline de una orden de compra o solicitud a través de las cuatro aplicaciones, con validación de hashes y sin dependencia de APIs externas, integrándose mediante Model Context Protocol (MCP).

El metadato del Hub indica 824 parámetros en los pesos completos y un tamaño de repositorio de 0,0 GB, lo que confirma que se trata de un artefacto muy ligero orientado a inferencia en CPU y dispositivos de borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador ridge sobre indicadores de palabras y frases (vector de 206 características, 4 salidas) |
| Parametros totales | 824 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada estructurada, no secuencial) |
| Tipos de cuantizacion | FP32 (classifier.onnx); el resto de formatos no especifica cuantización |
| Idiomas soportados | Inglés (en); idioma desconocido requiere interpretación externa |
| Licencia | MIT (código y parámetros); arte y marca de Tablinum con licencia separada |
| Formato de pesos | ONNX, TFLite/LiteRT, GGUF personalizado (sin soporte para chat ni llama.cpp), más Router.json obligatorio |

## Arquitectura y entrenamiento

El modelo es un clasificador ridge lineal entrenado sobre un vector de 206 características construido a partir de indicadores de palabras y frases. Cada perfil de aplicación (Excel, Word, PowerPoint, Outlook) comparte el mismo clasificador subyacente pero impone restricciones sobre qué estados de aplicación y fuentes de reglas están permitidos. El vector produce cuatro puntuaciones en el orden especificado en `Router.json`, y el host valida vocabulario cerrado, unidades, fechas, conflictos de revisión y alcance de aprobación.

El entrenamiento se realizó sobre 104 ejemplos sintéticos en inglés de comparadores. No se reporta uso de RLHF, DPO ni datos reales de empresa. La innovación técnica principal no está en la arquitectura (lineal y sencilla) sino en el flujo de trabajo: en lugar de interpretar cada frase de una orden con un LLM, se interpretan 13 frases una sola vez y se aplican comprobaciones locales. En una comparación controlada de cuatro aplicaciones, 128 órdenes generadas consumieron 65 858 tokens con revisión directa por lotes frente a 13 887 tokens con interpretación única de 13 frases y comprobaciones locales, con 127 y 128 decisiones coincidentes con la referencia respectivamente. El paquete incluye además un árbol de diapositivas de PowerPoint separado (`slides.json` y `slides.onnx`) activable con `MICROMANAGER_SUITE_SLIDES=1`.

## Capacidades

- Clasificación tabular binaria de políticas Clear/Hold por aplicación (Excel, Word, PowerPoint, Outlook).
- Comparación de una orden única a través de las cuatro aplicaciones y devolución de las aplicaciones afectadas cuando hay discrepancia.
- Detención de la revisión cuando falta evidencia (política de "missing evidence stops the review").
- Validación en el host de vocabulario cerrado, unidades, fechas, conflictos de revisión y alcance de aprobación.
- Integración con Model Context Protocol mediante la herramienta `review_policy` con parámetro `pack` = `Office`.
- Ejecución local offline con verificación de hashes SHA-256 antes de cargar datos.
- Selección automática de backend: un acelerador detectado debe ejecutar el grafo, devolver las respuestas de referencia y superar la búsqueda local para calificar.
- Soporte de árbol de diapositivas de PowerPoint como conjunto separado.
- No dispone de generación de texto, razonamiento abierto, código, matemáticas, visión, tool calling genérico ni capacidades multilingües más allá del inglés.

## Casos de uso

- Revisión de órdenes de compra entre aplicaciones: el modelo compara una orden en Excel, Word, PowerPoint y Outlook y devuelve las aplicaciones con estado discrepante, permitiendo bloquear la orden (Hold) o liberarla (Clear) de forma determinista.
- Automatización de aprobaciones con umbral económico: en el ejemplo incluido, las dos primeras entradas proponen Hold y la tercera queda Clear porque está un céntimo por encima del límite, lo que ilustra el uso para validar importes frente a topes definidos en la política.
- Integración en flujos MCP: un cliente MCP invoca `review_policy` con `pack` = `Office` y `example.json`, obteniendo decisiones auditables sin salir del entorno local.
- Despliegue offline en entornos sin red: extrayendo el ZIP en un directorio propio, apuntando `MICROMANAGER_HOME` y fijando `HF_HUB_OFFLINE=1`, el modelo funciona sin conexión con verificación de integridad por hash.
- Inferencia en dispositivos de borde y CPU: los formatos LiteRT y ONNX permiten ejecutar el grafo en hosts sin GPU; en un host Windows Snapdragon, DirectML ejecutó la matriz de comparación ONNX y coincidió en las 156 frases soportadas.
- Validación previa de documentos antes de edición: el modelo actúa como preflight de archivos y comprobación de política, aunque no infiere significado de negocio ni autoriza ediciones automáticas.
- Revisión de diapositivas de PowerPoint: con `MICROMANAGER_SUITE_SLIDES=1` se activa el árbol de diapositivas incluido, siempre que las entradas medidas sean compatibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos de evaluación reportados por el autor son:

| Prueba | Resultado |
|---|---|
| Lote sintético de 96 órdenes en modo frontera | Coincidencia con la referencia en JSON, ONNX, LiteRT, GGUF y modo automático |
| Frases soportadas en host Windows Snapdragon con DirectML (ONNX) | 156/156 coincidencias |
| Comparación de flujo con 128 órdenes generadas (revisión directa por lotes) | 65 858 tokens, 127/128 decisiones coincidentes |
| Comparación de flujo con 128 órdenes generadas (13 frases interpretadas una vez + comprobaciones locales) | 13 887 tokens, 128/128 decisiones coincidentes |
| Búsqueda local con ejemplos de revisor simulados | 128/128 coincidencias |
| NPU o TPU | No se reclama ningún resultado |

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo es un clasificador de 824 parámetros que cabe en memoria de CPU (el repositorio ocupa 0,0 GB).
- GPU recomendadas: no se especifican; el autor reporta ejecución en CPU y en un host Windows Snapdragon con DirectML para ONNX.
- Cabe en cualquier GPU consumer y en CPU sin requisitos relevantes.
- Opciones de despliegue: ONNX Runtime (classifier.onnx), LiteRT/TFLite (classifier.tflite), lector GGUF propio (classifier.gguf, sin soporte de llama.cpp ni chat), y cliente MCP mediante el wheel `micromanager_pptx-0.2.0rc1`.
- Latencia y throughput: no disponibles. El autor indica que la selección automática prefirió la búsqueda local en CPU por ser más rápida en el host probado.

## Comparativa con modelos similares

No disponible. El modelo pertenece a una categoría muy específica (clasificador tabular de políticas de Office empaquetado para MCP) y no se han identificado alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- Uso restringido a políticas binarias Clear o Hold donde una condición falsa implica el estado opuesto.
- La entrada debe ser datos estructurados; el preflight de archivos no puede inferir significado de negocio.
- Las aprobaciones aportadas por el llamador deben verificarse de forma independiente.
- El conjunto de entrenamiento es sintético (104 ejemplos); no se hace ninguna afirmación de precisión no asistida en empresas reales.
- No se autorizan ediciones automáticas.
- El paquete por sí solo no tiene una reducción de coste de API medida.
- El modelo de política no puede proporcionar las señales medidas que requieren los votos de diapositivas.
- Un idioma desconocido requiere interpretación externa; solo se declara inglés.
- La licencia MIT cubre código y parámetros, pero el arte y la marca de Tablinum quedan bajo licencia separada.
- El formato GGUF incluido es un tensor personalizado para el lector suministrado; no funciona con llama.cpp ni con interfaces de chat.
- La release estable solo de PowerPoint no ofrece revisión de políticas; esta capacidad es exclusiva de la versión 0.2.0rc1.
- El modelo está marcado como experimental y en estado de prelanzamiento (rc1).

## Enlaces

- Hugging Face: https://huggingface.co/tablinum/MicroManager-Office
- Descarga ZIP: https://huggingface.co/tablinum/MicroManager-Office/resolve/main/MicroManager-Office.zip?download=true
- SHA-256: https://huggingface.co/tablinum/MicroManager-Office/resolve/main/SHA256SUMS
- Router.json: https://huggingface.co/tablinum/MicroManager-Office/resolve/main/Router.json?download=true
- classifier.onnx: https://huggingface.co/tablinum/MicroManager-Office/resolve/main/classifier.onnx?download=true
- classifier.tflite: https://huggingface.co/tablinum/MicroManager-Office/resolve/main/classifier.tflite?download=true
- classifier.gguf: https://huggingface.co/tablinum/MicroManager-Office/resolve/main/classifier.gguf?download=true
- example.json: https://huggingface.co/tablinum/MicroManager-Office/resolve/main/example.json
- Release MCP v0.2.0rc1: https://github.com/chadstthomas-svg/MicroManager/releases/tag/v0.2.0rc1
- Cookbook de Office: https://github.com/chadstthomas-svg/MicroManager/blob/main/docs/cookbook.md
- Página de las cinco fichas: https://chadstthomas-svg.github.io/MicroManager/office.html
