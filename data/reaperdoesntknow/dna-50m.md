# reaperdoesntknow/DNA-50M

## Resumen
DNA-50M es un modelo de generación de texto de 50 millones de parámetros, publicado por el usuario reaperdoesntknow en Hugging Face. Según sus etiquetas, está construido con la arquitectura LiquidFormer y pertenece al portafolio "Convergent Intelligence LLC: Research Division", que enmarca sus trabajos bajo un marco teórico propio llamado Discrepancy Calculus (DISC). El modelo está pensado para inferencia de texto con la librería transformers y es compatible con los endpoints de Hugging Face.

En el momento de redactar esta ficha, la model card del autor es una plantilla sin cumplimentar y la mayor parte de la información técnica disponible se limita a etiquetas, tamaño del repositorio (0,2 GB) y al texto de presentación del marco DISC. No existen datos públicos detallados sobre datos de entrenamiento, benchmarks, licencia o idiomas, lo que limita las garantías de evaluación.

La relevancia de este modelo reside en su enfoque experimental: la arquitectura LiquidFormer (modelos de redes neuronales líquidas) propone dinámicas adaptativas de estado continuo frente a los transformers estándar. Es un caso interesante para investigar alternativas arquitectónicas, aunque con escasa documentación reproducible.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LiquidFormer (según etiquetas del repositorio) |
| Parámetros totales | 50 millones (según el nombre del modelo) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | pesos de transformers (formato no especificado en la info disponible; el repo ocupa 0,2 GB) |

## Arquitectura y entrenamiento
El modelo se distribuye como un checkpoint de `transformers` con la etiqueta `liquid-former`, lo que apunta a una red neuronal líquida (Liquid Neural Network) adaptada a la generación de texto. Las redes líquidas emplean ecuaciones diferenciales o funciones continuas en el tiempo para modelar el estado oculto, lo que les permite adaptar su dinámica a la entrada en lugar de usar un mecanismo de atención clásico. Con 50 millones de parámetros, se sitúa en la gama pequeña de modelos de lenguaje.

No hay información disponible sobre el conjunto de datos de entrenamiento, número de tokens, composición del corpus, ni sobre si se aplicaron técnicas de alineamiento como RLHF o DPO. El autor enmarca el modelo en el marco Discrepancy Calculus (DISC), que describe "operadores de discrepancia", "jump sets" y "ghost imprinting" como conceptos teóricos de análisis, pero no se aportan hiperparámetros ni detalles reproducibles del proceso de entrenamiento. Tampoco se documenta si hubo destilación desde un modelo profesor ni qué objetivos de entrenamiento concretos se usaron.

## Capacidades
- Generación de texto autoregresiva (pipeline `text-generation`).
- Integración con el ecosistema `transformers` de Hugging Face.
- Compatibilidad declarada con los endpoints de inferencia de Hugging Face (`endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo de razonamiento, visión, audio): no disponibles.

## Casos de uso
- Experimentación con arquitecturas líquidas en PLN: el modelo permite reproducir y estudiar cómo una LiquidFormer pequeña (50M) genera texto frente a transformers tradicionales del mismo tamaño, útil para investigación académica.
- Prototipado de pipelines de generación de texto: sirve como banco de pruebas en entornos de desarrollo con `transformers` sin requerir GPU de gran memoria, dado su tamaño.
- Servicios de inferencia de bajo coste: su compatibilidad con los endpoints de Hugging Face permite desplegar demos rápidas mediante la API gestionada.
- Ajuste fino (fine-tuning) exploratorio: con 50M de parámetros, es viable reentrenar sobre conjuntos pequeños para estudiar el efecto de la arquitectura líquida en dominios específicos.
- Investigación sobre marco DISC: el autor propone el modelo como artefacto del marco Discrepancy Calculus, por lo que puede usarse para validar sus hipótesis sobre "jump sets" y estabilidad del entrenamiento.
- Evaluación comparativa de eficiencia: permite comparar consumo de memoria y throughput con transformers de 50M parámetros en tareas como generación libre o continuación de texto.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: con 50M de parámetros, en fp16 ocuparía en torno a 100 MB de pesos; en fp32, unos 200 MB. La memoria total depende de la ventana de contexto, no disponible.
- GPU recomendadas: cualquier GPU de consumo reciente (RTX 3060 o superior) o incluso CPU; por la escala del modelo no necesita A100 ni H100.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU con más de 1 GB de VRAM, y también en CPU.
- Opciones de despliegue: `transformers` (PyTorch) como vía principal; llama.cpp, Ollama, vLLM o TGI requieren conversión a formatos compatibles, no confirmada en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DNA-50M (este) | 50M | no disponible | no disponible | Hugging Face |
| GPT-2 small | 124M | 1024 tokens | MIT | Hugging Face |
| DistilGPT-2 | 82M | 1024 tokens | Apache 2.0 | Hugging Face |
| TinyStories-33M | 33M | 512 tokens (aprox.) | MIT (repositorio público) | Hugging Face |

La comparación se limita a escala y disponibilidad, ya que no hay datos de rendimiento público para DNA-50M. Frente a GPT-2 small o DistilGPT-2, DNA-50M tiene menos parámetros y una licencia desconocida, lo que dificulta su uso comercial frente a alternativas con licencias permisivas.

## Limitaciones y advertencias
- La model card es una plantilla sin cumplimentar: no hay información verificable sobre datos de entrenamiento, evaluación ni hiperparámetros.
- Licencia no disponible: no se puede garantizar el uso comercial ni la redistribución; trate el modelo como experimental hasta que el autor aclare la licencia.
- Idiomas soportados no disponibles: no hay garantía de cobertura multilingüe; se desconoce si fue entrenado en castellano.
- Contexto y capacidad de tool calling no documentados: no es apto para casos de uso que requieran ventanas largas o integración con herramientas sin validación previa.
- Riesgo de alucinación: por su tamaño (50M) y la ausencia de técnicas de alineamiento documentadas, es probable que genere contenido factualmente incorrecto y repita patrones.
- Sin benchmarks: no hay evidencia pública de rendimiento frente a modelos comparables.
- Marco teórico propio (DISC) sin replicación independiente conocida: conviene tratar las afirmaciones metodológicas del autor con cautela.
- Solo 0 descargas y 0 likes en el momento de la ficha: escasa validación por parte de la comunidad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/DNA-50M
- Repositorio del autor: https://huggingface.co/reaperdoesntknow
- Discrepancy Calculus: Foundations and Core Theory: https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus (DOI: 10.57967/hf/8194)
- Structure Over Scale: https://huggingface.co/reaperdoesntknow/Structure-Over-Scale (DOI: 10.57967/hf/8165)
- Three Teachers to Dual Cognition: https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy
- Artículo citado en la model card (Lacoste et al., 2019, impacto ambiental): https://arxiv.org/abs/1910.09700
