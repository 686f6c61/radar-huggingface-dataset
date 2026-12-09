# RS-ALF-Model/webshop-qwen3-1.7b-randrotating42-alllayer-lr1e-6-cp100-20261206

## Resumen

webshop-qwen3-1.7b-randrotating42-alllayer-lr1e-6-cp100-20261206 es un ajuste fino (fine-tuning) del modelo Qwen3-1.7B de Alibaba, desarrollado por el usuario RS-ALF-Model y publicado en Hugging Face bajo licencia Apache 2.0. El modelo está especializado en la tarea de agente dentro del entorno WebShop, un benchmark de compras online en el que un agente debe navegar por un sitio web simulado para encontrar y adquirir productos que satisfagan una instrucción en lenguaje natural.

El entrenamiento emplea una metodología denominada "sparse_rotating" sobre las 28 capas del transformer base, con una tasa de aprendizaje de 1e-6, un calentamiento de 10 pasos y 100 pasos totales de entrenamiento. El checkpoint final corresponde al paso 100. El nombre del repositorio codifica los hiperparámetros principales: rotación aleatoria con semilla 42, aplicación a todas las capas y checkpoint en el paso 100.

Se trata de un artefacto de investigación con cero descargas y cero "likes" en el momento de la consulta, orientado a experimentación con técnicas de ajuste selectivo de capas en modelos pequeños para tareas de agente. Su relevancia es acotada: sirve como referencia reproducible de un pipeline de fine-tuning sparse sobre Qwen3-1.7B y como punto de comparación en estudios de eficiencia de ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-1.7B) |
| Parametros totales | 1.700 millones (aproximado, segun modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el protocolo de test usa prompt/response 4096/512) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (repo de 1.9 GB, compatible con safetensors de Qwen3-1.7B) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-1.7B, un transformer decoder-only de 1.700 millones de parámetros con 28 capas. Sobre esta base se aplica un ajuste fino con la técnica "sparse_rotating", que selecciona y actualiza de forma rotativa un subconjunto de capas en cada paso. El historial de capas seleccionadas y las uniones de capas retenidas se almacenan en los directorios selection/ y keep/ del repositorio.

El entrenamiento parte de RS-ALF-Model/base-webshop-qwen3-1.7b-cp10, con un calentamiento completo de los pasos 1 a 10 a una tasa de aprendizaje de 1e-6, seguido de pasos sparse del 11 al 100 también a 1e-6. El checkpoint final es el paso 100. Las capas seleccionadas (unión, indexadas desde 1) son: 1, 3, 7, 8, 9, 10, 12, 14, 15, 17, 19, 20, 22 y 24. El protocolo de test emplea IDs 0-499, temperatura 0.4, modo no-thinking, prompt/response de 4096/512 tokens y horizonte 15. Los resultados se almacenan en RS-ALF-Model/results. Solo se conservan los checkpoints existentes; los pasos eliminados no pueden reconstruirse.

## Capacidades

- Generación de texto y razonamiento sobre instrucciones en lenguaje natural, heredadas del modelo base Qwen3-1.7B.
- Navegación de entornos web simulados: el ajuste está orientado específicamente a la tarea WebShop, donde el agente debe buscar productos, comparar atributos y completar compras.
- Ejecución de acciones multi-paso dentro de un horizonte de 15 pasos, según el protocolo de test.
- Modo no-thinking: el protocolo de evaluación emplea explícitamente decodificación sin etiquetas think.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades de visión o audio: no disponibles (el modelo base es solo texto).

## Casos de uso

