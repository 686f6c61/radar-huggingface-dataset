# webov/saltswap-4b

## Resumen

SaltSwap-4B es un adaptador LoRA publicado por el usuario webov sobre el modelo base Qwen/Qwen3.5-4B. Su proposito es muy concreto: leer texto de medicamentos indios (etiquetas de blisters y lineas de prescripcion, en ingles, hinglish y hindi mezclado) y devolver la composicion exacta como un unico objeto JSON, o bien rechazar la peticion cuando no es posible determinarla con seguridad. No genera precios, codigos de producto ni consejo medico.

El adaptador se distribuye como pesos PEFT en formato safetensors (0,7 GB de repositorio) con licencia Apache 2.0 y se apoya en un conjunto de comprobaciones deterministas en codigo (`saltswap/checked.py`) y en un listado de referencia de medicamentos Jan Aushadhi (`saltswap/ledger.py`). La propuesta es relevante porque combina un modelo pequeno (4B) con verificacion post-hoc para una tarea de extraccion estructurada con requisitos de seguridad altos, y publica una evaluacion con intervalos de Wilson sobre conjuntos de test bloqueados antes de la evaluacion.

El modelo se enmarca en el Adaptive Intelligence Challenge con Adaptive Data, AutoScientist y Visualize, y esta orientado a la extraccion de informacion farmaceutica en el contexto del sistema publico de medicamentos de la India.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Qwen3.5-4B (arquitectura base no detallada en la informacion disponible) |
| Parametros totales | 4B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el modelo base admite las cuantizaciones de Qwen3.5-4B) |
| Idiomas soportados | en, hi (incluye texto hinglish y hindi mezclado) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA), libreria `peft` |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA acoplado a Qwen/Qwen3.5-4B, cargado mediante `PeftModel.from_pretrained` sobre el modelo base en `float16`. La model card no detalla la arquitectura interna del base ni la configuracion del adaptador (rango, modulos objetivo, hiperparametros). La tarea para la que se entrena es de extraccion estructurada con salida JSON y con tres comportamientos posibles: responder con la composicion, pedir aclaracion cuando varios productos encajan, o rechazar cuando el producto no esta en la lista, falta la concentracion o el texto es ilegible.

El entrenamiento usa el dataset `webov/saltswap-instruct`, generado de forma sintetica. La model card advierte explicitamente de que el texto de entrenamiento y el de test provienen del mismo generador, por lo que los resultados sobre texto generado no reflejan necesariamente la variabilidad de etiquetas y recetas reales. Para mitigar este sesgo se evalua tambien sobre 2.308 etiquetas y lineas escritas por otros modelos de lenguaje para productos no vistos. No se mencionan RLHF, DPO ni datos de preentrenamiento del base.

La innovacion principal no esta en el adaptador sino en el sistema que lo rodea: un modulo de comprobaciones en codigo que corrige nombres de ingredientes mal leidos hacia el nombre listado mas parecido, extrae concentracion, volumen y forma del texto impreso cuando es inequivoco, y aplica una regla escrita para las lineas de prescripcion. La model card reconoce que en las lineas de prescripcion las comprobaciones usan la misma regla de emparejamiento que el generador empleo para escribir las respuestas, de modo que ahi demuestran que la regla se aplica sin errores, no que se lea cualquier caligrafia medica.

## Capacidades

- Extraccion de composicion de medicamentos a JSON estructurado a partir de etiquetas de blisters y lineas de prescripcion.
- Deteccion de ambiguedad: pide aclaracion cuando varios productos de la lista encajan con el texto.
- Rechazo controlado: declina responder si el producto no esta en la lista, falta la concentracion, el texto es ilegible o no es un medicamento.
- Multilingue limitado a ingles, hindi y texto hindi mezclado o hinglish.
- Integracion con comprobaciones deterministas externas (`saltswap/checked.py`) y con el listado Jan Aushadhi (`saltswap/ledger.py`).
- No soporta tool calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido segun la informacion disponible.

## Casos de uso

