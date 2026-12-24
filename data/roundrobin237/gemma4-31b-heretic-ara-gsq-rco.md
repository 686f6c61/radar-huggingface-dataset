# RoundRobin237/Gemma4-31B-Heretic-ARA-GSQ-RCO

## Resumen

Gemma4-31B-Heretic-ARA-GSQ-RCO es una cuantizacion mixta en formato GGUF del checkpoint Gemma 4 31B IT de Google, publicada por el usuario RoundRobin237. El modelo parte de una version modificada con el metodo Heretic (orientado a reducir las tasas de rechazo del modelo original) denominada Heretic ARA, concretamente el Trial 96 de 100, y aplica una asignacion de precision por capas guiada por sensibilidad (GSQ) con refinamiento iterativo (RCO, Refine24) para generar dos archivos GGUF independientes: IQ2_S e IQ3_XS.

El modelo resuelve el problema de llevar un LLM de aproximadamente 30.700 millones de parametros a entornos con VRAM limitada (el autor indica que los pesos BF16 ocupaban unos 58 GiB y su GPU tenia 24 GiB). Con IQ2_S el archivo pesa 10,568 GB (2,75 BPW) y con IQ3_XS 12,678 GB (3,30 BPW), lo que permite ejecutar el modelo en GPU de consumo de gama alta mediante llama.cpp. Es relevante ahora porque combina una reduccion agresiva de bits con una evaluacion de fidelidad frente al checkpoint de referencia, algo poco habitual en cuantizaciones GGUF divulgadas.

La informacion disponible es limitada en cuanto a arquitectura del modelo base, datos de entrenamiento y benchmarks estandar; esta ficha refleja exclusivamente los datos publicados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (se infiere transformer causal a partir del pipeline text-generation; el modelo base es Gemma 4 31B IT) |
| Parametros totales | 30.697.345.596 (metadatos del Hub); archivo IQ2_S de 10,568 GB y IQ3_XS de 12,678 GB |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | no disponible (la evaluacion del autor usa un split de 128.000 tokens de entrada, pero no confirma el contexto maximo del modelo) |
| Tipos de cuantizacion | GGUF mixta por capas: IQ2_S (2,75 BPW) e IQ3_XS (3,30 BPW), con mapas de precision por capa publicados como imagenes |
| Idiomas soportados | no disponible en metadatos; la evaluacion cubre coreano, ingles, japones y chino simplificado, con especial peso en coreano |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (dos archivos independientes) |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura del modelo base (google/gemma-4-31B-it) mas alla de que es un modelo de generacion de texto de aproximadamente 30.700 millones de parametros en version instruct. Tampoco se publican datos de preentrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO.

Sobre el proceso de cuantizacion si hay informacion concreta. El autor aplica primero una modificacion con el metodo Heretic (basado en el proyecto Heretic de p-e-w) sobre el modelo base, en la variante denominada ARA, seleccionando el Trial 96 de 100. Posteriormente utiliza su propia herramienta LORA HERETIC, que carga pesos capa a capa y permite buscar, probar y fusionar trials ARA, cuantizar en GGUF y refinar. La cuantizacion GSQ-RCO asigna bits por capa segun mediciones de sensibilidad y, en el caso de IQ3_XS, aplica un preset de refinamiento iterativo de 24 pasos (Refine24). El checkpoint de referencia para las pruebas es la exportacion BF16 del modelo Trial 96 fusionado, construido a partir de una base NVFP4 utilizada en la ejecucion de Heretic. Cada GGUF evaluado se dequantiza a BF16 para la comparacion, comparando la distribucion de probabilidad del candidate frente a la referencia en cada paso de prediccion.

## Capacidades

- Generacion de texto conversacional en el estilo de un modelo instruct, con soporte de plantilla de conversacion.
- Soporte de llamadas a herramientas (tool calls): la evaluacion del autor incluye una categoria especifica de tool calls con 2.653 tokens puntuados y un 98,27% de acuerdo Top-1 frente a la referencia.
- Uso en tareas de matematicas, ciencia y programacion: el split de evaluacion contiene posiciones puramente de respuesta en math (5.113), science (634) y programming (6.484).
- Capacidad multilingue: la evaluacion cubre coreano, ingles, japones y chino simplificado, aunque no se documenta la lista oficial de idiomas del modelo base.
- Entrada de contexto largo: el split de evaluacion tiene 128.000 tokens de entrada y una categoria de long context (291 posiciones), con un acuerdo Top-1 inferior (81,44%) en ese subconjunto.
- Uso con endpoints compatibles: el modelo aparece etiquetado como endpoints_compatible en el Hub.
- No se documentan capacidades de vision, audio, modo thinking ni agentes multi-paso.

## Casos de uso

