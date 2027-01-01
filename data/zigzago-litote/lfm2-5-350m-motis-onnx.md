# zigzago-litote/LFM2.5-350M-motis-ONNX

## Resumen

`motis-lfm350m-tools10` es un ajuste fino por LoRA de LFM2.5-350M, el modelo pequeño de LiquidAI, especializado en el chat de la aplicación `motis-mcp-app` y exportado en ONNX para ejecutarse con Transformers.js sobre WebGPU. Su propósito es que un navegador llame a un servidor MCP de transporte público global (datos abiertos de Transitous) mediante diez herramientas concretas: `plan_journey`, `departures`, `search_places`, `explore_area`, `route_details`, `trip_details`, `reachability`, `rentals`, `data_sources` y `server_info`.

El modelo resuelve el problema de seleccionar y parametrizar correctamente llamadas a herramientas (tool calling) en un asistente conversacional de movilidad, manteniendo el modelo lo bastante pequeño (350M parámetros, cuantizado en 4 bits f16) como para ejecutarse del lado del cliente en un navegador. El autor publica los pesos modificados fusionando los adaptadores LoRA sobre el export ONNX de `onnx-community/LFM2.5-350M-ONNX` y recuantizando con el mismo esquema original.

La relevancia radica en que demuestra un flujo de extremo a extremo (fine-tuning → exportacu antización ONNX → Transformers.js WebGPU) para agentes con llamada a herramientas ejecutándose íntegramente en el navegador, sin backend de inferencia. El repositorio ocupa 1,3 GB y se publica bajo la LFM Open License v1.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LFM2 (Liquid Foundation Model 2), transformer; export ONNX para Transformers.js |
| Parámetros totales | 350M (según base_model LFM2.5-350M) |
| Parámetros activos | no disponible (no es MoE según la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | ONNX cuantizado en 4 bits (bloques de 32), variante `model_q4f16.onnx` con `dtype: "q4f16"` |
| Idiomas soportados | no disponible como campo del repo; el entrenamiento usó plantillas en francés, inglés, alemán, español, italiano, neerlandés y portugués |
| Licencia | LFM Open License v1.0 (`lfm1.0`, `license: other`, `license_name: lfm1.0`) |
| Formato de pesos | ONNX (Transformers.js) |

## Arquitectura y entrenamiento

El modelo deriva de `LiquidAI/LFM2.5-350M` y del export `onnx-community/LFM2.5-350M-ONNX` (`onnx/model_q4f16.onnx`). Se ajustaron adaptadores LoRA para el chat de `motis-mcp-app`, y tras fusionar los adaptadores se recuantizaron los pesos afectados con el mismo esquema de 4 bits en bloques de 32, conservando el resto del export original.

Los datos de entrenamiento se generaron a partir de plantillas de preguntas y llamadas a herramientas en siete idiomas (francés, inglés, alemán, español, italiano, neerlandés y portugués), ejecutadas contra el servidor MCP real: ante lugares ambiguos se reintentaba y los identificadores se copiaban directamente de los resultados. Las respuestas finales fueron redactadas por un modelo y se conservaron solo cuando superaban las comprobaciones automáticas de la aplicación (`web/eval/finetune`). El prompt emplea la plantilla de chat del modelo con un system prompt idéntico para todas las preguntas (`web/src/agent.ts`), lo que permite calcular el estado del prompt una única vez. El conjunto de herramientas se describe con las descripciones cortas del perfil de navegador de la aplicación (`web/eval/lite.ts`). No se proporcionan detalles sobre número de tokens de entrenamiento, composición exacta del dataset ni uso de RLHF/DPO.

## Capacidades

- Generación de texto conversacional orientada a un asistente de transporte público.
- Tool calling / function calling sobre diez herramientas del servidor MCP de motis: `plan_journey`, `departures`, `search_places`, `explore_area`, `route_details`, `trip_details`, `reachability`, `rentals`, `data_sources` y `server_info`.
- Manejo de flujos de múltiples pasos: reintento de búsquedas ambiguas de lugares y propagación de identificadores devueltos por el servidor.
- Redacción de respuestas finales a partir de los resultados de las herramientas superando comprobaciones automáticas.
- Ejecución en navegador mediante Transformers.js y WebGPU.
- Soporte multilingüe limitado al entrenamiento recibido: plantillas en francés, inglés, alemán, español, italiano, neerlandés y portugués; no hay una lista oficial de idiomas en el repo.

## Casos de uso

- Asistente de transporte público en navegador: embebido en una aplicación web con Transformers.js y WebGPU, el modelo interpreta la consulta del usuario y emite la llamada a `plan_journey` o `departures` contra el servidor MCP de motis, sin necesidad de servidor de inferencia.
- Desambiguación de lugares: ante topónimos ambiguos en la consulta, el modelo encadena `search_places` y reenvía el identificador correcto a la herramienta de planificación, aprovechando el entrenamiento basado en reintentos con el servidor real.
- Consulta de salidas y llegadas en tiempo real: el modelo llama a `departures` y resume las próximas salidas de una parada seleccionada por el usuario, combinando resultados estructurados con texto generado.
- Exploración de áreas: con `explore_area` y `reachability`, el modelo puede responder preguntas del tipo «qué puedo alcanzar en X minutos» desde un punto dado, usando las descripciones cortas de herramientas definidas en el perfil de navegador.
- Información de alquiler de bicicletas o vehículos compartidos: integración de la herramienta `rentals` para consultar disponibilidad y ubicaciones cercanas en la conversación.
- Diagnóstico y transparencia de fuentes: las herramientas `data_sources` y `server_info` permiten que el asistente informe al usuario del origen de los datos o del estado del servidor MCP cuando la consulta lo requiera.
- Ejecución de demostración y evaluación de agentes en el cliente: útil como base para prototipar agentes de tool calling en navegador con un modelo de 350M y sin tráfico a servicios de inferencia externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el modelo se ejecuta en formato ONNX cuantizado de 4 bits en bloques de 32 (`q4f16`); el repositorio ocupa 1,3 GB en total, pero el tamaño del único archivo `model_q4f16.onnx` no se detalla en la información disponible.
- GPU recomendadas: no se indican; el modelo está diseñado para WebGPU en navegador, por lo que una GPU con soporte WebGPU funcional es suficiente.
- Compatibilidad con GPU de consumo: probable en tarjetas gráficas de consumo con WebGPU por el tamaño reducido del modelo (350M en 4 bits), aunque no se especifican modelos concretos.
- Opciones de despliegue: Transformers.js con WebGPU (propósito principal del repositorio); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI para esta variante ONNX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tool calling | Licencia | Formato |
|---|---|---|---|---|---|
| zigzago-litote/LFM2.5-350M-motis-ONNX | 350M | no disponible | Enfocado a 10 herramientas de motis | LFM Open License v1.0 | ONNX (Transformers.js) |
| LiquidAI/LFM2.5-350M | 350M | no disponible | Genérico | LFM Open License v1.0 | Safetensors y ONNX (según el export de referencia) |
| onnx-community/LFM2.5-350M-ONNX | 350M | no disponible | Genérico | LFM Open License v1.0 | ONNX |

La información proporcionada no incluye datos de rendimiento comparativo; la única diferencia documentada entre este modelo y sus predecesores es el ajuste LoRA para las herramientas específicas de motis-mcp-app.

## Limitaciones y advertencias

- Modelo especializado: está ajustado exclusivamente para las diez herramientas de motis-mcp-app y las preguntas de transporte público de su dominio; fuera de ese entorno su comportamiento no está documentado.
- Sesgo y cobertura geográfica: depende de los datos abiertos de Transitous y de las plantillas de entrenamiento en siete idiomas; la cobertura real de países y los sesgos del dataset no se detallan en la información.
- Riesgo de alucinación: las respuestas finales fueron generadas por un modelo y filtradas por comprobaciones automáticas, pero no se documenta ningún estudio sobre falsos positivos ni tasas de alucinación en producción.
- Licencia: LFM Open License v1.0 (`license: other`); deben revisarse las condiciones del archivo LICENSE del repositorio antes de uso comercial, ya que no se describe su contenido en la información.
- Idiomas no oficiales: aunque el entrenamiento usó siete idiomas, el campo de idiomas del repositorio no está disponible; su rendimiento en otros idiomas distintos de los entrenados no está garantizado.
- Longitud de contexto y parámetros de decodificación no documentados: no se proporcionan valores, lo que impide estimar límites de conversación o su calidad en diálogos largos.
- Ejecución en navegador dependiente de WebGPU: usuarios con navegadores o hardware sin WebGPU pueden experimentar incompatibilidades o recurrir a fallbacks más lentos no descritos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zigzago-litote/LFM2.5-350M-motis-ONNX
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M
- Export ONNX de referencia: https://huggingface.co/onnx-community/LFM2.5-350M-ONNX
- Repositorio de la aplicación motis-mcp-app: https://github.com/Litote/motis-mcp-app
- Documentación de Transformers.js: https://huggingface.co/docs/transformers.js
- Datos abiertos de transporte público de Transitous: https://transitous.org
