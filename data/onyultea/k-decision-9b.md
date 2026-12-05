# ONYULTEA/K-Decision-9B

## Resumen

K-Decision-9B es un modelo especializado en la toma de decisiones estructuradas, desarrollado por ONYULTEA y publicado como su primera release pública. No es un modelo conversacional al uso: parte del modelo base Qwen/Qwen3.5-9B y se afina para recibir un estado (texto libre) junto con un conjunto de preguntas tipadas y devolver, en una sola pasada hacia delante, distribuciones de probabilidad calibradas sobre las opciones de respuesta de cada pregunta. El modelo no genera texto; predice únicamente los logits de los símbolos de respuesta asociados a cada campo.

La propuesta encaja en el paradigma que el autor denomina "System One": un motor de decisión ligero que sustituye bucles de decodificación por una predicción única y determinista de todos los campos de un esqueleto JSON. Con 8.953.803.264 parámetros (aproximadamente 9B) y pesos en safetensors, está orientado a tareas de enrutamiento, clasificación zero-shot, triaje y control de herramientas en agentes, con especial énfasis en coreano y soporte de inglés.

Su relevancia actual reside en la combinación de tres elementos poco habituales: decisiones tipadas con probabilidades que suman uno por construcción, calibración por tipo de pregunta (choice/noul) y un coste de inferencia bajo (una sola pasada, latencia p50 declarada de 168 ms). La licencia Apache-2.0 facilita su adopción comercial, aunque el alcance funcional está deliberadamente acotado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3.5-9B, tag `qwen3_5_text`) |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como ventana formal; el estado de entrada admite hasta 6.000 caracteres |
| Tipos de cuantizacion | Entrenamiento con LoRA en int8; el autor indica que 4 bits degrada la precisión de probabilidad. Pesos publicados en safetensors (bf16 en el ejemplo de carga) |
| Idiomas soportados | Coreano (ko), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 18,2 GB) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3.5-9B, un transformer decoder-only, y se afina mediante LoRA con rango 32 en precisión int8 sobre una única GPU de consumo de 24 GB. La innovación central es el mecanismo de "marker single-pass": se añade al prompt un esqueleto JSON con marcadores (`{"route":□,"urgent":□}`) y el logit inmediatamente anterior a cada marcador predice el campo correspondiente, de modo que todos los campos se resuelven en una sola pasada sin bucle de decodificación. La decodificación restringida limita el softmax a los símbolos legales de respuesta (A–Z para preguntas de elección, Y/N para preguntas de sí/no), lo que garantiza probabilidades que suman uno sobre todas las opciones.

La calibración se realiza ajustando una temperatura por tipo de pregunta (choice/noul) sobre datos de retención, optimizando Brier y ECE; el autor declara un ECE en torno a 0,001 en el holdout por dominio. Los datos de entrenamiento combinan aproximadamente 28.000 registros sintéticos del dominio de la vida cotidiana coreana (20 servicios gubernamentales, triaje médico, atención al cliente de compras, infraestructura, educación, entorno laboral y control de herramientas de agentes, con aumentación de registro honorífico/coloquial, erratas y jerga), junto con muestras de tasksource-jev-typed-decisions (CC-BY-4.0), destilación multilingüe con etiquetas blandas de profesor (Apache-2.0) y un pool de decisiones de herramientas (CC-BY-4.0). Se incluye además una tarea de cumplimiento normativo sobre documentos de reglamentos universitarios públicos.

## Capacidades

- Clasificación zero-shot y toma de decisiones tipadas: preguntas de elección con entre 2 y 26 opciones y preguntas de sí/no (`noul`).
- Predicción de todos los campos de un esqueleto JSON en una sola pasada, sin generación de texto libre.
- Probabilidades calibradas por opción, utilizables como puntuaciones de confianza para umbrales operativos.
- Enrutamiento y triaje: asignación de casos a departamentos o categorías con distribución de probabilidad.
- Control de herramientas en agentes: decisión de invocar o no una herramienta concreta (tool gating).
- Cumplimiento normativo: enrutamiento temático, detección de violación de umbrales numéricos y aplicabilidad sobre documentos de reglamentos.
- Capacidades multilingües limitadas a coreano e inglés.
- Compatibilidad con clientes System One / Jev y con el kit de reproducción de Decision Index.
- Rechazo honesto: entradas fuera de límites devuelven `Unsupported` con HTTP 422.
- No dispone de tool calling generativo, agentes multi-paso autónomos, visión ni audio según la información disponible.

## Casos de uso

