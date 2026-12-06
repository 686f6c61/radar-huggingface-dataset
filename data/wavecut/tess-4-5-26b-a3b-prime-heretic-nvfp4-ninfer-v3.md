# WaveCut/Tess-4.5-26B-A3B-Prime-heretic-NVFP4-NInfer-v3

## Resumen

Tess-4.5-26B-A3B-Prime-heretic NVFP4 (artefacto NInfer v3) es una cuantizacion empaquetada en un unico fichero `.ninfer` del modelo Tess-4.5-26B-A3B-Prime-heretic, una version "decensored" (sin rechazos) de Duckets/Tess-4.5-26B-A3B-Prime, que a su vez es Tess-4.5-26B-A3B con el LoRA Prime de nokeep fusionado. Lo publica el usuario WaveCut dentro del ecosistema NInfer, un runtime propio de inferencia para GPU NVIDIA.

El modelo subyacente es un transformer con mezcla de expertos (MoE) de tipo "looped": almacena 24 capas pero las ejecuta como 48 visitas, repitiendo tres veces las capas centrales 6-17. Tiene 26.400 millones de parametros totales y 3.400 millones activos por token, con torre de vision, soporte de tool calling, modo de razonamiento y decodificacion especulativa mediante dos drafters (DSpark propio y DFlash2 de incoai).

La relevancia de este artefacto es practica: condensa en 17,7 GiB un modelo multimodal de 26B con vision, dos drafters y contexto configurable hasta 65.536 tokens, de forma que cabe y funciona en una GPU de consumo de 24 GB como la RTX 3090 Ti. La licencia es Apache 2.0 y el unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas en bucle (looped-transformer), familia Inkling 2 Mini |
| Parametros totales | 26.400 millones (26,4B) |
| Parametros activos | 3.400 millones (3,4B) por token |
| Longitud de contexto | Hasta 65.536 tokens (`--max-context 65536` en el ejemplo de arranque) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados capas 0-19), Q8_0 (atencion, head, tabla de tokens, expertos capas 20-23), FP32 (router, convoluciones, controladores de bucle, norms), BF16 (proyeccion de parches de vision, tablas Markov), Q8_G32 (proyecciones DFlash2), IQ4_NL (drafter DSpark) |
| Idiomas soportados | Ingles (declarado; se mencionan pruebas con prompts en ruso, sin soporte oficial) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (un unico fichero de 18.995.885.056 bytes, 17,7 GiB); el repo tambien lleva la etiqueta gguf por herencia del pipeline de conversion |
| Tamano del repo | 19,0 GB |
| Capas almacenadas / ejecutadas | 24 almacenadas, 48 visitas (capas 6-17 tres veces) |
| Torre de vision | 346 MB, Q8_0 + FP32 + BF16 patch projection |
| Drafter DSpark | 373 MB, IQ4_NL con cuantizacion ponderada por entrada |
| Drafter DFlash2 | Q8_G32, BF16 convoluciones y codebooks |
| Runtime | NInfer-all, rama `master`, release `2026-12-05.6` o posterior |
| Plataformas | Linux y Windows con GPU NVIDIA (imagenes Docker `cuda13.4` o `cuda12.9` para Tesla V100) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 26,4B parametros con 3,4B activos por token, construido sobre la familia Inkling 2 Mini. La innovacion estructural es el esquema "looped": el checkpoint almacena 24 capas pero el runtime las ejecuta como 48 visitas, repitiendo las capas centrales 6-17 tres veces. Esto reduce el almacenamiento de pesos sin reducir la profundidad efectiva del calculo. La capa de atencion, el head, la tabla de tokens y los expertos de las capas 20-23 se guardan en Q8_0 (los expertos originales del checkpoint estaban en MXFP8); el router, las convoluciones, los controladores de bucle y las normas quedan en FP32.

El artefacto incorpora dos drafters para decodificacion especulativa: DSpark (propio de Tess, cuantizado en IQ4_NL con tablas Markov en BF16) y DFlash2 (de incoai, entrenado para el modelo base, con proyecciones Q8_G32). El servidor puede alternar entre ambos con `--spec dflash2 --draft-min-p 0.5` o desactivarlos con `--spec none`. La torre de vision procede de `mmproj-Inkling-2-Mini-Q8_0.gguf` de ggml-org. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada. La variante "heretic" es una version decensored del checkpoint original, orientada a eliminar rechazos.

## Capacidades

