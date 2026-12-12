# the-mitre-corporation/BUSTA-BB-Qwen3-1.7B-GGUF

## Resumen

BUSTA-BB-Qwen3-1.7B es un ajuste fino de Qwen3-1.7B especializado en una tarea muy concreta de ingenieria inversa: predecir los valores de los registros de entrada de un unico bloque basico x86-64 a partir de su desensamblado y del estado de salida deseado. Lo desarrolla The MITRE Corporation y forma parte de un par de modelos (junto a una variante sobre NVIDIA Nemotron 3 Nano 30B-A3B) descritos en un articulo cientifico. La tarea resuelve un problema clasico del analisis binario: dada una transformacion sobre registros, determinar que valores de entrada la producen y, cuando no es posible determinarlos de forma unica, etiquetarlos como "unknowable".

El modelo parte de la arquitectura transformer densa de Qwen3-1.7B (1.720.574.976 parametros) y se post-entrena con Group Relative Policy Optimization (GRPO). Esta ficha cubre la version GGUF, una conversion de los pesos originales en bfloat16 a formatos cuantizados para llama.cpp y herramientas derivadas (Ollama, LM Studio, llama-cpp-python). La conversion no altera los pesos mas alla del formato numerico.

Es relevante para investigadores en reversing, analisis de malware y verificacion de programas que necesiten un componente ligero, ejecutable en hardware modesto, capaz de razonar sobre semantica de bloques basicos y devolver predicciones estructuradas con etiquetas de certeza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-1.7B), ajustado con GRPO |
| Parametros totales | 1.720.574.976 (1,72 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0, F16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (original en bfloat16) |

## Arquitectura y entrenamiento

El modelo es un transformer denso heredado de Qwen3-1.7B, sin cambios estructurales. El post-entrenamiento emplea Group Relative Policy Optimization (GRPO), una variante de optimizacion por politica con recompensas relativas dentro de grupos de muestras, orientada a mejorar la calidad de las predicciones estructuradas. El objetivo de entrenamiento puntua tanto las predicciones de valores de registros de entrada como las etiquetas knowable/unknowable.

Los datos de entrenamiento provienen de ejecuciones emuladas de bloques basicos extraidos de binarios Windows Portable Executable (PE) del corpus Assemblage. El dataset distribuido contiene 17.801 ejemplos (15.243 de entrenamiento, 2.076 de validacion y 482 de prueba) procedentes de 31 binarios fuente con licencias permisivas. Los conjuntos de entrenamiento, validacion y prueba son disjuntos por funcion de origen, lo que evita fuga de informacion entre splits. El ajuste modifico poco los pesos: en bfloat16, el 51% de los 1,72 mil millones de pesos son identicos bit a bit al modelo base y la distancia L2 relativa entre ambos es del 0,18%.

## Capacidades

- Prediccion de valores de registros de entrada para un bloque basico x86-64 dado su desensamblado y un estado de salida objetivo.
- Etiquetado de cada registro devuelto como knowable o unknowable, indicando cuando multiples valores de entrada son consistentes con la misma salida.
- Salida estructurada apta para parseo automatico (tasa de respuesta valida del 94,1% en la evaluacion del modelo completo).
- Modo de razonamiento activado por defecto mediante etiquetas think en la plantilla de chat, suprimible con `enable_thinking=False` en transformers o la opcion equivalente en llama.cpp.
- Generacion de texto conversacional en ingles.
- No se documentan capacidades de tool calling, vision, audio ni soporte multilingue mas alla del ingles.

## Casos de uso

- Analisis de malware: dado el desensamblado de un bloque basico sospechoso y un estado de registro de salida observado, el modelo estima que entradas lo producen, ayudando a reconstruir la logica de transformacion de datos.
- Verificacion de programas: comprobar si una secuencia de instrucciones implementa la transformacion esperada comparando las predicciones de registros de entrada con las especificadas formalmente.
- Ingenieria inversa asistida: integrado en un pipeline que desensambla funciones y consulta al modelo bloque a bloque para inferir flujo de datos entre registros.
- Generacion de casos de prueba: las predicciones de entrada sirven como semillas para construir entradas que ejerciten rutas concretas de un binario.
- Analisis de parches y diferencias: comparar las predicciones sobre bloques de dos versiones de un binario para localizar cambios semanticos en el manejo de registros.
- Docencia e investigacion en seguridad: herramienta ligera para experimentar con razonamiento sobre semantica de bajo nivel sin necesidad de infraestructura pesada, gracias a que la version Q4_K_M ocupa 1,11 GB.
- Etiquetado de datos a escala: usar el modelo para pre-etiquetar pares entrada/salida de bloques basicos y reducir el coste de anotacion manual en la construccion de nuevos datasets.

## Benchmarks y rendimiento

Resultados del articulo sobre 635 ejemplos reservados del split de prueba. La tasa valida mide la proporcion de salidas parseables; la cobertura, el porcentaje de registros esperados predichos; las tres ultimas columnas, la exactitud en valores knowable, en etiquetas knowable frente a unknowable y en valores unknowable.

| Modelo | Valida | Cobertura | Valor knowable | Etiquetas | Valor unknowable |
|---|---:|---:|---:|---:|---:|
| Qwen3-1.7B (base) | 97,2% | 77,8% | 73,2% | 59,5% | 6,3% |
| BUSTA-BB-Qwen3-1.7B | 94,1% | 89,4% | 85,3% | 72,8% | 10,2% |
| Nemotron-3-Nano (base) | 72,0% | 68,3% | 63,3% | 58,4% | 9,3% |
| BUSTA-BB-Nemotron-3-Nano | 99,8% | 99,5% | 95,2% | 91,2% | 11,8% |

Nota: estas cifras se midieron sobre el modelo en precision completa, no sobre los ficheros GGUF cuantizados. La model card indica que la generacion greedy del build Q4_K_M y de los pesos bfloat16 originales produjo salida identica token a token en la misma peticion.

## Requisitos de hardware

- VRAM estimada: unos 1,2 GB para Q4_K_M, 1,4 GB para Q5_K_M, 2,0 GB para Q8_0 y 3,6 GB para F16, contando pesos y margen de contexto.
- Cabe en cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) e incluso en CPU mediante llama.cpp.
- GPU recomendadas para mayor throughput: RTX 4090 o A100/H100 si se procesan lotes grandes de bloques en pipelines de analisis.
- Despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python y cualquier herramienta compatible con GGUF. La conversion se hizo con llama.cpp en el commit `0a59041`.
- Latencia y throughput concretos: no disponibles en la informacion proporcionada.
- Aviso de uso con llama-cli: activa el modo conversacion automaticamente cuando el modelo lleva plantilla de chat y reaplica la plantilla a un prompt ya formateado; usar `-no-cnv` si se entrega un prompt completamente formateado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (valor knowable) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BUSTA-BB-Qwen3-1.7B | 1,72 mil millones | no disponible | 85,3% | Apache-2.0 | GGUF y pesos completos en Hugging Face |
| Qwen3-1.7B (base) | 1,72 mil millones | no disponible | 73,2% | Apache-2.0 | Hugging Face |
| BUSTA-BB-Nemotron-3-Nano | 30B totales, 3B activos (MoE) | no disponible | 95,2% | sujeta a NVIDIA Nemotron Open Model License | Hugging Face |
| Nemotron-3-Nano (base) | 30B totales, 3B activos (MoE) | no disponible | 63,3% | NVIDIA Nemotron Open Model License | Hugging Face |

