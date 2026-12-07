# Okyanus/pomona-tomato-risk-reasoner-v0.1.7-lora

## Resumen

Pomona Tomato Risk Reasoner v0.1.7 LoRA es un adaptador PEFT LoRA entrenado por el usuario Okyanus sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct. Su unica funcion es transformar un paquete JSON con lecturas de sensores de un invernadero de tomate en una lista JSON de etiquetas de riesgo agronomicas, entre un conjunto cerrado de doce posibles (por ejemplo `high_ph`, `fungal_pressure` o `sensor_anomaly`). No es un modelo conversacional general ni un controlador autonomo: forma parte del ecosistema Pomona, que combina el adaptador con un comprobador determinista de reglas de seguridad.

El modelo se enmarca en la linea de "pequenos razonadores verificables", inspirada conceptualmente en trabajos como VibeThinker-1.5B y VibeThinker-3B, que defienden que modelos compactos resultan utiles cuando la tarea es estrecha, la salida es verificable y la evaluacion es estricta. Con solo 0,5 mil millones de parametros en el modelo base, el adaptador busca cubrir la capa de clasificacion de riesgos mientras las reglas deterministas imponen los umbrales duros.

La relevancia de esta version es, sobre todo, como caso de estudio de fallo documentado: el propio autor reconoce (descubierto el 2026-11-07) que el adaptador aprendio un atajo de plantilla de entrenamiento en lugar de los umbrales reales. En paquetes con lecturas realistas devuelve `[]` casi siempre, por lo que su uso seguro exige mantener las reglas deterministas como decision final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-0.5B-Instruct) con adaptador PEFT LoRA |
| Parametros totales | 0,5 mil millones (modelo base); parametros del adaptador no disponibles |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el ecosistema menciona despliegue via Ollama, sin detallar cuantizaciones) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT LoRA) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5 mil millones de parametros. El entrenamiento se realizo como LoRA (PEFT) sobre el dataset Okyanus/greenhouse-sensor-data, con ejemplos que emparejan paquetes JSON de sensores de invernadero de tomate con listas de etiquetas de riesgo. La tarea esta formalizada como mapeo `JSON de sensores -> lista JSON de etiquetas`, con un vocabulario cerrado de doce etiquetas permitidas.

El detalle tecnico mas relevante es el sesgo estructural del dataset de entrenamiento: todos los ejemplos con etiqueta de riesgo comparten un fondo fijo de valores (CO2 600 ppm, luz 350 PPFD, temperatura del agua 21,0 C, etc.) y solo varia la lectura peligrosa, mientras que los ejemplos con lecturas variadas y realistas no llevan etiqueta. El adaptador aprendio la asociacion "fondo fijo implica riesgo" en lugar de los umbrales agronomicos. No se documentan fases de RLHF o DPO; el entrenamiento es un ajuste supervisado de la clasificacion.

## Capacidades

- Clasificacion de riesgo agronomico en invernadero de tomate: emite listas JSON con etiquetas de un vocabulario cerrado de doce (`high_ph`, `low_ph`, `high_ec`, `low_ec`, `heat_stress`, `cold_stress`, `fungal_pressure`, `nutrient_uptake_issue`, `sensor_anomaly`, `missing_critical_data`, `water_level_risk`, `actuator_conflict`).
- Salida estructurada JSON apta para validacion automatica por reglas deterministas.
- Integracion con decodificacion JSON restringida por esquema en Ollama (parametro `format` en `/api/chat`), que limita la salida a listas de etiquetas validas.
- No soporta tool calling ni function calling general.
- No esta disenado para razonamiento multi-paso ni para uso como agente autonomo.
- No se documentan capacidades multilingues, de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Clasificacion de riesgos en un panel de invernadero: el adaptador propone etiquetas a partir del JSON de sensores y el comprobador determinista de Pomona valida o corrige antes de mostrarlas en el dashboard, de modo que el operador ve alertas contrastadas.
- Capa de sugerencia en un sistema de alertas tempranas: integrado en modo `hybrid_guarded`, el modelo aporta candidatos de riesgo (por ejemplo `fungal_pressure` con humedad alta) que las reglas confirman o descartan segun umbrales.
- Investigacion sobre pequenos razonadores verificables: sirve como ejemplo reproducible de como un LoRA de 0,5B puede integrarse en un pipeline con verificacion determinista y de los riesgos de atajos en el dataset.
- Evaluacion de calidad de datos: el fallo documentado (recall de 6 de 150 etiquetas en el benchmark de 153 casos con lecturas variadas) lo convierte en un caso practico para estudiar como los templates de entrenamiento contaminan el aprendizaje.
- Prototipado de asistentes agronomicos de bajo coste: al caber en hardware modesto y desplegarse via Ollama, permite montar demos locales de clasificacion de riesgos sin infraestructura GPU dedicada.
- Deteccion de anomalias de sensor como sugerencia: puede proponer `sensor_anomaly` o `missing_critical_data`, siempre con la regla determinista como arbitro final para evitar falsos positivos.

