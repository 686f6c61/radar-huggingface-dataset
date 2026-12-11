# sybeeria/halo-cad-ministral3-8b-lora

## Resumen

Halo CAD Ministral3 8B LoRA es un adaptador LoRA de tipo PEFT sobre el modelo base Ministral 3 8B Instruct de Mistral AI, desarrollado por el usuario sybeeria. Su proposito es convertir descripciones textuales de piezas mecanicas en programas Python ejecutables con la libreria build123d, de forma que la geometria resultante sea editable mediante parametros en lugar de quedar fijada como un fichero STEP. El adaptador se entreno en el marco de la competicion White Circle Halo, en la pista ft-mistral.

El modelo resuelve un problema concreto: la generacion de codigo CAD parametrico a partir de lenguaje natural para una unica pieza de revolucion o mecanica simple, especificando dimensiones, ejes y caracteristicas en milimetros. No se trata de un modelo generalista, sino de un ajuste fino especializado que hereda del base la capacidad conversacional y de generacion de texto, y anade la convencion de emitir un programa Python en bloque de codigo que asigna el solido a la variable `result`.

Es relevante ahora porque demuestra un flujo de trabajo reproducible de ajuste fino con LoRA sobre un modelo de 8B en una sola GPU H200, con datos y evaluacion publicados, y porque expone con honestidad sus limites: el propio autor documenta que en un conjunto de 200 soportes de rodamiento retenidos el adaptador no supero ninguna prueba de geometria, lo que lo situa como prototipo de investigacion y no como herramienta de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (Ministral 3 8B Instruct) |
| Parametros totales | no disponible (adaptador LoRA de 0,4 GB; el base es de 8B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (entrenamiento con tope de 4096 tokens) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base en BF16) |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); el base en BF16 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Ministral 3 8B Instruct, un transformer decoder-only de 8.000 millones de parametros. El ajuste se realizo con LoRA de rango 64 y alpha 128, batch efectivo de 8, semilla 42, tope de 4096 tokens y perdida calculada solo sobre la completacion (completion-only loss). El entrenamiento consistio en dos epocas de SFT con Halo sobre una unica GPU Modal H200; el checkpoint publicado (B1) es el paso 1.267 del run.

El conjunto de datos contiene 10.130 conversaciones: 7.500 pares de CAD procedural y 2.630 ejemplos de dialogo, herramientas y aritmetica. El adaptador se debe cargar sobre el base BF16 en la revision `fb3313d27dd71163eb24636a1845883489b542f2`, y el adaptador en la revision `1f0f0c54ced318eb021be5c35f878bbd27689a1f`; el SHA-256 de los pesos es `1e8b7eac3f7fb3d5abf83a512f4a7261681269373aa5d24a8a7064b25ddf1002`. Se usa la plantilla de chat del base con el mensaje de sistema de cualquier par CAD del mix de entrenamiento.

## Capacidades

- Generacion de codigo Python para CAD parametrico con build123d a partir de descripciones textuales de una pieza mecanica.
- Interpretacion de dimensiones, ejes y caracteristicas expresadas en milimetros (por ejemplo, arandela plana en XY con diametro exterior de 40 mm, taladro de 14 mm y espesor de 3 mm).
- Emision de la respuesta como programa Python en bloque de codigo que asigna el solido a la variable `result`.
- Conservacion de la capacidad conversacional y de generacion de texto heredada del base Ministral 3 8B Instruct.
- Ejemplos de dialogo, uso de herramientas y aritmetica incluidos en el mix de entrenamiento (2.630 ejemplos).
- Capacidad multilingue limitada al ingles segun la model card.

## Casos de uso

- Generacion de piezas parametricas editables: dado un enunciado con cotas, el adaptador produce codigo build123d que el ingeniero puede modificar cambiando parametros, a diferencia de un STEP que solo conserva geometria.
- Prototipado rapido de utillaje sencillo: arandelas, soportes y piezas de revolucion descritas en texto se convierten en un script ejecutable para iterar sobre dimensiones antes de fabricar.
- Automatizacion de variantes de diseno: partiendo de una plantilla de codigo generada, se pueden barrer familias de cotas en un pipeline de CI para producir variantes de una misma pieza.
- Asistencia en entornos de aprendizaje de CAD programatico: el modelo sirve para ilustrar la traduccion de una especificacion mecanica a codigo build123d, siempre con revision humana del resultado.
- Investigacion sobre ajuste fino especializado: el adaptador, sus datos y su evaluacion constituyen un caso reproducible para estudiar SFT con LoRA en tareas de codigo con verificacion geometrica.
- Integracion en herramientas de diseno asistido: el script generado puede alimentar un visor o un exportador a STEP, manteniendo el codigo fuente como artefacto principal del diseno.
- Evaluacion comparativa de modelos base: sirve como referencia de cuanto puede aportar un ajuste fino pequeno frente al base sin ajustar en una tarea de codigo CAD.

