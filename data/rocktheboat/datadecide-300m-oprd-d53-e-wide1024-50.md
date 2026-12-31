# RockTheBoat/DataDecide-300M-OPRD-D53-E-wide1024-50

## Resumen

Checkpoint experimental de investigación publicado por el usuario RockTheBoat en Hugging Face, derivado de `allenai/DataDecide-dolma1_7-300M`. Consiste en un modelo de 371.491.840 parámetros entrenados con la técnica OPRD (knowledge distillation con regularización tipo on-policy) durante 50 pasos sobre el checkpoint `step42500-seed-default`, usando como profesor `step45787-seed-default` del mismo linaje DataDecide. Los pesos se han convertido a la arquitectura Llama para su carga con tooling estándar.

Se trata de un experimento de ablación ("d53_ablation_wide1024") más que de un modelo listo para producción: la NLL en held-out Dolma mejora ligeramente respecto al modelo de partida (2.3578882 frente a 2.3606719), lo que confirma que la configuración de destilación reduce la pérdida en un margen reducido. Su interés es metodológico —reproducibilidad de configuraciones de destilación sobre la suite DataDecide— y no de despliegue.

No hay información sobre licencia, idiomas, pipeline ni rendimiento en benchmarks más allá de la NLL reportada, por lo que los apartados correspondientes se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (pesos convertidos a arquitectura Llama desde el modelo base DataDecide) |
| Parámetros totales | 371.491.840 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible en la información proporcionada |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `allenai/DataDecide-dolma1_7-300M`, un transformer denso de ~371M parámetros perteneciente a la suite DataDecide de Ai2, entrenada sobre el corpus Dolma 1.7. Sobre el checkpoint `step42500-seed-default` se aplica una fase de destilación OPRD (tag `knowledge-distillation`, `oprd`) con el checkpoint `step45787-seed-default` como profesor. La configuración concreta es la ablación `d53_ablation_wide1024`, con batch de 64, learning rate pico de 2e-05 y 50 pasos de entrenamiento.

Los pesos resultantes se convierten al formato de arquitectura Llama, lo que permite cargarlos con librerías y servidores estándar de Llama. El resultado medido es una NLL en held-out Dolma de 2.3578882 frente a 2.3606719 del checkpoint de partida, es decir, una mejora de aproximadamente 0.0028 en pérdida. No se han publicado datos sobre composición del dataset de destilación, tokens totales de entrenamiento ni detalles del algoritmo OPRD en la información disponible.

## Capacidades

- Generación de texto autoregresiva como modelo de lenguaje base (no ajustado para instrucciones).
- Destilación de conocimiento desde un profesor del mismo linaje DataDecide.
- Participación en experimentos de ablación de recetas de entrenamiento sobre Dolma 1.7.
- No consta soporte de tool calling, function calling ni agentes.
- No consta modo de razonamiento explícito ni etiquetas think.
- No consta capacidad multimodal (visión o audio).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Reproducción de experimentos de destilación: el checkpoint permite replicar la configuración `d53_ablation_wide1024` con el código del repositorio OPRD-Link y verificar la mejora de NLL reportada sobre Dolma.
- Ablaciones de hiperparámetros en investigación: sirve como punto de comparación frente a otras variantes `d53` para estudiar el efecto del ancho (wide1024) y del número de pasos de destilación en modelos de 300M.
- Evaluación de calidad de datos de entrenamiento: al tratarse de un modelo pequeño sobre Dolma, puede usarse en pipelines de DataDecide para medir cómo cambios en la receta de destilación afectan a la pérdida en held-out.
- Estudio de conversión de checkpoints entre arquitecturas: al publicarse los pesos convertidos a Llama, es útil para validar flujos de conversión de estado y compatibilidad con tooling de Llama.
- Línea base en investigación de modelos pequeños: sirve como referencia mínima de un modelo de ~371M parámetros entrenado con destilación para comparar contra modelos propios del mismo tamaño.
- Conformación de suites de evaluación académica: útil para generar predicciones y curvas de pérdida en estudios comparativos de recetas de preentrenamiento, siempre con fines de investigación y no en producción.

## Benchmarks y rendimiento

| Modelo | NLL held-out Dolma |
|---|---|
| DataDecide-300M-OPRD-D53-E-wide1024-50 (este modelo) | 2.3578882 |
| Checkpoint de partida (step42500-seed-default) | 2.3606719 |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 1,5 GB para los 371.491.840 parámetros, más activaciones y overhead.
- VRAM estimada en fp16/bf16: en torno a 0,8 GB, más activaciones y overhead.
- VRAM estimada en cuantización int8: aproximadamente 0,4 GB de pesos.
- GPU recomendadas: apto para cualquier GPU consumer reciente (RTX 3060 12 GB, RTX 4090, etc.) y para aceleradores de datacenter (A100, H100) si se integra en baterías de evaluación.
- Cabe en GPU consumer con holgura: sí, en cualquier GPU con 2 GB o más de VRAM.
- Opciones de despliegue: pesos safetensors compatibles con la arquitectura Llama, cargables con vLLM, HF Transformers, llama.cpp (previa conversión a GGUF) u Ollama (previa publicación en formato compatible).
- Repo de 0,7 GB; tamaño compatible con almacenamiento local.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DataDecide-300M-OPRD-D53-E-wide1024-50 | 371.491.840 | No disponible | NLL 2.3578882 en held-out Dolma | No disponible | Hugging Face (RockTheBoat) |
| allenai/DataDecide-dolma1_7-300M (modelo base) | ~371M (300M nominal) | No disponible | NLL 2.3606719 en el checkpoint de partida | No disponible en la información proporcionada | Hugging Face (Ai2) |
| Otras variantes DataDecide de ~300M | ~300M nominales | No disponible | No disponible | No disponible | Hugging Face (Ai2) |

No se dispone de datos suficientes para comparar frente a alternativas como Pythia-400M o Llama de 1B; no disponibles en la información proporcionada.

## Limitaciones y advertencias

- Modelo puramente experimental y de investigación; no está ajustado para instrucciones ni alineado con preferencias humanas.
- La mejora reportada es marginal (NLL 2.3578882 frente a 2.3606719) y solo sobre held-out Dolma; conviene no extrapolar mejoras a otras distribuciones o tareas.
- Licencia no disponible: no puede asumirse uso comercial hasta que el autor la publique o se consulte la del modelo base.
- Idiomas no disponibles: no se especifica si el entrenamiento es multilingüe ni cuáles.
- No se han publicado evaluaciones de sesgo, seguridad o alucinación.
- La longitud de contexto no está documentada, por lo que no debe asumirse una ventana estándar de Llama.
- 0 descargas y 0 likes: sin validación comunitaria de que el artefacto cargue correctamente en todos los entornos.
- Los pesos están convertidos a arquitectura Llama desde un modelo base DataDecide; pueden existir diferencias sutiles con el entrenamiento original que no están documentadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RockTheBoat/DataDecide-300M-OPRD-D53-E-wide1024-50
- Código de entrenamiento (OPRD-Link): https://github.com/adamo1139/OPRD-Link/tree/dca9246/olmicro
- Modelo base: https://huggingface.co/allenai/DataDecide-dolma1_7-300M
