# taylonmcfly/ExistenceCode-Falcon-3.09B-Standard-RU

## Resumen

ExistenceCode Falcon 3.09B Standard RU es un ajuste fino del modelo tiiuae/Falcon-H1-3B-Instruct, desarrollado por el usuario taylonmcfly. Está orientado a conversaciones cortas en ruso: consejo, prompts creativos y diálogo fundamentado en registros de un personaje. El modelo integra componentes adicionales sobre la base Falcon H1: actualizaciones de bajo rango (rank-12) en las cuatro últimas capas, proyecciones de memoria y un router de diálogo, todo empaquetado en un único checkpoint de 3.090.939.287 parámetros (6,2 GB en safetensors).

El objetivo declarado es ofrecer respuestas de personaje coherentes y con recuperación de evidencia a partir de registros SQLite opcionales. La evaluación publicada es subjetiva y de muestra pequeña: en la revisión original de desarrollo, un revisor automático aceptó 27 de 40 respuestas abiertas, el modelo devolvió la evidencia correcta en 9 de 10 sondas de recuperación y pidió aclaración en 10 de 10 tras eliminar el registro correcto.

Es relevante para desarrolladores que necesiten un modelo pequeño (3B) de diálogo en ruso con arquitectura personalizada y soporte de memoria persistente, aunque su licencia Falcon y la necesidad de un cargador propio (no AutoModel genérico) condicionan su adopción en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | falcon_h1 (Falcon H1 con arquitectura personalizada: actualizaciones de bajo rango, proyecciones de memoria y router de diálogo) |
| Parámetros totales | 3.090.939.287 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens de presupuesto de entrada en el wrapper GameChat (contexto base no disponible) |
| Tipos de cuantización | GGUF (directorio opcional incluido en el repo); cuantizaciones específicas no disponibles |
| Idiomas soportados | ruso (ru) |
| Licencia | falcon-llm-license (otra; enlace en la model card) |
| Formato de pesos | safetensors (model.safetensors), GGUF opcional |

## Arquitectura y entrenamiento

El modelo parte de Falcon-H1-3B-Instruct y añade una arquitectura personalizada que el autor describe como falcon_h1: actualizaciones de bajo rango de rango 12 aplicadas a las cuatro últimas capas, proyecciones de memoria y un router de diálogo. Todo ello se consolida en un único checkpoint de 3.090.939.287 parámetros, sin requerir un segundo modelo de lenguaje. El cargador propio (módulo `existence`) implementa la arquitectura; los cargadores genéricos de AutoModel omiten los componentes adicionales.

El ajuste se realizó sobre el dataset taylonmcfly/ExistenceCode-Falcon-Dialogues-Standard-RU. Se seleccionó la época 5 de 9; un experimento posterior de preference tuning quedó excluido. No se especifican el número de tokens de entrenamiento, la composición detallada del dataset ni si se emplearon RLHF o DPO. El wrapper GameChat mantiene como máximo tres intercambios previos dentro de un presupuesto de 1.024 tokens y admite persistencia de registros de personaje en un fichero SQLite.

## Capacidades

- Generación de texto en ruso con foco en diálogo conversacional.
- Diálogo fundamentado en registros de personaje (recuperación de evidencia y petición de aclaración cuando el registro falta).
- Mantenimiento de rol y coherencia de personaje en respuestas cortas.
- Consejo y prompts creativos.
- Memoria conversacional de hasta tres intercambios previos dentro del presupuesto de 1.024 tokens.
- Persistencia opcional de registros mediante fichero SQLite.
- No se documentan tool calling, function calling, agentes, visión, audio ni modo thinking.

## Casos de uso