## Benchmarks y rendimiento

| Evaluacion | B1 (adaptador publicado) | Base sin ajustar | Otro run de entrenamiento |
|---|---|---|---|
| 600 disenos originales, 1 muestra por diseno y 3 semillas (1800 casos) | 655/1800 | 1/1800 | 551/1800 |
| 200 soportes de rodamiento retenidos, por semilla | 0 casos superados en cada semilla | no disponible | no disponible |

Las puntuaciones del conjunto de 600 disenos fueron visibles durante la seleccion de checkpoint, por lo que no constituyen una medida limpia de generalizacion. El conjunto de 200 soportes de rodamiento se retuvo hasta despues de esa decision y el adaptador no supero ningun caso en ninguna semilla. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El adaptador ocupa 0,4 GB; el modelo base BF16 de 8B requiere aproximadamente 16 GB de VRAM solo para pesos, mas memoria para el contexto y el runtime.
- GPU recomendadas: H200 (usada en el entrenamiento), A100 80 GB o H100 para inferencia comoda en BF16; una RTX 4090 de 24 GB puede alojar el base en BF16 con contexto moderado.
- En GPUs de consumo es viable con cuantizacion del base (por ejemplo, 4 bits) y carga del adaptador PEFT, aunque la informacion proporcionada no detalla cuantizaciones probadas.
- Opciones de despliegue: transformers con PEFT, vLLM o TGI con soporte de adaptadores; llama.cpp u Ollama requeririan fusionar el adaptador en el base y convertir a GGUF, procedimiento no documentado en la model card.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Halo CAD Ministral3 8B LoRA | 8B (base) + LoRA | no disponible | CAD parametrico build123d | apache-2.0 | Hugging Face, 2 descargas |
| Ministral 3 8B Instruct (base) | 8B | no disponible | proposito general | no disponible en la informacion | Hugging Face |
| Otros adaptadores CAD sobre modelos abiertos | no disponible | no disponible | CAD | no disponible | no disponible |

No se dispone de datos de benchmarks comparables con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor califica el modelo como prototipo de investigacion para piezas de un unico solido y especificadas; no es apto para fabricacion sin verificacion.
- En el conjunto retenido de 200 soportes de rodamiento el adaptador no supero ningun caso en ninguna semilla, lo que indica escasa generalizacion fuera de la distribucion de entrenamiento.
- Los modelos con apariencia correcta pueden omitir caracteristicas, orientar mal un taladro o ignorar silenciosamente una cota.
- Un build correcto no garantiza que la geometria coincida con la especificacion, ni el rendimiento estructural, ni la aptitud para fabricacion.
- El codigo generado debe tratarse como codigo no confiable: inspeccionarlo, ejecutarlo solo en aislamiento y comprobar la forma antes de usarlo.
- El STEP exporta geometria sin los parametros Python; para conservar la editabilidad hay que retener el codigo fuente.
- Idioma limitado al ingles segun la model card.
- Riesgo de alucinacion inherente al modelo base y sesgos no documentados en la informacion disponible.
- La licencia apache-2.0 se aplica al adaptador; deben revisarse las condiciones del modelo base Ministral 3 8B Instruct para uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sybeeria/halo-cad-ministral3-8b-lora
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16/tree/fb3313d27dd71163eb24636a1845883489b542f2
- Dataset de entrenamiento: https://huggingface.co/datasets/sybeeria/halo-cad-sft
- Dataset de evaluacion: https://huggingface.co/datasets/sybeeria/halo-cad-eval
- Demo en Spaces: https://huggingface.co/spaces/sybeeria/halo-cad
- Generacion en vivo: https://sybeeria--halo-cad-demo-ui.us-east.modal.run/
