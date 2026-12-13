# zigzago-litote/gemma-4-E2B-it-motis-q4f16_1-MLC

## Resumen

motis2 es un ajuste fino de google/gemma-4-E2B-it orientado a la invocación de herramientas de transporte público dentro de la aplicación motis-mcp-app. El autor, zigzago-litote, ha entrenado adaptadores LoRA sobre el modelo base para que el asistente del navegador sepa llamar correctamente a tres funciones concretas: `plan_journey`, `departures` y `search_places`, servidas por un servidor MCP de Motis. El resultado se distribuye ya cuantizado en formato q4f16_1 y empaquetado para WebLLM, de modo que puede ejecutarse íntegramente en el navegador del usuario.

La relevancia del modelo es doble. Por un lado, demuestra un flujo de trabajo reproducible para especializar un modelo pequeño de la familia Gemma 4 en un dominio vertical mediante LoRA y datos generados contra un servidor real. Por otro, su empaquetado MLC permite inferencia local en cliente sin backend, algo poco habitual en asistentes con tool calling.

El repositorio ocupa 2,8 GB y se apoya en la librería mlc-llm. No se han publicado especificaciones detalladas del modelo base en la información disponible, por lo que varios parámetros técnicos figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4), ajustado con LoRA y fusionado; empaquetado MLC para WebLLM |
| Parametros totales | no disponible (modelo base google/gemma-4-E2B-it) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4f16_1 (4 bits con activaciones en float16); los tensores modificados por los adaptadores se recuantizan, el resto se hereda del paquete mlc-ai |
| Idiomas soportados | no disponible en la model card; los datos de entrenamiento proceden de plantillas en varios idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | MLC (compilado para WebLLM); repo de 2,8 GB |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E2B-it, un transformer decoder-only de la familia Gemma 4 en su variante E2B. Sobre él se entrenaron adaptadores LoRA dirigidos al chat de motis-mcp-app y posteriormente se fusionaron en los pesos de las últimas capas. El paquete se construye a partir de mlc-ai/gemma-4-E2B-it-q4f16_1-MLC: los tensores afectados por los adaptadores se vuelven a cuantizar en q4f16_1 y el resto se conserva tal cual, por lo que es compatible con la librería de modelos WebLLM de `gemma-4-E2B-it-q4f16_1-MLC`.

Los datos de entrenamiento consisten en preguntas y llamadas a herramientas generadas a partir de plantillas en varios idiomas, ejecutadas contra el servidor MCP real. Las respuestas finales las escribió el propio modelo y se conservaron solo las que superaron las comprobaciones de validación, sin uso de modelo profesor. El prompt empleado es la plantilla de chat oficial de Gemma 4 (`chat_template.jinja`), con las herramientas declaradas y el modo de razonamiento desactivado; la aplicación es la encargada de renderizarla. Las herramientas cubiertas son `plan_journey`, `departures` y `search_places`.

## Capacidades

- Generación de texto conversacional en el contexto del asistente de transporte público.
- Tool calling específico para tres funciones: planificación de trayectos, consulta de salidas y búsqueda de lugares.
- Integración con servidores MCP (Model Context Protocol) a través de motis-mcp-app.
- Ejecución local en navegador mediante WebLLM, sin backend de inferencia.
- Manejo de conversaciones multi-turno con el formato de chat de Gemma 4.
- Cobertura multilingüe derivada de las plantillas de entrenamiento (idiomas exactos no disponibles).
- Modo de razonamiento desactivado en el prompt de referencia (etiquetas think no empleadas en la configuración descrita).

## Casos de uso

- Asistente de transporte público embebido en una web: el modelo interpreta la consulta del usuario y emite la llamada a `plan_journey` o `departures` para que la aplicación consulte el servidor Motis y devuelva horarios y rutas reales.
- Planificador de trayectos multi-etapa: gracias al tool calling entrenado, puede encadenar la búsqueda de lugares (`search_places`) con la planificación de ruta entre origen y destino.
- Consulta de salidas en tiempo real desde el navegador: el usuario pregunta por las próximas salidas de una parada y el modelo genera la llamada con los parámetros correctos sin necesidad de backend propio.
- Demo o widget sin infraestructura: al ejecutarse con WebLLM en el cliente, permite desplegar un asistente de movilidad en una página estática sin costes de servidor GPU.
- Base para especialización vertical: sirve como ejemplo reproducible de ajuste LoRA sobre Gemma 4 E2B con datos generados contra una API real, útil para equipos que quieran replicar el flujo en otros dominios.
- Pruebas de integración MCP: permite validar el comportamiento de un servidor MCP de transporte desde el propio navegador antes de invertir en despliegues mayores.
- Investigación sobre tool calling en modelos pequeños cuantizados: útil para medir hasta qué punto un modelo de 2B efectivos puede gestionar funciones estructuradas en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo pesa 2,8 GB en q4f16_1, por lo que se espera un consumo en el entorno de 3-4 GB al cargar en memoria, aunque no está confirmado en la model card.
- GPU recomendadas: no disponible. Al estar empaquetado para WebLLM, el requisito principal es un navegador con soporte de WebGPU.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas con suficiente memoria para un modelo de 2B en 4 bits, aunque el dato no está publicado.
- Opciones de despliegue: WebLLM (objetivo principal), mlc-llm; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Despliegue |
|---|---|---|---|---|---|
| motis2 (este modelo) | no disponible (base E2B) | no disponible | Sí, 3 herramientas de transporte | Apache 2.0 | WebLLM / MLC |
| google/gemma-4-E2B-it | no disponible | no disponible | Genérico | Gemma (según modelo base) | Múltiple |
| mlc-ai/gemma-4-E2B-it-q4f16_1-MLC | no disponible | no disponible | Genérico | Según modelo base | WebLLM / MLC |

La comparativa se limita a los modelos citados en la información disponible; no se dispone de datos de rendimiento para contrastar.

## Limitaciones y advertencias

- El ajuste está especializado en tres herramientas concretas de transporte público; fuera de ese dominio su comportamiento puede degradarse respecto al modelo base.
- No se han publicado evaluaciones formales de precisión en tool calling ni de tasa de alucinación.
- Los idiomas soportados no están documentados; aunque el entrenamiento usó plantillas multilingües, no hay garantía de cobertura.
- La longitud de contexto no está especificada en la información disponible.
- El modelo depende del formato de prompt de la aplicación (plantilla de chat de Gemma 4 con herramientas declaradas y razonamiento desactivado); usarlo con otro formato puede romper el tool calling.
- Requiere un navegador con WebGPU para su despliegue previsto; no se documentan otras rutas de inferencia.
- Licencia Apache 2.0 para este ajuste, pero conviene verificar las condiciones del modelo base google/gemma-4-E2B-it antes de uso comercial.
- Repositorio con muy pocas descargas y sin likes: no hay evidencia de uso en producción ni validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zigzago-litote/gemma-4-E2B-it-motis-q4f16_1-MLC
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Paquete MLC de referencia: https://huggingface.co/mlc-ai/gemma-4-E2B-it-q4f16_1-MLC
- Aplicación motis-mcp-app: https://github.com/Litote/motis-mcp-app
- WebLLM: https://github.com/mlc-ai/web-llm
