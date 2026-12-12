# the-mitre-corporation/BUSTA-BB-Qwen3-1.7B

## Resumen

BUSTA-BB-Qwen3-1.7B es un ajuste fino del modelo Qwen3-1.7B desarrollado por The MITRE Corporation para una tarea muy concreta de ingeniería inversa: predecir los valores de los registros de entrada de un bloque básico x86-64 a partir de su desensamblado y del estado de salida deseado. El modelo devuelve predicciones estructuradas y etiqueta cada registro como conocible o no conocible, lo que resulta relevante porque en muchos casos varios valores de entrada son compatibles con el mismo estado de salida.

El modelo forma parte de la familia BUSTA, que incluye también una variante sobre NVIDIA Nemotron 3 Nano 30B-A3B. La relevancia actual reside en su enfoque: demuestra que modelos pequeños (1.720 millones de parámetros) pueden razonar sobre semántica de ejecución binaria tras un post-entrenamiento con Group Relative Policy Optimization (GRPO), una técnica de aprendizaje por refuerzo. Está pensado para investigación sobre comportamiento de programas de bajo nivel, no para uso general.

La ficha se basa únicamente en la información publicada por el autor. El modelo tiene licencia Apache-2.0, soporta únicamente inglés y está disponible en formato safetensors para transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (repo en safetensors; se asume bfloat16) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer denso de 1.720 millones de parámetros, y se post-entrena mediante Group Relative Policy Optimization (GRPO). La tarea de entrenamiento puntúa tanto la predicción de los valores de los registros de entrada como la etiqueta conocible/no conocible de cada registro. Los datos de entrenamiento provienen de ejecuciones emuladas de bloques básicos extraídos de binarios Windows Portable Executable (PE) del corpus Assemblage.

El conjunto de datos preparado para distribución contiene 17.801 ejemplos (15.243 de entrenamiento, 2.076 de validación y 482 de prueba) procedentes de 31 binarios fuente con licencias permisivas. Las particiones de entrenamiento, validación y prueba son disjuntas por función de origen, lo que evita filtración de información entre splits. Según el autor, el post-entrenamiento modificó solo ligeramente los pesos: en bfloat16, el 51% de los 1.720 millones de pesos son idénticos bit a bit al modelo base y la distancia L2 relativa entre ambos es del 0,18%; las proyecciones MLP up y down de las capas 1 a 4 son las que más cambiaron.

## Capacidades

- Predicción de valores de registros de entrada de un bloque básico x86-64 a partir de su desensamblado y de un estado de salida objetivo.
- Etiquetado de cada registro devuelto como conocible o no conocible.
- Generación de salida estructurada (predicciones de registros y etiquetas).
- Razonamiento sobre semántica de ejecución de bajo nivel (program-reasoning).
- Ajuste específico para binarios Windows PE; no se ha medido su comportamiento en otras arquitecturas.
- Capacidades multilingües limitadas al inglés.
- No se documentan tool calling, function calling, modo thinking, visión ni audio.

## Casos de uso

- Análisis de malware: dado el desensamblado de un bloque básico y un estado de salida observado, el modelo propone valores de registro de entrada candidatos para ayudar al analista a reconstruir el flujo de datos.
- Ingeniería inversa asistida: integración en herramientas de desensamblado para sugerir estados de entrada plausibles en puntos de interés de un binario.
- Investigación en razonamiento sobre ejecución binaria: base para experimentos sobre cómo modelos pequeños aprenden semántica de bajo nivel mediante GRPO.
- Generación de datos sintéticos para entrenamiento: usar las predicciones como candidatos a validar y ampliar conjuntos de ejecuciones emuladas.
- Docencia en análisis de binarios: ilustrar la relación entre estado de entrada y salida en bloques básicos x86-64 con ejemplos generados y verificados manualmente.
- Evaluación comparativa de modelos: servir como referencia de un ajuste fino pequeño frente a variantes mayores como BUSTA-BB-Nemotron-3-Nano en tareas de razonamiento de programa.
- Apoyo a la verificación de parches: comprobar si un cambio en un bloque básico altera los estados de entrada esperados, siempre con verificación independiente.

## Benchmarks y rendimiento

Resultados de la Tabla 1 del paper sobre 635 ejemplos retenidos del split de prueba. La tasa de respuesta válida mide la frecuencia con la que la salida se parsea; la cobertura es el porcentaje de registros esperados que el modelo predijo; las tres últimas columnas miden precisión en valores conocibles, en etiquetas conocible/no conocible y en valores no conocibles.

| Modelo | Válida | Cobertura | Valor conocible | Etiquetas | Valor no conocible |
|---|---:|---:|---:|---:|---:|
| Qwen3-1.7B (base) | 97,2% | 77,8% | 73,2% | 59,5% | 6,3% |
| BUSTA-BB-Qwen3-1.7B | 94,1% | 89,4% | 85,3% | 72,8% | 10,2% |
| Nemotron-3-Nano (base) | 72,0% | 68,3% | 63,3% | 58,4% | 9,3% |
| BUSTA-BB-Nemotron-3-Nano | 99,8% | 99,5% | 95,2% | 91,2% | 11,8% |

## Requisitos de hardware

- VRAM estimada: en bfloat16, aproximadamente 3,5 GB solo para pesos; en cuantización de 8 bits, alrededor de 1,8 GB; en 4 bits, en torno a 1 GB (estimaciones a partir del número de parámetros, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bfloat16; A100, H100, RTX 4090 y RTX 3090 son suficientes con holgura.
- Cabe en GPU de consumo: sí, en modelos como RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4090 y similares.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM; llama.cpp y Ollama requerirían conversión a GGUF, no documentada por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (valor conocible) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BUSTA-BB-Qwen3-1.7B | 1,72B | No disponible | 85,3% | Apache-2.0 | Hugging Face |
| BUSTA-BB-Nemotron-3-Nano | 30B (MoE, 3B activos) | No disponible | 95,2% | Sujeta a licencia NVIDIA Nemotron Open Model | Hugging Face |
| Qwen3-1.7B (base) | 1,72B | No disponible | 73,2% | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- La evaluación cubre únicamente bloques básicos individuales x86-64 de binarios Windows PE; el rendimiento en otras arquitecturas, en ejecución multi-bloque y en programas completos no se ha medido.
- El modelo puede omitir registros, devolver salida malformada o dar valores incorrectos; cada predicción debe tratarse como candidato y verificarse de forma independiente cuando la corrección sea crítica.
- La precisión en valores no conocibles es baja (10,2%), por lo que las predicciones de registros no deterministas son poco fiables.
- La tasa de respuesta válida (94,1%) es inferior a la del modelo base, lo que implica cierta pérdida de formato tras el ajuste.
- Soporte de idioma limitado al inglés.
- Sesgos conocidos: no documentados por el autor.
- Riesgo de alucinación: presente; el modelo puede generar valores de registro plausibles pero incorrectos.
- Licencia Apache-2.0 para el ajuste, pero conviene revisar los términos asociados a los artefactos publicados y a los binarios fuente del dataset.
- Uso previsto exclusivamente para investigación; no se recomienda su uso en producción sin validación adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/the-mitre-corporation/BUSTA-BB-Qwen3-1.7B
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset: https://huggingface.co/datasets/the-mitre-corporation/BUSTA-BB-Execution
- Paper: https://arxiv.org/abs/2610.36288
- Variante Nemotron: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Licencia NVIDIA Nemotron Open Model: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
