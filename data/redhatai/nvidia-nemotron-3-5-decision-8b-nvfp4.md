# RedHatAI/NVIDIA-Nemotron-3.5-Decision-8B-NVFP4

## Resumen

NVIDIA-Nemotron-3.5-Decision-8B-NVFP4 es un checkpoint cuantizado en precisión mixta del modelo de decisión NVIDIA Nemotron 3.5 Decision 8B, desarrollado por NVIDIA Corporation y redistribuido en Hugging Face por RedHatAI. Se trata de un transformer denso de 8,49 mil millones de parámetros basado en la arquitectura Ministral 3 con atención bidireccional, diseñado específicamente para tareas de decisión estructurada: clasificación, triaje, selección de modelos y herramientas, y control de flujo en agentes de IA.

El modelo lee evidencia en texto o JSON y devuelve decisiones JSON estructuradas, probabilidades sí/no o puntuaciones de rúbrica. Su propósito es actuar como componente rápido de enrutamiento y gating dentro de sistemas agénticos, de modo que los modelos grandes solo procesen los pasos que realmente los requieren. Soporta hasta 131.072 tokens de entrada por lectura, lo que permite incluir estado, instrucciones, opciones candidatas y tokens de plantilla en una sola pasada.

La relevancia de este checkpoint concreto reside en su cuantización NVFP4/FP8 generada con NVIDIA ModelOpt mediante destilación con conciencia de cuantización: 139 proyecciones del decodificador usan NVFP4 y 99 usan FP8, mientras que embeddings, cabeza de salida y normalizaciones permanecen en BF16. El resultado son aproximadamente 7,09 GB de pesos (6,60 GiB), pensados para ejecución nativa en GPUs NVIDIA Blackwell con vLLM o SGLang.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ministral 3, transformer denso con atención bidireccional |
| Parametros totales | 8,49B antes de cuantización |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens (128K) de entrada por lectura; los límites de servicio pueden ser menores |
| Tipos de cuantizacion | NVFP4 y FP8 mixtos (ModelOpt), con embeddings, cabeza de salida y normalizaciones en BF16 |
| Idiomas soportados | Inglés y multilingüe |
| Licencia | OpenMDW 1.1 |
| Formato de pesos | safetensors (librería vLLM; también compatible con SGLang) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Ministral 3, un transformer denso con atención bidireccional. A diferencia de los modelos causales habituales, la atención bidireccional permite que la evidencia y las opciones candidatas se atiendan mutuamente en una sola pasada de forward, lo que encaja con la tarea de decisión sobre un estado y un conjunto de alternativas. El modelo base fue entrenado por NVIDIA como modelo de decisión post-entrenable, orientado a producir salidas estructuradas en JSON.

Este checkpoint concreto es una exportación de precisión mixta del modelo BF16 original, obtenida mediante destilación con conciencia de cuantización con NVIDIA ModelOpt. La cuantización distribuye NVFP4 en 139 proyecciones del decodificador y FP8 en 99, manteniendo en BF16 los embeddings, la cabeza de salida y los pesos de normalización para preservar la estabilidad numérica. El modelo admite dos modos de atención: modo precisión (por defecto), que lee cada pregunta por separado, y modo rendimiento, que codifica el estado una sola vez para varias preguntas compartidas; en este último la precisión puede degradarse porque el estado deja de atender a las preguntas. NVIDIA no publica en la información disponible el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Clasificación y triaje de documentos, tickets y alertas con salida estructurada.
- Selección de modelos y herramientas dentro de flujos agénticos (enrutamiento y gating).
- Revisión de acciones propuestas y decisión de escalado a un modelo mayor o a una persona.
- Salida de decisiones en JSON, probabilidades sí/no y puntuaciones de rúbrica.
- Procesamiento de entradas en texto o JSON con contexto de hasta 128K tokens por lectura.
- Atención bidireccional sobre estado, instrucciones y opciones candidatas en una única pasada.
- Dos modos de atención configurables (precisión y rendimiento) para equilibrar exactitud y throughput.
- Capacidades multilingües según la model card (idioma principal: inglés).
- Post-entrenamiento abierto sobre ejemplos propios del flujo de trabajo del usuario.

## Casos de uso

