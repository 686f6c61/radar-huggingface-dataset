# Simplepotat/D1-2B-Discord-Engagement

## Resumen

D1-2B-Discord-Engagement es un ajuste fino (fine-tune) del modelo LiquidAI/d1-2B de Liquid AI, desarrollado por el usuario Simplepotat. El modelo se presenta como un "decision model" orientado a decidir de forma humanizada cuándo intervenir en una conversación dentro de un canal de chat concurrido, en concreto Discord. Parte de la arquitectura base del D1-2B, un transformer de aproximadamente 2.180 millones de parámetros, y se publica con la pipeline de clasificación de texto.

El problema que aborda es concreto: en canales de chat con mucho tráfico, un agente automatizado debe decidir si responde o permanece en silencio. En lugar de generar texto libre, este ajuste se plantea como un clasificador de decisión ("system-one", es decir, respuesta rápida e intuitiva) que evalúa el contexto conversacional y emite una decisión de participación. Es relevante para quienes construyen bots conversacionales que necesitan moderar su propia intervención y evitar respuestas intrusivas o fuera de lugar.

La información pública disponible es muy limitada: el repositorio tiene 0 descargas y 0 likes, el autor no detalla el dataset de entrenamiento ni publica resultados de benchmarks, y la model card se reduce a una única frase descriptiva. Por tanto, muchos de los datos técnicos de esta ficha deben marcarse como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de LiquidAI/d1-2B); detalles internos no disponibles |
| Parámetros totales | 2.180.325.888 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | inglés (en) |
| Licencia | lfm1.0 (license: other / license_name: lfm1.0) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune de LiquidAI/d1-2B, por lo que hereda la arquitectura del modelo base de Liquid AI. Sin embargo, la model card no especifica la arquitectura interna exacta (tipo de atención, número de capas, dimensión oculta ni si incorpora componentes híbridos propios de la familia LFM). Tampoco se detalla el número de tokens de entrenamiento, la composición del dataset de ajuste fino ni si se emplearon técnicas de RLHF o DPO.

La única información sobre el propósito del ajuste es que busca una "selección humanizada de cuándo participar en una conversación en un canal de chat concurrido", y se etiqueta como decision-model y system-one. No se documentan innovaciones técnicas adicionales, procesos de destilación ni detalles sobre el corpus de Discord utilizado.

## Capacidades

- Clasificación de texto orientada a la decisión de participar o no en una conversación (pipeline text-classification).
- Modelado de contexto conversacional multi-turno en canales de chat (según la descripción del autor).
- Decisión "system-one": respuesta rápida e intuitiva sobre la conveniencia de intervenir.
- Idioma: únicamente inglés.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multimodales (visión, audio): no disponible.
- Modo "thinking" explícito: no disponible.

## Casos de uso

- Moderación de intervención en bots de Discord: el modelo evalúa el flujo del canal y decide si el bot debe responder o mantenerse al margen, reduciendo respuestas intrusivas en conversaciones muy activas.
- Asistentes de comunidad con silencio selectivo: integrado en un bot de soporte, permite que el agente solo intervenga cuando detecta una pregunta dirigida o una oportunidad clara, evitando ruido.
- Filtrado previo en pipelines conversacionales: actuar como clasificador de primera etapa que decide si se invoca un LLM generativo mayor, ahorrando coste computacional.
- Automatización de atención al cliente en canales públicos: decidir cuándo un agente debe entrar en una conversación abierta entre usuarios y un operador humano.
- Investigación sobre comportamiento conversacional: estudiar patrones de participación humana en chats mediante un modelo entrenado para imitar esa decisión.
- Prototipado de agentes sociales: base para experimentar con políticas de intervención en comunidades online antes de desplegar sistemas más complejos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): en torno a 4,4 GB solo para pesos, más overhead de activaciones y contexto; se recomienda al menos 8-10 GB de VRAM para un margen cómodo.
- Cuantización: no se documentan versiones GGUF ni cuantizadas por el autor; sería necesario generarlas a partir de los safetensors.
- GPU recomendadas: tarjetas consumer como RTX 3060 12 GB, RTX 4070 o RTX 4090 pueden alojar el modelo en fp16; para mayor throughput, A100 o H100.
- Cabe en GPU consumer: sí, dado el tamaño de ~2,2B parámetros.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama tras convertir los pesos a GGUF; al ser un modelo de clasificación, requiere una cabeza o mapeo de etiquetas definido por el autor (no documentado).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| D1-2B-Discord-Engagement | 2,18B | no disponible | Clasificación de decisión conversacional | lfm1.0 | Hugging Face |
| LiquidAI/d1-2B (base) | ~2,18B | no disponible | Modelo base de lenguaje | lfm1.0 | Hugging Face |
| Otros clasificadores de decisión conversacional | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre alternativas específicas de la misma tarea para una comparación cuantitativa.

## Limitaciones y advertencias

- Información pública mínima: la model card no detalla dataset, métricas ni metodología de evaluación, lo que impide validar su rendimiento real.
- Sin benchmarks ni validación externa: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.
- Idioma limitado al inglés: no se ha entrenado ni evaluado en castellano ni en otros idiomas.
- Riesgo de sesgos: al derivar de conversaciones de Discord, puede heredar sesgos de ese tipo de comunidades; no documentado.
- Riesgo de alucinación o decisiones erróneas: al ser un clasificador de decisión, puede producir falsos positivos o negativos sobre cuándo intervenir.
- Licencia lfm1.0: es necesario revisar los términos del archivo LICENSE del repositorio antes de un uso comercial, ya que la licencia del modelo base puede imponer restricciones.
- Falta de documentación sobre el formato de salida: no se especifican las etiquetas ni el esquema de clasificación, lo que complica su integración directa.
- Contexto máximo desconocido: no se puede garantizar el manejo de conversaciones largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Simplepotat/D1-2B-Discord-Engagement
- Modelo base: https://huggingface.co/LiquidAI/d1-2B
- Licencia (archivo LICENSE del repositorio): https://huggingface.co/Simplepotat/D1-2B-Discord-Engagement/blob/main/LICENSE