## Limitaciones y advertencias

- El modelo solo maneja bloques basicos x86-64 individuales; no razona sobre funciones completas ni sobre flujo de control entre bloques.
- La exactitud en valores unknowable es baja (10,2%), muy por debajo de la variante Nemotron (11,8%) y lejos de ser fiable para decidir cuando un registro carece de valor unico.
- La tasa de respuesta valida (94,1%) es inferior a la del modelo base (97,2%), aunque compensa con mayor cobertura y exactitud.
- Entrenado exclusivamente con binarios PE de Windows del corpus Assemblage; el rendimiento en otros formatos (ELF, Mach-O) u otras arquitecturas no esta documentado.
- Solo soporta ingles; no se documentan capacidades multilingues.
- La cuantizacion es con perdida; las metricas publicadas corresponden al modelo en precision completa. La verificacion de equivalencia se limita a una unica peticion con generacion greedy.
- Riesgo de alucinacion inherente a los modelos de lenguaje: las predicciones de registros deben validarse con ejecucion o herramientas formales antes de usarse en produccion.
- La licencia Apache-2.0 cubre el ajuste fino y el modelo base Qwen3; la variante Nemotron tiene condiciones adicionales de NVIDIA para redistribuir derivados.
- La model card incluye una nota de aprobacion para publicacion publica (Public Release Case Number 26-2613) de MITRE; conviene revisar los terminos de los artefactos liberados.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/the-mitre-corporation/BUSTA-BB-Qwen3-1.7B-GGUF
- Modelo base del ajuste: https://huggingface.co/the-mitre-corporation/BUSTA-BB-Qwen3-1.7B
- Dataset de ejecucion: https://huggingface.co/datasets/the-mitre-corporation/BUSTA-BB-Execution
- Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- NVIDIA Nemotron 3 Nano 30B-A3B BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Articulo (arXiv 2610.36288): https://arxiv.org/abs/2610.36288
- Licencia NVIDIA Nemotron Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