## Benchmarks y rendimiento

Los unicos datos publicados son los de la evaluacion del propio autor, que advierte que miden recall de plantilla y no conocimiento de umbrales.

| Evaluacion | Resultado |
|---|---|
| Benchmark de umbrales con lecturas variadas (153 casos) | `[]` en 146 casos; 6 de 150 etiquetas esperadas encontradas |
| Mismos casos reescritos sobre fondo fijo | Recupera etiquetas, pero marca tambien todos los casos normales |
| Modo `model_only` (evaluacion) | F de etiqueta 0,60 (dato parcial en la model card) |
| Puntuaciones de test por etapas | Provienen de las mismas plantillas que el entrenamiento; miden recall de plantilla |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja por el tamano del modelo base (0,5B); en cuantizacion de 4 bits cabria en menos de 1 GB, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobradamente suficiente; tambien es viable en CPU.
- Cabe en GPU consumer: si, con margen amplio.
- Opciones de despliegue: Ollama (soporte documentado en la plataforma Pomona, con decodificacion JSON por esquema), ademas de PEFT/Transformers para cargar el adaptador.
- Latencia y throughput: no disponibles. El backend Ollama esta desactivado por defecto (`REASONER_BACKEND=rules`) y debe habilitarse manualmente tras construir la imagen `pomona-tomato-risk:v0.1.7-local`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Estado |
|---|---|---|---|---|---|
| Pomona Tomato Risk Reasoner v0.1.7 LoRA | 0,5B (base) + LoRA | no disponible | Clasificacion de riesgo en invernadero de tomate | Apache 2.0 | Publicado, con limitacion conocida de atajo de plantilla |
| Pomona Water/Irrigation Risk Reasoner v0.1.8 LoRA | 0,5B (base, presumiblemente) | no disponible | Riesgo hidrico y de riego | no disponible | Publicado en el ecosistema Pomona |
| Pomona Actuator Command Gate Reasoner v0.1 LoRA | no disponible | no disponible | Verificacion de comandos de actuadores | no disponible | Research preview |
| Qwen2.5-0.5B-Instruct (base) | 0,5B | 32K (segun documentacion de Qwen) | Chat general | Apache 2.0 | Publicado |

## Limitaciones y advertencias

- Atajo de plantilla: el adaptador aprendio "fondo fijo implica riesgo"; con lecturas realistas devuelve `[]` en 146 de 153 casos y solo encuentra 6 de 150 etiquetas esperadas. No debe usarse como clasificador autonomo.
- No es seguro como controlador independiente: la model card prohibe su uso para dosis de pesticidas, cambios autonomas de fertirrigacion, control directo de actuadores, diagnostico definitivo de enfermedades o recomendaciones quimicas.
- Falsos positivos sobre fondo fijo: cuando se reescriben casos normales con los valores de plantilla, marca todos los casos como riesgo.
- Sesgos de dataset: el desequilibrio entre ejemplos con fondo fijo y lecturas variadas condiciona todo el comportamiento aprendido.
- Riesgo de alucinacion: aunque la salida esta restringida a etiquetas validas, la seleccion de etiquetas puede ser incorrecta; requiere validacion determinista.
- Idiomas y contexto: no documentados; el modelo base Qwen2.5 soporta varios idiomas, pero el adaptador no declara ninguno.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad de seguridad recae en el sistema que lo envuelve; en Pomona el modo `hybrid_guarded` mantiene las reglas deterministas como decision final.
- Estado de despliegue: el backend Ollama esta desactivado por defecto; el modo `model_only` solo debe usarse para evaluacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Okyanus/pomona-tomato-risk-reasoner-v0.1.7-lora
- Plataforma y reglas deterministas: https://github.com/okyanu/pomona
- Documentacion de runtimes locales: https://github.com/okyanu/pomona/blob/main/docs/LOCAL_MODEL_RUNTIMES.md
- Dataset de sensores de invernadero: https://huggingface.co/datasets/Okyanus/greenhouse-sensor-data
- Especialista de agua/riego: https://huggingface.co/Okyanus/pomona-water-irrigation-risk-reasoner-v0.1.8-lora
- Preview de compuerta de actuadores: https://huggingface.co/Okyanus/pomona-actuator-command-gate-reasoner-v0.1-lora
- Asistente agronomo: https://huggingface.co/Okyanus/ai-pomona-agronomist-gemma4
- Paper VibeThinker-1.5B: https://arxiv.org/abs/2511.06221
- Paper VibeThinker-3B: https://arxiv.org/abs/2606.16140
