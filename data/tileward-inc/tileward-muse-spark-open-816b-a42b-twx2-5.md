# Tileward-Inc/Tileward-Muse-Spark-Open-816B-A42B-TWX2.5

## Resumen
Tileward-Muse-Spark-Open-816B-A42B-TWX2.5 es una cuantizacion del modelo Muse Spark Open de Meta, desarrollada por Tileward. El modelo resultante pesa 388,1 GB en disco, un 27 % menos que la version NVFP4 de Meta, y mantiene un rendimiento dentro de un punto del original en MMLU. La arquitectura subyacente es un transformer MoE de 816 mil millones de parametros totales con 42 mil millones activos, segun la nomenclatura del identificador. El proyecto busca reducir el numero de GPUs B300 necesarias para operar el modelo con su ventana completa de 1.048.576 tokens: dos tarjetas en lugar de cuatro para la build NVFP4 de Meta y ocho para la version original de 16 bits. Esta cuantizacion es relevante porque las cuantizaciones convencionales a 4 bits reducen el tamano a costa de degradar la fidelidad; TWX2.5 busca mantener compatibilidad funcional con el original a menor coste de memoria. Hay que senalar que los pesos no se publican en el repositorio de Hugging Face: el modelo solo esta disponible previa peticion.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Muse Spark Open 816B-A42B) |
| Parametros totales | 816 mil millones |
| Parametros activos | 42 mil millones |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | TWX2.5 (metodo propietario de Tileward de 388,1 GB); cuantizaciones de referencia del autor: 16 bits original y NVFP4 |
| Idiomas soportados | no disponibles |
| Licencia | muse-model-license (ver enlace de licencia en la seccion de enlaces) |
| Formato de pesos | no disponible (pesos no publicados en el repositorio) |

## Arquitectura y entrenamiento
El modelo es una cuantizacion por compresion de pesos del Muse Spark Open 816B-A42B de Meta. La arquitectura subyacente es un transformer de mezcla de expertos con 816 mil millones de parametros totales y 42 mil millones activos. Tileward no especifica en la informacion disponible el esquema exacto de compresion TWX2.5 (tipos de dato, granularidad de cuantizacion ni calibracion), pero si las metricas de fidelidad frente al original: 0,6 % de hechos inventados al escribir documentos frente al 0,4 % del modelo original, 1.200 llamadas a herramientas correctas de 1.200 frente a 1.197 del original, y acuerdo de siguiente palabra del 89,2 % frente al original.

La informacion sobre los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF o DPO) no esta disponible en la informacion proporcionada. El valor diferencial de esta build reside en la gestion de memoria: el autor indica que funciona en dos tarjetas B300 con la ventana completa de 1.048.576 tokens, mientras que la build NVFP4 de Meta necesita cuatro y la version original de 16 bits necesita ocho.

## Capacidades
- Generacion de texto y razonamiento: el autor reporta 89,8 de precision en MMLU (5-shot) y acuerdo de siguiente palabra del 89,2 % con el modelo original.
- Llamadas a herramientas (tool calling): el autor reporta 1.200 llamadas correctas de 1.200, por encima de las 1.197 del original.
- Recuperacion en contexto largo: el autor reporta 80 hechos ocultos encontrados de 80 hasta 1.040.000 tokens.
- Escritura de documentos con datos verificables: el autor reporta 0,6 % de hechos inventados frente al 0,4 % del original.
- Capacidades multilingues: no disponibles.
- Capacidades especiales de modo thinking, vision o audio: no disponibles.

## Casos de uso
- Analisis de repositorios o corpus documentales completos: con 1.048.576 tokens de contexto el modelo puede procesar libros, expedientes o conjuntos de articulos en una sola pasada; el autor reporta 80 de 80 hechos encontrados hasta 1.040.000 tokens en pruebas de recuperacion en contexto.
- Agentes con herramientas: el rendimiento reportado (1.200 de 1.200 llamadas correctas) lo hace adecuado para pipelines automaticos que requieren invocar APIs y encadenar pasos.
- Redaccion tecnica con trazabilidad: el autor reporta un 0,6 % de hechos inventados en la redaccion de documentos, lo que reduce el riesgo en informes que deben ceñirse a fuentes proporcionadas en el contexto.
- Razonamiento generalista: el 89,8 de MMLU (5-shot) lo posiciona para tareas de evaluacion de conocimiento en dominios academicos y tecnicos.
- Despliegue en infraestructura acotada: al requerir dos B300 con la ventana completa en lugar de cuatro (build NVFP4) u ocho (version de 16 bits), el modelo permite operar capacidades de 816 mil millones de parametros en menor hardware.
- Integracion en entornos de alta densidad de memoria: el peso de 388,1 GB en disco reduce el almacenamiento y el tiempo de carga frente a los 533 GB de la build NVFP4 y los 1.644,3 GB de la version original.

