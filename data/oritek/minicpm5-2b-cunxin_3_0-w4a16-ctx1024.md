# oritek/MiniCPM5-2B-Cunxin_3_0-W4A16-CTX1024

## Resumen

MiniCPM5-2B-Cunxin_3_0-W4A16-CTX1024 es una conversión del modelo base openbmb/MiniCPM5-2B realizada por el usuario oritek mediante la herramienta Cunxin 3.0. No se trata de un modelo entrenado desde cero, sino de un artefacto de despliegue (OfflineModel) cuantizado con esquema W4A16 (pesos en 4 bits, activaciones en 16 bits) y con la longitud de contexto recortada a 1024 tokens. El resultado está pensado para ejecutarse en hardware con aceleradores NPU compatibles con la cadena de herramientas Cunxin 3.0, no para inferencia convencional en GPU.

El interés de esta ficha es doble: por un lado documenta un caso típico de empaquetado de un LLM pequeño para edge/NPU; por otro, sirve de advertencia sobre las limitaciones que introduce la cuantización y el recorte de contexto respecto al modelo original. El repositorio ocupa 3,5 GB y no registra descargas ni interacciones en el momento de la consulta.

La licencia declarada es Apache 2.0, heredada del modelo base, y los idiomas soportados según la model card son chino (zh) e inglés (en). No se publican resultados de benchmarks ni detalles sobre el proceso de calibración de la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de openbmb/MiniCPM5-2B; detalles no disponibles en la informacion proporcionada) |
| Parametros totales | 2B (aproximado, segun nombre del modelo base) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 1024 tokens (recortada respecto al modelo base) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits) |
| Idiomas soportados | zh, en |
| Licencia | Apache 2.0 |
| Formato de pesos | OfflineModel Cunxin 3.0 (no safetensors ni GGUF estandar) |

## Arquitectura y entrenamiento

El artefacto no incluye información sobre la arquitectura interna del modelo base MiniCPM5-2B más allá de su naturaleza transformer y su tamaño de 2B parámetros. La model card sólo describe el proceso de conversión: se parte de los pesos safetensors del modelo original (model.safetensors.index.json, config.json, tokenizer.json) y se aplican las herramientas de Cunxin 3.0 (`omg`) para generar un OfflineModel con cuantización W4A16 y contexto fijado a 1024 tokens.

No se documentan datos de entrenamiento, número de tokens, composición del dataset, ni si el modelo base pasó por RLHF o DPO. Tampoco se detalla el algoritmo de cuantización (por ejemplo, GPTQ, AWQ o una calibración propia de Cunxin), el conjunto de calibración empleado ni las métricas de degradación respecto al modelo en precisión completa. Cualquier afirmación sobre calidad tras la cuantización sería especulativa.

## Capacidades

- Generación de texto en chino e inglés, heredada del modelo base MiniCPM5-2B.
- Conversación de un solo turno mediante el modo prompt de `openai_server`.
- Servicio HTTP compatible con la API de chat completions de OpenAI en modo server, lo que permite conectar clientes externos (se recomienda ChatBox en la documentación).
- Ejecución en plataformas de chips soportadas por Cunxin 3.0 (NPU), no en GPU convencional.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito.
- El contexto efectivo de 1024 tokens limita el multi-turno y el razonamiento de cadena larga.

## Casos de uso

- Asistente conversacional embebido en dispositivos edge: el modelo puede atender preguntas sencillas de un solo turno en una NPU compatible con Cunxin 3.0, con un footprint reducido gracias a la cuantización W4A16.
- Servicio local de chat completions en placa: mediante `openai_server --host 0.0.0.0 --port 8000` se expone un endpoint compatible con OpenAI al que puede conectarse un cliente de escritorio como ChatBox, útil para demos o entornos aislados.
- Pruebas de integración de la cadena Cunxin 3.0: sirve como artefacto de referencia para validar drivers, versiones de toolchain y flujos de conversión `omg` antes de desplegar modelos mayores.
- Generación de texto corto en chino o inglés: resúmenes de una o dos frases, respuestas a FAQ o clasificación simple, siempre que la entrada quepa en 1024 tokens.
- Prototipado de asistentes de voz o interfaz en dispositivos con NPU: al poder levantarse un servidor HTTP local, se puede integrar con un front-end de reconocimiento de voz y síntesis en el mismo dispositivo.
- Evaluación comparativa de cuantizaciones: útil para medir la pérdida de calidad de W4A16 frente al modelo base en tareas concretas, siempre que se disponga del modelo original como referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni comparaciones de perplejidad antes y después de la cuantización. Tampoco se documentan latencia ni throughput en las plataformas NPU soportadas.

