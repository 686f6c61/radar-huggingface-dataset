# Okyanus/pomona-tomato-risk-reasoner-v0.1.7-GGUF

## Resumen

Pomona Tomato Risk Reasoner v0.1.7 (GGUF) es un modelo de lenguaje de pequeno tamano (494 millones de parametros) desarrollado por Okyanus, orientado a la clasificacion de riesgos en invernaderos de tomate. Se trata de una conversion a formato GGUF F16 del adaptador LoRA `Okyanus/pomona-tomato-risk-reasoner-v0.1.7-lora`, fusionado sobre `Qwen/Qwen2.5-0.5B-Instruct` y empaquetado para su uso con llama.cpp y Ollama. Su funcion es recibir un paquete JSON de lecturas de sensores (pH, temperatura, humedad, EC, etc.) y devolver una lista JSON de etiquetas de riesgo permitidas, o `[]` si el paquete es normal.

El modelo se presenta explicitamente como una "research preview" y no como un clasificador autonomo. La propia model card advierte de que, en 153 casos de umbral frescos del benchmark Agri Telemetry Sanity Bench, obtiene un F1 de etiqueta de 0.34, practicamente identico a responder siempre `[]`, mientras que las reglas deterministas de Pomona alcanzan 1.00. El fallo se atribuye a un sesgo aprendido en los datos de entrenamiento: el modelo asocio los fondos fijos de sensores con la presencia de riesgo, en lugar de aprender los umbrales numericos reales.

La relevancia de esta ficha es doble: por un lado, documenta un caso de uso concreto de IA en agricultura de precision con un modelo pequeno desplegable en hardware modesto; por otro, constituye un ejemplo instructivo de como un dataset mal disenado puede producir un modelo que memoriza plantillas en lugar de aprender la tarea, incluso en tareas aparentemente sencillas de comparacion numerica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-0.5B-Instruct) con adaptador LoRA fusionado |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | F16 (unica publicada en este repo) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es `Qwen/Qwen2.5-0.5B-Instruct`, un transformer decoder-only de 0.5B parametros. Sobre el se entreno un adaptador LoRA (fuente: `Okyanus/pomona-tomato-risk-reasoner-v0.1.7-lora`), que posteriormente se fusiono en los pesos base y se convirtio a GGUF F16 para su uso con llama.cpp y Ollama. El dataset de entrenamiento declarado es `Okyanus/greenhouse-sensor-data`.

Segun la model card, el entrenamiento presenta un defecto estructural grave: todos los ejemplos con etiqueta de riesgo comparten valores de fondo fijos (por ejemplo, CO2 600, luz 350, temperatura del agua 21.0), cambiando unicamente la lectura que dispara el riesgo, mientras que los ejemplos con lecturas realistas y variadas nunca llevan etiqueta. El modelo aprendio la correlacion espuria "fondo fijo implica riesgo" en lugar de los umbrales numericos. Ademas, los datos de entrenamiento solo contenian dos valores de pH alto (7.2 y 7.4), lo que limita la generalizacion. La model card indica que el adaptador FP32 y la conversion GGUF producen las mismas respuestas, descartando que el problema sea un artefacto de cuantizacion.

No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto y clasificacion: devuelve una lista JSON de etiquetas de riesgo a partir de un paquete JSON de sensores.
- Etiquetas permitidas: `high_ph`, `low_ph`, `high_ec`, `low_ec`, `heat_stress`, `cold_stress`, `fungal_pressure`, `nutrient_uptake_issue`, `sensor_anomaly`, `missing_critical_data`, `water_level_risk`, `actuator_conflict`.
- Salida estructurada: la model card recomienda restringir la salida con un esquema JSON (`format`) en Ollama para garantizar JSON valido; en las evaluaciones el modelo produjo JSON valido en el 100 % de los casos.
- Razonamiento numerico: limitado; el modelo no realiza comparaciones de umbral de forma fiable, como demuestran los resultados del benchmark.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles (`en`).
- Capacidades especiales: ninguna destacable; no hay modo thinking, vision ni audio.

## Casos de uso

- Evaluacion de investigacion sobre sesgos de dataset: el modelo sirve como caso de estudio de como un dataset con fondos fijos y plantillas repetidas produce memorizacion en lugar de aprendizaje de reglas; util para equipos que disenan pipelines de datos sinteticos.
- Clasificacion de riesgos en invernadero como capa auxiliar: en el modo `hybrid_guarded` de la plataforma Pomona, el modelo se ejecuta junto a las reglas deterministas sin modificar sus etiquetas; su utilidad es limitada, pero puede servir para comparar senales en fase de validacion.
- Prototipado rapido en Ollama: con un unico comando `ollama create` se despliega en un portatil o en una Raspberry Pi, lo que permite probar la interfaz de clasificacion antes de integrar el motor de reglas definitivo.
- Generacion de explicaciones preliminares: el modelo puede producir una primera etiqueta que un revisor humano contraste con las reglas, como paso de documentacion en auditorias de telemetria agricola.
- Pruebas de robustez de prompts: al ser un modelo pequeno y determinista (`temperature 0`), resulta util para comparar variantes de prompt (la model card reporta 0.31 F1 con el prompt corto del router frente a 0.34 con el prompt largo) en experimentos de ingenieria de prompts.
- Docencia y divulgacion: ejemplo accesible de un modelo de 0.5B con salida JSON restringida por esquema, util para explicar el flujo completo de LoRA, fusion, conversion GGUF y despliegue en Ollama.
- Filtrado previo de paquetes anomalos: con las debidas salvaguardas, podria marcar paquetes que merecen revision humana, aunque la model card indica que responde `[]` a casi todo en casos frescos, por lo que no sustituye a las reglas.