- Asistente conversacional local en GPU de consumo: con IQ2_S (10,568 GB) o IQ3_XS (12,678 GB) el modelo cabe en una GPU de 24 GiB, por lo que puede levantarse con llama.cpp como servidor de chat local sin depender de la nube.
- Integracion en herramientas de agentes con tool calling: el acuerdo del 98,27% en la categoria de tool calls frente al checkpoint BF16 de referencia indica que la cuantizacion preserva razonablemente las decisiones de invocacion de funciones, lo que permite usarlo en pipelines que llaman a APIs o ejecutan funciones.
- Generacion de codigo asistida en entornos de desarrollo: con 6.484 posiciones evaluadas en la categoria de programacion y 91,15% de acuerdo Top-1, el modelo puede emplearse para autocompletado y explicacion de codigo dentro de IDE o scripts de revision.
- Razonamiento matematico y cientifico en cuadernos o pipelines offline: 5.113 posiciones en math (93,31% Top-1) y 634 en science (93,06%) respaldan su uso para resolver ejercicios y generar explicaciones paso a paso en entornos sin conectividad.
- Atencion al cliente multilingue en mercados asiaticos: el reparto de la evaluacion (520 posiciones en coreano, 268 en japones, 255 en chino simplificado) sugiere que la cuantizacion mantuvo mejor el coreano (92,31%) que el chino simplificado (91,76%), por lo que es mas adecuado para despliegues en coreano o japones que en chino.
- Procesamiento de documentos largos: con un split de evaluacion que alcanza 128.000 tokens de entrada, el modelo sirve para resumir, extraer informacion o responder preguntas sobre contratos o informes extensos, teniendo en cuenta que el subconjunto de long context es el que muestra peor fidelidad (81,44% Top-1, KLD 0,4330).
- Ejecucion en portatiles con GPU de 24 GiB (por ejemplo RTX 5090 Laptop, hardware que cita el autor): la cuantizacion IQ2_S permite cargar el modelo completo con margen para el Contexto y KV cache reducido, algo inviable con los pesos BF16 de 58 GiB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor publica una evaluacion de fidelidad de la cuantizacion frente al checkpoint BF16 de referencia, no de capacidad absoluta del modelo.

Resultados de fidelidad frente al Trial 96 ARA-merged BF16 (mediciones del autor):

| Ambito | IQ2_S KLD | IQ2_S Top-1 | IQ3_XS KLD | IQ3_XS Top-1 |
|---|---:|---:|---:|---:|
| Global | 1,5658 | 64,73% | 1,0557 | 70,15% |
| Solo respuestas | 0,3600 | 91,42% | 0,2377 | 93,10% |

La KLD se mide en nats y el Top-1 es el porcentaje de posiciones en las que ambos modelos predicen el mismo token mas probable. El autor advierte que los perfiles difieren en asignacion de precision y refinamiento, por lo que la comparacion no aísla el efecto del numero de bits.

Desglose por tarea de IQ3_XS (solo respuestas, split prompt128k-v1.REPORT, 16.590 posiciones puntuadas, 15.445 coincidencias Top-1):

| Tarea | Posiciones | Top-1 | KLD |
|---|---:|---:|---:|
| Coreano | 520 | 92,31% | 0,3040 |
| Ingles | 372 | 96,51% | 0,1213 |
| Japones | 268 | 95,90% | 0,2021 |
| Chino simplificado | 255 | 91,76% | 0,4804 |
| Matematicas | 5.113 | 93,31% | 0,1542 |
| Ciencia | 634 | 93,06% | 0,2311 |
| Programacion | 6.484 | 91,15% | 0,3042 |
| Tool calls | 2.653 | 98,27% | 0,1999 |
| Long context | 291 | 81,44% | 0,4330 |
| Todas las respuestas | 16.590 | 93,10% | 0,2377 |

## Requisitos de hardware

- VRAM estimada para inferencia: al menos el tamano del archivo mas la cache KV y el contexto. IQ2_S ocupa 10,568 GB (9,842 GiB) y IQ3_XS 12,678 GB (11,808 GiB).
- GPU recomendadas: el autor trabaja en una RTX 5090 Laptop con 24 GiB de VRAM; modelos con 24 GiB como la RTX 4090 o RTX 5090 permiten cargar ambas cuantizaciones con holgura. GPU de 16 GiB pueden intentar IQ2_S con contexto reducido; A100 40/80 GB o H100 no son necesarias pero admiten ambas versiones con contextos largos.
- Cabe en GPU de consumo: si, en GPU de 24 GiB (RTX 4090, RTX 5090 y equivalentes) para ambas variantes; en 16 GiB solo IQ2_S con contexto moderado; en 12 GiB muy probablemente no.
- Opciones de despliegue: llama.cpp con soporte de Gemma 4 (indicado por el autor), derivados tipicos como Ollama o servidores compatibles con GGUF; el Hub marca el modelo como endpoints_compatible. No se menciona vLLM ni TGI con soporte GGUF para este caso.
- Latencia y throughput estimados: no disponibles. El autor menciona pruebas de inferencia con cientos de miles de tokens generados sin colapso generativo, pero no publica cifras de tokens por segundo ni latencia.

