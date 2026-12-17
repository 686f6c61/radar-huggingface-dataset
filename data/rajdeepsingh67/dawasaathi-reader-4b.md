# rajdeepsingh67/dawasaathi-reader-4b

## Resumen
DawaSaathi Reader 4B es un modelo multimodal de tipo image-text-to-text especializado en la lectura y extraccion estructurada de datos de documentos farmaceuticos indios: facturas de farmacia, prescripciones, notas de voz transcritas y PDFs. Lo desarrolla el usuario rajdeepsingh67, y forma parte del proyecto DawaSaathi, un asistente en hindi que ayuda a familias a comprobar si un medicamento concreto se vende en tiendas gubernamentales Jan Aushadhi, cuanto se ahorrarian al mes y si les han cobrado por encima del precio maximo legal fijado por la NPPA.

El modelo se construye como un fine-tuning de Qwen/Qwen3.5-4B mediante Adaption AutoScientist (run 6, LoRA r32 fusionado) y devuelve exclusivamente los hechos impresos en el documento en formato JSON. El diseno es deliberadamente conservador: el modelo solo lee, todo calculo se realiza en codigo, y cuando la lectura es incierta el sistema pregunta al usuario en lugar de responder. La version cuantizada Q4_K_M en GGUF ocupa 2,6 GB y se ejecuta en la CPU de un portatil en aproximadamente 40 segundos por factura.

Es relevante ahora porque demuestra que un modelo de 4B ajustado con LoRA sobre documentos reales del dominio puede igualar en precision de extraccion a modelos hospedados cien veces mayores (Qwen3.5-397B, GLM-5.2) en un caso de uso sensible como la salud y el precio de medicamentos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivada de Qwen/Qwen3.5-4B; fine-tuning con LoRA r32 fusionado |
| Parametros totales | 4B (modelo base Qwen/Qwen3.5-4B; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M en GGUF (2,6 GB) |
| Idiomas soportados | hi, en, bn, mr, te, ta, gu, kn, ml, pa, or, ur |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers), GGUF (Q4_K_M) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-4B, un transformer multimodal de 4B parametros, y se ajusta mediante Adaption AutoScientist en la iteracion run 6 con LoRA de rango 32 posteriormente fusionado en los pesos base. El pipeline de inferencia del proyecto es multimodal: recibe una imagen (foto de movil o PDF) o texto, pasa por una etapa de OCR externa, y el modelo lee ese texto para devolver unicamente los hechos impresos como JSON.

El entrenamiento se realizo sobre el dataset rajdeepsingh67/dawasaathi-reader-data, orientado a facturas y prescripciones farmaceuticas indias. La evaluacion se hizo con dos conjuntos de facturas reales de farmacia que no participaron en la construccion del modelo (procedentes de un dataset publico CC BY 4.0): un conjunto held-out de 33 facturas etiquetado despues de congelar los datos de entrenamiento de run 6, y un conjunto blind de 68 facturas muestreadas aleatoriamente de una particion nunca abierta, con protocolo y hash SHA-256 de las etiquetas comprometidos antes de ejecutar ningun modelo. La decodificacion es greedy (temperatura 0), de modo que los resultados son reproducibles exactamente.

## Capacidades
- Extraccion estructurada de informacion de facturas, prescripciones, notas de voz transcritas y PDFs, devolviendo JSON con los hechos impresos en el documento.
- Lectura OCR de documentos farmaceuticos indios en hindi, ingles y hinglish.
- Multilingue en 12 idiomas: hindi, ingles, bengali, marathi, telugu, tamil, gujarati, kannada, malayo, punyabi, oriya y urdu.
- Disenado para el dominio sanitario indio y de precios de medicamentos (Jan Aushadhi, NPPA).
- Integracion con un motor de reglas y comprobaciones en codigo para validar marcas, codigos de dosis (1-0-1), precios plausibles y coincidencias exactas de sal, concentracion, forma y liberacion.
- Mecanismo de abstenccion: cuando la lectura es incierta, el sistema pregunta al usuario en lugar de responder.
- No realiza calculos ni genera respuestas de chat libre: su salida es solo JSON de hechos.
- No se documentan capacidades de tool calling, agentes o razonamiento multi-paso.

