# SuperNintendoChalmers/Swift-Qwen4-35B-A3B-EXL3

## Resumen

Swift-Qwen4-35B-A3B-EXL3 es una cuantizacion EXL3 del modelo ukisai/Swift-Qwen4-35B-A3B, publicada por el usuario SuperNintendoChalmers. Se trata de un artefacto de pesos comprimidos orientado a inferencia con ExLlamaV3, no de un modelo entrenado desde cero: el autor aplica cuantizacion auto-calibrada sobre el checkpoint base y distribuye tres variantes con distintos niveles de precision (4,17, 5,13 y 6,08 bits por peso). El prefijo del nombre y la nomenclatura "35B-A3B" sugieren una arquitectura de mezcla de expertos con aproximadamente 35 mil millones de parametros totales y unos 3 mil millones activos por token, aunque esta informacion no se detalla en la model card del repositorio.

La relevancia del artefacto es practica: permite ejecutar un modelo de gran tamano en hardware con VRAM limitada reduciendo el peso de los pesos a costa de una degradacion medible mediante divergencia KL. El autor reporta valores de KLD media de 0,0450, 0,0317 y 0,0268 para las variantes de 4,17, 5,13 y 6,08 bpw respectivamente, lo que ofrece una guia cuantitativa para elegir el compromiso entre tamano y fidelidad.

El repositorio tiene 93,9 GB y no registra descargas ni likes en el momento de la consulta, lo que indica una publicacion muy reciente y de nicho. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere MoE con ~35B totales y ~3B activos, sin confirmar en la model card) |
| Parametros totales | no disponible (el identificador indica 35B) |
| Parametros activos | no disponible (el identificador indica A3B, ~3B activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 auto-calibrada: 4,17 bpw, 5,13 bpw y 6,08 bpw (todas H6, NG8) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | EXL3 (safetensors con cuantizacion ExLlamaV3; incluye ngram safetensors copiados del repositorio de turboderp) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base. El identificador "35B-A3B" y el linaje respecto a la familia Qwen apuntan a un transformer con mezcla de expertos de aproximadamente 35 mil millones de parametros totales y unos 3 mil millones activos por token, pero el repositorio no confirma esta estructura ni aporta detalles sobre numero de expertos, capas o dimensiones ocultas. Tampoco se documentan los datos de entrenamiento del modelo base, el numero de tokens procesados ni si hubo fases de RLHF o DPO.

Lo que si documenta el autor es el proceso de cuantizacion. Se aplica EXL3 con calibracion propia: la traza de auto-calibracion y la traza de evaluacion en held-out se generan a partir de la cuantizacion intermedia de 6 bpw, siguiendo el procedimiento descrito en la documentacion de ExLlamaV3. Las tres variantes usan H6 (no H5 para la de 4 bpw) y NG8, y los tensores de ngram se toman del repositorio de turboderp. El resultado se evalua mediante divergencia KL frente al modelo sin cuantizar, con los valores ya citados.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base, sin verificar en este repositorio.
- Generacion de codigo y matematicas: presumiblemente presentes por el linaje Qwen, no documentadas aqui.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Despliegue en GPU de consumo con VRAM ajustada: la variante de 4,17 bpw reduce el peso de los pesos y permite cargar el modelo en tarjetas de 24-48 GB, con una degradacion de calidad medida por KLD de 0,0450 frente al checkpoint original.
- Servicio de inferencia de alta fidelidad: la variante de 6,08 bpw ofrece la menor divergencia (KLD 0,0268) y es la opcion adecuada cuando se dispone de VRAM suficiente y se prioriza la calidad sobre el ahorro de memoria.
- Evaluacion comparativa de cuantizaciones: las tres variantes con sus valores de KLD permiten estudiar el compromiso precision-tamano en un mismo modelo y calibrar umbrales de aceptacion para pipelines propios.
- Prototipado local con ExLlamaV3: al estar en formato EXL3, se integra directamente en el ecosistema ExLlamaV3 para pruebas de generacion en estaciones de trabajo con una o varias GPU.
- Investigacion sobre degradacion por cuantizacion: el repositorio incluye trazas de calibracion y evaluacion, utiles para reproducir el analisis de divergencia KL.
- Base para fine-tuning o destilado posterior: al conservar licencia Apache 2.0, el artefacto puede servir como punto de partida en experimentos que toleren pesos cuantizados.

## Benchmarks y rendimiento

| Variante | Bits por peso | Configuracion | KLD media |
|---|---|---|---|
| 4.17bpw_h6_ng8 | 4,17 | H6, NG8 | 0,0450 |
| 5.13bpw_h6_ng8 | 5,13 | H6, NG8 | 0,0317 |
| 6.08bpw_h6_ng8 | 6,08 | H6, NG8 | 0,0268 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el repositorio ocupa 93,9 GB en total, repartido entre las tres variantes. La variante de 4,17 bpw es la mas ligera y la de 6,08 bpw la mas pesada.
- GPU recomendadas: no especificadas por el autor. Por el formato EXL3, requiere GPU NVIDIA con soporte de ExLlamaV3.
- Cabe en GPU de consumo: no confirmado; depende de la variante y de la VRAM disponible, dato que no se detalla.
- Opciones de despliegue: ExLlamaV3 (formato nativo EXL3). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-EXL3 | no disponible (~35B totales, ~3B activos segun identificador) | no disponible | EXL3 4,17 / 5,13 / 6,08 bpw | Apache 2.0 | Hugging Face |
| ukisai/Swift-Qwen4-35B-A3B (base) | no disponible (~35B totales, ~3B activos segun identificador) | no disponible | pesos sin cuantizar | no disponible | Hugging Face |
| Otras cuantizaciones EXL3 del mismo base | no disponible | no disponible | EXL3 | Apache 2.0 | no disponible |

No se dispone de datos de rendimiento de modelos alternativos en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion medible: incluso la variante de 6,08 bpw presenta una KLD media de 0,0268 frente al modelo sin cuantizar.
- La model card no documenta sesgos, riesgos de alucinacion ni limitaciones de contexto o idioma del modelo base.
- No se especifican los idiomas soportados, lo que impide garantizar un comportamiento correcto en castellano u otras lenguas.
- El repositorio no registra descargas ni likes, y su fecha de creacion es muy reciente; no hay validacion independiente de la calidad de las cuantizaciones.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base y conviene verificar las condiciones del checkpoint original antes de desplegarlo en produccion.
- El formato EXL3 limita el despliegue a ExLlamaV3; no es compatible directamente con llama.cpp, Ollama o vLLM sin conversion.
- No hay informacion sobre latencia, throughput ni requisitos minimos de VRAM, lo que dificulta planificar un despliegue en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SuperNintendoChalmers/Swift-Qwen4-35B-A3B-EXL3
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Variante 4.17 bpw: https://huggingface.co/SuperNintendoChalmers/Swift-Qwen4-35B-A3B-EXL3/tree/4.17bpw_h6_ng8
- Variante 5.13 bpw: https://huggingface.co/SuperNintendoChalmers/Swift-Qwen4-35B-A3B-EXL3/tree/5.13bpw_h6_ng8
- Variante 6.08 bpw: https://huggingface.co/SuperNintendoChalmers/Swift-Qwen4-35B-A3B-EXL3/tree/6.08bpw_h6_ng8
- Grafico de KLD: https://huggingface.co/SuperNintendoChalmers/Swift-Qwen4-35B-A3B-EXL3/resolve/main/qb_kld.png
- Documentacion de ExLlamaV3: no disponible en la informacion proporcionada.
