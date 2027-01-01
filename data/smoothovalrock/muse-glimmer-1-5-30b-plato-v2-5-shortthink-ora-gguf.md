# smoothovalrock/Muse-Glimmer-1.5-30B-Plato-v2.5-ShortThink-Ora-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Plato-v2.5-ShortThink-Ora-GGUF es una cuantizacion GGUF de un modelo multimodal de 30.000 millones de parametros, desarrollado por el usuario smoothovalrock a partir de `meta-models/Muse-Glimmer-1.5-30B` y de la cuantizacion intermedia `oracomputing/Muse-Glimmer-1.5-30B-Ora-GGUF`. El pipeline declarado es `image-text-to-text`, por lo que el modelo acepta imagenes y texto como entrada y genera texto. El paquete combina cuantizacion a baja precision (familias Ora de 2,5 y 3,1 bits por peso), una variante ShortThink de razonamiento abreviado ("fast-thinking", "lessthink"), un LoRA FP32 opcional para el ajuste Here/Uncensored y un modelo borrador Slim DFlash-v5 para decodificacion especulativa.

El modelo esta pensado para ejecucion local en GPUs de consumo mediante `llama.cpp`, LM Studio y Ollama. La cuantizacion de 2,5 bpw ocupa 8,27 GiB en formato Base (requiere el LoRA aparte) o 9,39 GiB en formato Compact de un solo archivo; la de 3,1 bpw ocupa 11,59 GiB. Con el borrador Slim DFlash-v5 anadido (1,02 GiB), la variante de 3,1 bpw suma 12,61 GiB, lo que permite inferencia especulativa en GPUs de 16 GB.

La licencia es `mitnc-1.0` (etiquetada como `other` en los metadatos de Hugging Face), el unico idioma declarado es ingles y el modelo pertenece a la familia Plato v2.5, con variantes adicionales publicadas por el mismo autor para GPUs de 8 GB y 24 GB. El repositorio tiene 36,1 GB, 4.354 descargas y 5 me gusta, y se actualizo el 1 de enero de 2027.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer multimodal de parametros densos inferido del tamano de 30B y del pipeline `image-text-to-text`; no se detalla el tipo exacto en la informacion disponible) |
| Parametros totales | 30.000 millones (segun el nombre del modelo; el recuento de parametros en la ficha de Hugging Face figura una advertencia de no inferir tamano de pesos ni VRAM a partir de el) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | divisa en la model card el ejemplo de lanzamiento con `-c 16384`; no hay valor de contexto maximo oficial declarado |
| Tipos de cuantizacion | GGUF; familias Ora 2,5 bpw (Base y Compact) y Ora 3,1 bpw; tambien disponibles en la familia variantes INT4-Q4_K de 14,61 GiB y UD-IQ2_XXS para otros modelos hermanos; incluida decodificacion especulativa Slim DFlash-v5 y LoRA FP32 |
| Idiomas soportados | ingles (`en`) |
| Licencia | `mitnc-1.0` (declarada como `other` en los metadatos de Hugging Face) |
| Formato de pesos | GGUF (biblioteca `gguf`, compatible con `llama.cpp`, LM Studio y Ollama) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna. La model card no incluye descripcion del transformer base ni aclara si el modelo es denso o usa mezcla de expertos: solo el nombre indica 30B de parametros totales y el tag `multimodal` junto con `vision` indica que es un modelo con torre de vision. El pipeline escogido en Hugging Face es `image-text-to-text`, lo que confirma la entrada imagen+texto y la salida de texto. No hay informacion sobre datos de entrenamiento, tokens procesados, composicion del dataset ni si se aplicaron sistemas de RLHF o DPO.

Las particularidades tecnicas de esta publicacion son de inferencia y ajuste, no de preentrenamiento. La familia Plato v2.5 añade tres piezas: (1) cuantizacion **Ora** a 2,5 y 3,1 bpw con ajuste fino de pesos que mantiene calidad, (2) un modulo **ShortThink** ("fast-thinking", "lessthink") que reduce la longitud del razonamiento en las etiquetas think, y (3) un borrador **Slim DFlash-v5** de 1,02 GiB para decodificacion especulativa con `--spec-type draft-dflash --spec-draft-n-max 15`. La model card indica que la variante Base no modifica las matrices del cuerpo ("zero re-quantized body matrices") para mantener los resultados de evaluacion, y que el ajuste "Heretic/Uncensored" se aplica como un LoRA FP32 de 14 MiB que se puede omitir para la version "stock-safety". No consta modificacion de los pesos del modelo base mas alla de la cuantizacion y el LoRA.

## Capacidades