## Casos de uso
- Comprobacion de precios de medicamentos en tiendas Jan Aushadhi: el modelo lee la factura o prescripcion del usuario y extrae marca, sal, concentracion, forma y precio; el motor de reglas compara con el catalogo Jan Aushadhi y el techo legal NPPA para calcular el ahorro mensual.
- Deteccion de sobreprecio en farmacias: a partir de la factura fotografiada, el modelo extrae lineas de medicamento y precios, y el sistema calcula si se supero el precio maximo legal mas GST.
- Atencion al ciudadano en hindi o hinglish: el modelo procesa notas de voz transcritas y devuelve los datos relevantes para que el asistente genere una respuesta fija en hindi.
- Procesamiento de facturas de distribuidor a farmacia (GST): extraccion de lineas de tabletas y capsulas en facturas reales, con validacion de marcas y codigos de dosis.
- Digitalizacion de prescripciones en entornos con recursos limitados: el modelo Q4_K_M de 2,6 GB funciona en la CPU de un portatil en unos 40 segundos por documento, lo que permite desplegarlo en farmacias o centros comunitarios sin GPU.
- Auditoria de facturacion farmaceutica: verificar en lote que las lineas facturadas corresponden a productos reales y que los importes son plausibles, usando la salida JSON del modelo y las comprobaciones en codigo.
- Asistencia a familias en la comparacion de medicamentos: el modelo lee la factura y el sistema genera una tarjeta de respuesta fija en hindi con el ahorro estimado y la equivalencia exacta en Jan Aushadhi.

## Benchmarks y rendimiento
Los resultados se evaluan sobre lineas de medicamento leidas correctamente en facturas reales de farmacia india, con el mismo texto OCR, el mismo prompt y el mismo codigo de puntuacion para todos los modelos.

| Modelo | Held-out (77 lineas) | Blind (125 lineas) | Ambos (202 lineas) |
|---|---|---|---|
| Qwen3.5-4B sin ajustar (base) | 16 (21%) | 12 (10%) | 28 (14%) |
| DawaSaathi run 6 (este modelo, 4B, CPU de portatil) | 55 (71%) | 75 (60%) | 130 (64%) |
| Qwen3.5-397B (~100x mayor) | 53 (69%) | 80 (64%) | 133 (66%) |
| GLM-5.2 | 46 (60%) | 81 (65%) | 127 (63%) |
| DeepSeek-V4.1-Flash | 39 (51%) | 71 (57%) | 110 (54%) |
| Gemma-4-26B-A4B | 43 (56%) | 63 (50%) | 106 (52%) |
| Gemma-4-31B | 35 (45%) | 68 (54%) | 103 (51%) |
| Qwen4-35B-A3B | 35 (45%) | 48 (38%) | 83 (41%) |

Facturas completamente correctas / preguntadas / confiadamente erroneas en el conjunto blind (68 facturas): base sin ajustar 1 / 36 / 31; DawaSaathi run 6 15 / 46 / 7; Qwen3.5-397B 20 / 38 / 10; GLM-5.2 15 / 47 / 6.

Resultados en el conjunto held-out de 33 facturas (77 lineas): Qwen3.5-4B sin ajustar 2 / 17 / 14 facturas correctas/preguntadas/erroneas y 16/77 lineas; DawaSaathi run 5 0 / 24 / 9 y 3/77 lineas; DawaSaathi run 6 12 / 15 / 6 y 55/77 lineas.

