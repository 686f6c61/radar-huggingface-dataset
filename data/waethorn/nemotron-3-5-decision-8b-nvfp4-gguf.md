# Waethorn/Nemotron-3.5-Decision-8B-NVFP4-GGUF

## Resumen

Nemotron 3.5 Decision 8B es un modelo de decisión compacto y abierto de 8.490 millones de parámetros desarrollado por NVIDIA Corporation, diseñado específicamente para que agentes de IA tomen decisiones rápidas y fiables: selección de modelos y herramientas, revisión de acciones propuestas, triaje de documentos, tickets y alertas, o determinación de cuándo escalar a un modelo mayor o a una persona. A diferencia de un modelo generativo generalista, lee evidencia suministrada y devuelve elecciones, probabilidades sí/no o puntuaciones de rúbrica en JSON estructurado que el agente puede consumir directamente.

La arquitectura es un Transformer denso Ministral 3 con atención bidireccional, con una longitud máxima de entrada de 131.072 tokens (128K) por lectura del modelo, lo que cubre estado, instrucciones, opciones candidatas y tokens de plantilla. El modelo es post-entrenable: NVIDIA publica recetas abiertas para ajustarlo con ejemplos de flujos de trabajo propios.

Esta ficha corresponde a la conversión a GGUF realizada por el usuario Waethorn del checkpoint NVFP4 oficial de NVIDIA, preservando las capas NVFP4 en una configuración FP8-como-Q8. Es relevante ahora porque permite desplegar el modelo cuantizado en entornos que consumen GGUF (vLLM, SGLang), con un peso aproximado de 7,09 GB (6,60 GiB) más el overhead de inferencia, en GPUs NVIDIA Blackwell con ejecución nativa FP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ministral 3, Transformer denso con atención bidireccional |
| Parametros totales | 8.489.554.198 (8,49B antes de cuantización) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens (128K) por lectura del modelo; los límites de servicio pueden ser inferiores |
| Tipos de cuantizacion | NVFP4 mixto con FP8 y BF16 (ModelOpt): NVFP4 en 139 proyecciones del decodificador, FP8 en 99, BF16 en embeddings, cabeza de salida y normalización. La conversión GGUF preserva NVFP4 en configuración FP8-como-Q8 |
| Idiomas soportados | Inglés y multilingüe |
| Licencia | OpenMDW 1.1 (OpenMDW License Agreement, version 1.1) |
| Formato de pesos | GGUF (repo de conversión); el checkpoint original es NVFP4 y el base es BF16 |

## Arquitectura y entrenamiento

El modelo emplea un Transformer denso Ministral 3 con atención bidireccional, lo que lo hace adecuado para tareas de lectura y clasificación sobre evidencia completa en lugar de generación autoregresiva libre. La entrada puede ser texto o JSON, y la salida es siempre una decisión JSON estructurada. Cada pregunta se procesa en un único forward pass por lectura, y por defecto cada pregunta tiene su propia lectura; existe un modo de throughput que responde varias preguntas en una misma lectura, a costa de precisión frente al modo de precisión por defecto.

La cuantización es un export de precisión mixta del checkpoint BF16 mediante destilación con conciencia de cuantización de NVIDIA ModelOpt: pesos y activaciones NVFP4 en 139 proyecciones del decodificador y FP8 en 99, con embeddings, cabeza de salida y pesos de normalización en BF16. Para fine-tuning se recomienda partir del checkpoint BF16 y, una vez adaptado, cuantizar y exportar de nuevo a NVFP4 si se necesita el despliegue en 4 bits. No se han publicado en la información disponible datos sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Decisión estructurada: devuelve elecciones, probabilidades sí/no o puntuaciones de rúbrica en JSON a partir de evidencia suministrada.
- Clasificación y triaje: documentos, tickets y alertas.
- Selección de modelos y herramientas dentro de un flujo de agente.
- Revisión y gating de acciones propuestas antes de ejecutarlas.
- Escalado: decide cuándo derivar a un modelo mayor o a una persona.
- Procesamiento de entradas en texto o JSON con ventana de hasta 128K tokens por lectura.
- Modo de precisión (una lectura por pregunta, por defecto) y modo de throughput (varias preguntas por lectura).
- Soporte multilingüe, con inglés como idioma principal.
- No se documentan en la información disponible capacidades de visión, audio, tool calling nativo ni etiquetas think.

## Casos de uso

