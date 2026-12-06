# nexiloopofficial/nexi-juice-v1-GGUF

## Resumen

NEXI-Juice v1 es un modelo de lenguaje de 1.881.825.088 parámetros (clase 2B) especializado en una única tarea: generar especificaciones de dirección creativa para diseño web a partir de un brief. Lo desarrolla nexiloopofficial dentro del ecosistema NEXI y se distribuye en formato GGUF con cuantización Q4_K_M de aproximadamente 1,3 GB. No genera HTML ni CSS: produce un documento JSON con concepto, mood, roles de paleta, escala tipográfica, sistema de espaciado, estructura de layout, hooks de copy, restricciones anti-slop y movimientos distintivos que un modelo de código (como NEXI-4) ejecuta después.

La premisa arquitectónica del autor es que la calidad del diseño reside en la dirección y no en la ejecución, de modo que un modelo de dirección puede ser pequeño y ejecutarse íntegramente en local. El modelo se entrenó mediante destilación LoRA a partir de especificaciones generadas por un profesor de razonamiento de mayor tamaño (Inkling-2-Mini) sobre briefs diversos, complementadas con QA de principios de diseño (disciplina de escala tipográfica, sistemas de espaciado, cohesión de paleta, anti-slop).

Es relevante ahora porque propone un patrón de descomposición de tareas: separar la "intuición" de diseño del motor de código, permitiendo que la fase creativa corra en hardware de consumo con unos 2 GB de RAM mientras el modelo de código asume la generación del marcado. El autor declara explícitamente que es una prueba de concepto y no una paridad con modelos de diseño propietarios como Gestalt.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (transformer, inferido por el formato GGUF; no confirmado en la model card) |
| Parámetros totales | 1.881.825.088 (~1,88B) |
| Parámetros activos | no disponible (no es MoE según la información proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M (tamaño ~1,3 GB); no se documentan otras |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 1,3 GB); pesos originales en safetensors según el dato de parámetros |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna más allá de que se trata de un modelo de clase 2B destilado. El entrenamiento se realizó mediante LoRA distillation: un profesor de razonamiento de gran tamaño (Inkling-2-Mini) generó especificaciones de dirección de diseño para briefs diversos, y esas salidas, junto con QA de principios de diseño, sirvieron para ajustar el modelo pequeño. Los datos de entrenamiento se reformatearon en un estilo "razonamiento y luego respuesta limpia", lo que sugiere un formato de salida que separa el proceso de pensamiento del JSON final.

