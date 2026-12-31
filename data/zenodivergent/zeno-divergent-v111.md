# ZenoDivergent/zeno-divergent-v111

## Resumen

Zeno Divergent v1.11 es un modelo de agregación y calibración de pronósticos desarrollado por ZenoDivergent. No genera predicciones desde cero: recibe paneles de pronósticos procedentes de modelos, expertos o agentes de IA (hasta 11 por caso, con sus rangos declarados, señales de contexto y texto de la pregunta) y devuelve un pronóstico corregido allí donde la corrección tiene evidencia demostrada, manteniendo la referencia original cuando no la tiene. Cubre 19 campos distintos (cripto, energía, meteorología, salud, estado del mar, etc.) con una única red compartida de 15,9 millones de parámetros.

El modelo está pensado como capa de auditoría («forecast polygraph») para sistemas de forecasting y para agentes mediante MCP. Es relevante por su enfoque de «modelo de modelos»: aprende de la estructura de los errores —desacuerdo, dispersión, historial y formulación de la pregunta— en lugar de la física o del mercado subyacente, lo que le permite transferir a dominios no vistos. La model card advierte explícitamente de que su función de aviso de fallo conjunto no está validada y de que, frente a una referencia de rango construida con errores pasados, el modelo empeora en todos los campos re-evaluados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal compartida (transformer no especificado; «shared 15.9M-parameter core»), orientada a regresión tabular sobre paneles de pronosticadores |
| Parametros totales | 15.928.714 |
| Parametros activos | no disponible |
| Longitud de contexto | 128 tokens de texto de pregunta; hasta 11 pronosticadores, sus rangos y 7 señales de contexto por caso |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch, safetensors y ONNX |
| Campos cubiertos | 19 campos (v1.11); v1.06 cubría 13 |
| Libreria | pytorch |
| Pipeline | tabular-regression |
| Tamano del repositorio | 0,2 GB |
| Descargas / likes | 60 / 0 |

## Arquitectura y entrenamiento

La arquitectura es una red compartida de 15,9 millones de parámetros que procesa casos limpios derivados de registros brutos de pronóstico. Cada caso se normaliza (centrado y escalado sobre el propio panel), de modo que la misma red trata grados, megavatios y probabilidades sin copias específicas por campo. La entrada combina hasta 11 pronosticadores, sus rangos declarados, 7 señales de contexto (campo, horizonte, temporalidad) y 128 tokens de texto de la pregunta; la salida es un pronóstico corregido, una decisión de mantener o sustituir la referencia y evidencia retenida por campo. La red también es sensible al texto: ocultar la formulación de la pregunta empeoró el error 1,31 veces sobre 1.623 preguntas no vistas.

No se dispone de datos públicos sobre volumen de tokens, composición del dataset ni uso de RLHF o DPO. Sí se documentan varios hallazgos de entrenamiento: el tope sobre la escala del resultado recorta 1.653 de 185.168 resultados (<1%); los casos con un único pronosticador degradan la escala y, al añadirlos al entrenamiento, los resultados recortados suben de 1.653 a 22.287; el entrenamiento es exactamente reproducible (un control reentrenado igualó los pesos bit a bit); y las ausencias de rango en los paneles (mar, energía, histórico) perjudican el rendimiento. La v1.11 añade evaluación en campo no visto (COVID, retenido por completo) y exportación a safetensors y ONNX frente a la v1.06.

## Capacidades

- Corrección de pronósticos sobre paneles heterogéneos: modelos, expertos, crowds o agentes de IA.
- Decisión de mantener la referencia frente a sustituirla, con salida de evidencia por campo (held-out).
- Manejo de dominios muy distintos con una sola red: cripto, energía, meteorología, hospitalizaciones por COVID, estado del mar.
- Integración con el texto de la pregunta, no solo con los números del panel.
- Auditoría de pronósticos como servicio MCP gratuito en `https://zenodivergent.dev/mcp`.
- Transferencia a campos no entrenados (COVID hospitalizaciones).
- Exportación a ONNX y safetensors para despliegue fuera de PyTorch.
- No se documentan capacidades de tool calling nativo, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Auditoría de pronósticos financieros: dados los pronósticos de varios analistas o modelos sobre precios de criptoactivos, Zeno devuelve un pronóstico corregido y decide si la referencia es fiable; en cripto obtuvo +25% de skill frente a una referencia de número único (428 casos).
- Consolidación de ensembles meteorológicos: ingesta hasta 11 corridas o modelos meteo con sus rangos y devuelve un pronóstico corregido con decisión campo a campo, útil para pipelines que mezclan ensembles (6.542 casos en el examen congelado).
- Predicción de demanda energética: uso como capa de calibración sobre pronósticos de operadores o modelos de demanda, con la advertencia de que el campo de energía está bajo revisión por una fuga temporal detectada.
- Aviso y corrección en epidemiología: transferencia a hospitalizaciones por COVID, campo no incluido en entrenamiento, donde obtuvo 17% menos error que una referencia de número único sobre 5.726 casos.
- Agentes de IA con MCP: cualquier agente puede llamar al servidor MCP para auditar un pronóstico asociado a una pregunta abierta y recibir una decisión (`zeno_proven` / `zeno_unproven`) junto con la referencia intacta si no hay evidencia.
- Investigación en competiciones de predicción: uso como meta-modelo que combina predicciones de participantes y detecta paneles con sobreconfianza, con el texto de la pregunta como señal relevante.

