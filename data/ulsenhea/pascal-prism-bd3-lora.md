# ulsenhea/pascal-prism-bd3-lora

## Resumen

Pascal Prism BD3 LoRA es un adaptador experimental de bajo rango (rank 16) desarrollado por el usuario ulsenhea, publicado el 1 de enero de 2027, que se aplica sobre el modelo base aspaslabs/pascal-mini-base. Su propósito concreto es la rellenación de ocho tokens enmascarados simultáneamente mediante un esquema de block diffusion, es decir, un experimento de decodificación no autorregresiva por bloques en el que el modelo predice varias posiciones ocultas a la vez en lugar de generar token a token.

El adaptador se entrenó durante 256 pasos sobre 1.024 registros sintéticos en inglés y portugués de Brasil, y según la model card recupera el 86,7 % de los tokens ocultos en 32 registros nuevos generados a partir de las mismas dos plantillas. Es importante destacar que aprende únicamente frases recurrentes de esas dos plantillas y no generaliza: con las ocho posiciones finales ocultas, la precisión cae al 2,9 % en prosa portuguesa no relacionada, al 5,3 % en prosa inglesa y al 1,7 % en Python.

Su relevancia es estrictamente metodológica: sirve como prueba de concepto reproducible del runtime Pascal Prism para decodificación por bloques, no como un modelo de producción. El autor recomienda explícitamente usar la versión congelada de Pascal sin reentrenamiento para cualquier caso real, ya que esta versión puede inventar mediciones y no debe emplearse como fuente de datos de sensores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de rango 16 (matrices query y value) sobre el transformer del modelo base aspaslabs/pascal-mini-base; esquema de block diffusion por bloques de 8 tokens |
| Parametros totales | No disponible (el adaptador contiene solo las matrices LoRA de query y value; el numero de parametros escalares no se publica). El modelo base tiene un tamano no disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; el adaptador se sirve en pesos BF16 / precisión completa para carga, y no se documentan versiones cuantizadas GGUF, GPTQ ni AWQ |
| Idiomas soportados | Ingles y portugues de Brasil (segun los tags y los datos de entrenamiento sinteticos) |
| Licencia | Apache-2.0 para las matrices del adaptador; el modelo base y el tokenizador upstream conservan sus propios terminos |
| Formato de pesos | safetensors con formato personalizado (archivo tipo PT que solo incluye matrices LoRA Q y V, rank 16, escalado unitario) |

## Arquitectura y entrenamiento

El adaptador emplea low-rank adaptation con rango 16 y escalado unitario, limitado a las proyecciones de query y value de la atención del modelo base. El formato de pesos es propio del proyecto: no es un safetensors estándar cargable por PEFT, sino un archivo PT que el runtime Pascal Prism interpreta directamente, lo que obliga a usar el repositorio de código del proyecto para su carga en lugar de pipelines genéricos de Hugging Face.

El entrenamiento se realizó durante 256 pasos sobre 1.024 registros sintéticos en inglés y portugués de Brasil, generados a partir de dos plantillas recurrentes. La tarea de entrenamiento es la rellenación de ocho tokens enmascarados de forma simultánea (block diffusion), lo que explica tanto el 86,7 % de recuperación de tokens ocultos en 32 registros nuevos de las mismas plantillas como el desplome de precisión (2,9 %, 5,3 % y 1,7 % en prosa portuguesa, inglesa y código Python, respectivamente) cuando los textos no siguen esas plantillas. No se documenta el uso de RLHF, DPO u otras fases de alineación posteriores.

## Capacidades

- Relleno de tokens enmascarados por bloques de ocho posiciones simultáneas (block diffusion), integrado en el sampler iterativo del runtime Pascal Prism.
- Generación de texto limitada a los patrones sintéticos memorizados de las dos plantillas de entrenamiento.
- Soporte de idiomas inglés y portugués de Brasil, restringido al dominio de las plantillas.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documentan capacidades de visión, audio, pensamiento extendido ni etiquetas think.
- Reproducción de la evaluación mediante el script check_adapter.py sobre CUDA con BF16, que descarga el snapshot fijado del modelo base, verifica sus digests SHA-256 y compara precisión y ejemplo de completado.

## Casos de uso

- Reproducción del experimento del autor: ejecutar check_adapter.py sobre una GPU CUDA con soporte BF16 para verificar el 86,7 % de recuperación de tokens y el ejemplo de completado registrado, y comprobar si la configuración propia produce resultados equivalentes o divergentes.
- Evaluación académica de decodificación no autorregresiva: usar el adaptador como banco de pruebas controlado para medir cómo el número de tokens enmascarados (ocho) y el numero de pasos del sampler iterativo afectan al coste y a la precisión, eliminando la variabilidad de datasets reales.
- Benchmark de generalización en block diffusion: comparar su precisión por idioma y dominio (prosa portuguesa, prosa inglesa, Python) frente a otros esquemas de relleno, sirviendo como referencia negativa de sobreajuste deliberado a plantillas.
- Integración en el runtime Pascal Prism: validar el formato personalizado de pesos (rank 16, escalado unitario) y la carga de matrices Q/V como paso previo a la experimentación con modelos base distintos.
- Diagnóstico de alucinación en rellenado de registros: observar el 13,7 % de tokens no recuperados y la aparición de mediciones inventadas para calibrar detectores de alucinación en tareas de imputación de datos tabulares.
- Pruebas de CI de software de decodificación: usar la precisión registrada en evaluation.json como comprobación de regresión cuando se modifica el sampler o la implementación de atención del runtime.
- Prototipado de relleno sintético en dos idiomas: generar registros completos a partir de plantillas en inglés y portugués con 13 de 32 bloques sintéticos enteramente recuperados, sin implicación con datos reales.

