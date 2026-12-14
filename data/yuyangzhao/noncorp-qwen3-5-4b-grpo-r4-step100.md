# YuyangZhao/NonCorp-Qwen3.5-4B-GRPO-R4-Step100

## Resumen

NonCorp-Qwen3.5-4B-GRPO-R4-Step100 es un ajuste fino del modelo multimodal Qwen3.5-4B llevado a cabo por el autor independiente YuyangZhao dentro del experimento NonCorp. El modelo actúa como comprador ("buyer") en negociaciones simuladas y fue entrenado mediante aprendizaje por refuerzo (GRPO, Group Relative Policy Optimization) contra un vendedor fijo, el Qwen3.5-27B. El checkpoint corresponde al paso 100 del optimizador de la ronda 4 del experimento, por lo que es una instantánea intermedia de un proceso de entrenamiento más amplio.

El problema que aborda es la negociación automatizada bajo una restricción presupuestaria dura: el agente debe cerrar acuerdos sin superar un límite de gasto, y la función de recompensa penaliza terminar sin acuerdo. Se trata de un modelo de investigación sobre regateo simulado, no de un modelo generalista de producción. Al derivar de Qwen3.5-4B conserva la arquitectura y el pipeline image-text-to-text del modelo base, con 5.174.964.736 parámetros según los metadatos del Hub y un repositorio de 10,4 GB en safetensors.

La relevancia es acotada pero clara para quien investiga RL aplicado a agentes: el checkpoint permite reproducir y auditar una política de negociación entrenada con rollouts síncronos y grupos de ocho negociaciones completas por escenario, sin supervisión auxiliar sobre el coste o el siguiente movimiento del vendedor. La licencia Apache 2.0 facilita su reutilización experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Qwen3.5-4B (image-text-to-text) |
| Parametros totales | 5.174.964.736 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer multimodal del pipeline image-text-to-text, y se ajusta con GRPO (Group Relative Policy Optimization). En cada paso, un grupo de ocho negociaciones completas del mismo escenario se compara de forma relativa para estimar la ventaja de cada trayectoria, con rollouts síncronos contra un vendedor fijo basado en Qwen3.5-27B. La recompensa incorpora una penalización explícita por finalizar sin acuerdo, lo que empuja la política hacia el cierre de tratos dentro del presupuesto.

No se proporcionan datos sobre el volumen de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO adicionales. Tampoco hay información sobre innovaciones arquitectónicas propias: el interés técnico reside en el procedimiento de RL y en la configuración del entorno de negociación, no en cambios estructurales del modelo base. El checkpoint excluye el estado del optimizador y los registros de entrenamiento, e incluye tokenizador y plantilla de chat.

## Capacidades

- Negociación simulada de compra bajo un límite presupuestario duro, con formato de acción JSON y prompt de comprador de NonCorp.
- Generación de texto y razonamiento heredados del modelo base Qwen3.5-4B.
- Procesamiento de entradas imagen-texto, según el pipeline image-text-to-text del modelo base.
- Razonamiento multi-turno dentro de una negociación: propuestas, contraofertas y cierre.
- Evaluación diseñada para ejecutarse con las etiquetas think desactivadas, según indica la model card.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking: existe en el modelo base, pero la evaluación original se realizó con thinking desactivado.

## Casos de uso

- Investigación en aprendizaje por refuerzo para agentes: el checkpoint sirve como política de referencia entrenada con GRPO para comparar variantes de recompensa, número de rollouts o pasos de optimización en entornos de regateo.
- Simulación de compradores automáticos en mercados sintéticos: se puede desplegar como contraparte del vendedor Qwen3.5-27B para generar trayectorias de negociación etiquetadas y estudiar estrategias de cierre.
- Evaluación de robustez frente a restricciones presupuestarias: útil para medir con qué frecuencia la política respeta el límite de gasto y qué tasa de acuerdos alcanza bajo distintos escenarios.
- Análisis de formatos de acción estructurados: al usar JSON para las acciones, permite estudiar la fiabilidad del cumplimiento de esquemas en modelos pequeños sometidos a RL.
- Docencia y demostraciones de RL aplicado a agentes conversacionales: un modelo de 4B es manejable en laboratorio para ilustrar cómo una recompensa con penalización moldea el comportamiento multi-turno.
- Generación de datos sintéticos de negociación: las trayectorias producidas pueden filtrarse y reutilizarse para entrenar o evaluar otros agentes de compra.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (BF16): aproximadamente 10-11 GB solo para pesos, más overhead de activaciones y caché KV.
- Cuantización no documentada por el autor; al ser un modelo transformers con safetensors, sería necesario convertir los pesos a GGUF u otros formatos para cuantizar.
- GPU consumer: un modelo de ~5.000 millones de parámetros en BF16 encaja en GPUs con 16 GB o más (RTX 4080, RTX 4090, RTX 5090); en 12 GB requeriría cuantización de 8 bits o inferior.
- GPU de datacenter: A100, H100 o L40S para servir con mayor throughput o en paralelo con el vendedor Qwen3.5-27B, que necesita bastante más memoria.
- Despliegue: transformers es la vía documentada; vLLM, TGI, llama.cpp u Ollama no están confirmados para esta arquitectura concreta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NonCorp-Qwen3.5-4B-GRPO-R4-Step100 | 5.174.964.736 | no disponible | RL para negociación (GRPO) | Apache 2.0 | Hugging Face |
| Qwen3.5-4B (modelo base) | no disponible en la informacion | no disponible | Modelo multimodal generalista | no disponible en la informacion | Hugging Face |
| Qwen3.5-27B (vendedor del entorno) | no disponible en la informacion | no disponible | Modelo generalista de mayor tamano | no disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento comparado ni de otros ajustes de negociación con los que contrastar métricas.

## Limitaciones y advertencias

- Checkpoint intermedio (paso 100) de un experimento de investigación: no es un modelo final ni validado para producción.
- Entrenado exclusivamente como comprador frente a un vendedor fijo (Qwen3.5-27B); su comportamiento puede degradarse frente a otros agentes o distribuciones de escenarios.
- La evaluación original requiere el prompt de comprador de NonCorp, el formato de acción JSON y thinking desactivado; usos fuera de esa configuración no están validados.
- Riesgo de alucinación y de incumplimiento del esquema JSON inherente a un modelo de 4B ajustado con RL.
- No hay información sobre sesgos, cobertura idiomática ni comportamiento fuera del dominio de negociación.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no está pensado ni probado para ello; cualquier despliegue comercial exigiría evaluación propia.
- El repositorio excluye estado del optimizador y registros de entrenamiento, lo que limita la reproducibilidad exacta del proceso.
- El tamaño del repo (10,4 GB) supera el de los pesos puros, por lo que conviene verificar qué artefactos adicionales incluye antes de descargarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YuyangZhao/NonCorp-Qwen3.5-4B-GRPO-R4-Step100
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