- Enrutamiento de incidencias en atención ciudadana: el modelo recibe la descripción del caso (por ejemplo, olor a gas en un centro de llamadas) y devuelve la distribución sobre departamentos competentes, lo que permite dirigir el ticket con un umbral de confianza configurable.
- Triaje médico administrativo: clasificación de síntomas o solicitudes en categorías de urgencia y servicio, con probabilidades calibradas que permiten derivar a revisión humana cuando la confianza es baja.
- Atención al cliente de comercio electrónico: decisión tipada sobre tipo de reclamación, urgencia y departamento responsable a partir de mensajes con erratas, jerga o registro coloquial, gracias a la aumentación del entrenamiento.
- Control de herramientas en pipelines de agentes: decidir en una sola pasada si el agente debe invocar una herramienta concreta, reduciendo la latencia frente a un LLM generativo que tendría que producir texto y parsearlo.
- Cumplimiento normativo documental: evaluación de si una solicitud cumple umbrales numéricos o es aplicable según reglamentos universitarios o administrativos, con salida estructurada y probabilística.
- Moderación y clasificación de seguridad en trazas de agentes: etiquetado de trazas con preguntas tipadas sobre dominios de seguridad, informática o facturación, útil para auditoría automatizada.
- Servicio de clasificación de alto volumen: con latencia p50 declarada de 168 ms y cero errores sobre 140.000 peticiones en el suite público, es adecuado para endpoints de decisión con requisitos de throughput y estabilidad.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Metrica | Resultado | Escala |
|---|---|---|---|
| LocalLLaMA typed-decisions (test, 400 casos / 2.000 decisiones, fitted) | accuracy | 0,818 | Agentes, seguridad, informática, facturación (4 dominios, 5 preguntas cada uno) |
| KoBEST 5-task conversion (boolq/copa/hellaswag/sentineg/wic) | accuracy | 0,866 | 2.600 items |
| Korean Life-Domain Holdout | accuracy | 0,997 | 7 dominios (admin, médico, CS de compras, infraestructura, educación, trabajo, agentes) |
| korean-jev-decision-index | accuracy | 0,635 | 64 fuentes de benchmark coreano, 3.000 items |
| University Regulation Compliance | accuracy | 0,791 | Tarea novedosa (3 documentos de reglamentos) |
| Decision Index 0.3 public suite | índice | 30,7 (raw 44,8) | 140.000 peticiones, 0 errores, p50 168 ms |
| KMMLU (conocimiento del mundo) | accuracy | 45,4 % | Base 9B tras fine-tuning (+22 pp sobre zero-shot 23,4 %) |

## Requisitos de hardware

- VRAM estimada: en bf16, los 8,95B parámetros ocupan aproximadamente 18 GB, por lo que encajan en una GPU de 24 GB; en int8, alrededor de 9-10 GB más overhead.
- GPU recomendadas: el autor entrenó y sirvió el modelo en una única GPU de consumo de 24 GB; para producción de alto volumen son adecuadas A100, H100 o L40S.
- GPU de consumo: sí cabe en tarjetas de 24 GB (por ejemplo, RTX 4090 o RTX 3090) en bf16 o int8.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM`; servidor propio `/v1/systemone` del repositorio `github.com/onyultea/k-decision` (`src/serve_systemone.py`). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: p50 de 168 ms declarado en el suite público de 140.000 peticiones con 0 errores; no se especifica el hardware de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| K-Decision-9B | 8,95B | estado hasta 6.000 caracteres | Decisiones tipadas en una pasada, probabilidades calibradas | Apache-2.0 | Hugging Face, 113 descargas |
| Qwen3.5-9B (base) | ~9B | no disponible | LLM generativo decoder-only | no disponible en esta ficha | Hugging Face |
| LLM generativos de ~9B para clasificación | ~7-9B | variable | Generación de texto + parseo posterior | variable | amplia |

La comparación directa con alternativas específicas de decisión estructurada no está disponible en la información proporcionada. Frente a su modelo base, K-Decision-9B renuncia a la generación de texto a cambio de predicción única, calibración explícita y menor latencia por consulta.

## Limitaciones y advertencias

- Alcance funcional acotado: no genera texto; solo responde a preguntas tipadas con opciones predefinidas.
- Límites de entrada: máximo 26 opciones por pregunta de elección y estados de hasta 6.000 caracteres; lo que exceda devuelve `Unsupported`.
- Conocimiento del mundo limitado: KMMLU del 45,4 %, propio de un base de 9B; no es fiable como fuente de conocimiento factual.
- Idiomas: solo coreano e inglés; el rendimiento en castellano no está evaluado ni garantizado.
- Calibración declarada por el autor y benchmarks no verificados de forma independiente (marcados como `verified: false`).
- Una probabilidad alta no garantiza corrección; se recomienda operación con umbrales y revisión humana en decisiones de alto impacto (medicina, credenciales, contratación).
- Riesgo de sesgo derivado de los datos sintéticos y de las fuentes coreanas utilizadas en el entrenamiento.
- Licencia Apache-2.0 sobre los pesos, derivada de Qwen3.5-9B; conviene revisar las condiciones del modelo base para uso comercial.
- Ecosistema joven: 113 descargas y 1 like en el momento de la ficha, primera release pública (v0.1), sin validación externa conocida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ONYULTEA/K-Decision-9B
- Sitio del autor: https://onyultea.kr
- Repositorio de código de entrenamiento y evaluación: https://github.com/onyultea/k-decision
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
