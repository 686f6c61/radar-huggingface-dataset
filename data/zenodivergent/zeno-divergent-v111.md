# ZenoDivergent/zeno-divergent-v111

## Resumen

Zeno v1.11, publicado por ZenoDivergent, es una red neuronal de 15,9 millones de parametros disenada para auditar y corregir pronosticos ajenos en lugar de generar pronosticos propios. El modelo recibe un panel de hasta 11 pronosticadores (modelos, expertos, multitudes o agentes de IA) junto con sus rangos declarados, siete senales de contexto y hasta 128 tokens de texto de la pregunta, y devuelve un pronostico corregido solo en los campos donde la correccion esta respaldada por evidencia, manteniendo la referencia original en el resto.

La propuesta tecnica es un "modelo de modelos": no necesita la fisica subyacente ni datos de mercado, sino que aprende patrones de sobreconfianza, dispersion y desacuerdo a partir de los propios pronosticos. Una unica red cubre 19 campos (clima, energia, criptomonedas, salud, etc.) sin copias por dominio, y se distribuye en PyTorch, safetensors y ONNX con licencia Apache 2.0.

Su relevancia actual reside en el despliegue como servicio MCP (Model Context Protocol) en `https://zenodivergent.dev/mcp`, que permite a cualquier agente con navegacion auditar una probabilidad declarada sobre un evento futuro. El propio autor advierte que la senal de "fallo conjunto" del panel no esta medida todavia y que el modelo es una vista previa de investigacion, no una senal de trading.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal compartida (tipo transformer/MLP no detallado en la model card) con nucleo de 15,9 M de parametros |
| Parametros totales | 15.928.714 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 128 tokens de texto de pregunta, mas panel de hasta 11 pronosticadores y 7 senales de contexto |
| Tipos de cuantizacion | No disponible (pesos en FP32/estandar; no se documentan variantes cuantizadas) |
| Idiomas soportados | No disponible (el texto de pregunta se procesa en 128 tokens; no se especifican idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`weights.pt`), safetensors (`model.safetensors`, identico bit a bit), ONNX (`model.onnx`, diferencia maxima 6,0e-08 frente a PyTorch) |

## Arquitectura y entrenamiento

La model card describe un nucleo compartido de 15,9 millones de parametros que procesa casos normalizados: cada caso se centra y escala sobre el propio panel, de modo que la misma red maneja grados, megavatios y probabilidades sin cambios. La entrada combina hasta 11 pronosticadores con sus rangos declarados, siete senales de contexto (campo, horizonte, temporalidad) y 128 tokens de texto de la pregunta. La salida incluye pronostico corregido, decision de mantener la referencia y evidencia por campo. No se detalla en la informacion disponible si el nucleo es un transformer puro, un MLP o una arquitectura hibrida, ni el numero de capas o dimensiones internas.

El entrenamiento cubre 19 campos y, segun el autor, es exactamente reproducible: un control reentrenado coincidio bit a bit con los pesos publicados. Se menciona un limite de escala de resultados que afecta a 1.653 de 185.168 resultados (<1%) y que los casos con un solo pronosticador eran el punto debil (anadirlos elevo los resultados truncados de 1.653 a 22.287). No se especifica el numero total de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. La version v1.11 amplia de 13 a 19 campos respecto a v1.06 y anade exportaciones safetensors y ONNX.

## Capacidades

- Correccion de pronosticos: dado un panel de pronosticadores, devuelve un pronostico corregido en los campos con evidencia y mantiene la referencia en el resto.
- Decision de fiabilidad: emite una decision explicita (`decision: zeno_unproven` en campos no probados, como energia) y evidencia por campo.
- Procesamiento de texto de la pregunta: incorpora hasta 128 tokens de la pregunta; ocultar el texto empeoro el error 1,31x en 1.623 preguntas no vistas.
- Generalizacion a campos no vistos: en hospitalizaciones por COVID, campo nunca visto en entrenamiento, mejoro la referencia un +17%.
- Manejo de incertidumbre: acepta rangos declarados por los pronosticadores (aunque su ausencia degrada el rendimiento en mar, energia e historial).
- Integracion con agentes: servicio MCP en `https://zenodivergent.dev/mcp` para auditar cualquier pronostico desde un agente con navegacion.
- Regresion tabular: pipeline declarado `tabular-regression`.
- Multilingue: no disponible.
- Tool calling / function calling nativo: no disponible (la integracion es via MCP, no via function calling del propio modelo).
- Vision, audio, modo thinking: no disponibles.

## Casos de uso

