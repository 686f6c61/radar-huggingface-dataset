# ZenoDivergent/zeno-divergent-v111

## Resumen

Zeno v1.11 es una red neuronal de 15,9 millones de parámetros desarrollada por ZenoDivergent que no genera pronósticos propios, sino que evalúa y corrige los pronósticos de terceros. Recibe paneles de hasta 11 predictores (modelos, expertos, crowds o agentes de IA) junto con sus rangos declarados, señales de contexto y hasta 128 tokens del texto de la pregunta, y devuelve tres salidas: un pronóstico corregido, una alerta de fallo confiado y una puntuación de sorpresa respecto a una referencia nombrada.

El modelo se posiciona como un "modelo de modelos": aprende patrones de ruptura de expectativas (sobreconfianza, dispersión del panel, historial) en lugar de la física o la dinámica subyacente del dominio. Un único núcleo compartido cubre 19 campos distintos, desde meteorología y demanda energética hasta criptomonedas y salud pública, sin copias por dominio. La versión 1.11 añade exportación a safetensors y ONNX y una evaluación en campo nunca visto (hospitalizaciones COVID).

Es relevante para desarrolladores que construyen pipelines de forecasting o sistemas de agentes que necesitan calibración y auditoría de probabilidades. Su tamaño reducido (0,2 GB de repo) permite despliegue en CPU y entornos con recursos limitados, y expone un servidor MCP público para auditar pronósticos de forma programática.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal feed-forward con núcleo compartido (no se especifica la topología interna exacta); procesa paneles de predictores y texto de pregunta |
| Parámetros totales | 15.928.714 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens de texto de pregunta, más hasta 11 predictores por caso y 7 señales de contexto |
| Tipos de cuantización | No disponible (se distribuyen pesos en precisión completa: PyTorch, safetensors y ONNX) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`weights.pt`), safetensors (`model.safetensors`, bit-idéntico) y ONNX (`model.onnx`) |

## Arquitectura y entrenamiento

La arquitectura se describe como un núcleo compartido de 15,9 millones de parámetros que ingiere un panel de hasta 11 predictores con sus rangos declarados, 7 señales de contexto (campo, horizonte, temporalidad) y 128 tokens de texto de la pregunta. Cada caso se centra y escala sobre el propio panel, lo que permite que la misma red maneje grados, megavatios y probabilidades sin normalización externa por dominio. El modelo produce tres cabeceras de salida: pronóstico corregido, alerta de fallo confiado y puntuación de sorpresa.

El entrenamiento cubre 19 campos y, según la model card, es exactamente reproducible: un control reentrenado coincidió bit a bit con los pesos publicados. No se detallan el número de tokens de entrenamiento ni la composición exacta del dataset, ni si se aplicaron RLHF o DPO (no aplica en un modelo de regresión tabular). La model card menciona que el límite de escala de resultados afecta a 1.653 de 185.168 resultados (menos del 1%) y que los casos con un solo predictor eran el punto débil, lo que motivó cambios en la versión sucesora. La evaluación en campo no visto (COVID) sirve como validación de transferencia.

## Capacidades

- Corrección de pronósticos: recibe un panel de predictores y devuelve un pronóstico corregido con mejora medida sobre la referencia.
- Detección de fallo confiado: emite una alerta cuando el panel tiene alta probabilidad de estar equivocado con exceso de confianza.
- Puntuación de sorpresa: cuantifica la desviación respecto a una referencia nombrada.
- Procesamiento de texto de la pregunta: incorpora hasta 128 tokens del enunciado; según la model card, ocultar el texto empeora el error 1,31 veces en 1.623 preguntas no vistas.
- Transferencia entre dominios: un único núcleo para 19 campos, sin copias por dominio.
- Integración con agentes: servidor MCP público en `https://zenodivergent.dev/mcp` para auditar cualquier pronóstico.
- Forecasting de series temporales y regresión tabular (pipeline declarado: `tabular-regression`).
- Exportación a ONNX con diferencia máxima de 6,0e-08 frente a PyTorch.
- No se documentan capacidades de visión, audio, generación de texto libre ni tool calling genérico más allá del endpoint MCP.

## Casos de uso