## Benchmarks y rendimiento

| Evaluacion | Casos | JSON valido | Etiquetas permitidas | Coincidencia exacta | F1 de etiqueta |
|---|---|---|---|---|---|
| Golden suite, modelo solo | 15 | 1.00 | 1.00 | 0.60 | 0.60 |
| Test split misma distribucion, modelo solo | 473 | 1.00 | 1.00 | 0.88 | 0.89 |
| Agri Telemetry Sanity Bench `tomato_risk`, casos de umbral frescos, modelo solo | 153 | 1.00 | 1.00 | 0.33 | 0.34 |
| Ruta protegida de Pomona (reglas tras el modelo) | 15 golden | 1.00 | 1.00 | 1.00 | 1.00 |

Medido el 2026-09-27 con `scripts/models/evaluate_tomato_risk_runtime.py` a traves de Ollama con `temperature 0`. La model card advierte de que el test split de misma distribucion comparte plantillas con el entrenamiento y el modelo las memorizo en gran medida; el resultado relevante es la fila del benchmark de umbrales frescos (0.34 F1), equivalente a la linea base de responder siempre `[]` (0.33). Cambiar un campo irrelevante como `growth_stage` puede convertir un `high_ph` correcto en `[]`.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en F16 (494M parametros), con overhead adicional del runtime.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; tambien funciona en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer (GTX 1050, RTX 3050, RTX 4090, etc.), asi como en mini-PC y Raspberry Pi.
- Opciones de despliegue: llama.cpp, Ollama (recomendado en la model card), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; al tratarse de un modelo de 0.5B en F16, se espera una latencia muy baja en GPU y aceptable en CPU, aunque no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pomona Tomato Risk Reasoner v0.1.7 GGUF | 494M | no disponible | 0.34 F1 en umbrales frescos; 0.60 en golden suite | apache-2.0 | Hugging Face, Ollama |
| Reglas deterministas de Pomona | no aplica (motor de reglas) | no aplica | 1.00 F1 en golden suite | no disponible | Repositorio okyanu/pomona |
| Qwen2.5-0.5B-Instruct (base) | 494M | no disponible | no evaluado en esta tarea | apache-2.0 | Hugging Face |
| Clasificadores de riesgo agricola especializados | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicados de otros modelos comparables especificamente en clasificacion de riesgos de invernadero de tomate. La comparacion mas informativa es con el propio motor de reglas de Pomona, que supera al modelo en la tarea.

## Limitaciones y advertencias

- No es un clasificador autonomo: la model card lo califica de "research preview" y exige usarlo detras de las reglas deterministas, el verificador de seguridad y la revision humana.
- Sesgo de dataset: el modelo aprendio "fondo fijo implica riesgo" en lugar de los umbrales; con lecturas realistas variables responde `[]` casi siempre.
- Fragilidad: cambiar un campo irrelevante (`growth_stage`) puede alterar la etiqueta de salida.
- Memorizacion de plantillas: el buen resultado en el test split de misma distribucion (0.89 F1) no se traslada a casos frescos (0.34 F1).
- Riesgo de alucinacion: puede emitir etiquetas no justificadas por los valores de entrada, aunque el esquema JSON restringe el conjunto de etiquetas permitidas.
- Idioma: solo ingles; no soporta castellano.
- Contexto: no se documenta la longitud de contexto efectiva en esta ficha.
- Restricciones de seguridad: uso exclusivamente advisory; nunca para dosificar pesticidas o fertilizantes, cambiar fertirrigacion, controlar actuadores ni diagnosticar enfermedades. `fungal_pressure` significa "inspeccionar el cultivo", no un diagnostico.
- Licencia apache-2.0: permite uso comercial, pero las advertencias de seguridad de la model card deben respetarse en produccion.
- Ausencia de benchmarks frente a alternativas: no hay datos publicados de modelos comparables en esta tarea.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Okyanus/pomona-tomato-risk-reasoner-v0.1.7-GGUF
- Adaptador LoRA fuente: https://huggingface.co/Okyanus/pomona-tomato-risk-reasoner-v0.1.7-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/Okyanus/greenhouse-sensor-data
- Benchmark Agri Telemetry Sanity Bench: https://huggingface.co/datasets/Okyanus/agri-telemetry-sanity-bench
- Plataforma Pomona (GitHub): https://github.com/okyanu/pomona
- Documentacion del razonador de riesgo: https://github.com/okyanu/pomona/blob/main/docs/TOMATO_RISK_REASONER.md
- Modelo base Qwen2.5-0.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