- Auditoria de pronosticos de agentes de IA: un agente con navegacion declara una probabilidad sobre un evento ("¿ocurrira X antes de fecha Y?") y consulta el MCP para obtener una correccion o una decision de mantener la referencia, con evidencia por campo.
- Agregacion de pronosticos meteorologicos: con paneles de conjuntos (ensembles) de hasta 11 pronosticadores, el modelo mejora la referencia un +15% en 6.542 casos, util para refinar predicciones operativas sin acceder a la fisica del modelo.
- Estimacion de demanda energetica: aunque el autor marca el +16% como bajo revision por una fuga de reloj, el modelo puede integrarse en pipelines de prevision de demanda con la salvaguarda de devolver `zeno_unproven` y no alterar la referencia.
- Prevision de precios de criptomonedas: con +25% de mejora sobre la referencia en 428 casos, sirve como capa de calibracion sobre pronosticos existentes, no como senal de trading autonoma.
- Sanidad y salud publica: el +17% en hospitalizaciones por COVID demuestra transferencia a dominios no vistos; aplicable a previsiones de ocupacion hospitalaria o incidencia a partir de paneles de expertos.
- Calibracion de preguntas abiertas: en 1.623 preguntas no vistas, el modelo aprovecha el texto de la pregunta para reducir el error, util para plataformas de prediccion o encuestas de probabilidad.
- Control de calidad de paneles de expertos: detecta cuando un panel esta sobreconfiado o disperso, informando decisiones de agregacion en comites de prevision.

## Benchmarks y rendimiento

Skill = mejora sobre el pronostico de referencia (mayor es mejor); rangos al 99,17% (Bonferroni sobre 6 campos).

| Campo | Skill | Rango | Casos |
|---|---|---|---|
| Precios de criptomonedas | +25% | +8% a +34% | 428 |
| Demanda energetica | +16% (bajo revision) | +13% a +18% | 1.271 |
| Clima (ensembles) | +15% | +12% a +17% | 6.542 |
| Clima (historial) | +9% | +6% a +15% | 286 |
| Hospitalizaciones COVID (nunca entrenado) | +17% | +9% a +23% | 5.726 |

Resultados negativos declarados: en estado del mar, clima (ejecucion unica), viento en aire y miembros individuales de ensembles el modelo fue peor en una muestra de 40 dias; el MCP reporta esos campos como no soportados. En preguntas no vistas, ocultar el texto de la pregunta empeoro el error 1,31x. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para los 15,9 M de parametros (el repositorio completo ocupa 0,2 GB); en ONNX o safetensors cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer (GTX 1660, RTX 3060, RTX 4090) es suficiente. No requiere A100 ni H100.
- Cabe en consumer GPU: si, en practicamente cualquier GPU con mas de 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: PyTorch (`weights.pt`), safetensors, ONNX Runtime y el servicio MCP alojado en `https://zenodivergent.dev/mcp`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo tabular de este tamano).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de modelos comparables directos en la informacion proporcionada: Zeno v1.11 opera como "modelo de modelos" para auditar pronosticos, una categoria sin alternativas publicas equivalentes documentadas en la model card.

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zeno v1.11 | 15,9 M | 128 tokens de texto + panel de 11 pronosticadores | Auditoria y correccion de pronosticos | Apache 2.0 | Hugging Face, ONNX, MCP |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La senal de "fallo conjunto" del panel ("este panel esta a punto de equivocarse con confianza") no esta medida todavia; ninguna respuesta servida debe leerse como advertencia validada.
- El resultado de demanda energetica (+16%) esta bajo revision por una fuga de reloj detectada en la auditoria; el MCP devuelve `zeno_unproven` y mantiene la referencia en ese campo.
- Campos no soportados (estado del mar, clima de ejecucion unica, viento en aire, miembros individuales de ensembles) reportan resultados peores; el MCP los marca como no soportados en lugar de adivinar.
- Los casos con un solo pronosticador son un punto debil conocido: sin panel, la escala colapsa y los resultados se truncan.
- La ausencia de rangos declarados degrada el rendimiento en mar, energia e historial.
- Es una vista previa de investigacion, no una senal de trading; no debe usarse para decisiones financieras autonomas.
- No se documentan sesgos conocidos, idiomas soportados ni riesgos de alucinacion especificos (el modelo no genera texto libre, sino valores corregidos y decisiones).
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; el autor no ofrece SLA ni soporte.

## Enlaces

- Hugging Face: https://huggingface.co/ZenoDivergent/zeno-divergent-v111
- Demo en Spaces: https://huggingface.co/spaces/mbarbosa1/zeno-v111
- Servicio MCP: https://zenodivergent.dev/mcp
- Endpoint de auditoria: https://zenodivergent.dev/mcp/audit?question=...&probability=0.6&deadline=2026-12-31&format=md
- Sitio del proyecto: https://zenodivergent.dev
