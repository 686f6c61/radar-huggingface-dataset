# run-saina/saina-helm-0.8b-GGUF

## Resumen

Saina Helm 0.8B es un modelo de decisión desarrollado por run-saina que no genera texto: responde preguntas tipadas (sí/no, elección única, elección múltiple y valoración) devolviendo probabilidades. El modelo base `run-saina/saina-helm-0.8b` tiene 752.393.024 parámetros y esta versión GGUF está pensada para ejecución en CPU mediante un runner específico sobre llama.cpp. La arquitectura exacta del trunk no se detalla en la información disponible; se sabe que el modelo GGUF contiene únicamente el trunk y que la cabeza de probabilidad (`head.safetensors`) se aplica en Python mediante `helm.py`.

El interés de esta ficha radica en su enfoque poco habitual: en lugar de un modelo conversacional, es un clasificador con soporte de abstención (modo decisión con umbral y margen mínimo), lo que permite integrarlo en pipelines donde se necesita escalar decisiones a un humano cuando la confianza es baja. La versión GGUF permite desplegarlo en entornos sin GPU, a costa de requerir un runner propio (`helm-hidden`) que expone el estado oculto final para una lista de token IDs.

La licencia es Apache 2.0, el repo pesa 2,4 GB y los pesos se distribuyen en dos cuantizaciones: q8_0 (0,8 GB) y f16 (1,5 GB). No se han publicado idiomas soportados ni resultados de benchmarks en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (trunk del modelo base; detalles no disponibles) |
| Parámetros totales | 752.393.024 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | q8_0, f16 (GGUF) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (trunk) + `head.safetensors` (cabeza de probabilidad) |

## Arquitectura y entrenamiento

El modelo es un trunk transformer de 752 millones de parámetros del que no se detallan capa a capa ni el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La innovación principal no está en el trunk sino en la interfaz: el modelo no decodifica texto, sino que calcula una probabilidad por cada opción de una pregunta tipada. La cabeza de probabilidad se distribuye por separado en `head.safetensors` y se aplica en Python, mientras que el GGUF contiene solo el trunk.

El flujo de inferencia requiere compilar un binario específico (`helm-hidden`) contra un commit concreto de llama.cpp (`abeada335e2e78bd3fe63febafab7e900ce75810`), porque la API C que utiliza cambia entre versiones. El runner devuelve el estado oculto final para una lista de token IDs, y `helm.py` aplica la cabeza sobre ese estado. Cada pregunta tipada implica su propio forward pass, por lo que el coste de inferencia escala linealmente con el número de preguntas.

## Capacidades

- Clasificación de preguntas sí/no con probabilidades `yes`, `no` y `confidence`.
- Elección única entre 2 y 255 opciones, con `probabilities`, `selection` y `confidence`.
- Elección múltiple con membresías independientes por opción (2 a 255 opciones).
- Valoración ordinal entre 2 y 10 niveles, con `expected_level` y confianza que penaliza la dispersión entre niveles distantes.
- Modo decisión con umbral (por defecto 0,8) y margen mínimo opcional, que devuelve `None` con un motivo (`below_threshold`, `below_margin`, `tie`) para permitir abstención y escalado.
- Predicción de puntuaciones crudas mediante `model.predict` en modos `single_label` y `multi_label`.
- Entrada de estado en texto plano o JSON.
- No genera texto ni funciona como modelo de chat en `llama-server`, Ollama o LM Studio.
- No se documentan capacidades multilingües, tool calling, agentes ni visión.

## Casos de uso

- Triaje de tickets de soporte: el modelo recibe el texto del ticket como estado y responde preguntas tipadas sobre si se solicita reembolso, qué equipo debe gestionarlo y qué problemas aplican, con umbral de decisión para escalar los casos dudosos a un humano.
- Enrutamiento de correo entrante: clasificación de elección única entre departamentos (facturación, envíos, técnico) usando descripciones por opción, con abstención cuando la confianza cae por debajo del umbral.
- Moderación de contenido con etiquetas múltiples: evaluación independiente de varias categorías de riesgo sobre un mismo texto, aprovechando el modo `multi_choice`.
- Encuestas y feedback estructurado: conversión de comentarios libres en valoraciones ordinales (por ejemplo, urgencia en cuatro niveles) con `expected_level` como medida continua.
- Validación de formularios y datos JSON: el estado puede ser un objeto JSON, lo que permite comprobar consistencia o clasificar registros en pipelines de ingesta.
- Automatización de decisiones con abstención: en flujos donde un error es costoso, el modo decisión con `min_margin` permite que el sistema se declare no concluyente y derive a revisión manual.
- Procesamiento por lotes en CPU: al ser un GGUF de 0,8 GB en q8_0, puede ejecutarse en servidores sin GPU para clasificación masiva de baja latencia por ítem.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo indica que f16 reproduce fielmente el modelo original y que q8_0 es más pequeño y rápido con diferencias de probabilidad ligeramente mayores, manteniendo las opciones principales en sus comprobaciones.

## Requisitos de hardware

- VRAM estimada: no aplica en la ruta CPU; el GGUF q8_0 ocupa 0,8 GB y el f16 1,5 GB en memoria del sistema.
- GPU: no se documenta soporte GPU; la compilación de referencia usa `-DGGML_CUDA=OFF -DGGML_METAL=OFF`.
- Consumer GPU: no se indica compatibilidad; el flujo oficial es CPU.
- Despliegue: no funciona en vLLM, Ollama, LM Studio ni `llama-server`; requiere el runner `helm-hidden` compilado contra el commit de llama.cpp indicado, más `helm.py` en Python con `transformers`, `safetensors`, `numpy` y `huggingface_hub`.
- Latencia y throughput: no disponibles; cada pregunta tipada añade un forward pass adicional.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoría (clasificadores de decisión con cabecera de probabilidad y abstención) en la información disponible.

## Limitaciones y advertencias

- Las probabilidades no están calibradas; es necesario ajustar los umbrales con datos propios.
- Los resultados son sensibles a la redacción de las preguntas y de las descripciones de las opciones.
- Debe evaluarse en la tarea concreta antes de usarlo en decisiones con consecuencias.
- No es un modelo de chat: no genera texto y no funciona en herramientas estándar de inferencia.
- El runner depende de un commit concreto de llama.cpp; actualizar la librería puede romper la compilación.
- Las puntuaciones pueden cambiar entre versiones; conviene fijar una etiqueta (por ejemplo `v1.0`) si se han ajustado umbrales.
- No se documentan idiomas soportados ni sesgos conocidos.
- No se documenta la longitud de contexto, lo que limita la planificación de entradas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/run-saina/saina-helm-0.8b-GGUF
- Modelo base: https://huggingface.co/run-saina/saina-helm-0.8b
- Demo en el navegador: https://huggingface.co/spaces/mendrikarama/saina-helm-decision-demo
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