- Enrutado de peticiones entre modelos: el modelo recibe el estado de la conversación y la lista de modelos disponibles y devuelve qué modelo debe atender la siguiente petición, aprovechando su ventana de 128K para incluir historial y criterios de enrutado completos.
- Selección de herramientas en agentes: dado el objetivo del usuario y el catálogo de herramientas con sus esquemas JSON, el modelo devuelve la herramienta adecuada o ninguna, actuando como paso de gating barato antes de invocar un modelo mayor.
- Triaje de tickets de soporte: clasifica cada ticket en categorías y prioridades con puntuación de rúbrica, permitiendo que solo los casos ambiguos o críticos escalen a un modelo grande o a un operario humano.
- Revisión de acciones propuestas: antes de ejecutar una acción generada por un agente (envío de correo, cambio en un sistema, llamada a una API), el modelo evalúa la acción contra políticas y devuelve aprobación o rechazo con probabilidad, reduciendo el riesgo en pipelines automatizados.
- Moderación y clasificación de contenido: con salida JSON de probabilidades sí/no, se integra en pipelines de moderación donde se requiere baja latencia y decisiones auditables.
- Enrutado de alertas en observabilidad: recibe el contexto de una alerta (métricas, logs resumidos, historial) y decide si es ruido, incidente a investigar o escalado inmediato, con la ventana de 128K para adjuntar evidencia extensa.
- Paso de decisión en sistemas multi-agente: como componente desplegado junto a modelos generativos, decide qué subagente actúa en cada turno y cuándo terminar el flujo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 7,09 GB (6,60 GiB) de pesos más el overhead de inferencia; el tamaño del repositorio GGUF es de 7,2 GB.
- GPU recomendadas: NVIDIA Blackwell para ejecución nativa FP4 (el checkpoint original está pensado para GPUs Blackwell con ejecución FP4 nativa).
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada; la ejecución nativa NVFP4 requiere Blackwell, y no se documenta el comportamiento en GPUs consumer anteriores.
- Opciones de despliegue: vLLM y SGLang (etiquetas del repositorio y instrucciones de serving en la model card original); el formato GGUF abre la puerta a otros runtimes GGUF, aunque no se detallan en la información disponible.
- Latencia y throughput: no se publican cifras concretas; la model card menciona un forward pass por lectura y la disyuntiva entre modo de precisión (una lectura por pregunta) y modo de throughput (varias preguntas por lectura).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron 3.5 Decision 8B (NVFP4 GGUF) | 8,49B | 131.072 tokens | Modelo de decisión con salida JSON estructurada | OpenMDW 1.1 | Hugging Face (conversión GGUF de Waethorn) |
| NVIDIA Nemotron 3.5 Decision 8B NVFP4 | 8,49B | 131.072 tokens | Modelo de decisión con salida JSON estructurada | OpenMDW 1.1 | Hugging Face (checkpoint oficial NVIDIA) |
| NVIDIA Nemotron 3.5 Decision 8B BF16 | 8,49B | 131.072 tokens | Modelo de decisión con salida JSON estructurada | OpenMDW 1.1 | Hugging Face (checkpoint base para fine-tuning) |

No se dispone en la información proporcionada de modelos de decisión comparables de otros fabricantes con datos verificables de parámetros, contexto y rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible.
- Riesgo de alucinación: el modelo está diseñado para devolver decisiones estructuradas sobre evidencia suministrada, pero no se publican tasas de error ni evaluaciones de fiabilidad; conviene validar en el propio flujo de trabajo antes de producción.
- Limitaciones de contexto e idioma: la ventana es de 131.072 tokens por lectura, pero los límites de servicio pueden ser inferiores; el inglés es el idioma principal y el soporte multilingüe no está cuantificado.
- Restricciones de licencia: OpenMDW 1.1 permite uso comercial y no comercial según la model card, pero deben revisarse los términos completos del acuerdo.
- Esta ficha corresponde a una conversión GGUF no oficial realizada con herramientas automatizadas por el usuario Waethorn; no es un artefacto publicado por NVIDIA, por lo que la fidelidad de la cuantización respecto al checkpoint NVFP4 oficial no está garantizada por el fabricante.
- La ejecución nativa NVFP4 requiere GPUs NVIDIA Blackwell; en otras GPUs el comportamiento de la conversión GGUF no está documentado.
- Para fine-tuning debe partirse del checkpoint BF16, no de esta conversión cuantizada.
- El modo de throughput reduce la precisión frente al modo de precisión por defecto; debe evaluarse el compromiso en cada carga de trabajo.
- El repositorio no registra descargas ni valoraciones en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Repositorio Hugging Face de esta conversión: https://huggingface.co/Waethorn/Nemotron-3.5-Decision-8B-NVFP4-GGUF
- Checkpoint NVFP4 oficial de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-NVFP4
- Checkpoint BF16 base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16
- NVIDIA API Catalog: https://build.nvidia.com/nvidia/nemotron-3.5-decision-8b
- Página de desarrolladores Nemotron: https://developer.nvidia.com/nemotron
- Receta de fine-tuning NeMo AutoModel Decision: https://docs.nvidia.com/nemo/automodel/recipes-e2e-examples/nemotron-3-5-decision
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Texto de la licencia OpenMDW 1.1 en GitHub: https://github.com/OpenMDW/OpenMDW/blob/main/1.1/LICENSE.OpenMDW-1.1
- Discord de NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