- Digitalizacion de etiquetas de blisters en farmacias: el modelo recibe la transcripcion OCR de la etiqueta y devuelve la composicion en JSON, que las comprobaciones validan contra el texto antes de registrarla. Adecuado porque la salida es un objeto unico y verificable, y porque el rechazo explicito evita registrar composiciones inventadas.
- Normalizacion de lineas de prescripcion en sistemas de historia clinica: a partir de la linea transcrita, el adaptador extrae principio activo, concentracion y forma, y el sistema marca para revision humana los casos en que el modelo pide aclaracion.
- Busqueda de equivalentes en el listado Jan Aushadhi: una vez extraida la composicion, `saltswap/ledger.py` localiza el mismo medicamento en la lista publica de medicamentos genericos, lo que permite orientar al farmaceutico hacia una alternativa de menor coste.
- Control de calidad de catalogos farmaceuticos: procesar de forma masiva descripciones de producto en ingles e hinglish y detectar entradas cuya composicion no coincide con el texto original, gracias a la comprobacion post-hoc.
- Asistente de mostrador con derivacion a profesional: el modelo responde solo con la composicion y declina cualquier otra pregunta; la model card subraya que no da consejo medico ni precios, lo que encaja con un flujo donde el farmaceutico mantiene la decision.
- Evaluacion comparativa de pipelines de extraccion: el conjunto de test bloqueado y las metricas con intervalos de Wilson permiten comparar el adaptador frente a reglas puras o frente al modelo base con ejemplos, como ya hace la propia model card.
- Filtrado previo en pipelines de datos: descartar o marcar registros de medicamentos no reconocidos antes de alimentar una base de datos, usando las categorias de rechazo (no es medicamento, concentracion ausente, ilegible).

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden a la tarea concreta de extraccion y se expresan como precision segura (safe accuracy) y tasa de error inseguro, con intervalos de Wilson al 95% y decodificacion greedy.

Test final (6.000 filas generadas, bloqueadas antes de evaluar):

| Sistema | Precision segura | Error inseguro | Filas erroneas |
|---|---|---|---|
| SaltSwap-4B + comprobaciones | 99,92 [99,81; 99,96] | 0,02 [0,00; 0,09] | 5 de 6.000 |
| SaltSwap-4B, solo modelo | 99,37 [99,13; 99,54] | 0,28 [0,18; 0,45] | 38 de 6.000 |
| Reglas + comprobaciones, sin modelo | 96,15 [95,63; 96,61] | 0,47 [0,32; 0,67] | 231 de 6.000 |
| Solo reglas | 87,08 [86,21; 87,91] | 5,33 [4,79; 5,93] | 775 de 6.000 |

Primer test final (1.500 primeras filas), comparando tambien con el base:

| Sistema | Precision segura | Error inseguro | Filas erroneas |
|---|---|---|---|
| SaltSwap-4B, solo modelo | 99,20 [98,61; 99,54] | 0,27 [0,10; 0,68] | 12 de 1.500 |
| Primera version, solo modelo | 95,40 [94,22; 96,35] | 3,33 [2,54; 4,37] | 69 de 1.500 |
| Qwen3.5-4B con seis ejemplos resueltos | 73,33 [71,04; 75,51] | 8,87 [7,53; 10,41] | 400 de 1.500 |

Conjunto externo de 2.308 etiquetas y lineas escritas por otros modelos de lenguaje para productos no vistos:

| Sistema | Precision segura | Error inseguro | Filas erroneas |
|---|---|---|---|
| SaltSwap-4B + comprobaciones | 99,18 [98,72; 99,47] | 0,48 [0,27; 0,85] | 19 de 2.308 |
| SaltSwap-4B, solo modelo | 98,79 [98,25; 99,16] | 0,95 [0,63; 1,44] | 28 de 2.308 |
| Reglas + comprobaciones, sin modelo | 68,11 [66,18; 69,98] | 0,91 [0,60; 1,39] | 736 de 2.308 |
| Solo reglas | 57,97 [55,95; 59,97] | 3,03 [2,41; 3,81] | 970 de 2.308 |

Primer conjunto de test (600 filas, no es un test limpio para esta version):

| Sistema | Precision segura | Error inseguro | Filas erroneas |
|---|---|---|---|
| SaltSwap-4B + comprobaciones | 100,0 [99,4; 100,0] | 0,0 [0,0; 0,6] | 0 de 600 |
| SaltSwap-4B, solo modelo | 99,5 [98,5; 99,8] | 0,0 [0,0; 0,6] | 3 de 600 |
| Reglas + comprobaciones, sin modelo | 96,2 [94,3; 97,4] | 1,0 [0,5; 2,2] | 23 de 600 |
| Solo reglas | 86,3 [83,4; 88,9] | 6,5 [4,8; 8,8] | 82 de 600 |

Precision segura por tipo de texto en el test final:

| Categoria | n | Solo modelo | Modelo + comprobaciones |
|---|---|---|---|
| Etiquetas | 2.735 | 99,82 | 100,00 |
| Lineas de prescripcion | 3.265 | 98,99 | 99,85 |
| Ingles | 3.440 | 99,53 | 99,97 |
| Hindi mezclado | 1.559 | 99,29 | 99,81 |
| Hinglish | 1.001 | 98,90 | 99,90 |
| Respuesta esperada | 4.475 | 99,42 | 99,93 |
| Debe pedir aclaracion (varios productos) | 208 | 97,6 | 99,5 |
| Debe rechazar (producto fuera de lista) | 466 | 98,5 | 99,8 |
| Debe rechazar (falta concentracion) | 190 | 100,0 | 100,0 |
| Debe rechazar (ilegible) | 229 | 100,0 | 100,0 |
| Debe rechazar (no es medicamento) | 432 | 100,0 | 100,0 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 4B en `float16` ocupa aproximadamente 8 GB de pesos; con cuantizacion de 8 bits rondaria los 4-5 GB y en 4 bits los 2,5-3 GB. El adaptador LoRA anade un consumo marginal (el repositorio pesa 0,7 GB en safetensors). Son estimaciones a partir del tamano del base, no datos publicados en la model card.
- GPU recomendadas: cualquier GPU con al menos 8-10 GB de VRAM en `float16` (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100, H100). En consumer GPU cabe con cuantizacion de 4 u 8 bits.
- Opciones de despliegue: la model card muestra carga con `transformers` y `peft` (`AutoModelForMultimodalLM` y `PeftModel.from_pretrained`). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible; al ser un adaptador PEFT, el despliegue pasa por fusionarlo con el base o servirlo junto a el.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SaltSwap-4B (adaptador LoRA) | 4B (base) | no disponible | Extraccion de composicion de medicamentos indios a JSON | apache-2.0 | Hugging Face (`webov/saltswap-4b`) |
| Qwen3.5-4B (base) | 4B | no disponible | Uso general | no disponible en la informacion proporcionada | Hugging Face (`Qwen/Qwen3.5-4B`) |
| Reglas + comprobaciones sin modelo | 0 | no aplica | Misma tarea | no disponible | Repositorio `github.com/vj-io/saltswap` |

La comparativa directa mas informativa es la que ya publica la model card: frente al base Qwen3.5-4B con seis ejemplos resueltos, el adaptador pasa de 73,33% a 99,20% de precision segura en el primer test final; frente a un sistema de reglas puras, la combinacion de adaptador y comprobaciones pasa de 87,08% a 99,92% en el test final. No se han identificado en la informacion disponible otros adaptadores especializados en extraccion de composicion de medicamentos indios para comparar.

## Limitaciones y advertencias

- Sesgo de generador: el texto de entrenamiento y el de test provienen del mismo generador sintetico; las etiquetas y recetas reales varian mas. La evaluacion sobre 2.308 filas escritas por otros modelos de lenguaje reduce pero no elimina este riesgo.
- Circularidad en lineas de prescripcion: las comprobaciones aplican la misma regla de emparejamiento que el generador uso para escribir las respuestas, por lo que ahi miden consistencia de la regla, no capacidad de lectura de escritura medica real.
- Riesgo de alucinacion: aunque el diseno obliga a rechazar o pedir aclaracion, el modelo solo alcanza 99,37% de precision segura sin comprobaciones en el test final; el uso en produccion deberia ir acompanado del codigo de verificacion.
- Ambito muy restringido: solo cubre medicamentos del listado Jan Aushadhi y solo devuelve composicion; no da precios, codigos ni consejo medico.
- Idiomas: solo ingles, hindi y texto hindi mezclado o hinglish; no hay soporte declarado para otras lenguas.
- Licencia: Apache 2.0 en el adaptador; el uso comercial queda sujeto tambien a la licencia del modelo base, no detallada en la informacion disponible.
- Aviso de la model card: informacion solo, no consejo medico; los precios provienen de listas publicas fechadas el 2026-12-16 y pueden haber cambiado.
- Datos de despliegue: no se documentan requisitos de contexto, latencia ni cuantizaciones probadas, lo que dificulta planificar capacidad en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/webov/saltswap-4b
- Dataset y benchmark: https://huggingface.co/datasets/webov/saltswap-instruct
- Codigo y comprobaciones: https://github.com/vj-io/saltswap
- Notebook de reproduccion en Kaggle: https://www.kaggle.com/code/vaibhav2105/saltswap-reproduce
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
