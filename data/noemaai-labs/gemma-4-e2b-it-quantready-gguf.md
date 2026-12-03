# NoemaAI-labs/gemma-4-E2B-it-QuantReady-GGUF

## Resumen

Gemma 4 E2B-it QuantReady GGUF es una distribucion cuantizada del modelo Gemma 4 E2B-it de Google, preparada por NoemaAI-labs mediante su metodo QuantReady (denominado tecnicamente zero-drift format-randomized distillation, ZD-FRD, en el informe tecnico asociado). El objetivo no es mejorar el modelo original, sino producir pesos que, al ser cuantizados por terceros, se mantengan mas proximos al modelo en precision completa que si se cuantizara directamente el original. Segun la model card, en 29 de 30 exportadores reales el resultado queda mas cerca del original, con una divergencia KL 1,26 veces menor en media geometrica.

El modelo base declarado es NoemaAI-labs/gemma-4-E2B-it-QuantReady, a su vez derivado de google/gemma-4-E2B-it. El repositorio contiene pesos en formato GGUF con cuatro niveles de cuantizacion (Q8_0, Q5_K_M, Q4_K_M y Q3_K_M) listos para llama.cpp y Ollama. El dato de parametros reportado en safetensors es de 4.628.569.635 parametros, aunque la nomenclatura "E2B" del nombre sugiere una variante de la familia Gemma 4 con un tamano efectivo distinto; la model card no aclara esta discrepancia.

La relevancia actual reside en el problema del "format lock-in": un checkpoint publicado en un unico formato de cuantizacion obliga a los usuarios a aceptar la deriva (drift) introducida por ese exportador. QuantReady propone un checkpoint preparado para que cualquier exportador produzca resultados mas fieles. La licencia es Apache 2.0, igual que el modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4 E2B-it; la model card no detalla la arquitectura interna) |
| Parametros totales | 4.628.569.635 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (4,95 GB), Q5_K_M (3,62 GB), Q4_K_M (3,42 GB), Q3_K_M (3,19 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria gguf, compatible con llama.cpp) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base. Se trata de una variante de la familia Gemma 4 de Google, identificada como E2B-it, pero no se proporcionan detalles sobre si emplea transformer denso, mezcla de expertos, atencion lineal u otra innovacion. Tampoco se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La innovacion tecnica documentada es el proceso QuantReady aplicado por NoemaAI-labs: una destilacion con aleatorizacion de formato (ZD-FRD) que produce un checkpoint cuya funcion en precision completa es identica a la del original, pero cuya cuantizacion posterior preserva mejor la distribucion de salida. La model card reporta que, evaluado contra 30 exportadores reales, el resultado queda mas cerca del original en 29 de ellos, con divergencia KL reducida entre 1,19x (Q8_0) y 1,44x (Q3_K_M). Los ficheros publicados contienen unicamente el modelo de lenguaje; los codificadores de vision y audio son los originales sin modificar, y la evaluacion realizada cubre solo uso de texto.

## Capacidades

- Generacion de texto conversacional (etiqueta `conversational` en el repositorio).
- Razonamiento y respuesta multi-turno, heredados del modelo base instruct.
- Capacidades multimodales de vision y audio presentes en el modelo original, aunque los ficheros GGUF publicados solo incluyen el modelo de lenguaje y la evaluacion se limito a texto.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking u otras capacidades especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local en estaciones de trabajo: con Q4_K_M (3,42 GB) el modelo cabe en GPU de consumo y permite ejecutar un asistente conversacional en local mediante Ollama o llama.cpp sin depender de la nube.
- Prototipado rapido de aplicaciones conversacionales: la invocacion directa con `llama-cli -hf` o `ollama run hf.co/...` permite tener un endpoint conversacional operativo en minutos, util para validar ideas antes de invertir en infraestructura.
- Evaluacion de pipelines de cuantizacion: el repositorio sirve como referencia para comparar la deriva de distintos exportadores frente al original, gracias a los datos de divergencia KL publicados por nivel de cuantizacion.
- Inferencia en entornos con memoria limitada: la variante Q3_K_M (3,19 GB) permite ejecutar el modelo en equipos con menos de 4 GB de VRAM dedicada o en CPU, a costa de una mayor divergencia respecto al original.
- Educacion e investigacion sobre cuantizacion: el informe tecnico y el codigo de evaluacion en GitHub permiten reproducir los resultados y estudiar el efecto de la preparacion del checkpoint en la fidelidad tras cuantizar.
- Integracion en aplicaciones de escritorio o edge: al ser GGUF y compatible con llama.cpp, puede embeberse en herramientas de escritorio con requisitos modestos de hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos de rendimiento publicados son las divergencias KL frente al modelo original tras cuantizar:

| Fichero | Tamano | Divergencia KL frente al original (vs. fichero propio del original) |
|---|---:|---:|
| Q8_0 | 4,95 GB | 1,19x menor |
| Q5_K_M | 3,62 GB | 1,26x menor |
| Q4_K_M | 3,42 GB | 1,37x menor |
| Q3_K_M | 3,19 GB | 1,44x menor |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5 GB para Q8_0, 4 GB para Q5_K_M, 3,5-4 GB para Q4_K_M y 3,5 GB para Q3_K_M, incluyendo overhead de contexto y runtime.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, cualquier GPU con al menos 6-8 GB de VRAM deberia poder ejecutar las variantes Q4_K_M y Q3_K_M con holgura.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 8 GB o mas de VRAM para las cuantizaciones Q4_K_M y Q3_K_M; las cifras exactas no estan publicadas.
- Opciones de despliegue: llama.cpp (via `llama-cli -hf`) y Ollama (via `ollama run hf.co/...`), segun la model card. Otros motores compatibles con GGUF no se mencionan.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| NoemaAI-labs/gemma-4-E2B-it-QuantReady-GGUF | 4.628.569.635 | no disponible | GGUF (Q8_0, Q5_K_M, Q4_K_M, Q3_K_M) | Apache 2.0 | Checkpoint preparado para reducir la deriva al cuantizar |
| google/gemma-4-E2B-it | no disponible | no disponible | safetensors (original) | Apache 2.0 | Modelo base sin preparar; al cuantizarlo la deriva es mayor segun el autor |
| NoemaAI-labs/gemma-4-E2B-it-QuantReady | 4.628.569.635 | no disponible | safetensors | Apache 2.0 | Version en precision completa del mismo checkpoint |

No se dispone de datos de benchmarks que permitan comparar la calidad de estos modelos frente a alternativas de otros autores.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base ni del proceso de preparacion.
- Riesgo de alucinacion: no evaluado en la informacion disponible; como modelo generativo de lenguaje, es esperable, pero no hay datos especificos.
- La evaluacion de QuantReady cubre unicamente uso de texto; los codificadores de vision y audio incluidos son los del original sin modificar y no han sido evaluados en esta publicacion.
- Los ficheros GGUF contienen solo el modelo de lenguaje, por lo que las capacidades multimodales del modelo base no estan disponibles en estos pesos.
- La discrepancia entre la nomenclatura "E2B" y los 4.628.569.635 parametros reportados no se explica en la model card; conviene verificar el modelo base antes de asumir un tamano efectivo concreto.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo original de Google por si imponen condiciones adicionales no reflejadas en este repositorio.
- El repositorio tiene muy poca traccion (1 like, 1456 descargas) y fue creado en noviembre de 2026; no hay evidencia de validacion independiente de los resultados de divergencia KL reportados por el autor.
- No se especifican la longitud de contexto ni los idiomas soportados, lo que limita la planificacion de despliegues en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/NoemaAI-labs/gemma-4-E2B-it-QuantReady-GGUF
- Modelo en precision completa: https://huggingface.co/NoemaAI-labs/gemma-4-E2B-it-QuantReady
- Modelo original de Google: https://huggingface.co/google/gemma-4-E2B-it
- Informe tecnico (DOI): https://doi.org/10.5281/zenodo.24665150
- Codigo y resultados de evaluacion: https://github.com/noemaai-labs/quantready
