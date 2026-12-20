# tablinum/MicroManager-Office

## Resumen

MicroManager-Office es un modelo experimental de clasificación tabular desarrollado por Tablinum, publicado como preview de la versión 0.2.0rc3 del proyecto MicroManager. Su propósito es resolver un problema muy concreto de automatización de oficina: determinar, a partir de los estados registrados en Excel, Word, PowerPoint y Outlook, qué copias de un pedido están desactualizadas respecto a una regla de negocio vigente y proponer las correcciones oportunas.

Con solo 824 parámetros según los metadatos del Hub, no es un modelo generativo de lenguaje, sino un clasificador muy pequeño pensado para ejecutarse en local mediante LiteRT (TensorFlow Lite), ONNX o GGUF, y para integrarse en flujos de automatización a través del Model Context Protocol (MCP). El repositorio tiene un tamaño de 0,0 GB, lo que confirma que los pesos son de escala diminuta y el despliegue está orientado a CPU local, no a GPU.

Su relevancia actual reside en la tendencia de "small language models" y modelos tabulares ultraligeros que se integran como herramientas deterministas dentro de agentes: en lugar de pedir a un LLM que razone sobre datos estructurados, se delega la decisión en un clasificador especializado, rápido y verificable. El modelo está publicado bajo licencia MIT y solo declara soporte de inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (clasificador tabular; framework LiteRT, con exportaciones ONNX y GGUF) |
| Parametros totales | 824 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo tabular, no de secuencia de texto) |
| Tipos de cuantizacion | No disponible explícitamente; el repo ofrece artefactos ONNX, GGUF y TFLite/LiteRT |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | LiteRT/TFLite, ONNX, GGUF |

## Arquitectura y entrenamiento

No se ha publicado información detallada sobre la arquitectura interna ni sobre el proceso de entrenamiento en la información disponible. Los metadatos indican que el modelo se distribuye a través de la librería LiteRT y que existen exportaciones en ONNX y GGUF, lo que sugiere un modelo tabular muy pequeño (824 parámetros) entrenado para una tarea de clasificación de estados entre aplicaciones de Office.

La documentación del autor describe el comportamiento esperado sobre un conjunto sintético de 96 pedidos que cubren las 16 combinaciones de los estados "Clear" y "Hold" en cuatro aplicaciones (Excel, Word, PowerPoint y Outlook). En esa prueba, el modelo identificó correctamente las 192 copias incorrectas de un total de 384 estados y dejó intactas las otras 192, comparando además la lista exacta de aplicaciones afectadas. No se especifican datos sobre el dataset de entrenamiento, número de tokens, composición ni si hubo técnicas de ajuste como RLHF o DPO.

## Capacidades

- Clasificación tabular de estados de pedidos a partir de entradas estructuradas de cuatro aplicaciones de Office (Excel, Word, PowerPoint y Outlook).
- Detección de copias desactualizadas y propuesta de correcciones concretas (por ejemplo, proponer "Hold" cuando la regla vigente lo exige).
- Integración con el Model Context Protocol (MCP) mediante la herramienta `review_policy`, con paquetes como `Office`.
- Ejecución local en CPU mediante LiteRT, ONNX o GGUF, sin depender de servicios en la nube.
- Soporte de procesamiento por lotes: en la grabación publicada, 96 llamadas individuales tardaron 481,0 ms frente a 18,9 ms en una sola llamada por lotes, con las 96 decisiones coincidiendo.
- Capacidad de restauración de gráficos en presentaciones: el MCP de Office puede reconstruir un gráfico faltante a partir de un PDF aprobado coincidente, con coincidencia píxel a píxel.
- No dispone de generación de texto libre, razonamiento general, código ni matemáticas, al no ser un modelo de lenguaje.

## Casos de uso

- Revisión de coherencia de pedidos entre aplicaciones: el modelo compara los estados de un pedido en Excel, Word, PowerPoint y Outlook frente a una regla vigente y señala qué copias deben corregirse. Es adecuado porque la tarea es estrictamente de clasificación sobre datos estructurados y el modelo está entrenado para las 16 combinaciones posibles.
- Automatización de flujos de oficina vía MCP: se integra en un cliente MCP (por ejemplo, Codex o ZCode) para que un agente pueda invocar `review_policy` con un `example.json` y el paquete `Office`, obteniendo decisiones deterministas sin consumir tokens de un LLM.
- Auditoría de documentos antes de envío: antes de distribuir un pedido, el modelo verifica si la presentación, el correo y el documento de despacho coinciden con la hoja de cálculo y propone los cambios necesarios.
- Restauración de gráficos en presentaciones offline: el MCP de Office recupera un gráfico ausente a partir de un PDF aprobado, útil en entornos sin conexión donde los recursos enlazados se han perdido.
- Procesamiento por lotes en servidores CPU locales: con 96 decisiones en 18,9 ms en modo batch, es apto para revisiones masivas de pedidos en pipelines internos sin GPU.
- Validación en pipelines de CI/CD documental: puede ejecutarse como paso de verificación en la generación automatizada de informes de oficina, comprobando que los estados exportados cumplen las reglas antes de publicar.
- Despliegue en entornos air-gapped: al soportar `HF_HUB_OFFLINE=1` y ejecución con LiteRT/ONNX/GGUF, encaja en organizaciones que no permiten salida a internet.

