# redthing1/DeepSeek-V4.1-Flash-1017-EXL3-2.87bpw

## Resumen

DeepSeek-V4.1-Flash-1017-EXL3-2.87bpw es una cuantización EXL3 del modelo DeepSeek-V4.1-Flash-1017, publicada por el usuario redthing1. El modelo base es un transformer de tipo mixture-of-experts (MoE) desarrollado por DeepSeek, con capacidades multimodales de entrada imagen-texto según declara el pipeline del repositorio. Esta release aplica una compresión a 2,87 bits por peso mediante el motor Quantseek, orientada a preservar el comportamiento de razonamiento y uso de herramientas del modelo original bajo compresión agresiva.

La relevancia de esta ficha no está en el modelo base, sino en la metodología de cuantización: el autor compara su release contra otras seis cuantizaciones EXL3 de la comunidad midiendo la divergencia KL sobre el vocabulario completo (129.280 tokens posibles) en historiales completos de razonamiento y tool use. Los resultados reportados sitúan a esta cuantización con KL entre 0,01040 y 0,01994 según el dominio evaluado, frente a valores de 0,01569 a 0,02912 en las alternativas.

El repositorio ocupa 206,7 GB y requiere la librería exllamav3 para su carga. La licencia declarada es MIT, heredada del modelo base. El modelo está marcado como superado por una versión posterior (Quantseek v2) del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base DeepSeek-V4.1-Flash-1017) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 2,87 bits por peso (bpw) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3, libreria exllamav3) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture-of-experts según la etiqueta `moe` del repositorio, con pipeline `image-text-to-text`, lo que implica capacidad de procesar entradas multimodales de imagen y texto. No se dispone en la información proporcionada de detalles sobre el número de parámetros totales o activos, la composición del dataset de entrenamiento, el número de tokens vistos ni si se aplicaron fases de RLHF o DPO.

La innovación técnica de esta release es el proceso de cuantización con Quantseek: en lugar de calibrar con perplejidad sobre textos cortos, el autor construye proyectos de ingeniería sustanciales (solvers SAT con aprendizaje de conflictos, asignadores de registros, solvers de flujo de coste mínimo con ciclos de coste negativo, índices de texto) y conserva los historiales completos de razonamiento, implementación, resultados de herramientas y depuración. Sobre esos historiales compara las probabilidades del siguiente token en todo el vocabulario entre la cuantización y el modelo original, calculando la divergencia KL. El autor critica explícitamente las metodologías de otras releases por usar perplejidad en textos cortos, desactivar el modo de razonamiento en las evaluaciones o evaluar los pesos originales en lugar de la cuantización.

## Capacidades

- Generación de texto y razonamiento extendido, incluyendo cadenas de pensamiento largas con etiquetas think.
- Uso de herramientas (tool calling) y recuperación tras enfoques fallidos, según la metodología de evaluación del autor.
- Razonamiento multi-paso sobre problemas algorítmicos: solvers SAT, asignación de registros, flujo de coste mínimo.
- Procesamiento de entrada imagen-texto, según el pipeline declarado del repositorio.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento desactivable (thinking disabled), mencionado en las comparativas con otras releases.

## Casos de uso

- Razonamiento algorítmico asistido: el modelo puede generar y depurar implementaciones de solvers (SAT, flujo de red, asignación de registros) manteniendo el historial completo de decisiones, lo que lo hace adecuado para tareas donde el proceso importa tanto como el resultado.
- Agentes de ingeniería de software: con soporte de tool calling y recuperación de errores, puede integrarse en bucles de agente que ejecutan tests, leen resultados y corrigen el código de forma iterativa.
- Análisis de documentos con imágenes: al aceptar entrada imagen-texto, puede extraer información de capturas, diagramas o documentación escaneada y razonar sobre ella en texto.
- Asistencia en investigación técnica: la ventana de contexto (no especificada) y el razonamiento extendido permiten mantener discusiones largas sobre papers o especificaciones con integración de evidencia.
- Despliegue en hardware con VRAM limitada: al estar cuantizado a 2,87 bpw, reduce sustancialmente el espacio de pesos frente a FP16, lo que permite servir el modelo en configuraciones que no admitirían el original.
- Evaluación de cuantizaciones: sirve como referencia para estudiar el impacto de la compresión en el razonamiento, dado que el autor publica métricas de KL por dominio comparables con otras releases.

## Benchmarks y rendimiento

El autor publica divergencia KL sobre el vocabulario completo (129.280 tokens) en historiales de razonamiento y tool use. Menor KL indica mayor fidelidad al modelo original.

