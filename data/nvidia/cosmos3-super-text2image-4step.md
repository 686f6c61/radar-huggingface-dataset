# nvidia/Cosmos3-Super-Text2Image-4Step

## Resumen

Cosmos3-Super-Text2Image-4Step es un modelo de generación de imágenes a partir de texto desarrollado por NVIDIA como parte de la familia Cosmos3, una colección de modelos del mundo ("world models") omnimodales orientados a aplicaciones de IA física: robótica, conducción autónoma y entornos industriales. Este checkpoint concreto es una variante destilada del modelo base Cosmos3-Super-Text2Image, diseñada para generar imágenes de alta fidelidad en un número fijo de 4 pasos de muestreo, sin necesidad de classifier-free guidance (CFG).

El modelo emplea una arquitectura Mixture-of-Transformers (MoT) con dos torres complementarias: una transformer autorregresiva para generación de tokens discretos y una transformer de difusión para generación multimodal continua. Cuenta con 63.998.594.304 parámetros (aproximadamente 64B), lo que lo sitúa en la gama alta de modelos generativos y exige hardware de múltiples GPUs para su inferencia.

Su relevancia actual radica en la eficiencia: frente a los 100 pases de evaluación del modelo de difusión que requiere el modelo base con 50 pasos y CFG, esta variante destilada realiza solo 4 evaluaciones, lo que supone hasta 25 veces menos cómputo por imagen. Según la model card, en solo 4 pasos ocupa el puesto número 2 entre los modelos de código abierto en el ranking de texto a imagen de Artificial Analysis, a un puesto del modelo base de pasos completos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con Mixture-of-Transformers (MoT): torre autorregresiva + torre de difusión |
| Parámetros totales | 63.998.594.304 (≈64B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 (openmdw1.1-license) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Cosmos3 se construye sobre una arquitectura Mixture-of-Transformers (MoT) que combina dos torres transformer: una autorregresiva, encargada de la generación de tokens discretos mediante decodificación estándar de siguiente token, y una transformer de difusión que sintetiza modalidades continuas (imagen, vídeo, audio y acciones) mediante denoising iterativo. Esta separación permite modelar modalidades heterogéneas dentro de un mismo marco preservando el mecanismo de generación más adecuado para cada una.

Este checkpoint concreto es una destilación del modelo base Cosmos3-Super-Text2Image mediante Improved Distribution Matching Distillation (DMD2), referenciada con el identificador arXiv 2405.14867. La destilación fija un calendario de muestreo de 4 pasos y elimina la necesidad de classifier-free guidance. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de imágenes de alta fidelidad a partir de prompts de texto, con soporte de varias relaciones de aspecto y resoluciones.
- Generación en un calendario fijo de 4 pasos de muestreo, sin classifier-free guidance, lo que reduce drásticamente el coste de inferencia.
- Forma parte de la familia Cosmos3 omnimodal, cuyos modelos están diseñados para aceptar entradas de texto, imagen, vídeo (con o sin audio) y trayectorias de acción, y generar vídeo, imagen, audio y comandos de acción.
- Orientación a aplicaciones de IA física: comprensión del mundo, generación de mundo, simulación y aprendizaje de políticas encarnadas.
- No se dispone de información sobre soporte de tool calling, function calling, agentes o modo de razonamiento en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Generación de imágenes sintéticas para simulación en robótica: el modelo puede producir imágenes de escenas físicas coherentes con descripciones textuales, útiles para aumentar datasets de entrenamiento de percepción en entornos simulados.
- Prototipado rápido de conceptos visuales en diseño industrial: con solo 4 pasos de muestreo, permite iterar sobre variaciones de un prompt con latencia muy reducida, adecuado para flujos de exploración de diseño.
- Aumento de datos para conducción autónoma: generación de imágenes de escenarios de tráfico descritos por texto para complementar datasets reales en la formación de modelos de percepción.
- Creación de contenido para entornos de fábrica y espacios inteligentes: generación de imágenes de referencia de layouts industriales o configuraciones de sensores a partir de especificaciones textuales.
- Investigación en modelos del mundo: uso como componente de generación visual dentro de pipelines de investigación sobre simulación y comprensión del mundo físico.
- Generación de imágenes de alta calidad con presupuesto de cómputo limitado: al sustituir 100 evaluaciones por 4, encaja en escenarios donde el coste por imagen es crítico pese al tamaño del modelo.
- Evaluación comparativa de técnicas de destilación: sirve como referencia para estudiar el compromiso entre número de pasos y calidad en modelos de difusión a gran escala.

## Benchmarks y rendimiento

Según la model card, el modelo ocupa el puesto número 2 entre los modelos de código abierto en el ranking de texto a imagen de Artificial Analysis (a fecha de 2026/07/17), a un puesto del modelo base de pasos completos Cosmos3-Super-Text2Image. No se han publicado en la información disponible resultados numéricos detallados de benchmarks como MMLU, HumanEval o GSM8K, que además no aplican a un modelo de generación de imágenes. La model card remite a una sección de benchmarks y a un informe PBR de latencia que no se incluyen en los datos proporcionados.

## Requisitos de hardware

- El modelo de 64B requiere un nodo multi-GPU H100/H200 (4–8 GPUs) o una única B200; no cabe en una GPU de menor tamaño.
- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del checkpoint (197 GB en el repositorio) y los 64B de parámetros, se requiere agregación de memoria de varias GPUs de clase数据中心.
- No cabe en GPUs de consumo (RTX 4090 y similares).
- Opciones de despliegue: la model card indica inferencia mediante vLLM-Omni; la librería declarada es `cosmos`.
- Latencia y throughput: la model card menciona estimaciones de latencia en el informe PBR, pero no se incluyen cifras concretas en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Pasos de muestreo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cosmos3-Super-Text2Image-4Step | 64B | 4 (sin CFG) | no disponible | OpenMDW 1.1 | Hugging Face |
| Cosmos3-Super-Text2Image (base) | 64B | 50 + CFG (100 evaluaciones) | no disponible | OpenMDW 1.1 | Hugging Face |
| Otros modelos texto-a-imagen de código abierto | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada solo permite comparar con el modelo base de la misma familia. No se dispone de datos de otros modelos comparables de la misma categoría.

## Limitaciones y advertencias

- El modelo tiene 64B parámetros y no es desplegable en una sola GPU de consumo; requiere infraestructura multi-GPU de gama alta (H100/H200 o B200).
- Al ser una destilación a 4 pasos, puede presentar diferencias de calidad frente al modelo base de pasos completos, aunque la model card lo sitúa a un solo puesto en el ranking de Artificial Analysis.
- Riesgo de sesgos y alucinaciones visuales inherente a los modelos generativos entrenados con datos a gran escala; no se detallan sesgos conocidos en la información disponible.
- La licencia OpenMDW 1.1 permite uso comercial y no comercial según la model card, pero conviene revisar los términos completos del enlace de licencia antes de un despliegue en producción.
- No se dispone de información sobre idiomas soportados ni sobre limitaciones de contexto.
- Uso previsto centrado en IA física (robótica, conducción autónoma, espacios inteligentes); usos fuera de ese ámbito deben evaluarse con cautela.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/nvidia/Cosmos3-Super-Text2Image-4Step)
- [Colección Cosmos3](https://huggingface.co/collections/nvidia/cosmos3)
- [Ejemplos Cosmos3](https://huggingface.co/collections/nvidia/cosmos3-examples)
- [Código en GitHub](https://github.com/nvidia/cosmos)
- [White paper técnico](https://research.nvidia.com/labs/cosmos-lab/cosmos3/technical-report.pdf)
- [Sitio web de Cosmos3](https://research.nvidia.com/labs/cosmos-lab/cosmos3/)
- [Licencia OpenMDW 1.1](https://openmdw.ai/license/1-1/)
- [Paper DMD2 (arXiv 2405.14867)](https://arxiv.org/abs/2405.14867)
- [Modelo base Cosmos3-Super-Text2Image](https://huggingface.co/nvidia/Cosmos3-Super-Text2Image)
- [Cosmos Framework](https://github.com/nvidia/cosmos-framework)