## Benchmarks y rendimiento
Resultados declarados por el autor (no verificados en la model card):

| Prueba | Resultado |
|---|---|
| MMLU (5-shot), accuracy | 89,8 (no verificado) |

Comparativa del autor con el modelo base y otras builds:

| Modelo | Tamano en disco | Minimo de B300 | MMLU (5-shot) |
|---|---|---|---|
| Muse Spark Open 16 bits (original) | 1.644,3 GB | 8 | 90,3 |
| Build NVFP4 de Meta | 533,0 GB | 4 | 90,2 |
| Tileward TWX3 | 436,4 GB | 2 (4 con ventana completa) | 90,1 |
| Tileward TWX2.5 | 388,1 GB | 2 | 89,8 |

Fidelidad frente al original (una sesion en ocho tarjetas):

| Metrica | Original | NVFP4 de Meta | TWX2.5 |
|---|---|---|---|
| Hechos inventados al escribir documentos (menor es mejor) | 0,4 % | 0,6 % | 0,6 % |
| Llamadas a herramientas correctas (de 1.200) | 1.197 | 1.199 | 1.200 |
| Hechos ocultos encontrados hasta 1.040.000 tokens (de 80) | 80 | 80 | 80 |
| Acuerdo de siguiente palabra con el original | – | 95,0 % | 89,2 % |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- Peso en disco: 388,1 GB para TWX2.5; 436,4 GB para TWX3; 533,0 GB para la build NVFP4 de Meta; 1.644,3 GB para la version original de 16 bits.
- GPU recomendadas segun el autor: B300. Minimo de dos B300 para TWX2.5 con la ventana completa de 1.048.576 tokens; cuatro para la build NVFP4 de Meta; ocho para la version original.
- Cabe en GPU de consumo: no disponible; el tamano de 388,1 GB descarta GPU de consumo en una sola tarjeta.
- Opciones de despliegue: no disponibles (no se publican pesos ni instrucciones de servidores como vLLM, llama.cpp, Ollama o TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros totales / activos | Contexto | MMLU (5-shot) | Minimo de B300 | Tamano en disco | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Tileward Muse Spark Open TWX2.5 | 816B / 42B | 1.048.576 | 89,8 | 2 | 388,1 GB | muse-model-license | Previa peticion |
| Tileward Muse Spark Open TWX3 | 816B / 42B | 1.048.576 | 90,1 | 2 (4 con ventana completa) | 436,4 GB | muse-model-license | Previa peticion |
| Muse Spark Open NVFP4 (Meta) | 816B / 42B | 1.048.576 | 90,2 | 4 | 533,0 GB | muse-model-license | No disponible en la informacion proporcionada |
| Muse Spark Open 16 bits (Meta) | 816B / 42B | 1.048.576 | 90,3 | 8 | 1.644,3 GB | muse-model-license | Publicado por Meta en Hugging Face |

## Limitaciones y advertencias
- Los pesos no se publican en el repositorio de Hugging Face: el acceso es solo bajo peticion y no puede verificarse en local sin contacto previo con Tileward.
- La licencia muse-model-license es de tipo "other"; las condiciones exactas de uso comercial deben consultarse en el enlace de licencia del modelo base. No se proporcionan restricciones detalladas en la informacion disponible.
- La cuantizacion TWX2.5 reduce el acuerdo de siguiente palabra con el original al 89,2 % (frente al 95,0 % de la build NVFP4 de Meta): puede haber deriva en tareas generativas que no estan cubiertas por las pruebas del autor.
- El 0,6 % de hechos inventados frente al 0,4 % del original implica mayor riesgo de alucinacion en generacion de documentos.
- El resultado de MMLU (89,8) figura como no verificado en la model card.
- Los idiomas soportados no se indican; el rendimiento multilingue no puede evaluarse con los datos disponibles.
- El repositorio muestra 0,0 GB y 0 descargas, coherente con la ausencia de publicacion de pesos.
- Los detalles de la arquitectura del modelo base (entrenamiento, datos, RLHF/DPO) no estan disponibles en la informacion proporcionada.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Tileward-Inc/Tileward-Muse-Spark-Open-816B-A42B-TWX2.5
- Modelo base (Meta): https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B
- Licencia del modelo base: https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B/blob/main/LICENSE.md
- Build TWX3 de Tileward: https://huggingface.co/Tileward-Inc/Tileward-Muse-Spark-Open-816B-A42B-TWX3
- Investigacion de Tileward: https://tileward.com/research/a-smaller-muse-spark/
- Biblioteca de modelos de Tileward: https://tileward.com/model-library/#model-musesparkopentwx25
- Repositorio de investigacion de Tileward: https://tileward.com/research/
- Sitio de Tileward: https://tileward.com
- Reserva de llamada con un ingeniero: https://calendar.app.google/hg2DzFTxKJgwFWm19
