# quanatarabharath17/adaption_web_security_threat_detectio

## Resumen

`adaption_web_security_threat_detectio` es un adaptador LoRA publicado por el usuario `quanatarabharath17` sobre el modelo base `mistralai/Mixtral-8x7B-Instruct-v0.1`. Se trata de un ajuste fino supervisado (SFT) generado con la plataforma AutoScientist de Adaption Labs sobre un conjunto de datos sintéticos de detección de amenazas de seguridad web, dentro de un proyecto denominado EdgeGuard AI orientado al análisis de eventos de seguridad en sitios web.

El adaptador es de tipo PEFT/LoRA con rango 16 y se distribuye como pesos `safetensors` de aproximadamente 0,1 GB, lo que permite aplicarlo sobre el modelo base Mixtral 8x7B (46,7B parámetros) sin necesidad de duplicar los pesos completos. El modelo está etiquetado únicamente en inglés y su licencia es "other", por lo que conviene revisar los términos del repositorio y del modelo base antes de cualquier uso comercial.

Su relevancia es limitada pero ilustrativa: muestra un flujo completo de adaptación de un modelo MoE grande mediante LoRA para una tarea vertical concreta (ciberseguridad web), con evaluación basada en win-rate frente al modelo base. No obstante, el propio autor advierte de que el adaptador aún no está integrado en el runtime del dashboard EdgeGuard AI y de que las métricas reportadas no equivalen a precisión, recall o exactitud real de detección.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer MoE Mixtral-8x7B-Instruct-v0.1 |
| Parametros totales | Base: 46,7B (adaptador LoRA: no disponible en detalle; repo de 0,1 GB) |
| Parametros activos | No disponible en la ficha (el modelo base Mixtral 8x7B activa ~12,9B por token) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles (en) |
| Licencia | other |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El adaptador se construye sobre `mistralai/Mixtral-8x7B-Instruct-v0.1`, un transformer de mezcla de expertos (MoE) con 46,7B parámetros totales. El ajuste se realizó mediante SFT con LoRA de rango 16 (`lora_r: 16`), `lora_alpha: 32`, `lora_dropout: 0` y módulos entrenables `k_proj`, `o_proj`, `q_proj` y `v_proj`. Los hiperparámetros registrados incluyen 2 épocas, learning rate 5e-5, scheduler coseno con 0,5 ciclos, warmup ratio 0,07, weight decay 0,01, max_grad_norm 1 y `train_on_inputs: false`, con formato de datos de tipo chat.

El entrenamiento se llevó a cabo con AutoScientist de Adaption Labs sobre 800 filas de datos adaptados, con distribución de dominio 100% tecnología. El conjunto `web_security_threat_detection` contiene ejemplos sintéticos de ciberseguridad preparados para el proyecto EdgeGuard AI; el propio autor señala que la cobertura y el balance de clases limitan la generalización. No se documentan detalles sobre datos de pretraining adicionales, RLHF, DPO ni innovaciones técnicas específicas más allá del propio proceso de adaptación LoRA.

## Capacidades

- Generación de texto en inglés orientada a análisis de eventos de seguridad web.
- Clasificación e interpretación de actividad sospechosa en sitios web, según la descripción del proyecto EdgeGuard AI.
- Recomendaciones defensivas explicables (explicaciones de amenazas potenciales).
- Soporte de formato chat (mensajes con roles usuario/asistente), heredado de Mixtral-8x7B-Instruct.
- Capacidad de razonamiento y código heredada del modelo base Mixtral, no específicamente evaluada en este adaptador.
- Soporte de tool calling y function calling: no disponible en la información proporcionada para este adaptador.
- Soporte de agentes y razonamiento multi-paso: el proyecto describe una arquitectura de seis agentes (Sentinel, Investigator, Intelligence, Guardian, Recovery, Auditor), pero el adaptador no está integrado en el runtime del dashboard.
- Capacidades multilingües: limitadas al inglés según la etiqueta `language: en`.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Análisis de eventos de seguridad web en entornos de laboratorio: el adaptador puede recibir descripciones de eventos sospechosos en formato chat y devolver una interpretación textual del posible tipo de amenaza, útil para experimentación con datos sintéticos.
- Asistencia a analistas SOC en triaje preliminar: como capa de explicación en inglés sobre alertas ya normalizadas, siempre con revisión humana posterior.
- Generación de recomendaciones defensivas explicables: el modelo puede proponer acciones de mitigación en texto, aunque el propio proyecto indica que las acciones de Guardian y Recovery son solo simuladas.
- Investigación académica sobre adaptación LoRA de modelos MoE: el repositorio publica hiperparámetros, dataset y evidencias de evaluación, lo que permite reproducir o extender el experimento.
- Evaluación comparativa de adaptadores de dominio: el win-rate del 58% frente al modelo base en el dominio tecnología sirve como referencia metodológica para experimentos similares.
- Prototipado de pipelines de ciberseguridad con modelos abiertos: el adaptador puede integrarse en scripts de Python con `transformers` y `peft` para pruebas controladas con datos sintéticos o entornos autorizados.
- Formación y docencia en seguridad y machine learning: útil como ejemplo práctico de ajuste fino con AutoScientist y de las limitaciones de evaluar modelos con métricas de win-rate.

