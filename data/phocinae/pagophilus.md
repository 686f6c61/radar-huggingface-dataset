# Phocinae/Pagophilus

## Resumen

Pagophilus es un modelo de decisión estructurada en chino de 148,7 millones de parámetros, desarrollado por Phocinae. No es un modelo generativo: recibe un estado en JSON y un menú de candidatos, y devuelve una distribución de probabilidad sobre cada candidato junto con el argmax, sin generar ningún token de salida. Está pensado para tareas de elección de un solo paso (tipo `choice`, `score` y `noul`), como seleccionar la siguiente acción en un diálogo orientado a tareas o aplicar una compuerta de permitir/bloquear en flujos de seguridad.

Su relevancia radica en el coste: al ser un modelo discriminativo de 148,7 M de parámetros en fp32, se ejecuta en CPU o GPU local con latencias de decenas de milisegundos, lo que lo hace apto para despliegues on-premise donde no se quiere depender de un LLM generativo para decisiones acotadas. La arquitectura es un transformer MLM bidireccional (d=576, L=26, 9 cabezas, FFN 2.304, vocabulario de 64.000, contexto de 2.048 tokens con RoPE θ=160k) más una cabeza de decisión de 2 capas de encoder y tres embeddings de tipo de pregunta.

El modelo se publica bajo licencia Apache-2.0 y está orientado exclusivamente al chino; el rendimiento en inglés y en dominios cruzados es cercano al azar según el propio autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MLM bidireccional + cabeza de decisión (2 capas de encoder, 3 embeddings de tipo de pregunta, scorer) |
| Parámetros totales | 148.722.049 (backbone 140.408.640 + cabeza 8.313.409), fp32 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (`max_len`); `head_max_len` de 192 para pregunta y candidatos |
| Tipos de cuantización | No disponible (el modelo se distribuye y ejecuta en fp32) |
| Idiomas soportados | Chino (superficie objetivo); inglés solo como prueba de estrés de dominio cruzado, no validado |
| Licencia | Apache-2.0 (código, pesos y tokenizer) |
| Formato de pesos | Pesos PyTorch (librería `pytorch`, código personalizado); tamaño del repositorio 1,8 GB |
| Vocabulario / tokenizer | V=64.000 (`tokenizer/sds64k.json`) |
| Posicional | RoPE θ=160.000, embeddings atados (tied embeddings) |

## Arquitectura y entrenamiento

El backbone es un transformer de tipo masked language model bidireccional con dimensión oculta 576, 26 capas, 9 cabezas de atención de dimensión 64, FFN de 2.304 y vocabulario de 64.000 tokens. Sobre él se añade una cabeza de decisión compuesta por dos capas de encoder transformer, tres embeddings de tipo de pregunta y un scorer que produce una probabilidad por candidato. La entrada se formatea como una línea por pregunta con un campo `state` (objeto JSON o cadena) y un campo `questions` con los candidatos (`criteria`), y la salida es `pred` más `probabilities` por candidato, sin texto libre.

Según la model card, tanto el backbone como la cabeza se entrenaron desde cero, sin pesos de terceros y sin destilación, y las torres de visión y audio no participaron en el entrenamiento. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card sí menciona propiedades de calibración y de invariancia al orden de las opciones (`option-order-invariance`) como rasgos declarados del modelo.

## Capacidades

- Decisión estructurada de un solo paso sobre un menú de candidatos: elección (`choice`), puntuación ordinal (`score`) y compuerta binaria permitir/bloquear (`noul`).
- Salida de distribución de probabilidad por candidato y argmax, con cero tokens de salida generados.
- Adecuado para umbralización y revisión humana gracias a las probabilidades por candidato.
- Soporte declarado de invariancia al orden de las opciones.
- Capacidades de calibración declaradas por el autor (ECE reportado en el conjunto de evaluación).
- Sin soporte de generación de texto libre, razonamiento multi-paso, tool calling, agentes, visión, audio ni código.
- Multilingüe: no; solo chino como idioma objetivo.

## Casos de uso

- Selección de siguiente acción en diálogo orientado a tareas en chino: dado un estado de conversación y un conjunto de acciones candidatas, el modelo devuelve la acción más probable (`sg_action` con 0,9627 en la evaluación del autor), útil para enrutar intenciones en asistentes de atención al cliente.
- Compuerta de seguridad en flujos de agentes: con la tarea `noul` (permitir/bloquear), se puede usar como filtro previo a operaciones sensibles (por ejemplo, borrado de datos) con umbral sobre la probabilidad, dejando la decisión final a revisión humana (`sg_gate` con 0,9761).
- Puntuación ordinal de candidatos: asignar una nota de 1 a 5 a un candidato o resultado según criterios, por ejemplo para priorizar tickets o valorar adecuación de perfiles.
- Reducción de coste en pipelines con LLM: sustituir llamadas a un LLM generativo por este modelo en decisiones acotadas y repetitivas, con latencias de decenas de milisegundos y ejecución local.
- Procesamiento por lotes offline: clasificación y ordenación de grandes volúmenes de decisiones estructuradas en CPU, sin necesidad de GPU.
- Guardrails en producción: filtro de acciones propuestas por un agente antes de ejecutarlas, con probabilidad por candidato para auditar y ajustar umbrales.
- Evaluación de opciones en sistemas de recomendación con menú cerrado: cuando el conjunto de alternativas es pequeño (2–24, dentro de la distribución de entrenamiento), el modelo puntúa cada opción y permite ordenarlas.