## Requisitos de hardware

- El artefacto está diseñado para plataformas de chips NPU compatibles con Cunxin 3.0, no para GPU NVIDIA o AMD convencionales.
- El repositorio ocupa 3,5 GB, coherente con pesos de 2B parámetros en 4 bits más metadatos y tokenizer.
- No se especifican modelos de NPU concretos ni versiones mínimas de driver; la model card remite a `npu_toolchain_doc` para el listado de plataformas.
- No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI; el runtime previsto es `openai_server` de la propia cadena Cunxin.
- VRAM estimada para GPU: no aplica en el formato entregado. Si se quisiera ejecutar el modelo base en GPU, un modelo de 2B en fp16 requeriría del orden de 4-5 GB de VRAM, pero esa estimación corresponde al modelo original, no a este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Observaciones |
|---|---|---|---|---|---|
| oritek/MiniCPM5-2B-Cunxin_3_0-W4A16-CTX1024 | ~2B | 1024 | OfflineModel Cunxin 3.0 (W4A16) | Apache 2.0 | Orientado a NPU; sin benchmarks publicados |
| openbmb/MiniCPM5-2B | ~2B | no disponible en la informacion proporcionada | safetensors | Apache 2.0 (segun herencia) | Modelo base original; contexto completo |
| Otros LLM de ~2B (p. ej. Qwen2.5-1.5B, Gemma-2-2B) | 1,5-2B | 32K-8K tipicamente | safetensors, GGUF | Apache 2.0 / Gemma license | Ejecutables en GPU consumer; ecosistema amplio |

La comparación con alternativas de la misma categoría es limitada porque este artefacto no es un modelo entrenado de forma independiente, sino una conversión para NPU. La comparación relevante es contra el propio modelo base, cuyo contexto y rendimiento en precisión completa no se detallan en la información disponible.

## Limitaciones y advertencias

- Contexto reducido a 1024 tokens: insuficiente para documentos largos, conversaciones multi-turno extensas o razonamiento de cadena larga.
- Cuantización W4A16 sin métricas de degradación publicadas: se desconoce la pérdida de calidad respecto al modelo base.
- Dependencia de la cadena Cunxin 3.0 y de drivers específicos: la model card advierte que si el driver no es la última versión debe descargarse la rama de release correspondiente.
- Formato propietario (OfflineModel) no compatible con runtimes estándar como vLLM, llama.cpp u Ollama.
- Idiomas limitados a chino e inglés; no se declara soporte de castellano.
- Riesgo de alucinación inherente a un modelo de 2B, no cuantificado en la información disponible.
- Sesgos: no documentados; se heredan los del modelo base, que tampoco los detalla.
- Uso comercial permitido por Apache 2.0, pero conviene verificar la licencia y condiciones del modelo base openbmb/MiniCPM5-2B antes de desplegar en producción.
- Repositorio sin descargas ni likes y con autor no verificado (oritek): no hay evidencia de comunidad que valide la conversión.

## Enlaces

- Hugging Face: https://huggingface.co/oritek/MiniCPM5-2B-Cunxin_3_0-W4A16-CTX1024
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Documentación de la cadena de herramientas NPU (`npu_toolchain_doc`): no disponible como enlace en la información proporcionada
- Paper, blog o repositorio de Cunxin 3.0: no disponibles en la información proporcionada