## Benchmarks y rendimiento

| Evaluacion | Resultado |
|---|---|
| Win rate vs. modelo base (dominio tecnologia) | 58% |
| AutoScientist win-rate score, modelo base | 30 |
| AutoScientist win-rate score, modelo adaptado | 70 |

El autor advierte explícitamente de que estos resultados provienen de los flujos de evaluación de la plataforma y no constituyen precisión, recall ni exactitud real de detección de amenazas. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia del modelo base Mixtral-8x7B-Instruct-v0.1, la inferencia en precisión completa requiere del orden de 90-100 GB de VRAM; en cuantizaciones de 4 bits puede reducirse a aproximadamente 25-30 GB, aunque estos valores no están confirmados en la ficha del adaptador.
- GPU recomendadas: no especificadas por el autor. Por el tamaño del modelo base, serían necesarias GPU de clase A100 80GB, H100 o configuraciones multi-GPU; no cabe en una RTX 4090 en precisión completa.
- Cabe en consumer GPU: no disponible en la información proporcionada; el modelo base no cabe en GPU de consumo en precisión completa.
- Opciones de despliegue: el autor muestra un ejemplo con `transformers`, `peft` y `accelerate`, fusionando el adaptador con `merge_and_unload()`. No se documentan despliegues con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adaption_web_security_threat_detectio (este adaptador) | Base 46,7B (LoRA r=16) | No disponible | Win rate 58% vs. base en dominio tecnologia | other | Hugging Face, 19 descargas |
| mistralai/Mixtral-8x7B-Instruct-v0.1 | 46,7B (MoE) | No disponible en la ficha | Modelo base de referencia | Apache 2.0 (modelo base) | Hugging Face |
| Adaptadores LoRA de dominio equivalentes | No disponible | No disponible | No disponible | Variable | Variable |

No se dispone de información suficiente para establecer una comparativa cuantitativa con alternativas concretas de la misma categoría (adaptadores LoRA para ciberseguridad). Los datos de rendimiento del adaptador se limitan al win-rate frente al modelo base.

## Limitaciones y advertencias

- El adaptador no está integrado en el runtime del dashboard EdgeGuard AI; el componente Intelligence del dashboard usa actualmente análisis basado en reglas.
- Las acciones de Guardian y Recovery son solo simuladas; el proyecto no realiza cambios reales de firewall ni restaura sistemas en producción.
- Las métricas reportadas (win-rate 58%, scores 30/70) no equivalen a precisión, recall o exactitud de detección de amenazas.
- El conjunto de entrenamiento es sintético y de solo 800 filas, con distribución 100% tecnología; la generalización a datos reales no está validada.
- El modelo solo está etiquetado en inglés; no se garantiza un comportamiento adecuado en castellano u otros idiomas.
- La licencia es "other"; es necesario revisar los términos del repositorio y del modelo base (Mixtral-8x7B-Instruct-v0.1) antes de uso comercial o redistribución.
- Riesgo de alucinación inherente al modelo base; las salidas deben revisarse por un profesional.
- Uso restringido a sistemas y sitios web con autorización explícita; el autor recomienda entornos controlados y datos sintéticos.
- No debe usarse como única fuente para decisiones de seguridad en producción; se requiere validación independiente con datos reales representativos.
- El proyecto se declara con fines de investigación y educativos.

## Enlaces

- Hugging Face: https://huggingface.co/quanatarabharath17/adaption_web_security_threat_detectio
- Modelo base: https://huggingface.co/mistralai/Mixtral-8x7B-Instruct-v0.1
- Adaption Labs (AutoScientist): https://adaptionlabs.ai