- Atención al cliente automatizada en ruso: el wrapper GameChat gestiona turnos cortos con hasta tres intercambios previos en 1.024 tokens, adecuado para consultas breves de soporte con las limitaciones de contexto señaladas.
- Diálogo de personaje en videojuegos: el router de diálogo y las proyecciones de memoria permiten respuestas de rol cohesionadas con registros por personaje almacenados en SQLite.
- Asistentes de consejo breve en ruso: el modelo está ajustado para respuestas de una o dos frases tras un prompt de consejo, lo que encaja en interfaces de chat rápidas.
- Generación creativa de prompts: útil para redacción creativa breve en ruso, siempre que se valide la coherencia del personaje.
- Recuperación asistida de hechos del personaje: en sondas de recuperación el modelo devolvió la evidencia correcta en 9 de 10 casos y pidió aclaración en 10 de 10 sin registro, lo que permite escenarios de verificación de registros.
- Prototipado de investigación en arquitecturas personalizadas sobre Falcon H1: el checkpoint único y el cargador propio facilitan experimentos con actualizaciones de bajo rango y router de diálogo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El autor reporta resultados del checkpoint completo en Colab sobre una NVIDIA Tesla T4, por lo que cabe en una GPU consumer con 16 GB de VRAM.
- VRAM estimada: no disponible más allá de la observación de que funciona en T4 (16 GB); el checkpoint completo ocupa 6,2 GB en safetensors.
- GPU recomendadas: Tesla T4 (probado); GPU consumer con al menos 16 GB de VRAM como mínimo funcional; H100/A100 no se reportan.
- Opciones de despliegue: el autor indica que use el cargador propio (`existence.load_model`); los AutoModel genéricos omiten los componentes adicionales. Se incluye un directorio GGUF opcional, aunque el autor advierte de que los resultados reportados no miden la calidad GGUF. vLLM, llama.cpp, Ollama y TGI no se mencionan como soportados.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|
| ExistenceCode Falcon 3.09B Standard RU | 3.090.939.287 | 1.024 tokens (wrapper) | ruso | falcon-llm-license | Evaluación subjetiva: 27/40 respuestas aceptadas; 9/10 sondas de recuperación |
| tiiuae/Falcon-H1-3B-Instruct (modelo base) | no disponible | no disponible | multilingüe | falcon-llm-license | no disponible |
| Modelos de diálogo en ruso de ~3B | no disponible | no disponible | ruso | variable | no disponible |

## Limitaciones y advertencias

- Licencia falcon-llm-license: revise los términos en el enlace de la model card antes de uso comercial.
- Requiere cargador personalizado (`existence`): AutoModel genérico omite actualizaciones de bajo rango, proyecciones de memoria y router de diálogo, por lo que no se obtendría el comportamiento reportado.
- La evaluación es subjetiva, con muestras pequeñas (40 y 24 respuestas) y un solo revisor; el autor lo reconoce como limitación de las conclusiones.
- Los 40 prompts originales se usaron durante el desarrollo, por lo que la validación está contaminada.
- El contexto efectivo está limitado por el wrapper: máximo tres intercambios previos en un presupuesto de 1.024 tokens.
- Posibles fallos documentados por el autor: confusión de hablantes, invención de detalles y preguntas innecesarias en respuestas abiertas.
- El modelo está orientado exclusivamente a ruso; no se reportan capacidades multilingües.
- La calidad del GGUF incluido no está medida; los resultados reportados se refieren al checkpoint completo.
- El autor advierte de que los resultados no miden el rendimiento en juego real.
- Riesgo de alucinación en registros de personaje: una cita solo es tan fiable como la evidencia suministrada.
- Modelo de investigación (inference: false en la model card); sin descargas ni adopción comunitaria confirmada.
- Utilice SQLite solo con información apropiada para el personaje.

## Enlaces

- Hugging Face: https://huggingface.co/taylonmcfly/ExistenceCode-Falcon-3.09B-Standard-RU
- Colección: https://huggingface.co/collections/taylonmcfly/existencecode-falcon-6b36b392e4e58d349414f1f7
- Dataset de entrenamiento: https://huggingface.co/datasets/taylonmcfly/ExistenceCode-Falcon-Dialogues-Standard-RU
- Modelo base: https://huggingface.co/tiiuae/Falcon-H1-3B-Instruct
- Licencia: https://falconllm.tii.ae/falcon-terms-and-conditions.html
- Checkpoint completo: ./model.safetensors (dentro del repo)