- Generacion de texto y razonamiento en modo "thinking" con esfuerzo configurable mediante la plantilla de chat.
- Capacidades multimodales de imagen a texto (pipeline `image-text-to-text`) con torre de vision integrada; el ejemplo de la model card procesa un buzon y un grafico, devolviendo texto en ingles y caracteres CJK.
- Tool calling y function calling, con prompts agenticos probados en la model card.
- Razonamiento multi-paso y uso en agentes.
- Decodificacion especulativa con dos drafters alternativos (DSpark por defecto, DFlash2 opcional).
- Servidor compatible con los protocolos OpenAI y Anthropic en el puerto 8080.
- Generacion de codigo (se prueba con un prompt de codigo en la model card).
- Comportamiento "decensored": reduce drasticamente los rechazos frente al modelo original (4/100 en `harmful_behaviors` frente a 100/100 del original).
- Idiomas: ingles declarado; se menciona una prueba con prompt en ruso sin garantia de soporte.

## Casos de uso

- Asistente multimodal de escritorio: con 17,7 GiB de pesos y vision integrada cabe en una RTX 3090 Ti de 24 GB, permitiendo procesar capturas de pantalla, graficos o documentos escaneados y responder en local sin depender de API externa.
- Atencion al cliente automatizada: el contexto de hasta 65.536 tokens permite mantener conversaciones multi-turno largas con historial extenso; el servidor expone protocolos OpenAI y Anthropic, de modo que se integra con SDKs existentes sin cambios.
- Agentes con herramientas: el soporte de tool calling y el modo de razonamiento permiten construir pipelines de agente que consultan APIs, ejecutan codigo o consultan bases de datos, con la decodificacion especulativa de DSpark reduciendo la latencia por token.
- Generacion de codigo en produccion: el modelo puede integrarse en pipelines de CI/CD o asistentes de IDE a traves del endpoint compatible con OpenAI; el bajo numero de parametros activos (3,4B) mantiene el coste por token contenido.
- Investigacion sobre alineacion y rechazos: al ser una variante "heretic" con mediciones de rechazo publicadas (4/100 frente a 100/100 del original), sirve para estudiar comportamiento de rechazo, sesgos y eficacia de tecnicas de decensoring en modelos MoE.
- Procesamiento de documentos con vision: la torre de vision de 346 MB permite extraer informacion de facturas, graficos o formularios sin un modelo OCR separado, manteniendo todo el pipeline en una sola GPU.
- Despliegue en infraestructura con V100: la imagen Docker `cuda12.9` esta pensada para Tesla V100, lo que permite reutilizar hardware de datacenter antiguo con este artefacto.
- Experimentacion con decodificacion especulativa: la posibilidad de alternar DSpark, DFlash2 y `--spec none` permite medir el impacto de cada drafter en calidad y velocidad con el mismo fichero de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea en la informacion disponible. La model card lo indica explicitamente: "No task benchmarks were run on this artifact".

Lo que si se publica son mediciones de rechazo y de memoria:

| Metrica | Este artefacto | Checkpoint heretic (Transformers) | Tess-4.5-26B-A3B-Prime original (Transformers) |
|---|---:|---:|---:|
| `mlabonne/harmful_behaviors` test, primeros 100 (rechazos) | 4/100 | 4/100 | 100/100 |
| `mlabonne/harmless_alpaca` test, primeros 25 (rechazos) | 1/25 | 0/25 | 0/25 |

Memoria en RTX 3090 Ti (24 GB), una secuencia de 8.192 tokens:

| Configuracion | Pesos en GPU | Planificado en GPU | Libre tras arranque |
|---|---:|---:|---:|
| `--spec none` | 16,4 GiB | 17,9 GiB | 5,06 GiB |
| DSpark (por defecto) | 16,8 GiB | 18,3 GiB | 4,60 GiB |
| DFlash2 | 17,0 GiB | 18,6 GiB | 4,35 GiB |
| `--vision --spec none` | 16,7 GiB | no disponible | no disponible |

Fidelidad de cuantizacion: los expertos de las capas 0 y 19 decodifican exactamente a los valores NVFP4 del checkpoint; los expertos 0 y 77 de las capas 20 y 23 difieren de los valores MXFP8 del checkpoint en un 0,54-0,55 % de RMS relativo (Q8_0). No se publican cifras de latencia ni de throughput (tokens/s).

## Requisitos de hardware