- Investigación en ajuste selectivo de capas: el modelo sirve como artefacto reproducible para estudiar cómo la técnica sparse_rotating sobre 14 de las 28 capas afecta al rendimiento en tareas de agente, comparando con el checkpoint base y con otras configuraciones de rotación.
- Evaluación de agentes en WebShop: permite reproducir el protocolo de test (IDs 0-499, temperatura 0.4, horizonte 15) y obtener métricas de success rate y task score comparables con otras variantes del mismo pipeline.
- Baseline para experimentos de eficiencia de entrenamiento: al emplear solo 100 pasos y una tasa de aprendizaje baja (1e-6), resulta útil como referencia de bajo coste computacional en estudios de fine-tuning sparse.
- Generación de trayectorias sintéticas para entornos de compra: el modelo puede producir secuencias de acciones (búsqueda, filtrado, selección) que sirvan como datos de entrenamiento para agentes mayores.
- Pruebas de robustez de agentes pequeños: con 1.700 millones de parámetros, permite medir el límite inferior de capacidad necesaria para tareas de navegación web estructurada.
- Docencia y reproducción de pipelines: el repositorio incluye directorios de selección y keep que documentan el proceso, lo que facilita su uso en cursos o talleres sobre fine-tuning selectivo.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Success rate (test500) | 0.220000 |
| Task score (test500) | 0.548297 |
| Weighted score (test500) | 0.449808 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 3,4 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 4 y 6 GB según longitud de contexto y batch.
- VRAM estimada en cuantización de 8 bits: aproximadamente 1,7 GB para pesos; en 4 bits, alrededor de 0,9 GB.
- GPU recomendadas: cualquier GPU consumer con 8 GB o más (RTX 3060, RTX 4060, RTX 4070, RTX 4090) es suficiente para inferencia en FP16 con contexto moderado; A100 o H100 no son necesarias.
- Cabe en GPU consumer: sí, en todas las RTX de 8 GB o más, e incluso en GPUs integradas con suficiente memoria compartida en cuantización de 4 bits.
- Opciones de despliegue: llama.cpp, Ollama, vLLM, TGI y transformers con PyTorch, siempre que se disponga de los pesos en el formato adecuado (no confirmado en el repositorio).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en WebShop | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop-qwen3-1.7b-randrotating42 (este) | 1.700 M | no disponible | success rate 0.22; task score 0.548 | apache-2.0 | Hugging Face, 0 descargas |
| Qwen3-1.7B (base) | 1.700 M | no disponible | no disponible | apache-2.0 | Hugging Face, ampliamente disponible |
| base-webshop-qwen3-1.7b-cp10 (checkpoint previo) | 1.700 M | no disponible | no disponible | apache-2.0 | Hugging Face (RS-ALF-Model) |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- Modelo de nicho: especializado exclusivamente en el entorno WebShop; su rendimiento fuera de esa tarea no está validado y probablemente degrade las capacidades generales del Qwen3-1.7B original.
- Success rate bajo: 0.22 sobre 500 tareas indica que falla en aproximadamente 4 de cada 5 episodios, lo que lo hace inadecuado para producción sin mejoras sustanciales.
- Sin datos de sesgos: no se ha publicado información sobre sesgos demográficos, lingüísticos o de otro tipo.
- Riesgo de alucinación: inherente a los modelos de lenguaje; en un entorno de agente puede traducirse en acciones inválidas o compras incorrectas.
- Idiomas no documentados: la model card no especifica idiomas soportados; se asume herencia del modelo base, pero no está confirmado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3-1.7B puede tener sus propias condiciones que conviene verificar.
- Checkpoints incompletos: solo se conservan los pasos existentes; los eliminados no pueden reconstruirse, lo que limita la reproducibilidad exacta del entrenamiento.
- Cero tracción comunitaria: sin descargas ni validación externa, el artefacto no ha sido auditado por terceros.
- Formato de pesos no confirmado: aunque el tamaño del repo (1.9 GB) sugiere safetensors, no se especifica en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/RS-ALF-Model/webshop-qwen3-1.7b-randrotating42-alllayer-lr1e-6-cp100-20261206
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Checkpoint de partida: https://huggingface.co/RS-ALF-Model/base-webshop-qwen3-1.7b-cp10
- Resultados: https://huggingface.co/RS-ALF-Model/results