- Auditoría de pronósticos de agentes de IA: un agente que responde "¿ocurrirá X antes de Y?" con una probabilidad puede enviar su respuesta al endpoint MCP y recibir una puntuación de calibración y una alerta si el panel es propenso a fallo confiado.
- Corrección de ensembles meteorológicos: con 6.542 casos evaluados y una mejora del +15% sobre la referencia, se puede integrar en pipelines que combinan salidas de modelos numéricos para producir un pronóstico corregido.
- Previsión de demanda energética: con 1.271 casos y +16% de mejora, útil para operadores que combinan pronósticos de varios proveedores y necesitan una estimación calibrada con intervalos.
- Forecasting de precios de criptomonedas: con 428 casos y +25% de mejora, aplicable a mesas de análisis que agregan señales de múltiples modelos y quieren detectar sobreconfianza.
- Salud pública y epidemiología: la transferencia a hospitalizaciones COVID (+17% en 5.726 casos sin entrenamiento previo) permite usar el modelo en dominios nuevos donde no hay datos históricos propios.
- Agregación de juicios de expertos o crowds: cuando varios analistas emiten probabilidades con rangos, el modelo corrige el consenso y señala cuándo la dispersión del panel es engañosa.
- Investigación sobre calibración: el modelo sirve como banco de pruebas reproducible (entrenamiento bit a bit reproducible) para estudiar cómo se rompen las expectativas en distintos campos.

## Benchmarks y rendimiento

Resultados en datos retenidos. Skill = mejora sobre el pronóstico de referencia (mayor es mejor); rangos al 99,17% (Bonferroni sobre 6 campos).

| Campo | Skill | Rango | Casos |
|---|---|---|---|
| Precios de criptomonedas | +25% | +8% a +34% | 428 |
| Demanda energética | +16% | +13% a +18% | 1.271 |
| Meteorología (ensembles) | +15% | +12% a +17% | 6.542 |
| Meteorología (historial) | +9% | +6% a +15% | 286 |
| Hospitalizaciones COVID (nunca entrenado) | +17% | +9% a +23% | 5.726 |

Limitaciones de alcance declaradas por el autor: pérdidas medidas en estado del mar y meteorología de una sola pasada; viento y miembros individuales de ensemble fueron peores en una muestra de 40 días. El MCP reporta estos campos como no soportados en lugar de adivinar. No se publican resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque el modelo no es un LLM.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (15,9 M de parámetros, ~64 MB en fp32); cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; no requiere A100 ni H100. Funciona en CPU sin problema.
- Cabe en GPU consumer: sí, en cualquier modelo (RTX 3060, RTX 4090, integradas con suficiente memoria compartida).
- Opciones de despliegue: PyTorch nativo, ONNX Runtime (recomendado para producción por su portabilidad), safetensors; el servicio MCP público evita despliegue propio.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera latencia de milisegundos en CPU y sub-milisegundo en GPU, pero no se confirma.

## Comparativa con modelos similares

No se dispone de modelos directamente comparables en la información proporcionada: Zeno no es un LLM ni un modelo de forecasting convencional, sino un meta-modelo de calibración de pronósticos. Como referencia de categoría:

| Modelo | Parámetros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Zeno v1.11 | 15,9 M | 128 tokens de pregunta + panel de 11 predictores | Corrección y auditoría de pronósticos de terceros | Apache 2.0 |
| Zeno v1.06 (versión anterior del mismo autor) | No disponible | No disponible | Un núcleo, 13 campos, solo PyTorch | Apache 2.0 |
| Modelos de forecasting estándar (p. ej. familias de series temporales) | Variable | Variable | Generan su propio pronóstico | Variable |

No se han identificado en la información disponible alternativas de terceros con la misma función de meta-evaluación de pronósticos.

## Limitaciones y advertencias

- No es un LLM: no genera texto libre, no responde preguntas directamente ni soporta tool calling genérico; su función es acotada a la auditoría y corrección de pronósticos.
- Campos no soportados: estado del mar, meteorología de una sola pasada, viento y miembros individuales de ensemble dieron resultados peores; el MCP los marca como no soportados.
- Casos con un solo predictor: punto débil reconocido; la escala colapsa sin panel, lo que motivó cambios en la versión sucesora.
- Rangos faltantes: paneles de mar, energía e historial rara vez declaran incertidumbre, lo que degrada la calidad de la corrección.
- Dependencia del texto de la pregunta: ocultar el enunciado empeora el error 1,31 veces, por lo que la calidad del texto de entrada es crítica.
- Idiomas soportados no disponibles: no se documenta el rendimiento multilingüe del procesamiento de texto.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero el modelo puede emitir correcciones erróneas si el panel de entrada es atípico o está mal formado.
- Licencia Apache 2.0: permite uso comercial, pero el servicio MCP alojado en zenodivergent.dev tiene sus propias condiciones de uso no detalladas.
- Madurez: 105 descargas y 0 likes en el momento de la consulta; ecosistema pequeño y poca validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/ZenoDivergent/zeno-divergent-v111
- Sitio del proyecto: https://zenodivergent.dev
- Servidor MCP: https://zenodivergent.dev/mcp
- Endpoint de auditoría: https://zenodivergent.dev/mcp/audit
- Demo en Spaces: https://huggingface.co/spaces/mbarbosa1/zeno-v111
- Cita: Zeno v1.11: a model of models for forecast reliability, Zeno Divergent, 2026