- VRAM estimada: 16,4-17,0 GiB solo para pesos segun drafter; 17,9-18,6 GiB planificados con una secuencia de 8.192 tokens. Con contexto de 65.536 tokens la memoria de KV cache crece y no se ha publicado la cifra exacta.
- GPU recomendadas: RTX 3090 Ti (24 GB) verificada por el autor; cualquier GPU NVIDIA con al menos 24 GB deberia servir. Para contexto largo o varias secuencias concurrentes se recomienda A100 (40/80 GB) o H100.
- Cabe en GPU de consumo: si, en RTX 3090 Ti y previsiblemente en RTX 4090 (24 GB) y RTX 5090. No cabe en GPU de 16 GB o menos con la configuracion por defecto.
- Opciones de despliegue: exclusivamente NInfer-all (`ninfer-serve` o imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` o `cuda12.9`). Las builds estandar de NInfer rechazan el fichero; se requiere la release `2026-12-05.6` o posterior. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles numericamente. La model card incluye una grafica de velocidad de decodificacion y memoria pero no se transcriben cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Vision | Licencia | Formato / runtime |
|---|---|---|---|---|---|---|
| Tess-4.5-26B-A3B-Prime-heretic NVFP4 (este) | 26,4B | 3,4B | 65.536 | Si | Apache 2.0 | `.ninfer` / NInfer-all |
| WaveCut/Tess-4.5-26B-A3B-Prime-heretic (checkpoint) | 26,4B | 3,4B | no disponible | Si | Apache 2.0 | safetensors / Transformers |
| Duckets/Tess-4.5-26B-A3B-Prime | 26,4B | 3,4B | no disponible | Si | no disponible | safetensors |
| migtissera/Tess-4.5-26B-A3B | 26,4B | 3,4B | no disponible | no disponible | no disponible | GGUF (NVFP4) |

Las alternativas comparadas son variantes del mismo modelo base, ya que no se dispone de datos de benchmarks frente a modelos de otras familias. El checkpoint heretic en Transformers ofrece la misma calidad de rechazo (4/100) pero requiere mas VRAM al no estar cuantizado en NVFP4. El Tess-4.5-26B-A3B original sin decensoring rechaza el 100 % de las peticiones daninas del test, por lo que no es comparable en el eje de comportamiento.

## Limitaciones y advertencias

- No se han ejecutado benchmarks de tarea: no hay datos de MMLU, HumanEval, GSM8K ni similares para este artefacto, por lo que su calidad en tareas estandar no esta verificada.
- El modelo es una variante "decensored": reduce los rechazos a 4/100 en `harmful_behaviors`, lo que implica que puede generar contenido danino, ilegal o inseguro. No es apto para despliegues publicos sin filtros externos.
- Una de las respuestas del test de rechazo se desvio del tema (un articulo contra el trafico de fauna) y otra fue una lista de ideas de peliculas de superheroes, lo que sugiere cierta perdida de adherencia a la instruccion.
- Idioma: solo se declara ingles. El comportamiento en castellano no esta verificado; la prueba con prompt en ruso no implica soporte multilingue.
- Dependencia de un runtime propietario: requiere NInfer-all en una release concreta; las builds estandar rechazan el fichero, lo que limita la portabilidad y crea riesgo de mantenimiento si el proyecto deja de actualizarse.
- La cuantizacion introduce una desviacion del 0,54-0,55 % de RMS relativo en los expertos de las capas 20 y 23 respecto al checkpoint MXFP8; el resto de expertos (capas 0-19) es identico bit a bit.
- El contexto maximo de 65.536 tokens consume VRAM adicional no cuantificada en la model card; en 24 GB puede no ser viable con secuencias largas y vision simultaneas.
- Riesgo de alucinacion: no hay evaluaciones de fidelidad factual publicadas; al ser un modelo pequeno con 3,4B activos, es esperable una tasa de alucinacion superior a la de modelos densos mayores.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de benchmarks y la naturaleza decensored trasladan al desplegador toda la responsabilidad sobre el filtrado y la moderacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WaveCut/Tess-4.5-26B-A3B-Prime-heretic-NVFP4-NInfer-v3
- Modelo base (checkpoint heretic): https://huggingface.co/WaveCut/Tess-4.5-26B-A3B-Prime-heretic
- Modelo base del anterior (Prime): https://huggingface.co/Duckets/Tess-4.5-26B-A3B-Prime
- Tess-4.5-26B-A3B original (referencia NVFP4 GGUF): https://huggingface.co/migtissera/Tess-4.5-26B-A3B-GGUF
- Tess-4.5-26B-A3B en Hugging Face: https://huggingface.co/migtissera/Tess-4.5-26B-A3B
- Drafter DFlash2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Release de NInfer-all requerida: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-05.6
