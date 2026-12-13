# zigzago-litote/LFM2.5-350M-motis-ONNX

## Resumen

El modelo `zigzago-litote/LFM2.5-350M-motis-ONNX` es un ajuste fino de LFM2.5-350M, el modelo compacto de LiquidAI, adaptado por el usuario zigzago-litote para funcionar como agente conversacional de transporte público dentro de la aplicación motis-mcp-app. El modelo base es un transformer de 350 millones de parámetros, y este derivado incorpora adaptadores LoRA entrenados específicamente para invocar las diez herramientas del servidor MCP de la aplicación, que consulta datos abiertos de Transitous para planificar trayectos, buscar paradas y explorar áreas a nivel mundial.

La relevancia de esta ficha radica en que ejemplifica un patrón de despliegue muy concreto: un modelo pequeño cuantizado a 4 bits y exportado a ONNX para ejecutarse en el navegador mediante Transformers.js sobre WebGPU, con una latencia de primera llamada de herramienta de aproximadamente 0,3 segundos en un Apple M4. El modelo está entrenado con preguntas y llamadas a herramientas generadas a partir de plantillas en siete idiomas (francés, inglés, alemán, español, italiano, neerlandés y portugués) y validadas contra el servidor MCP real.

Se trata, por tanto, de un artefacto de nicho orientado a un caso de uso muy delimitado: la conversación con herramientas de transporte público. No es un modelo de propósito general y su valor está en la integración concreta con motis-mcp-app y en su formato ONNX listo para el navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (LFM2.5, base de LiquidAI); ajuste fino con LoRA fusionado |
| Parametros totales | 350 millones (modelo base LFM2.5-350M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ONNX q4f16 (4 bits, bloques de 32); pesos originales del export de onnx-community |
| Idiomas soportados | Entrenado con plantillas en frances, ingles, aleman, espanol, italiano, neerlandes y portugues; lista oficial de idiomas no disponible |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | ONNX (`onnx/model_q4f16.onnx`), para Transformers.js |

## Arquitectura y entrenamiento

El modelo parte de `LiquidAI/LFM2.5-350M`, un transformer de 350 millones de parámetros, y se construye a partir del export ONNX de `onnx-community/LFM2.5-350M-ONNX`, concretamente el archivo `onnx/model_q4f16.onnx`. Sobre ese export se aplicaron adaptadores LoRA entrenados para el chat de motis-mcp-app; posteriormente los adaptadores se fusionaron en los pesos y estos se volvieron a cuantizar con el mismo esquema (4 bits, bloques de 32), mientras que el resto de pesos se mantuvieron tal como venían del export original.

Los datos de entrenamiento consisten en preguntas y llamadas a herramientas generadas a partir de plantillas en siete idiomas, ejecutadas contra el servidor MCP real (con reintentos en lugares ambiguos y copia de identificadores desde los resultados), y respuestas finales redactadas por un modelo que se conservaron solo cuando pasaban las comprobaciones del pipeline de evaluación de la aplicación. El prompt utilizado es la plantilla de chat del modelo, con un system prompt idéntico para cada pregunta, lo que permite cachear el prefijo del prompt y reducir la latencia. Las herramientas cubiertas son `plan_journey`, `departures`, `search_places`, `explore_area`, `route_details`, `trip_details`, `reachability`, `rentals`, `data_sources` y `server_info`, con las descripciones cortas del perfil de navegador de la aplicación.

## Capacidades

- Generación de texto conversacional orientada a un dominio acotado (transporte público).
- Llamada a herramientas (tool calling) sobre las diez funciones del servidor MCP de motis-mcp-app.
- Razonamiento multi-paso dentro del flujo de agente de la aplicación (selección de herramienta, ejecución y redacción de respuesta).
- Capacidad multilingüe limitada a los siete idiomas usados en el entrenamiento.
- Ejecución en navegador mediante Transformers.js sobre WebGPU.
- No se ha documentado soporte de visión, audio ni modo de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso

- Asistente de planificación de trayectos en navegador: el modelo interpreta la consulta del usuario y llama a `plan_journey` para obtener rutas desde los datos de Transitous, con la ventaja de ejecutarse íntegramente en el cliente sin backend de inferencia.
- Consulta de salidas en tiempo real: mediante `departures`, el agente responde a preguntas del tipo "¿cuándo sale el próximo tren?" para una parada concreta, aprovechando la latencia baja de la primera llamada (unos 0,3 s en Apple M4).
- Búsqueda y desambiguación de lugares: `search_places` permite resolver nombres de estaciones o direcciones ambiguas antes de planificar, un paso crítico en un dominio con topónimos repetidos entre países.
- Exploración de áreas y puntos de interés: `explore_area` y `search_places` combinados permiten responder a preguntas sobre qué hay cerca de una ubicación o qué paradas cubren una zona.
- Detalle de rutas y viajes: `route_details` y `trip_details` sirven para ampliar información sobre una línea o un trayecto concreto tras la planificación inicial.
- Análisis de accesibilidad y cobertura: `reachability` permite estimar qué destinos son alcanzables desde un punto en un tiempo dado, útil para aplicaciones de movilidad urbana.
- Consulta de alquiler de bicicletas o vehículos: `rentals` cubre la información de sistemas de alquiler integrados en los datos de Transitous.
- Transparencia sobre las fuentes: `data_sources` y `server_info` permiten al agente explicar de dónde provienen los datos o el estado del servidor, algo relevante en producción para la confianza del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo indica que se evaluaron aproximadamente 25 de los 30 escenarios de la aplicación (`web/eval`) y que la primera llamada a herramienta tarda alrededor de 0,3 s en un Apple M4 con el prefijo del prompt en caché.

## Requisitos de hardware

- El modelo se distribuye en ONNX q4f16 y está pensado para ejecutarse en el navegador con Transformers.js sobre WebGPU; el tamaño del repositorio es de 0,8 GB.
- VRAM estimada: no disponible de forma explícita; por el tamaño del artefacto (0,8 GB) y la cuantización a 4 bits, el modelo es apto para GPUs integradas y consumer.
- GPU recomendadas: no hay una lista oficial; el único dato de rendimiento publicado corresponde a un Apple M4 (GPU integrada de Apple Silicon).
- Cabe en GPUs consumer: sí, por tamaño y cuantización, aunque no se especifican modelos concretos.
- Opciones de despliegue: Transformers.js con WebGPU (configuración `dtype: "q4f16"`); no se documentan otros runners como vLLM, llama.cpp, Ollama o TGI para este artefacto.
- Latencia: aproximadamente 0,3 s para la primera llamada a herramienta en Apple M4 con el prefijo del prompt en caché. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| zigzago-litote/LFM2.5-350M-motis-ONNX | 350 M | No disponible | ONNX q4f16 | LFM Open License v1.0 | Ajuste fino para herramientas de transporte público, navegador |
| LiquidAI/LFM2.5-350M (base) | 350 M | No disponible | Safetensors / ONNX | LFM Open License v1.0 | Modelo generalista compacto |
| onnx-community/LFM2.5-350M-ONNX | 350 M | No disponible | ONNX | LFM Open License v1.0 | Export ONNX del modelo base |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de este ajuste fino con alternativas de la misma categoría.

## Limitaciones y advertencias

- El ajuste fino está especializado en las diez herramientas de motis-mcp-app; fuera de ese flujo es probable que el rendimiento caiga respecto al modelo base.
- El entrenamiento se basa en plantillas y respuestas generadas por un modelo, filtradas por comprobaciones automáticas, lo que puede introducir sesgos de estilo y cobertura limitada de casos reales no representados en las plantillas.
- Riesgo de alucinación en identificadores de lugares o paradas: aunque el pipeline copia identificadores desde los resultados del servidor, no se documenta una garantía formal.
- Idiomas: solo se ha entrenado con siete lenguas; el resto no está cubierto de forma fiable.
- Licencia LFM Open License v1.0: es necesario revisar sus términos para uso comercial, ya que no es una licencia permisiva estándar (OSI).
- El modelo depende del servidor MCP y de los datos de Transitous; la calidad de las respuestas está acotada por la disponibilidad y exactitud de esas fuentes.
- No se documentan resultados de benchmarks ni evaluaciones independientes, por lo que las afirmaciones de calidad se limitan a los escenarios internos de la aplicación.
- El artefacto está pensado para Transformers.js en navegador; su uso en otros entornos de inferencia no está validado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zigzago-litote/LFM2.5-350M-motis-ONNX
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M
- Export ONNX de referencia: https://huggingface.co/onnx-community/LFM2.5-350M-ONNX
- Documentación de Transformers.js: https://huggingface.co/docs/transformers.js
- Aplicación motis-mcp-app: https://github.com/Litote/motis-mcp-app
- Datos abiertos de Transitous: https://transitous.org