## Benchmarks y rendimiento

Frente a una referencia de número único (test congelado, noviembre de 2026; skill = mejora sobre la referencia, intervalos al 99,17% Bonferroni):

| Campo | Skill | Rango | Casos |
|---|---|---|---|
| Precios de cripto | +25% | +8% a +34% | 428 |
| Demanda energética † | +16% | +13% a +18% | 1.271 |
| Meteorología (ensembles) | +15% | +12% a +17% | 6.542 |
| Meteorología (histórico) | +9% | +6% a +15% | 286 |
| Hospitalizaciones COVID (no entrenado) | +17% | +9% a +23% | 5.726 |

† Energía bajo revisión: se detectó una fuga de reloj (pronósticos capturados después de sus objetivos); el servicio devuelve `decision: zeno_unproven` para ese campo.

Frente a un rango simple construido con errores pasados de cada lugar (re-evaluación del 23 de diciembre de 2026; negativo = más error que el rango simple):

| Campo | Zeno vs rango simple | Rango | Casos | Cobertura al 90% (simple / Zeno) |
|---|---|---|---|---|
| Precios de cripto | -36% | -61% a -8% | 428 | 94% / 73% |
| Demanda energética † | -52% | -75% a -29% | 335 | 85% / 43% |
| Hospitalizaciones COVID | -40% | -52% a -29% | 4.047 | no reportado |
| Meteorología (histórico) | -60% | -71% a -49% | 286 | 86% / 86% |
| Meteorología (ensembles) | -62% | -67% a -58% | 5.919 | 88% / 98% |
| Meteorología (single run) | -106% | -116% a -96% | 1.568 | 87% / 99% |
| Estado del mar | -251% | -270% a -235% | 1.404 | 92% / 100% |

El autor atribuye la diferencia entre ambas tablas a que la primera referencia no recibía casos previos y colapsaba a un número; concluye que buena parte del efecto de Zeno proviene de la anchura de su rango, aún mal dimensionada. Hay un examen prospectivo fijado del 26 de diciembre de 2026 al 28 de febrero de 2027 con una única lectura el 4 de marzo de 2027. También se midieron pérdidas en estado del mar y meteorología (single run), y empeoramiento en viento en altura y miembros individuales de ensemble en una muestra de 40 días. Sin datos de MMLU, HumanEval, GSM8K ni benchmarks de texto general, por no ser un modelo de lenguaje generativo.

## Requisitos de hardware

- VRAM estimada: al tratarse de 15,9 millones de parámetros, los pesos en FP32 ocupan aproximadamente 64 MB y en FP16/BF16 alrededor de 32 MB; no se publican requisitos oficiales.
- Cabe con holgura en cualquier GPU de consumo (RTX 3060, RTX 4090) e incluso en CPU.
- GPU recomendadas para producción: cualquier GPU con al menos 1 GB de VRAM libre por instancia; no hay guía oficial.
- Opciones de despliegue: PyTorch, safetensors y ONNX; el acceso principal documentado es el servidor MCP en `https://zenodivergent.dev/mcp`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zeno Divergent v1.11 | 15,9 M | Corrección/calibración de paneles de pronóstico, 19 campos | 11 pronosticadores, 7 señales, 128 tokens de pregunta | Apache-2.0 | Hugging Face + MCP |
| Zeno Divergent v1.06 | no disponible | Una red, 13 campos, solo PyTorch | no disponible | Apache-2.0 (según la tabla comparativa de la model card) | Versión anterior |
| Rango simple de errores pasados (referencia estadística) | sin parámetros | Intervalo empírico por lugar | historial de errores del punto | no aplica | Referencia del autor; ganó a Zeno en los 7 campos re-evaluados |
| Otros modelos de agregación de pronósticos | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El aviso de fallo conjunto («este panel va a equivocarse con confianza») no está medido; ninguna respuesta servida debe interpretarse como aviso validado.
- Frente a una referencia de rango construida con errores pasados, Zeno tiene más error en todos los campos re-evaluados (-36% en cripto, -52% en energía, -251% en estado del mar) y peor cobertura al 90% en varios campos (43% frente a 85% en energía; 73% frente a 94% en cripto).
- El resultado de energía está bajo revisión por una fuga de reloj; el servicio devuelve `zeno_unproven` y mantiene la referencia.
- Pérdidas medidas en estado del mar y meteorología single run; viento en altura y miembros individuales de ensemble soportaron peor en una muestra de 40 días; el MCP los marca como no soportados en lugar de adivinar.
- Los paneles con un único pronosticador son un punto débil: la escala colapsa y el recorte de resultados se dispara (de 1.653 a 22.287 en el experimento de entrenamiento).
- Las ausencias de rango declarado en los paneles (mar, energía, histórico) degradan la calibración.
- La cuantificación de intervalos en la re-evaluación se basa en 5 a 7 bloques temporales, considerada poca muestra por el propio autor.
- Es una vista previa de investigación, no una señal de trading; no debe usarse para decisiones financieras.
- Licencia Apache-2.0: permite uso comercial con atribución, pero el estado de validación científica invita a cautela en producción.
- Idiomas y sesgos: no disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZenoDivergent/zeno-divergent-v111
- Endpoint MCP: https://zenodivergent.dev/mcp
- Paper y repositorio: no disponibles en la información proporcionada.