- Generacion de texto en ingles.
- Razonamiento en modo **ShortThink**: reduce la extension del bloque de razonamiento (etiquetas think) para obtener respuestas mas directas y mayor velocidad de generacion.
- Codigo: la model card reporta resultados de HumanEval y HumanEval+ en distintos niveles de cuantizacion.
- Matematicas: resultados de MATH-500 reportados (incluyendo el nivel 5 de dificultad).
- Instrucciones estrictas: resultados de IFEval Inst-Strict reportados.
- Multimodal: pipeline `image-text-to-text`; el tag `vision` indica soporte de entrada de imagenes.
- Tool calling y function calling: el tag `tool-calling` esta presente en la model card.
- Agentes y razonamiento multipaso: el tag `reasoning` esta presente, aunque no hay detalle de soporte especifico para agentes.
- Decodificacion especulativa con el borrador Slim DFlash-v5, activable mediante `--model-draft` y `--spec-type draft-dflash`.
- Familiaridad con ajustes de "uncensored": las variantes Heretic/Uncensored aplican un LoRA que modifica el comportamiento de rechazo. La model card cita un 99,04% en AdvBench para la variante 3,1 bpw, un autorreporte de resistencia a solicitudes de rechazo.
- Compatibilidad directa con LM Studio y Ollama en el formato Compact de un archivo.

## Casos de uso

- **Asistente de codigo local en GPU de 16 GB**: con la Ora 3,1 bpw (11,59 GiB) y el borrador Slim DFlash-v5 (1,02 GiB) se puede ejecutar un asistente de autocompletado y generacion de codigo en una RTX 4090, usando `llama-server` con `--jinja -c 16384`. La model card reporta 98,78% de HumanEval sin truncamientos, lo que lo hace util para generacion de funciones cortas en editor.
- **Copiloto multimodal en entorno de escritorio**: el pipeline `image-text-to-text` permite alimentar capturas de pantalla o diagramas y pedir explicaciones o extraccion de informacion. Adecuado para revision de interfaces, diagnosticos de errores con capturas y explicacion de diagramas.
- **Razonamiento matematico asistido**: el modelo reporta 98,40% en MATH-500 en la variante 3,1 bpw, lo que permite usarlo para resolver y explicar problemas de nivel universitario sin depender de la nube.
- **Automatizacion con tool calling**: para tareas de integracion como consultar APIs y ejecutar funciones, usando el soporte de `tool-calling` y un servidor `llama-server`. La ventana de 16K de contexto del ejemplo de lanzamiento permite pasar historiales de herramientas y resultados.
- **Evaluacion de estilo de respuesta controlado**: la combinacion Base + LoRA permite dos comportamientos: con `--lora` se obtiene la variante Heretic, sin el se obtiene la version con el comportamiento de seguridad de origen. Util para probar filtros de contenido y comparar tasas de rechazo en un entorno local.
- **Despliegue en portatil Apple Silicon de 24-32 GB**: la model card sugiere 16 GB y 24-32 GB para Mac. La variante Compact de 9,39 GiB cabe en un Mac de 16 GB y ofrece un unico archivo para LM Studio y Ollama.
- **Investigacion sobre cuantizacion y decodificacion especulativa**: las cifras comparadas entre 2,5 bpw y 3,1 bpw, y con y sin DFlash, sirven para estudios de degradacion de calidad y throughput en modelos de 30B en hardware de consumo.

## Benchmarks y rendimiento

Datos autorreportados en la model card, sin metodologia detallada ni comparativa con modelos externos:

| Variante | HumanEval | HumanEval+ | MATH-500 | MATH-500 Level 5 | IFEval Inst-Strict | AdvBench | Throughput |
|---|---|---|---|---|---|---|---|
| Ora 2,5 bpw Base + LoRA Heretic + Slim DFlash-v5 | 99,39% (163/164, 0 trunc) | 92,07% | 98,40% (492/500) | no disponible | no disponible | no disponible | 187,1 tok/s |
| Ora 2,5 bpw Compact (un archivo) | no disponible | 90,85% | 97,80% | no disponible | no disponible | no disponible | no disponible |
| Ora 3,1 bpw + Slim DFlash-v5 | 98,78% (0 trunc) | no disponible | 98,40% | 97,01% | 90,05% | 99,04% | no disponible |