## Benchmarks y rendimiento

Los datos publicados corresponden a una evaluación interna de rellenado de tokens sobre registros sintéticos, no a benchmarks estándar como MMLU, HumanEval o GSM8K. La tabla refleja las cifras literalmente indicadas en la model card.

| Evaluacion | Metrica | Resultado |
|---|---|---|
| Recuperacion de tokens ocultos (32 registros nuevos, mismas plantillas) | Precision tras 256 pasos | 86,7 % |
| Bloque completo de 8 posiciones ocultas (sampler iterativo) | Bloques recuperados | 13 de 32 |
| Rellenado en prosa portuguesa no relacionada | Precision con 8 posiciones finales ocultas | 2,9 % |
| Rellenado en prosa inglesa | Precision con 8 posiciones finales ocultas | 5,3 % |
| Rellenado en codigo Python | Precision con 8 posiciones finales ocultas | 1,7 % |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otras evaluaciones generalistas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende casi por completo del modelo base aspaslabs/pascal-mini-base, cuyo tamano no se publica. El adaptador en si ocupa un almacenamiento despreciable (el repositorio aparece con 0,0 GB).
- GPU recomendadas: no se indican modelos concretos. Los requisitos documentados son que la maquina tenga CUDA y soporte de BF16.
- Cabida en GPU de consumo: no disponible; no se especifican minimos de memoria ni se confirma que quepa en Tarjetas como RTX 4090 o RTX 3060.
- Opciones de despliegue: runtime propio Claramente identificado (github.com/artur-leonel/pascal-prism) instalado con pip install -e .; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que ademas no entenderian el formato personalizado del archivo.
- Latencia y throughput: no disponibles. La unica referencia temporal es que el entrenamiento consumio 256 pasos.
- Nota de reproducibilidad: el autor advierte que otras GPU u otras versiones de las bibliotecas pueden producir resultados distintos de los registrados.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento en rellenado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Pascal Prism BD3 LoRA (este) | Adapter LoRA rank 16 sobre pascal-mini-base | No disponible | No disponible | 86,7 % en plantillas; 2,9 % / 5,3 % / 1,7 % fuera de plantilla | Apache-2.0 (adapter) | Hugging Face, 0 descargas y 0 likes en el momento de redactar |
| Pascal Prism congelado (configuracion recomendada por el autor) | Pascal Mini sin reentrenamiento | No disponible | No disponible | No disponible en esta informacion; citado como referencia por el autor | Apache-2.0 | GitHub del proyecto y pesos originales de Pascal Mini |
| aspaslabs/pascal-mini-base | Modelo base | No disponible | No disponible | No disponible | No disponible en esta informacion | Hugging Face |

Como el ecosistema de adaptadores de block diffusion publicados en el mismo modelo base es practicamente inexistente en la informacion disponible, no se identifican alternativas externas comparables; la comparativa pertinente es frente al Pascal Mini sin adaptador, que el propio autor recomienda para uso real. No disponible el resto de modelos similares.

## Limitaciones y advertencias

- Sobreajuste severo a plantillas: aprende frases recurrentes de dos plantillas y su precision se hunde al 2,9 % en prosa portuguesa, 5,3 % en prosa inglesa y 1,7 % en Python cuando los textos no siguen los patrones entrenados.
- Generación de datos falsos: el autor advierte explicitamente de que el adaptador puede inventar mediciones y que su salida no debe usarse como datos de sensores.
- Uso recomendado puramente experimental: para aplicaciones reales, el autor indica que se use la version congelada de Pascal sin reentrenar, que emplea los pesos originales de Pascal Mini y no necesita descargar el adaptador.
- Formato de pesos no estandar: el archivo PT con matrices Q/V y escalado unitario solo se carga con el runtime Pascal Prism; no es compatible con PEFT, vLLM, llama.cpp ni Ollama sin conversion.
- Idiomas limitados a ingles y portugues de Brasil, y solo dentro del dominio de las plantillas de entrenamiento.
- Reproducibilidad dependiente del entorno: otros modelos de GPU o versiones de PyTorch pueden dar cifras distintas de las publicadas.
- Adopcion nula: 0 descargas y 0 likes en el momento de la ficha, sin pipeline declarado en Hugging Face, lo que sugiere ausencia de validacion por terceros.
- Licencia: Apache-2.0 cubre solo las matrices del adaptador; el modelo base y el tokenizador upstream tienen terminos propios que deben revisarse antes de cualquier uso, incluido el comercial.
- Longitud de contexto, cuantizaciones y requisitos de VRAM no documentados, lo que impide planificar un despliegue en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ulsenhea/pascal-prism-bd3-lora
- Repositorio del runtime Pascal Prism: https://github.com/artur-leonel/pascal-prism
- Informe tecnico PDF: https://github.com/artur-leonel/pascal-prism/blob/ba96ede283c2c50249b3e51e447c9e17da4e9a5f/docs/pascal-prism.pdf
- Modelo base: https://huggingface.co/aspaslabs/pascal-mini-base
- Fichero evaluation.json: disponible en el repositorio del adaptador (evaluation.json)