- Triaje de tickets de soporte: el modelo recibe el texto del ticket y un conjunto de categorías o niveles de prioridad, y devuelve una clasificación JSON con puntuación de confianza. Su contexto de 128K permite incluir historial completo del cliente y políticas internas en la misma lectura.
- Enrutamiento de consultas entre modelos: dentro de un agente, el modelo decide si una petición puede resolverse con un modelo pequeño o debe escalarse a uno grande, reduciendo coste y latencia del sistema global.
- Selección de herramientas en agentes: dado el estado de la conversación y el catálogo de herramientas disponibles, devuelve qué herramienta invocar o si ninguna es adecuada, con salida JSON directamente consumible por el orquestador.
- Revisión de acciones propuestas antes de ejecutarlas: el modelo evalúa una acción generada por otro componente (por ejemplo, una llamada a API o una modificación de datos) y emite una decisión de aprobar, rechazar o escalar.
- Clasificación de alertas de seguridad o monitorización: procesa alertas con contexto adjunto y asigna severidad y categoría, aprovechando el modo de rendimiento para evaluar varias alertas sobre el mismo estado en una sola pasada.
- Gating en pipelines de datos: decide si un documento o registro cumple los criterios para entrar en un proceso posterior, devolviendo puntuaciones de rúbrica que el pipeline usa como umbral.
- Evaluación con rúbricas en control de calidad: puntúa respuestas o contenidos según criterios definidos en las instrucciones, con salida estructurada apta para registro y auditoría.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7,09 GB (6,60 GiB) de pesos más el overhead de inferencia; el total depende de la longitud de contexto y del modo de atención.
- GPU recomendadas: NVIDIA Blackwell para ejecución nativa FP4; el modelo está pensado para GPUs NVIDIA bajo control del usuario, en local o en cloud.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada; la ejecución nativa NVFP4 requiere arquitectura Blackwell.
- Opciones de despliegue: vLLM y SGLang, con instrucciones de servicio incluidas en la model card; también está disponible en el catálogo de API de NVIDIA.
- Latencia y throughput: no disponibles; la model card menciona dos modos (precisión y rendimiento) sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Decision-8B-NVFP4 (este) | 8,49B | 131.072 tokens | NVFP4/FP8 mixto, BF16 en embeddings y norm | OpenMDW 1.1 | Hugging Face, API Catalog de NVIDIA |
| NVIDIA-Nemotron-3.5-Decision-8B-BF16 | 8,49B | 131.072 tokens | BF16 | OpenMDW 1.1 | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

La única alternativa documentada en la información disponible es el checkpoint BF16 del mismo modelo, del que este NVFP4 es una exportación cuantizada. El BF16 es la referencia para fine-tuning e inferencia con Transformers; el NVFP4 está orientado a despliegue en Blackwell.

## Limitaciones y advertencias

- El modo de rendimiento (varias preguntas por lectura compartida) puede degradar la precisión respecto al modo de precisión; conviene comparar ambos modos en la carga de trabajo concreta.
- Los límites de servicio pueden ser inferiores a los 131.072 tokens de entrada máximos del modelo.
- El modelo está especializado en decisiones estructuradas; no está orientado a generación abierta de texto.
- La cuantización NVFP4/FP8 puede introducir diferencias de precisión frente al checkpoint BF16; para fine-tuning debe partirse del BF16 y cuantizar después.
- La ejecución nativa FP4 requiere GPUs NVIDIA Blackwell; no se documenta soporte para otras arquitecturas.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible; al tratarse de un modelo de decisión, los errores se manifiestan como clasificaciones o puntuaciones incorrectas.
- Licencia OpenMDW 1.1: la model card indica que el modelo está listo para uso comercial y no comercial; deben revisarse los términos completos de la licencia.
- El recuento de parámetros de la ficha de Hugging Face figura como no verificado; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- [Hugging Face: RedHatAI/NVIDIA-Nemotron-3.5-Decision-8B-NVFP4](https://huggingface.co/RedHatAI/NVIDIA-Nemotron-3.5-Decision-8B-NVFP4)
- [Modelo base BF16: nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16)
- [Checkpoint NVFP4 de NVIDIA: nvidia/NVIDIA-Nemotron-3.5-Decision-8B-NVFP4](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-NVFP4)
- [NVIDIA API Catalog: Nemotron 3.5 Decision 8B](https://build.nvidia.com/nvidia/nemotron-3.5-decision-8b)
- [Página para desarrolladores de Nemotron](https://developer.nvidia.com/nemotron)
- [Receta de fine-tuning NeMo AutoModel Decision](https://docs.nvidia.com/nemo/automodel/recipes-e2e-examples/nemotron-3-5-decision)
- [Licencia OpenMDW 1.1](https://openmdw.ai/license/1-1/)
- [Texto de la licencia OpenMDW 1.1 en GitHub](https://github.com/OpenMDW/OpenMDW/blob/main/1.1/LICENSE.OpenMDW-1.1)
- [Discord de NVIDIA AI Developer](https://discord.gg/9xpKQtVvrk)