## Comparativa con modelos similares

No se dispone de modelos comparables documentados en la informacion. Como referencia interna, se pueden comparar las dos variantes publicadas por el autor:

| Variante | Tamano | BPW | KLD global | Top-1 global | KLD respuestas | Top-1 respuestas | Refinamiento |
|---|---:|---:|---:|---:|---:|---:|---|
| IQ2_S | 10,568 GB | 2,74999 | 1,5658 | 64,73% | 0,3600 | 91,42% | no indicado |
| IQ3_XS | 12,678 GB | 3,29999 | 1,0557 | 70,15% | 0,2377 | 93,10% | Refine24 (24 pasos) |

La variante IQ3_XS ocupa unos 2,11 GB mas y reduce la KLD global un 32,6% y la KLD de respuestas un 34,0% respecto a IQ2_S. El autor no publica comparativas frente a cuantizaciones alternativas (como Q4_K_M de llama.cpp) ni frente a modelos de tamano similar de otros autores, por lo que la comparativa externa queda como no disponible.

## Limitaciones y advertencias

- El modelo parte de una modificacion Heretic orientada a reducir rechazos; esto puede alterar el comportamiento respecto al Gemma 4 31B IT original en seguridad y puede implicar que no este alineado con las politicas de contenido del modelo oficial de Google.
- La licencia declarada es apache-2.0 en los metadatos del Hub y en la model card, pero el modelo base es google/gemma-4-31B-it, cuya licencia original (Gemma Terms of Use) no aparece referenciada en la model card; conviene verificar la compatibilidad antes de un uso comercial.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad factorial; las metricas publicadas miden fidelidad a la referencia, no correccion factual. El propio autor indica que la precision factual y la ejecucion de herramientas requieren pruebas separadas.
- La fidelidad cae de forma notable en contexto largo: Top-1 del 81,44% y KLD de 0,4330 en IQ3_XS, el subconjunto con peor resultado, lo que sugiere que la cuantizacion afecta mas a entradas largas que a respuestas cortas.
- La KLD global en IQ2_S es alta (1,5658), con un Top-1 global del 64,73%, aunque en respuestas asciende al 91,42%; el autor reconoce que su observacion cualitativa de ausencia de colapso no identifica un umbral de calidad objetivo.
- La evaluacion no esta estandarizada y no se publican benchmarks como MMLU o HumanEval, por lo que no es posible comparar la calidad absoluta frente a otros modelos de la misma categoria.
- No se documentan la longitud de contexto maxima del modelo ni la lista oficial de idiomas soportados; la cobertura observada en la evaluacion se concentra en coreano, ingles, japones y chino.
- El modelo es solo de texto; no incluye capacidades multimodales.
- La cuantizacion generada por herramientas propias (LORA HERETIC) no pertenece a la cadena oficial de llama.cpp; el autor indica que se necesita una compilacion de llama.cpp con soporte de Gemma 4, lo que puede limitar la compatibilidad con servidores que impongan versiones especificas.
- La fecha de actualizacion del repositorio es del 23 de diciembre de 2026 y la creacion del 18 de diciembre de 2026, con 4 likes y 1095 descargas en el momento de la consulta: se trata de un modelo poco testeado por la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/RoundRobin237/Gemma4-31B-Heretic-ARA-GSQ-RCO
- Archivo IQ2_S: https://huggingface.co/RoundRobin237/Gemma4-31B-Heretic-ARA-GSQ-RCO/resolve/main/Gemma4-31B-it-Heretic-IQ2_S.gguf
- Archivo IQ3_XS: https://huggingface.co/RoundRobin237/Gemma4-31B-Heretic-ARA-GSQ-RCO/resolve/main/Gemma4-31B-it-Heretic-IQ3_XS.gguf
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Herramienta LORA HERETIC (GitHub): https://github.com/LEPTONNW/LORA-HERETIC
- Guia de configuracion de LORA HERETIC: https://github.com/LEPTONNW/LORA-HERETIC#1-choose-a-base-for-heretic-ara
- Proyecto Heretic de p-e-w: https://github.com/p-e-w/heretic
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Mapa de precision IQ2_S: https://huggingface.co/RoundRobin237/Gemma4-31B-Heretic-ARA-GSQ-RCO/blob/main/layer-precision.png
- Mapa de precision IQ3_XS: https://huggingface.co/RoundRobin237/Gemma4-31B-Heretic-ARA-GSQ-RCO/blob/main/layer-precision-IQ3_XS.png
- Pago/apoyo al autor: https://www.paypal.com/ncp/payment/7BQPECZLT3R9A