## Benchmarks y rendimiento

| Prueba | Resultado | Contexto |
|---|---|---|
| 96 llamadas individuales | 481,0 ms | Servidor CPU local en caliente, MicroManager v0.2.0rc3 |
| 1 llamada por lotes (96 decisiones) | 18,9 ms | Mismo entorno; ahorro de 95 llamadas MCP |
| Conjunto sintético de 96 pedidos (16 combinaciones x 6) | 192 copias incorrectas identificadas de 384 estados; 192 correctas sin tocar | 90 pedidos requerían al menos una corrección |
| Reparación de gráfico desde PDF aprobado | Coincidencia píxel a píxel en la página renderizada | Grabación Repair |

El autor advierte que las cifras de latencia cubren solo comprobaciones locales y que el uso de tokens del modelo y el tiempo extremo a extremo de la aplicación quedaron fuera de la medición. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, lo cual es coherente con la naturaleza tabular del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con 824 parámetros y formatos LiteRT, ONNX y GGUF, la inferencia se plantea en CPU.
- GPU recomendadas: no disponibles; el caso de uso documentado emplea servidores CPU locales en caliente.
- ¿Cabe en GPU de consumo? No aplica; el modelo está diseñado para ejecución en CPU.
- Opciones de despliegue: LiteRT (librería declarada), ONNX Runtime, llama.cpp/GGUF, y el servidor MCP de MicroManager (rueda `micromanager_pptx-0.2.0rc3-py3-none-any.whl`).
- Latencia y throughput estimados: 481,0 ms para 96 llamadas individuales y 18,9 ms para una llamada por lotes de 96 decisiones en CPU local en caliente.

## Comparativa con modelos similares

No disponible. No se han encontrado en la información proporcionada modelos comparables de clasificación tabular con integración MCP y soporte multi-aplicación de Office. Los clasificadores tabulares convencionales (por ejemplo, árboles de decisión o modelos lineales exportados a ONNX) comparten la escala de parámetros, pero no se dispone de datos de rendimiento comparables publicados junto a este modelo.

## Limitaciones y advertencias

- Modelo experimental en preview (0.2.0rc3): la API y el comportamiento pueden cambiar sin aviso.
- No es un modelo de lenguaje: no genera texto, no razona y no debe usarse para tareas fuera de la clasificación tabular de estados.
- Solo soporta inglés en los metadatos; no hay evidencia de manejo de otros idiomas.
- Las métricas de acierto provienen de un conjunto sintético diseñado (96 pedidos, 16 combinaciones); el propio autor advierte que sus proporciones no estiman la frecuencia real de estos casos en una empresa.
- Las cifras de rendimiento cubren solo comprobaciones locales; no incluyen el uso de tokens del modelo ni el tiempo extremo a extremo de la aplicación.
- Las comprobaciones de archivos no pueden aportar las señales visuales del árbol de diapositivas; para cambios medidos en presentaciones se requiere el árbol incluido con `MICROMANAGER_SUITE_SLIDES=1` y `slides.json` (y opcionalmente `slides.onnx`).
- La release estable solo de PowerPoint no ofrece revisión de políticas; es necesario el paquete preview.
- Riesgo de alucinación: no aplica en el sentido habitual, pero sí existe riesgo de clasificación errónea si las entradas no siguen el esquema esperado; los estados ausentes requieren inspección manual.
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución y sin garantía.
- Sesgos conocidos: no disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tablinum/MicroManager-Office
- ZIP de inicio: https://huggingface.co/tablinum/MicroManager-Office/resolve/main/MicroManager-Office.zip?download=true
- Instalación del MCP (release v0.2.0rc3): https://github.com/chadstthomas-svg/MicroManager/releases/tag/v0.2.0rc3
- Cookbook de Office: https://github.com/chadstthomas-svg/MicroManager/blob/main/docs/cookbook.md
- Gráficos de Office: https://chadstthomas-svg.github.io/MicroManager/office.html#charts
- Grabaciones y comparativas: https://chadstthomas-svg.github.io/MicroManager/watch.html
- Grabación Office (vídeo): https://huggingface.co/tablinum/MicroManager-Office/resolve/main/recordings/Office.mp4?download=true
- Mediciones Office: https://huggingface.co/tablinum/MicroManager-Office/resolve/main/recordings/Office.json
- Grabación Repair (vídeo): https://huggingface.co/tablinum/MicroManager-Office/resolve/main/recordings/Repair.mp4?download=true
- Mediciones Repair: https://huggingface.co/tablinum/MicroManager-Office/resolve/main/recordings/Repair.json
- Reproducción de la comparativa: https://github.com/chadstthomas-svg/MicroManager/tree/main/benchmarks/recordings
- Resultados brutos: https://huggingface.co/tablinum/MicroManager-Office/blob/main/Results.json
- Reproducción del test de políticas: https://github.com/chadstthomas-svg/MicroManager/blob/v0.2.0rc3/benchmarks/policy_cards.py
- Ejemplo JSON: https://huggingface.co/tablinum/MicroManager-Office/resolve/main/example.json
- Configuración de Codex: https://github.com/chadstthomas-svg/MicroManager/blob/main/configs/preview.toml
- Configuración de cliente JSON y ZCode: https://github.com/chadstthomas-svg/MicroManager/blob/main/configs/preview.json
