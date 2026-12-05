# theatechcorporation/amaara-decide-business

## Resumen

amaara-decide-business es un modelo de decisión estructurada de 0,8 mil millones de parámetros desarrollado por The A-Tech Corporation PTY LTD (Queensland, Australia). A diferencia de un modelo generativo convencional, no produce texto: recibe un estado de negocio en formato JSON, una pregunta y un conjunto de opciones, y devuelve una elección acompañada de una probabilidad calibrada para cada opción en un único forward pass. Está afinado a partir de `unsloth/Qwen3.5-0.8B` mediante Unsloth.

El modelo está entrenado específicamente para cuatro familias de flujos de trabajo: atención al cliente, triaje de incidentes de seguridad, procesamiento de facturas y observabilidad de trazas de agentes. No es un modelo de decisión empresarial general; el propio autor documenta que una versión anterior, entrenada sin esos flujos en la mezcla, apenas superaba el azar y perdía frente a una línea base constante en dos de los cuatro casos.

Su relevancia radica en la eficiencia y en la calibración: según la model card, alcanza una precisión media de 0,775 con un ECE de 0,096 y una latencia mediana de 147 ms, superando en ese benchmark a modelos de decisión en la nube de mayor tamaño. La licencia es propietaria (a-tech-license) y el modelo solo declara soporte de inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5 (fine-tuning de `unsloth/Qwen3.5-0.8B`) |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Full merged 16-bit, FP8, GGUF (Q4_K_M, Q8_0 y otras variantes) |
| Idiomas soportados | en (inglés) |
| Licencia | a-tech-license (propietaria, enlazada en el repositorio) |
| Formato de pesos | safetensors (repo principal); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo parte del checkpoint Qwen3.5-0.8B y se afina con Unsloth, que el autor describe como un entrenamiento 2x más rápido. La innovación técnica declarada son unos kernels propios de decisión en Triton/CLEF ("custom Triton/CLEF decision kernels"), orientados a la tarea de scoring estructurado en lugar de generación de texto. El modelo emite una distribución de probabilidad sobre las opciones proporcionadas en un solo forward pass, sin decodificación autoregresiva de prosa.

El conjunto de entrenamiento cubre explícitamente las cuatro familias de flujos evaluadas (`customer_service`, `security_incidents`, `invoice_processing`, `agent_trace_observability`). La model card no detalla el número de tokens, la composición exacta del dataset ni si se emplearon RLHF o DPO. Sí documenta que los estados de entrenamiento y de test no se solapan (verificado por hashing) y que la evaluación se realiza únicamente sobre el split de test, con 200 filas por flujo.

## Capacidades

- Clasificación de decisiones estructuradas: devuelve una opción elegida más una probabilidad calibrada por opción.
- Enrutamiento y disposición de conversaciones de soporte al cliente.
- Triaje de eventos de seguridad.
- Conciliación, detección de duplicados y asignación de severidad en facturas.
- Lectura y evaluación del estado de trazas de agentes (observabilidad).
- Calibración de probabilidades (ECE entre 0,048 y 0,099 según el flujo).
- No genera texto libre ni prosa.
- No se documenta soporte de tool calling ni de razonamiento multi-paso más allá del scoring en un único paso.
- Capacidades multilingües: solo inglés.

## Casos de uso

- Enrutamiento de tickets de soporte: dado el estado JSON de una conversación y las opciones de cola o disposición, el modelo elige el destino con una probabilidad calibrada, útil para priorizar revisiones humanas cuando la confianza es baja.
- Triaje automático de alertas de seguridad: clasifica un evento en niveles de severidad o acciones de respuesta, con latencia de 147 ms que permite integrarlo en un pipeline de alertas en tiempo real.
- Conciliación de facturas: decide si una factura es duplicada, si requiere revisión o su severidad, a partir del estado estructurado del documento.
- Observabilidad de agentes: evalúa si una traza de agente ha terminado correctamente, ha fallado o requiere intervención, como paso de control de calidad en sistemas multiagente.
- Puerta de decisión en flujos automatizados: al devolver probabilidades calibradas, permite fijar umbrales de confianza y derivar a un humano los casos inciertos.
- Despliegue en el borde o en hardware modesto: con 0,8B parámetros y una cuantización Q4_K_M (un tercio del tamaño de Q8_0 según el autor, sin pérdida medible de precisión), cabe en entornos con recursos limitados y ofrece latencia baja.
- Filtrado previo en pipelines de agentes: decidir qué rama de un workflow seguir sin invocar un modelo generativo mayor, reduciendo coste y latencia.

## Benchmarks y rendimiento

Resultados del split de test (200 filas por flujo), con ablaciones de intercambio de estado entre flujos:

| Flujo | Precision | Intercambio mismo flujo | Intercambio otro flujo | Delta | Supera prior constante | ECE |
|---|---|---|---|---|---|---|
| customer_service | 0,830 | 0,497 | 0,413 | +0,417 | +0,240 | 0,048 |
| agent_trace_observability | 0,767 | 0,400 | 0,367 | +0,400 | +0,260 | 0,052 |
| security_incidents | 0,770 | 0,515 | 0,383 | +0,387 | +0,165 | 0,055 |
| invoice_processing | 0,833 | 0,540 | 0,479 | +0,354 | +0,213 | 0,099 |

Comparativa frente al campo público System One (OpenRouter Decisions API):

| Modelo | Precision | ECE | Brier | p50 | McNemar vs v5 |
|---|---|---|---|---|---|
| Amaara Decide v5 (0,8B) | 0,775 | 0,096 | 0,029 | 147 ms | — |
| typesafe/jev-1.14 | 0,750 | 0,089 | 0,032 | 463 ms | p = 0,026 |
| liquid/d1.2 | 0,728 | 0,150 | 0,016 | 612 ms | p < 0,0001 |
| cloudflare/clef-flash | 0,707 | 0,135 | 0,033 | 535 ms | p < 0,0001 |
| inception/mercury-decide | no servido (HTTP 404) | — | — | — | — |

El autor advierte que v5 se entrenó sobre la familia `typed-decisions` y se mide en un split reservado de la misma, mientras que los modelos en la nube no se entrenaron en ese benchmark. Según la model card, frente a clef:27b-cloud el resultado es p ≈ 1e-6 (284 aciertos propios contra 160 del otro modelo) y frente a clef-flash 9,1B, p = 0,022.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 873 millones de parámetros, la inferencia en 16-bit requiere aproximadamente 1,8 GB de pesos, y en Q4_K_M alrededor de 0,5-0,6 GB, más overhead de activaciones y contexto.
- GPU recomendadas: no especificadas por el autor; por tamaño, una RTX 4090 o cualquier GPU consumer con 4-8 GB de VRAM debería ser suficiente.
- Cabe en GPU consumer: sí, previsiblemente en tarjetas con 4 GB o más, aunque el dato no está confirmado en la documentación.
- Opciones de despliegue: llama.cpp mediante el repositorio GGUF (`amaara-decide-business-GGUF`); el repo principal contiene safetensors en 16-bit y FP8. No se documentan vLLM, TGI ni Ollama.
- Latencia: mediana de 147 ms en la comparativa del autor (entorno no especificado); throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Precision (benchmark) | ECE | Latencia p50 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Amaara Decide v5 | 0,8B | 0,775 | 0,096 | 147 ms | a-tech-license (propietaria) | Hugging Face |
| typesafe/jev-1.14 | no disponible | 0,750 | 0,089 | 463 ms | no disponible | OpenRouter Decisions API |
| liquid/d1.2 | no disponible | 0,728 | 0,150 | 612 ms | no disponible | OpenRouter Decisions API |
| cloudflare/clef-flash | 9,1B | 0,707 | 0,135 | 535 ms | no disponible | OpenRouter Decisions API |

La comparación solo es válida dentro del benchmark `typed-decisions`; el autor subraya que los modelos en la nube no se entrenaron en esa distribución y que fuera de ella la ventaja podría reducirse o invertirse.

## Limitaciones y advertencias

- Alcance restringido: solo está entrenado para cuatro familias de flujos; no es un modelo de decisión empresarial general.
- Dependencia de la distribución de entrenamiento: la versión anterior, sin esos flujos en la mezcla, apenas superaba el azar y perdía frente a la línea base constante en dos de cuatro casos.
- El benchmark comparativo es favorable por construcción (entrenamiento y evaluación en la misma familia de datos); falta el experimento fuera de distribución.
- Calibración inferior a typesafe/jev-1.14 (ECE 0,089 frente a 0,096) y Brier peor que liquid/d1.2 (0,029 frente a 0,016).
- Solo inglés; no se documentan capacidades multilingües.
- No genera texto: no sirve para tareas de redacción, resumen o diálogo abierto.
- Riesgo de alucinación no evaluado en la documentación; al ser un modelo de scoring, el riesgo se traslada a decisiones mal clasificadas con confianza alta.
- Licencia propietaria (a-tech-license): es necesario revisar el archivo LICENSE antes de cualquier uso comercial.
- Longitud de contexto no documentada, lo que limita la planificación para estados JSON extensos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/theatechcorporation/amaara-decide-business
- Repositorio GGUF: https://huggingface.co/theatechcorporation/amaara-decide-business-GGUF
- Licencia: https://huggingface.co/theatechcorporation/amaara-decide-business/blob/main/LICENSE
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-0.8B
- Unsloth (herramienta de entrenamiento): https://github.com/unslothai/unsloth
- Comunidad del autor (Skool): https://www.skool.com/open-source-ai-builders-club/about
