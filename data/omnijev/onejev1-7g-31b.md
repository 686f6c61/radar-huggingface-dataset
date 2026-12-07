# OmniJev/OneJev1.7g-31B

## Resumen

OneJev1.7g-31B es un modelo de decisión de "Sistema Uno" desarrollado por OmniJev, construido mediante ajuste fino sobre `google/gemma-4-31B-it`. A diferencia de un modelo generativo convencional, recibe un texto de estado junto con un conjunto de preguntas tipadas (sí/no, elección múltiple, puntuación) y devuelve, en un único forward pass, una probabilidad calibrada para cada opción. El resultado no es texto libre, sino una distribución de probabilidad estructurada que puede consumirse directamente en lógica de negocio.

El modelo resuelve el problema de convertir un LLM en un clasificador y decisor fiable sin necesidad de prompts de formato ni de parsear salidas. Al fijar las opciones y calibrar las probabilidades, facilita la integración en pipelines deterministas (enrutado de tickets, triaje, moderación) donde se necesita una confianza numérica en lugar de una respuesta abierta. Sus 31.273.086.512 parámetros (31B) provienen del modelo base de Google, aunque el nombre comercial "1.7g" no se corresponde con el tamaño real de los pesos publicados.

Es relevante ahora porque propone una interfaz distinta para el uso de LLM en producción: en lugar de generar y luego interpretar, el modelo expone directamente una API de decisión tipada servida mediante la librería `flide` (System One API). El repositorio ocupa 62,6 GB y se distribuye con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de google/gemma-4-31B-it); no se detalla la variante exacta |
| Parametros totales | 31.273.086.512 (31B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el repo ocupa 62,6 GB) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-31B-it`, un transformer de 31B parámetros ajustado para instrucciones, y se presenta como un ajuste fino orientado a decisión ("System One"). La model card no especifica el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Tampoco detalla modificaciones estructurales sobre el modelo base: la innovación declarada es la interfaz de salida (probabilidades calibradas por pregunta tipada) más que un cambio arquitectónico.

La técnica destacada es la calibración: el modelo asigna probabilidades a opciones predefinidas y devuelve, según el tipo de pregunta, `noul` (probabilidad de sí), `probabilities` (una por opción en preguntas de elección) o `score` (nivel esperado en preguntas de puntuación). El servicio se expone mediante `flide serve`, que implementa el endpoint `/v1/systemone`. No se documentan detalles sobre decodificación especulativa, atención lineal ni otras optimizaciones.

## Capacidades

- Clasificación y decisión tipada: responde preguntas de tipo sí/no (`noul`), elección múltiple (`choice`) y puntuación ordinal (`score`) con probabilidades calibradas.
- Procesamiento de estado textual: acepta un bloque de estado (por ejemplo, el cuerpo de un ticket) y múltiples preguntas en una sola llamada.
- Salida estructurada por pregunta: devuelve una distribución de probabilidad por opción, apta para umbrales y lógica de enrutado.
- Pipeline declarado como `text-classification`, con tags de `image-text-to-text` heredados del modelo base (no se detalla soporte multimodal efectivo en la model card).
- Servicio vía API HTTP (`/v1/systemone`) mediante la librería `flide`.
- Capacidades multilingües: no disponibles.
- Tool calling, agentes y razonamiento multi-paso: no documentados.

## Casos de uso

- Enrutado de tickets de soporte: el ejemplo de la model card envía el texto del ticket y pregunta a qué equipo asignarlo (`billing`, `tech`, `shipping`, `sales`), obteniendo una probabilidad por equipo que permite enrutar con umbral de confianza.
- Triaje de urgencia: con una pregunta de tipo `score` sobre niveles (`low`, `medium`, `high`, `critical`), el modelo devuelve el nivel esperado y permite priorizar colas de atención según la puntuación.
- Detección de intención de reembolso: una pregunta `noul` ("el cliente quiere el dinero de vuelta") devuelve la probabilidad de sí, útil para disparar flujos de devolución automáticos.
- Moderación de contenido: preguntas tipadas sobre categorías de riesgo permiten obtener probabilidades por clase y aplicar políticas con umbral configurable.
- Clasificación documental por lotes: al resolver varias preguntas en un solo forward pass, sirve para etiquetar documentos con múltiples atributos (tipo, departamento, prioridad) de forma consistente.
- Señal de confianza para sistemas híbridos: las probabilidades calibradas pueden alimentar un segundo modelo o una regla de escalado a revisión humana cuando la confianza cae por debajo de un umbral.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 31B parámetros en safetensors, los pesos en precisión completa ocupan aproximadamente 62 GB; en FP16 rondarían los 62 GB y en cuantización de 8 bits unos 31 GB (estimación por tamaño, no confirmada por el autor).
- GPU recomendadas: para FP16 se requiere al menos una A100 80 GB o H100 80 GB; con cuantización podría caber en una RTX 4090 de 24 GB solo en formatos de 4 bits, no confirmados.
- Cabe en GPU de consumo: no disponible de forma confirmada; el repo de 62,6 GB no es viable sin cuantización en GPUs de 24 GB.
- Opciones de despliegue: `flide serve` (según la model card); no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OneJev1.7g-31B | 31B | no disponible | Decisión tipada con probabilidades calibradas | apache-2.0 | Hugging Face (62 descargas) |
| google/gemma-4-31B-it | 31B | no disponible | LLM generativo instruido | licencia Gemma (no apache-2.0) | Hugging Face |
| Clasificadores BERT de decisión | típicamente <1B | limitado | Clasificación supervisada | variable | Hugging Face |

La comparativa directa con alternativas de la misma categoría (modelos de decisión sobre LLM) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El nombre "1.7g" no coincide con el tamaño real del modelo (31B parámetros); puede inducir a error al estimar requisitos de hardware.
- No se documentan idiomas soportados; el comportamiento multilingüe es desconocido.
- No se publican benchmarks ni métricas de calibración (ECE, Brier, etc.), por lo que la calidad de las probabilidades no está verificada de forma independiente.
- El modelo hereda los sesgos y el riesgo de alucinación del modelo base `gemma-4-31B-it`; la calibración no elimina errores de juicio.
- La licencia declarada es Apache 2.0, pero el modelo base de Google tiene su propia licencia Gemma; conviene verificar la compatibilidad para uso comercial antes de desplegar.
- El ecosistema es muy reciente y con pocas descargas (62) y cero likes: no hay evidencia de uso en producción ni de mantenimiento a largo plazo.
- La dependencia de la librería `flide` y de la API `/v1/systemone` limita la portabilidad frente a stacks estándar (vLLM, TGI).
- No se detalla el contexto máximo, lo que impide planificar entradas largas con garantías.

## Enlaces

- [Hugging Face: OmniJev/OneJev1.7g-31B](https://huggingface.co/OmniJev/OneJev1.7g-31B)
- [Perfil de OmniJev en Hugging Face](https://huggingface.co/OmniJev)
- [Repositorio GitHub OmniJev/OneJev](https://github.com/OmniJev/OneJev)
- [Sitio web del proyecto](https://omnijev.github.io/OneJev/)
- [Librería Flide](https://github.com/OmniJev/Flide)
- [Licencia Apache 2.0 del proyecto](https://github.com/OmniJev/OneJev/blob/main/LICENSE)
- [Modelo base: google/gemma-4-31B-it](https://huggingface.co/google/gemma-4-31B-it)