Conclusiones reportadas por el autor: el fine-tuning mejora claramente frente a su base (130 vs 28 lineas en el total); en el conjunto blind, 65 lineas solo las leyo bien run 6 y 2 solo la base (McNemar exacto p = 3x10^-17), y facturas totalmente correctas 15 vs 1 (p = 0,0001). Frente a Qwen3.5-397B y GLM-5.2 no hay diferencia significativa en ninguno de los dos conjuntos (blind: p = 0,46 y 0,34). Frente a GLM-5.2 en held-out si hay diferencia significativa (p = 0,02), y frente a Qwen4-35B-A3B en blind (p = 0,0001). El autor no afirma que sea mejor que los modelos grandes.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; la version Q4_K_M GGUF ocupa 2,6 GB en disco y se ejecuta en CPU.
- GPU recomendadas: no disponible. El autor indica ejecucion en CPU de portatil (aproximadamente 40 segundos por factura), lo que sugiere que no requiere GPU.
- Cabe en GPU consumer: no disponible de forma explicita; por tamano (4B, Q4_K_M de 2,6 GB) es compatible con GPUs consumer, pero no se documenta.
- Opciones de despliegue: transformers (libreria declarada), GGUF con llama.cpp u Ollama; el autor distribuye una version Q4_K_M en GGUF.
- Latencia y throughput: aproximadamente 40 segundos por factura en CPU de portatil con la cuantizacion Q4_K_M.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (202 lineas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DawaSaathi Reader 4B (este modelo) | 4B | no disponible | 130/202 (64%) | Apache 2.0 | Hugging Face (safetensors y GGUF Q4_K_M) |
| Qwen3.5-4B (base sin ajustar) | 4B | no disponible | 28/202 (14%) | no disponible | Hugging Face |
| Qwen3.5-397B | 397B | no disponible | 133/202 (66%) | no disponible | API hospedada por Adaption |
| GLM-5.2 | no disponible | no disponible | 127/202 (63%) | no disponible | API hospedada por Adaption |
| Gemma-4-31B | 31B | no disponible | 103/202 (51%) | no disponible | API hospedada por Adaption |

El modelo se compara en la model card con los modelos servidos por la API de inferencia de Adaption (thinking off, temperatura 0). No se dispone de datos de contexto ni de licencia de los modelos comparados en la informacion proporcionada.

## Limitaciones y advertencias
- El modelo solo lee y devuelve hechos en JSON; no calcula ni responde preguntas de chat. Cualquier calculo debe hacerse en codigo externo.
- Punto debil documentado: lista mas productos que no estan en la etiqueta (16 en el conjunto blind frente a 4 del modelo Qwen3.5-397B).
- El modelo pregunta al usuario con frecuencia (46 de 68 facturas en blind) y es confiadamente erroneo en 7 de 68; el autor considera este ultimo el numero mas critico.
- Riesgo de alucinacion en la extraccion: la evaluacion mide explicitamente respuestas "confiadamente erroneas", por lo que no debe confiarse en la salida sin las comprobaciones en codigo del pipeline (marcas en la factura, confusiones OCR como 0/O o 1/l, codigos de dosis, precios plausibles).
- Sesgos conocidos: no documentados en la informacion disponible.
- Limitaciones de contexto o idioma: no se documenta la longitud de contexto; el modelo esta especializado en documentos farmaceuticos indios y no se garantiza su comportamiento fuera de ese dominio.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen/Qwen3.5-4B tiene su propia licencia que debe verificarse por separado.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- El modelo se creo en diciembre de 2026 y no registra descargas ni likes en el momento de la consulta; su adopcion y mantenimiento son inciertos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/rajdeepsingh67/dawasaathi-reader-4b
- Version GGUF Q4_K_M: https://huggingface.co/rajdeepsingh67/dawasaathi-reader-4b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/rajdeepsingh67/dawasaathi-reader-data
- Demo en Kaggle: https://www.kaggle.com/code/rjdpsk/dawasaathi-demo-medicine-bill-checker
- Repositorio GitHub del proyecto: https://github.com/RajdeepKushwaha5/DawaSaathi
- Protocolo del conjunto blind: https://github.com/RajdeepKushwaha5/DawaSaathi/blob/main/data/real/BLIND_PROTOCOL.md
- Resultados de significancia estadistica: https://github.com/RajdeepKushwaha5/DawaSaathi/blob/main/results/significance.json
- Dataset de facturas medicas (Kaggle, CC BY 4.0): https://www.kaggle.com/datasets/dhruvasingh/medical-bills-dataset
