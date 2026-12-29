# zigzago-litote/LFM2.5-350M-motis-ONNX

## Resumen

LFM2.5-350M-motis-ONNX es un ajuste fino (fine-tuning) del modelo base LiquidAI/LFM2.5-350M, desarrollado por el usuario zigzago-litote. El modelo ha sido adaptado mediante adaptadores LoRA para funcionar como motor de chat del proyecto motis-mcp-app, una aplicación que conecta el navegador con un servidor MCP de transporte público basado en datos abiertos de Transitous. La especialización del modelo consiste en aprender a invocar las diez herramientas (tool calling) que expone la aplicación: `plan_journey`, `departures`, `search_places`, `explore_area`, `route_details`, `trip_details`, `reachability`, `rentals`, `data_sources` y `server_info`.

El modelo se distribuye en formato ONNX cuantizado a 4 bits (q4f16), listo para ejecutarse con Transformers.js sobre WebGPU directamente en el navegador. El repositorio ocupa 1,0 GB y está pensado para un despliegue ligero en el cliente, sin necesidad de infraestructura GPU en servidor.

Por su tamaño reducido (350M parámetros) y su especialización vertical en consultas de transporte público multilingües (francés, inglés, alemán, español, italiano, neerlandés y portugués), resulta relevante para desarrolladores que quieran integrar un asistente conversacional de movilidad en aplicaciones web sin depender de APIs externas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (LFM2.5, según modelo base) |
| Parámetros totales | 350M (según nombre y modelo base) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | q4f16 (4 bits, bloques de 32) en formato ONNX |
| Idiomas soportados | Francés, inglés, alemán, español, italiano, neerlandés y portugués (en los datos de entrenamiento) |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | ONNX (`model_q4f16.onnx`) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM2.5-350M, un transformer compacto de 350 millones de parámetros, y se ha afinado mediante adaptadores LoRA entrenados sobre el chat de motis-mcp-app. Los pesos cambiados por los adaptadores se fusionaron y se volvieron a cuantizar en 4 bits con bloques de 32, mientras que el resto de pesos proviene de la exportación ONNX de onnx-community/LFM2.5-350M-ONNX (`model_q4f16.onnx`).

Los datos de entrenamiento consisten en preguntas y llamadas a herramientas generadas al ejecutar las herramientas sobre el servidor MCP real: se reintentaron los lugares ambiguos y se copiaron los identificadores directamente de los resultados del servidor. Las respuestas finales fueron escritas por un modelo y se conservaron únicamente aquellas que superaban las comprobaciones del pipeline de evaluación (`web/eval/finetune`). Las plantillas de preguntas y llamadas a herramientas cubren siete idiomas: francés, inglés, alemán, español, italiano, neerlandés y portugués.

## Capacidades