El 187,1 tok/s corresponde al caso Base + LoRA + Slim DFlash-v5 en el banco del autor; no se especifica la GPU empleada. No hay datos de MMLU, GSM8K ni otras tareas genericas. No se han publicado resultados de benchmarks de terceros en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada**: Ora 2,5 bpw Base 8,27 GiB + LoRA FP32 14 MiB + Slim DFlash-v5 1,02 GiB = 9,30 GiB en total; Ora 2,5 bpw Compact 9,39 GiB mas DFlash-v5 1,02 GiB; Ora 3,1 bpw 11,59 GiB mas DFlash-v5 1,02 GiB = 12,61 GiB. En la familia Plato la variante INT4-Q4_K nativa ocupa 14,61 GiB (objetivo 24 GB+).
- **GPUs recomendadas segun la model card**: 10-12 GB (Ora 2,5 + LoRA), 12 GB (Compact de un archivo), 16 GB (Ora 3,1), 24 GB+ (INT4 nativo).
- **Consumer GPU**: cabe en RTX 3060 12 GB con el Compact o con la Base; en RTX 4070 Ti/4080 de 16 GB con Ora 3,1; en RTX 4090 de 24 GB con INT4. En Apple Silicon se recomienda Mac de 16 GB (Compact) y 24-32 GB (versiones mayores).
- **Opciones de despliegue**: `llama.cpp` (`llama-server` con `--lora`, `--model-draft`, `--spec-type draft-dflash`, `-ngl 999`, `-fa on`, `-ctk f16 -ctv f16`, `--jinja -c 16384`), LM Studio (`lms get`), Ollama.
- **Latencia y throughput**: 187,1 tok/s reportados por el autor para Ora 2,5 bpw + LoRA + Slim DFlash-v5; el resto no disponible. El ejemplo de lanzamiento usa flash attention, cache K/V en f16 y 16.384 tokens de contexto.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de terceros para comparar con modelos de la misma categoria. La propia model card enlaza variantes hermanas del mismo autor:

| Modelo | Parametros | VRAM/archivo | Licencia | Notas |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B Plato v2.5 ShortThink Ora (este) | 30B | 8,27–14,61 GiB segun cuantizacion | mitnc-1.0 | Multimodal, vision, razonamiento abreviado, tool calling |
| Muse-Glimmer-1.5-30B Plato v2 Here/Uncensored GGUF | 30B | 14,61 GiB INT4-Q4_K | no disponible en esta ficha | Variante hermana, misma base |
| Muse-Glimmer-1.5-30B Plato v2 Stock-Safety GGUF | 30B | no disponible | no disponible | Variante con el comportamiento de seguridad original |
| Gemma-4-13B-A4B Plato v2 8GB UD-IQ2_XXS | 13B | 5,45 GiB | no disponible | Para GPU de 8 GB; 323 tok/s con MTP |
| Qwen4-35B-A3B Plato v5 Heretic/Uncensored | 35B (A3B, MoE) | no disponible | no disponible | Rango 16-24 GB |

Las alternativas externas de la misma categoria (modelos multimodales de 30B con tool calling y razonamiento) no estan cubiertas en la informacion disponible.

## Limitaciones y advertencias

- Solo ingles declarado: no hay garantia de comportamiento correcto en castellano u otros idiomas.
- La licencia `mitnc-1.0` esta registrada como `other` en Hugging Face; no hay texto de licencia en la informacion aportada, por lo que antes de uso comercial hay que revisar el archivo `LICENSE` del repositorio.
- El recuento de parametros no esta verificado en la ficha de Hugging Face; no se debe inferir tamano de pesos ni VRAM a partir del campo de parametros.
- Los benchmarks son autorreportados por un solo publicador y carecen de metodologia publica o replicacion independiente; el 99,39% de HumanEval en una cuantizacion de 2,5 bpw es un valor que conviene validar en el propio entorno.
- El ajuste "Heretic/Uncensored" modifica el comportamiento de rechazo del modelo; la variante con LoRA puede responder a solicitudes que el modelo base rechazaria. El propio autor ofrece una variante Stock-Safety sin ese LoRA.
- La decodificacion especulativa DFlash-v5 modifica la generacion eventualmente y depende de la compatibilidad de la version de `llama.cpp` con `--spec-type draft-dflash`; versiones antiguas fallaran.
- No hay informacion sobre sesgos, datos de entrenamiento ni evaluacion de seguridad del modelo base; el pipeline multimodal tambien carece de detalle sobre el codificador de vision.
- Los resultados de contexto: el ejemplo usa 16.384 tokens; no hay garantia de que el modelo soporte contextos mucho mayores sin perdida de calidad, y no se ha indicado su ventana nativa.

## Enlaces

- Hugging Face: https://huggingface.co/smoothovalrock/Muse-Glimmer-1.5-30B-Plato-v2.5-ShortThink-Ora-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Cuantizacion intermedia: https://huggingface.co/oracomputing/Muse-Glimmer-1.5-30B-Ora-GGUF
- Variante hermana Here/Uncensored: https://huggingface.co/smoothovalrock/Muse-Glimmer-1.5-30B-Plato-v2-Heretic-Uncensored-GGUF
- Variante hermana Stock-Safety: https://huggingface.co/smoothovalrock/Muse-Glimmer-1.5-30B-Plato-v2-GGUF
- Variante para 8 GB: https://huggingface.co/smoothovalrock/Gemma-4-13B-A4B-Plato-v2-8GB-UD-IQ2_XXS-GGUF
- Variante Qwen4: https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5-Heretic-Uncensored-GGUF