## Benchmarks y rendimiento

| Superficie | n | Resultado | 95% CI | CE (soft) | ECE |
|---|---:|---:|---|---:|---:|
| face3q (media de 3 semillas) | 17.317 | 0,8906 (s42 0,8838 / s43 0,8904 / s44 0,8977) | — | — | — |
| face3q mejor semilla individual (s44, cabeza entregada) | 17.317 | 0,8977 | [0,8932, 0,9021] | 0,9306 | 0,0858 |
| sg_gate | 7.317 | 0,9761 | — | — | — |
| sg_action | 7.317 | 0,9627 | — | — | — |
| da_nextact | No disponible (dato truncado en la información) | — | — | — | — |

Latencias reportadas por el autor: GPU fp32 batch 1, p50 de 29,8 ms y p90 de 43,1 ms; CPU con 10 hilos, p50 de 92,5 ms; CPU con 4 hilos simulados, p50 de 164,7 ms. El autor advierte de que la superficie en inglés y en dominios cruzados está cerca de la línea de azar, que las probabilidades son excesivamente confiadas y que la evaluación es de retención en la misma distribución con sesgo de selección de modelo.

## Requisitos de hardware

- VRAM estimada: el modelo en fp32 ocupa aproximadamente 1,8 GB de pesos; con overhead de activaciones y batch pequeño, se puede ejecutar en GPUs con 4 GB o más.
- GPU recomendadas: cualquier GPU moderna con al menos 4 GB de VRAM (RTX 3060, RTX 4090, A100, H100); el modelo es lo bastante pequeño para no requerir hardware de datacenter.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo actual.
- Ejecución en CPU: sí, con latencias de 92,5 ms (10 hilos) a 164,7 ms (4 hilos) en p50 según el autor.
- Opciones de despliegue: el repositorio usa PyTorch con código personalizado (`infer.py`); no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: p50 de 29,8 ms en GPU fp32 batch 1; p90 de 43,1 ms; CPU 10 hilos p50 92,5 ms.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | face3q (media 3 semillas) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Phocinae-Pagophilus-v1 | 148,7 M | 2.048 | 0,8906 | Apache-2.0 | Hugging Face (`Phocinae/Pagophilus`) |
| Phocinae-Sibirica-v1 | 55,9 M | 512 | 0,8874 | No disponible en la información | Hugging Face (`Phocinae/Sibirica`) |

No se dispone de datos de otros modelos comparables de decisión estructurada en la información proporcionada.

## Limitaciones y advertencias

- El rendimiento en inglés y en dominios cruzados está cerca del azar; el modelo solo está validado en chino y en la distribución de entrenamiento.
- Las probabilidades son excesivamente confiadas (ECE de 0,0858 en la mejor semilla), por lo que los umbrales deben calibrarse con datos propios.
- La evaluación es de retención en la misma distribución y presenta sesgo de selección de modelo; los números de la model card deben tomarse con cautela.
- No sirve para generación de texto libre, preguntas abiertas, resumen, traducción, código, planificación multi-paso, uso de herramientas ni orquestación de agentes.
- El conjunto de candidatos debe estar entre 2 y 24, dentro de la distribución de entrenamiento; no está pensado para selección sobre conjuntos grandes.
- La entrada debe caber en 2.048 tokens; el estado se trunca por la cola si se excede.
- No debe usarse para decisiones de alto riesgo totalmente automáticas (médicas, legales, financieras, concesión de crédito o autorizaciones de seguridad) sin revisión humana.
- No dispone de conocimiento factual, información actualizada ni verificación de identidad.
- Antes de aplicar el modelo a dominios como tickets, aprobaciones o salud, es obligatorio reevaluarlo con un conjunto anotado local.
- La licencia Apache-2.0 permite uso comercial, pero el autor exige revisar `MODEL_CARD.md`, `LICENSE`, `NOTICE` y `CREDITS.md` para conocer los términos completos.

## Enlaces

- Hugging Face: https://huggingface.co/Phocinae/Pagophilus
- Modelo ligero hermano: https://huggingface.co/Phocinae/Sibirica
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Repositorio y archivos de la model card: `MODEL_CARD.md`, `LICENSE`, `NOTICE`, `CREDITS.md` (dentro del repositorio de Hugging Face)
- Evaluación JevBench (Epoch 2): recibo `174BB467`, resultados pendientes de publicación por la plataforma