La innovación técnica destacable no está en la arquitectura sino en el planteamiento de producto: destilar la capacidad de dirección creativa en un modelo local de ~2 GB que actúa como módulo de "gusto" dentro de un pipeline donde otro modelo ejecuta el código. El autor cita como referencia conceptual a Gestalt (Contra Frontier Design Benchmark #1, acceso por invitación), que también separa planificación de diseño y dirección de modelos de código. No se documentan número de tokens de entrenamiento, composición exacta del dataset ni detalles sobre RLHF o DPO.

## Capacidades

- Generación de especificaciones de dirección creativa en JSON a partir de un brief de diseño.
- Producción de concepto, mood, roles de paleta, escala tipográfica, sistema de espaciado y estructura de layout.
- Generación de hooks de copy y restricciones anti-slop.
- Salida en estilo razonamiento seguido de respuesta limpia (etiquetas think en el formato de entrenamiento).
- Enfoque específico en diseño web, mockups de producto y landing pages.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso más allá del formato razonamiento-respuesta.
- Capacidades multilingües: no disponibles (idiomas no declarados).
- No se documentan capacidades de visión, audio ni modo thinking explícito más allá del formato de entrenamiento.

## Casos de uso

- Generación de landing pages en local: dado un brief de producto, el modelo emite un spec JSON que un modelo de código convierte en HTML/CSS, todo el pipeline en hardware de consumo con ~2 GB de RAM para la fase de dirección.
- Prototipado rápido de mockups: el spec de layout, escala tipográfica y paleta sirve como contrato entre diseñador y desarrollador antes de escribir código.
- Módulo de "taste" en pipelines de generación web automatizada: se inserta antes del modelo de código para elevar la calidad del resultado, con una mejora medida de +7,3 puntos en rúbrica de diseño según el autor.
- Enseñanza de principios de diseño: las salidas incluyen disciplina de escala tipográfica, sistemas de espaciado y cohesión de paleta, útiles como material didáctico reproducible.
- Generación de variantes de dirección creativa: ejecutar el modelo varias veces sobre el mismo brief produce specs alternativos para explorar conceptos antes de comprometerse con uno.
- Evaluación reproducible de calidad de diseño: el harness y la rúbrica del repo NEXI-Models-Drivers permiten medir el impacto de un spec frente a la ausencia de él con el mismo modelo de código.
- Integración en herramientas de diseño asistido: el JSON estructurado encaja en editores o generadores que consumen tokens de diseño (colores, espaciado, tipografía) de forma programática.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre 5 briefs retenidos (disjuntos del entrenamiento), con el mismo modelo de código (NEXI-4) ejecutando con y sin spec de Juice:

| Condición | Puntuación media (rúbrica de diseño, /100) |
|---|---|
| Base (sin spec) | 35,3 |
| Dirigido por Juice | 42,6 |
| Delta | +7,3 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los resultados anteriores son de rúbrica de diseño propia, reproducibles según el autor mediante eval_results.json y el harness del repo NEXI-Models-Drivers.

## Requisitos de hardware

- VRAM/RAM estimada: ~2 GB de RAM para la cuantización Q4_K_M, según la model card.
- GPU recomendadas: no especificadas; por tamaño, cualquier GPU consumer con 4 GB o más de VRAM es suficiente.
- Cabe en GPU consumer: sí, con amplio margen (RTX 3060, RTX 4060, RTX 4090, etc.).
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF; el tag endpoints_compatible sugiere compatibilidad con endpoints de inferencia estándar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NEXI-Juice v1 | ~1,88B | no disponible | Dirección de diseño (spec JSON) | Apache 2.0 | Público en Hugging Face |
| Gestalt (Contra) | no disponible | no disponible | Dirección de diseño + código | no disponible | Invitación (beta cerrada) |
| Modelos de código generalistas (p. ej. clase 2B) | ~2B | variable | Generación de código | variable | Público |

La comparación directa con Gestalt no es posible porque es de acceso por invitación, como reconoce el propio autor. Frente a modelos de código generalistas, la diferencia es de especialización: Juice no ejecuta código, solo produce la dirección. No se dispone de datos de benchmarks comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Es una prueba de concepto (v1); el autor no reclama paridad con Gestalt ni con modelos de diseño propietarios.
- La calidad final de las páginas depende del modelo de código que ejecuta el spec; Juice solo dirige.
- Los benchmarks son de rúbrica propia sobre 5 briefs, una muestra pequeña y no comparable con estándares externos.
- Riesgo de alucinación en los specs: al ser un modelo pequeño destilado, puede generar combinaciones de paleta, tipografía o espaciado incoherentes que el modelo de código replicará sin filtro.
- Sesgos: no documentados; al entrenarse con salidas de un profesor concreto, puede heredar el estilo y los sesgos estéticos de ese profesor.
- Idiomas no declarados; el soporte multilingüe no está garantizado.
- Longitud de contexto no documentada, lo que limita el tamaño de brief que puede procesar.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre idoneidad en producción.
- Cero descargas y cero likes en el momento de la consulta: ecosistema y validación comunitaria inexistentes.

## Enlaces

- Hugging Face: https://huggingface.co/nexiloopofficial/nexi-juice-v1-GGUF
- Repositorio del harness y rúbrica (NEXI-Models-Drivers, carpeta nexi-juice/): mencionado en la model card, sin URL directa disponible
- Model card de referencia Gestalt (Contra): no disponible como enlace público (acceso por invitación)