| Release | Flow | Text | Long text | SAT | Register |
|---|---:|---:|---:|---:|---:|
| Esta cuantizacion | 0.01994 | 0.01048 | 0.01040 | 0.01453 | 0.01205 |
| LibertAI 2.9 | 0.02912 | 0.01780 | 0.01888 | 0.02237 | 0.02263 |
| jayleaton 2.8 | 0.02861 | 0.01705 | 0.01762 | 0.02082 | 0.02159 |
| sudoingx 2.8 | 0.02141 | 0.01260 | 0.01313 | 0.01773 | 0.01590 |
| HeNryous 2.75 | 0.02158 | 0.01258 | 0.01316 | 0.01817 | 0.01569 |
| EAQ v1 2.9 | 0.02781 | 0.01684 | 0.01781 | 0.02087 | 0.02085 |
| EAQ v1.1 2.9 | 0.02652 | 0.01635 | 0.01770 | 0.02057 | 0.02072 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 206,7 GB, por lo que la inferencia requiere al menos esa cantidad de memoria de GPU o reparto entre GPUs; no se dispone de una cifra exacta de VRAM en ejecución.
- GPU recomendadas: no especificadas en la información disponible; por tamaño, requiere configuraciones multi-GPU de centro de datos (A100, H100, H200) o GPUs con memoria unificada de gran capacidad.
- No cabe en GPU de consumo convencionales (RTX 4090, 24 GB) de forma individual.
- Despliegue: librería exllamav3 (ExLlamaV3), según declara el repositorio. Otras opciones como vLLM, llama.cpp u Ollama no están indicadas para este formato EXL3.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / bpw | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta release (redthing1) | no disponible | no disponible | EXL3 2,87 bpw | MIT | Hugging Face, 47 descargas |
| LibertAI 2.9 | no disponible | no disponible | EXL3 2,9 bpw | no disponible | Hugging Face |
| sudoingx 2.8 | no disponible | no disponible | EXL3 2,8 bpw | no disponible | Hugging Face |
| EAQ v1.1 2.9 | no disponible | no disponible | EXL3 2,9 bpw | no disponible | Hugging Face |
| Quantseek v2 (misma familia) | no disponible | no disponible | EXL3 2,87 bpw | MIT | Hugging Face |

Todas las alternativas comparten el mismo modelo base (DeepSeek-V4.1-Flash-1017) y difieren en el proceso de calibración y cuantización. La comparación de rendimiento disponible es la tabla de KL de la sección anterior.

## Limitaciones y advertencias

- El autor marca esta release como superada por Quantseek v2, con 15-35 % menos KL al mismo tamaño; para nuevos despliegues conviene evaluar la versión posterior.
- La cuantización a 2,87 bpw introduce divergencia respecto al modelo original; aunque el autor reporta la menor KL de su comparativa, la fidelidad no es total.
- No se dispone de información sobre sesgos del modelo base ni sobre su comportamiento en idiomas distintos del inglés.
- Riesgo de alucinación inherente al modelo base; no cuantificado en la información disponible.
- La licencia MIT se hereda del modelo base, pero conviene verificar las condiciones del modelo original de DeepSeek antes de uso comercial.
- El formato EXL3 requiere exllamav3; no es portable a otros runners sin reconversión.
- El tamaño del repositorio (206,7 GB) limita el despliegue a infraestructura de centro de datos.
- Las métricas publicadas por el autor son de fidelidad a la cuantización, no de calidad absoluta de la tarea; no sustituyen a una evaluación propia en el caso de uso concreto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/redthing1/DeepSeek-V4.1-Flash-1017-EXL3-2.87bpw
- Versión Quantseek v2: https://huggingface.co/redthing1/DeepSeek-V4.1-Flash-1017-EXL3-2.87bpw-Quantseekv2
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- LibertAI 2.9: https://huggingface.co/LibertAIDAI/DeepSeek-V4.1-Flash-1017-EXL3-2.9bpw
- jayleaton 2.8: https://huggingface.co/jayleaton/DeepSeek-V4.1-Flash-1017-EXL3-2.8bpw
- sudoingx 2.8: https://huggingface.co/sudoingx/DeepSeek-V4.1-Flash-1017-EXL3-2.8bpw
- HeNryous 2.75: https://huggingface.co/HeNryous/DeepSeek-V4.1-Flash-1017-EXL3-2.75bpw-DGX-Spark
- EAQ v1 2.9: https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1017-EXL3-EAQ-v1-2.9-bpw
- EAQ v1.1 2.9: https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1017-EXL3-EAQ-v1.1-2.9-bpw
- Repositorio de scripts de cuantización de sudoingx: https://github.com/sudoingX/dgx-spark-deepseek-v41
