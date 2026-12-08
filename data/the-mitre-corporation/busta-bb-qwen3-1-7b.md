# the-mitre-corporation/BUSTA-BB-Qwen3-1.7B

## Resumen

BUSTA-BB-Qwen3-1.7B es un ajuste fino del modelo Qwen3-1.7B desarrollado por The MITRE Corporation para una tarea muy concreta de ingeniería inversa: predecir los valores de los registros de entrada de un bloque básico x86-64 a partir de su desensamblado y del estado deseado de los registros de salida. El modelo devuelve predicciones estructuradas y etiqueta cada registro como conocible o no conocible, ya que para un registro no conocible pueden existir múltiples valores de entrada compatibles con el mismo estado de salida.

Forma parte de una familia de dos variantes (junto a BUSTA-BB-Nemotron-3-Nano) entrenadas con Group Relative Policy Optimization (GRPO) sobre el modelo base, y se publica bajo licencia Apache-2.0. El interés reside en que demuestra que un modelo pequeño de 1.700 millones de parámetros puede adquirir capacidades de razonamiento sobre ejecución binaria de bajo nivel, una tarea tradicionalmente abordada con análisis simbólico o ejecución emulada.

Es relevante para investigadores en análisis de binarios, verificación de software y razonamiento sobre programas, así como para quienes exploran el ajuste fino con RL en dominios técnicos especializados. El modelo está pensado para investigación y su evaluación se limita a bloques básicos individuales de binarios PE de Windows.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos publicados en safetensors) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer decoder-only denso de 1.700 millones de parámetros, y se ajusta mediante Group Relative Policy Optimization (GRPO), una técnica de aprendizaje por refuerzo que optimiza la política comparando recompensas relativas dentro de un grupo de muestras. El objetivo de entrenamiento puntúa tanto las predicciones de los valores de los registros de entrada como las etiquetas conocible/no conocible.

Los datos de entrenamiento provienen de ejecuciones emuladas de bloques básicos extraídos de binarios Portable Executable (PE) de Windows del corpus Assemblage. El conjunto preparado para distribución contiene 17.801 ejemplos (15.243 de entrenamiento, 2.076 de validación y 482 de prueba) procedentes de 31 binarios fuente con licencias permisivas. Los splits de entrenamiento, validación y prueba son disjuntos por función fuente, lo que evita filtración de datos entre conjuntos. No se detalla en la información disponible el número de tokens de entrenamiento ni la composición completa del dataset más allá de lo indicado.

## Capacidades

- Predicción de valores de registros de entrada de un bloque básico x86-64 dado su desensamblado y un estado de salida deseado.
- Clasificación de cada registro como conocible o no conocible según si su valor queda determinado por el estado de salida.
- Generación de salida estructurada con predicciones y etiquetas por registro.
- Razonamiento sobre semántica de instrucciones de bajo nivel (x86-64).
- Capacidad conversacional heredada del formato de chat de Qwen3.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido en la información proporcionada.
- Capacidades multilingües limitadas al inglés según la model card.

## Casos de uso

- Análisis de binarios en investigación de seguridad: dado el desensamblado de un bloque básico y un estado de salida observado, el modelo propone valores de entrada candidatos para ayudar a reconstruir el flujo de datos y validar hipótesis sobre el comportamiento del código.
- Verificación de parches y regresiones: comparar predicciones de registros de entrada antes y después de un cambio en un bloque permite detectar alteraciones de semántica de bajo nivel que podrían pasar desapercibidas en revisiones de alto nivel.
- Generación de casos de prueba para emuladores y desensambladores: las predicciones de valores de entrada sirven como semillas para construir entradas que ejerciten rutas concretas de un bloque básico.
- Docencia e investigación en razonamiento sobre programas: el modelo sirve como banco de pruebas para estudiar cómo modelos pequeños adquieren habilidades de razonamiento simbólico mediante RL (GRPO).
- Análisis de malware asistido: en un entorno controlado y con verificación humana, el modelo puede priorizar bloques candidatos a inspección manual señalando registros no conocibles y valores plausibles.
- Automatización de tareas de ingeniería inversa repetitivas: integrado en un pipeline que desensambla, consulta al modelo y valida las predicciones con un emulador, reduce el trabajo manual en la caracterización inicial de funciones.
- Evaluación comparativa de estrategias de ajuste: al existir una variante sobre Nemotron-3-Nano, permite comparar el efecto de GRPO completo frente a GRPO con LoRA en una misma tarea.

## Benchmarks y rendimiento