- Generación de texto conversacional (chat multi-turno) en la ventana de contexto del modelo base.
- Tool calling y function calling restringido a las diez herramientas del proyecto motis-mcp-app: `plan_journey`, `departures`, `search_places`, `explore_area`, `route_details`, `trip_details`, `reachability`, `rentals`, `data_sources` y `server_info`.
- Planificación de trayectos, consulta de salidas, búsqueda de lugares, exploración de áreas, detalles de rutas y viajes, cálculo de accesibilidad y alquileres de transporte.
- Razonamiento de varios pasos orientado a agentes (copiar identificadores de resultados previos, reintentar búsquedas ambiguas).
- Capacidad multilingüe en francés, inglés, alemán, español, italiano, neerlandés y portugués.
- Ejecución en navegador mediante Transformers.js y WebGPU (`dtype: "q4f16"`).
- No se han documentado capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Asistente de movilidad urbana embebido en web: el modelo atiende consultas en lenguaje natural del usuario y traduce intenciones a llamadas a las herramientas del servidor MCP de Transitous para devolver itinerarios en tiempo real.
- Planificador de trayectos integrado en una aplicación de viajes: mediante `plan_journey` y `route_details`, puede resolver consultas de origen a destino con transbordos y horarios.
- Consulta de salidas y llegadas en tiempo real: gracias a `departures`, responde a preguntas del tipo «próximo tren desde X» en las siete lenguas entrenadas.
- Búsqueda y desambiguación de lugares: usando `search_places` y `explore_area`, el modelo identifica puntos de interés y reintenta búsquedas ambiguas antes de construir la consulta final.
- Atención al cliente multilingüe sin infraestructura GPU: la versión ONNX q4f16 se ejecuta en WebGPU del navegador, lo que evita servir el modelo desde un backend.
- Integración en agentes de terceros vía MCP: clientes externos pueden invocar el modelo como capa conversacional sobre el servidor motis-mcp-app para calcular rutas y accesibilidad (`reachability`).
- Demostración educativa de tool calling en el navegador: sirve como ejemplo reproductible de fine-tuning con LoRA sobre LFM2.5-350M exportado a ONNX con Transformers.js.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Almacenamiento: el repositorio ONNX ocupa 1,0 GB.
- VRAM estimada para inferencia: por el tamaño del modelo (350M parámetros) y la cuantización q4f16, el peso de los pesos ronda los 175-250 MB; memoria total de trabajo (KV cache, buffers de WebGPU) típicamente por debajo de 1 GB.
- GPU recomendadas: cualquier GPU con soporte WebGPU para ejecución en navegador; para ejecución local con ORT/ONNX Runtime, tarjetas con 2-4 GB de VRAM son suficientes.
- También puede ejecutarse en CPU (por ejemplo, con ONNX Runtime), a costa de menor latencia.
- Cabe en GPU de consumo: sí, en GPUs integradas modernas con WebGPU y en GPUs dedicadas como RTX 3060 o superiores.
- Opciones de despliegue: Transformers.js con WebGPU (`dtype: "q4f16"` en navegador) y ONNX Runtime en servidor; no se documentan pesos GGUF para llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Formato |
|---|---|---|---|---|---|
| LFM2.5-350M-motis-ONNX | 350M | No disponible | Tool calling de transporte público (Transitous) | LFM Open License v1.0 | ONNX (q4f16) |
| LiquidAI/LFM2.5-350M (base) | 350M | No disponible | Modelo generalista de texto | LFM Open License v1.0 | Safetensors |
| onnx-community/LFM2.5-350M-ONNX | 350M | No disponible | Modelo generalista de texto en ONNX | LFM Open License v1.0 | ONNX |

La comparativa se limita al ecosistema LFM2.5 porque la información disponible solo referencia el modelo base y su exportación ONNX. No se han facilitado datos de otros modelos comparables.

## Limitaciones y advertencias

- El fine-tuning está orientado específicamente a las diez herramientas del proyecto motis-mcp-app; fuera de ese dominio y de esas herramientas el rendimiento será inferior al del modelo base.
- Al ser un modelo de 350M parámetros, presenta mayor riesgo de alucinación en preguntas abiertas o de conocimiento general, especialmente en chats fuera del ámbito del transporte público.
- Longitud de contexto no documentada; no se garantiza el manejo de conversaciones largas ni de múltiples pasos muy complejos.
- El multilingüismo está limitado a los siete idiomas presentes en los datos de entrenamiento; otros idiomas no han sido validados.
- Licencia LFM Open License v1.0 (lfm1.0): es necesario revisar las condiciones de uso comercial del texto completo de la licencia antes de productos derivados; el autor indica que se mantiene la licencia original del modelo base.
- Al estar cuantizado a 4 bits, se espera cierta pérdida de precisión respecto al modelo base en formato original.
- No se han publicado benchmarks formales de evaluación que permitan medir la calidad de las llamadas a herramientas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zigzago-litote/LFM2.5-350M-motis-ONNX
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M
- Exportación ONNX de referencia: https://huggingface.co/onnx-community/LFM2.5-350M-ONNX
- Aplicación motis-mcp-app: https://github.com/Litote/motis-mcp-app
- Datos abiertos Transitous: https://transitous.org
- Transformers.js: https://huggingface.co/docs/transformers.js
