# olaverse/PurpleMIST-Mini-1.0

## Resumen

PurpleMIST-Mini-1.0 es un modelo de decisión de tipo "System One" desarrollado por olaverse, diseñado para clasificar y puntuar opciones sobre un estado no estructurado (un mensaje, una incidencia, un registro o una transcripción) en una sola pasada hacia delante. No genera texto: recibe un estado y un conjunto de preguntas tipadas, y devuelve una distribución de probabilidad calibrada para cada respuesta. Es el miembro más pequeño de la familia PurpleMIST, con 1.881.825.088 parámetros reales según los pesos en safetensors, y comparte interfaz con PurpleMIST-Flash-1.0 a menos de una cuarta parte de su tamaño.

El modelo parte del backbone de texto de Qwen/Qwen3.5-2B-Base, al que se le han eliminado la torre de visión y la cabeza de generación de lenguaje, sustituyéndolas por una cabeza pointer de 4,2 millones de parámetros. La arquitectura conserva 24 capas (18 de atención lineal Gated DeltaNet y 6 de atención completa), con un tamaño oculto de 2048. Soporta hasta 32.768 tokens de contexto por pasada y está afinado a peso completo (full fine-tune), no con LoRA.

Su relevancia actual reside en tres puntos: ofrece una precisión zero-shot en inglés de 0,601 en el conjunto LocalLLaMA/typed-decisions, por encima de modelos hasta cuatro veces más grandes como Bongard-mini (7,5B, 0,594) y Jeff-Gemma4-E2B (4,6B, 0,561); está calibrado con un ECE de 0,058 en inglés y 0,050 en ocho lenguas africanas; y es rápido, con una mediana de 46 ms y una media de 67 ms por petición sobre 140.620 peticiones. Está publicado con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido derivado de Qwen3.5 (18 capas de atención lineal Gated DeltaNet + 6 capas de atención completa) con cabeza pointer de decisión |
| Parametros totales | 1.881.825.088 (1,9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 32.768 tokens por pasada; 2.048 por defecto en el cliente `Decider` |
| Tipos de cuantizacion | No disponible (los pesos se almacenan en bf16; el modelo debe ejecutarse en fp32) |
| Idiomas soportados | en, yo, ha, ig, pcm, sw, am, so, zu |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer híbrido que reutiliza el backbone de texto de Qwen/Qwen3.5-2B-Base con 24 capas, de las cuales 18 emplean atención lineal Gated DeltaNet y 6 emplean atención completa, con un tamaño oculto de 2048. Sobre ese backbone se monta una cabeza pointer de 4,2 millones de parámetros: el logit de cada opción se calcula como un producto escalar escalado entre proyecciones (2048 → 1024) de la posición de respuesta y la línea propia de la opción. Se eliminaron la torre de visión y la cabeza de generación de lenguaje del modelo base.

El entrenamiento consistió en un fine-tune completo de todos los pesos (a diferencia de PurpleMIST-Flash-1.0, que usa LoRA). Los datos provienen de los conjuntos olaverse/african-typed-decisions y LocalLLaMA/typed-decisions. El modelo se entrenó con pesos en fp32 y multiplicaciones de matrices en bf16; ejecutarlo íntegramente en bf16 cuesta unos 3 puntos de precisión (0,568 en inglés frente a 0,601). La configuración `purplemist_config.json` declara `inference_dtype: float32` y el cliente `Decider` carga fp32 automáticamente. No se especifica en la información disponible el número de tokens de entrenamiento ni si hubo fases de RLHF o DPO.

## Capacidades

- Clasificación probabilística tipada sobre estados no estructurados: preguntas de tipo `choice` (opciones con nombre), `noul` (enunciado sí/no) y `score` (niveles ordenados).
- Devuelve una distribución de probabilidad calibrada por pregunta en una sola pasada hacia delante; todas las preguntas sobre un mismo estado comparten una única secuencia.
- Soporta cualquier número de opciones por pregunta.
- Manejo automático de desbordamiento de contexto: si las preguntas no caben junto al estado, se reparten en varias pasadas.
- Capacidades multilingües en inglés y ocho lenguas africanas: yoruba (yo), hausa (ha), igbo (ig), pidgin nigeriano (pcm), suajili (sw), amhárico (am), somalí (so) y zulú (zu).
- Servido por HTTP mediante `serve.py` con el formato de petición System One (`POST /v1/systemone`), compatible con la API de decisión de Ollama 0.35+.
- No genera texto libre; no soporta tool calling ni razonamiento multi-paso en el sentido de un LLM generativo.

## Casos de uso

- Triaje de incidencias en atención al cliente: el modelo recibe el mensaje del cliente y clasifica en una sola pasada el equipo responsable (`choice`), si solicita reembolso (`noul`) y la urgencia (`score`), con probabilidades calibradas que permiten priorizar la cola.
- Enrutamiento de tickets en mesas de ayuda: con 32.768 tokens de contexto puede procesar transcripciones o hilos completos y decidir la categoría y el nivel de escalado sin truncar la entrada.
- Moderación y etiquetado de contenido en lenguas africanas: al estar calibrado en yo, ha, ig, pcm, sw, am, so y zu, puede aplicarse a la clasificación de mensajes en plataformas que operan en esos mercados.
- Extracción de decisiones sobre registros estructurados: cualquier objeto serializable en JSON (un registro médico, una ficha de producto, un formulario) sirve como estado, lo que permite puntuar cumplimiento o riesgo con preguntas tipadas.
- Automatización de flujos con la API System One de Ollama: al compartir el endpoint `POST /v1/systemone`, se puede integrar en pipelines existentes construidos para modelos de decisión sin reescribir los clientes.
- Clasificación de bajo coste y baja latencia en producción: con una mediana de 46 ms por petición y 1,9B de parámetros, es adecuado para servicios que necesitan muchas decisiones por segundo sobre una única GPU.
- Análisis de encuestas o feedback abierto: las preguntas de tipo `score` con niveles ordenados permiten obtener la distribución esperada de satisfacción o gravedad sin necesidad de un LLM generativo.

## Benchmarks y rendimiento

Resultados en LocalLLaMA/typed-decisions (zero-shot en inglés), según la model card:

| Modelo | Parametros | Precision | KL | Brier |
|---|---|---|---|---|
| OpenDecider-small | 4B | 0,648 | no disponible | no disponible |
| PurpleMIST-Mini-1.0 | 1,9B | 0,601 | 0,280 | 0,156 |
| Bongard-mini | 7,5B | 0,594 | no disponible | no disponible |
| Jeff-Gemma4-E2B | 4,6B | 0,561 | no disponible | no disponible |
| Jeff-Qwen3.5-2B | 2,2B | 0,511 | no disponible | no disponible |
| Prior (input-blind) | no disponible | 0,470 | no disponible | no disponible |

Calibración: ECE de 0,058 en inglés y 0,050 en el conjunto de ocho lenguas africanas. En ejecución íntegra en bf16 la precisión en inglés baja a 0,568. Latencia medida sobre 140.620 peticiones de todas las longitudes, de una en una en una GPU: mediana de 46 ms y media de 67 ms por petición.

## Requisitos de hardware

- Memoria: aproximadamente 7,5 GB en fp32, según la model card; los pesos se almacenan en bf16 (repositorio de 3,8 GB), pero la inferencia recomendada es fp32.
- GPU recomendadas: el modelo se validó en fp32 sobre una GPU de 96 GB para el contexto completo de 32.768 tokens; para contextos cortos (2.048 tokens por defecto) basta con una GPU con al menos 8-10 GB de VRAM.
- GPU de consumo: cabe en tarjetas consumer con 8 GB o más en fp32 para contextos cortos; no se especifica compatibilidad con cuantizaciones de 4 bits.
- Despliegue: transformers >= 5.19 con el cliente `Decider` incluido en el repositorio; servidor HTTP local mediante `serve.py` (`POST /v1/systemone`); compatible con la API de decisión de Ollama 0.35+. No se mencionan vLLM, TGI ni llama.cpp.
- Aceleración opcional: `flash-linear-attention` y `causal-conv1d` para las capas de atención lineal.
- Latencia: mediana de 46 ms y media de 67 ms por petición en una GPU, procesando una petición a la vez; el servidor atiende una petición cada vez.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Precision (typed-decisions) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PurpleMIST-Mini-1.0 | 1,9B | Modelo de decisión System One | 0,601 | Apache 2.0 | Hugging Face |
| PurpleMIST-Flash-1.0 | no disponible (mayor que Mini) | Modelo de decisión System One con LoRA | no disponible | no disponible | Hugging Face |
| Bongard-mini | 7,5B | Modelo de decisión | 0,594 | no disponible | no disponible |
| Jeff-Gemma4-E2B | 4,6B | Modelo de decisión | 0,561 | no disponible | no disponible |
| OpenDecider-small | 4B | Modelo de decisión | 0,648 | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre, no soporta tool calling ni razonamiento multi-paso; solo puntúa opciones predefinidas.
- Debe ejecutarse en fp32 para obtener la precisión publicada; en bf16 pierde unos 3 puntos (0,568 frente a 0,601 en inglés).
- La precisión zero-shot en inglés (0,601) queda por debajo de OpenDecider-small (4B, 0,648), un modelo del doble de tamaño.
- El contexto por defecto del cliente `Decider` es de 2.048 tokens; para entradas largas hay que pasar `max_len=32768` explícitamente, lo que incrementa el uso de memoria.
- El servidor `serve.py` procesa una petición a la vez, lo que limita el throughput en despliegues concurrentes.
- La cobertura lingüística se limita al inglés y ocho lenguas africanas; no se documenta soporte para castellano ni otras lenguas.
- No se han publicado datos sobre sesgos, riesgo de alucinación en el sentido generativo (no aplica directamente, pero sí puede haber errores de calibración en distribuciones fuera de dominio) ni restricciones adicionales de uso comercial más allá de la licencia Apache 2.0.
- No se dispone de información sobre cuantizaciones de 4 u 8 bits ni sobre el número de tokens de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/PurpleMIST-Mini-1.0
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- PurpleMIST-Flash-1.0: https://huggingface.co/olaverse/PurpleMIST-Flash-1.0
- Dataset de evaluación: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
- Dataset de entrenamiento: olaverse/african-typed-decisions (referenciado en la model card, sin URL directa disponible)