Resultados del artículo (tabla 1) sobre 635 ejemplos reservados del split de prueba. La tasa válida mide la proporción de salidas que se parsean correctamente; la cobertura, el porcentaje de registros esperados que el modelo predice; las tres últimas columnas, la precisión en valores conocibles, en etiquetas conocible/no conocible y en valores no conocibles.

| Modelo | Valido | Cobertura | Valor conocible | Etiquetas | Valor no conocible |
| --- | ---: | ---: | ---: | ---: | ---: |
| Qwen3-1.7B (base) | 97,2% | 77,8% | 73,2% | 59,5% | 6,3% |
| BUSTA-BB-Qwen3-1.7B | 94,1% | 89,4% | 85,3% | 72,8% | 10,2% |
| Nemotron-3-Nano (base) | 72,0% | 68,3% | 63,3% | 58,4% | 9,3% |
| BUSTA-BB-Nemotron-3-Nano | 99,8% | 99,5% | 95,2% | 91,2% | 11,8% |

El ajuste mejora la cobertura (+11,6 puntos), la precisión en valores conocibles (+12,1) y en etiquetas (+13,3) respecto al Qwen3-1.7B base, a costa de una ligera caída en la tasa de respuestas válidas (-3,1 puntos). La precisión en valores no conocibles sigue siendo baja (10,2%), lo que refleja la dificultad intrínseca de esa sub-tarea.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: en torno a 3,5 GB solo para pesos, más memoria para el contexto y el estado de la caché KV.
- En cuantización de 8 bits: aproximadamente 1,8 GB; en 4 bits: en torno a 1 GB (estimaciones a partir de los 1.720 millones de parámetros; no se publican cuantizaciones oficiales en la información disponible).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para FP16; tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090 24 GB son suficientes. Para despliegue en servidor, A100 o H100 no son necesarias por el tamaño del modelo.
- Cabe en GPU de consumo: sí, en modelos con 6 GB o más en FP16 y en tarjetas de 4 GB con cuantización de 4 bits.
- Opciones de despliegue: transformers (librería indicada en la model card), text-generation-inference (TGI) y endpoints compatibles; llama.cpp, Ollama y vLLM son opciones plausibles al ser un transformer Qwen3 estándar, aunque no se confirman explícitamente en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (valor conocible) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BUSTA-BB-Qwen3-1.7B | 1,72 B | No disponible | 85,3% | Apache-2.0 | Hugging Face |
| BUSTA-BB-Nemotron-3-Nano | 30 B (MoE, 3 B activos) | No disponible | 95,2% | Apache-2.0 (fine-tune); licencia NVIDIA para el base | Hugging Face |
| Qwen3-1.7B (base) | 1,72 B | No disponible | 73,2% | Apache-2.0 | Hugging Face |

La variante sobre Nemotron-3-Nano supera a la de Qwen3-1.7B en todas las métricas (99,5% de cobertura, 95,2% en valores conocibles), pero requiere un modelo MoE de 30.000 millones de parámetros totales frente a 1.700 millones, con el coste de cómputo y memoria asociado. La variante Qwen3-1.7B ofrece un equilibrio más favorable para despliegue en hardware modesto.

## Limitaciones y advertencias

- La evaluación cubre únicamente bloques básicos individuales de binarios PE de Windows; el rendimiento en otras arquitecturas, en ejecución multi-bloque y en programas completos no se ha medido.
- El modelo puede omitir registros, devolver salidas mal formadas o dar valores incorrectos; cada predicción debe tratarse como candidata y verificarse de forma independiente cuando la corrección sea crítica.
- La precisión en valores de registros no conocibles es muy baja (10,2%), por lo que esa sub-tarea no es fiable de forma aislada.
- El modelo está entrenado y evaluado solo en inglés; no se documenta soporte multilingüe.
- Riesgo de alucinación en la generación de valores de registros y etiquetas, inherente a un modelo generativo aplicado a una tarea determinista.
- No se documentan sesgos específicos más allá de los heredados del corpus de binarios PE y del modelo base Qwen3-1.7B.
- La licencia Apache-2.0 permite uso comercial del ajuste, pero debe verificarse la procedencia y licencia de los binarios fuente del dataset (31 binarios con licencias permisivas según la model card).
- El modelo está aprobado para publicación pública (caso 26-2613), pero su uso previsto es la investigación; no se garantiza idoneidad para producción sin validación adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/the-mitre-corporation/BUSTA-BB-Qwen3-1.7B
- Dataset BUSTA-BB-Execution: https://huggingface.co/datasets/the-mitre-corporation/BUSTA-BB-Execution
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Variante Nemotron: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Articulo BUSTA (arXiv): https://arxiv.org/abs/2610.36288
- Licencia NVIDIA Nemotron Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
