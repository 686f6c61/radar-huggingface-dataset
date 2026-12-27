# PorsukR/P220X-ThaiOCR-9B-GGUF

## Resumen
P220X-ThaiOCR-9B es un modelo de vision-lenguaje (image-text-to-text) de 9.197 millones de parametros (unos 9,2 B), desarrollado por Porsuk Rungarunsrisuk y afinado a partir de Qwen/Qwen3.5-9B. Esta especializado en OCR de documentos en tailandes: texto impreso y manuscrito, tablas, formularios, recibos, PDF gubernamentales y escaneos. Convierte paginas en texto plano, Markdown o tablas HTML, y responde preguntas sobre el contenido del documento sin necesitar reglas por plantilla.

Esta ficha corresponde a la variante GGUF (PorsukR/P220X-ThaiOCR-9B-GGUF), pensada para llama.cpp y Ollama. Es relevante porque el modelo declara una precision competitiva frente a modelos cerrados mucho mayores: en BF16 obtiene un CER de 5,73 % en manuscrito y 0,28 % en impreso, frente a 9,76 % y 0,31 % de GPT-6.1 Sol; en ThaiOCRBench alcanza 0,733 frente a 0,738. La cuantizacion a Q4_K_M (6,7 GB) mantiene 6,13 % / 0,33 % de CER, lo que permite despliegue en CPU, Mac y GPU de consumo.

La arquitectura es la del modelo base Qwen3.5-9B (vision-lenguaje, transformer), con un codificador visual mmproj separado en los ficheros GGUF. Soporta tailandes e ingles y se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje transformer (base Qwen/Qwen3.5-9B) |
| Parametros totales | 9.197.093.888 (~9,2 B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en ficha; el ejemplo de llama-server usa `-c 32768` |
| Tipos de cuantizacion | GGUF: BF16, Q8_0, Q4_K_M, Q3_K_M, Q2_K; mmproj en F16 y Q8_0; otras variantes del proyecto: FP8, W4A16, NVFP4 |
| Idiomas soportados | Tailandes (th) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (vision encoder en fichero mmproj aparte) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-9B (Apache-2.0), un modelo vision-lenguaje que procesa imagenes mediante un codificador visual externo (en GGUF, el fichero `mmproj-P220X-ThaiOCR-9B-*.gguf`) y genera texto con el backbone. El autor describe el entrenamiento como una receta "Read -> Reject -> Reward": ajuste fino hibrido multi-etapa con LoRA en capas seleccionadas, un gradiente de "unlikelihood" (UL) frente a malinterpretaciones casi correctas, y despues aprendizaje por refuerzo con GRPO, con fusion posterior de los adaptadores.

Las cuantizaciones no se generaron de forma generica: los ficheros de 4, 3 y 2 bits usan una imatrix construida a partir de texto OCR en tailandes para conservar la precision de reconocimiento; W4A16 y NVFP4 se calibraron con el mismo texto, mientras que FP8 y Q8_0 no requieren calibracion. El modelo se entreno y evaluo con el modo thinking desactivado, aunque llama.cpp y Ollama lo activan por defecto, por lo que el autor recomienda pasar `--chat-template-kwargs '{"enable_thinking": false}'` (llama.cpp) o `--think=false` (Ollama). El ajuste recomendado es `--image-min-tokens 64`.

## Capacidades
- OCR de texto impreso en tailandes, con CER de 0,28 % en BF16 y 0,33 % en Q4_K_M segun el autor.
- Lectura de texto manuscrito en tailandes, con CER de 5,73 % en BF16 y 6,13 % en Q4_K_M.
- Transcripcion completa a texto plano, Markdown o tablas HTML (incluye tablas, titulos y numeros).
- Respuesta a preguntas sobre documentos: extraccion de informacion clave, clasificacion, interpretacion de graficos y diagramas.
- Comprension de documentos sin reglas por plantilla (PDF gubernamentales, escaneos, formularios, recibos).
- Soporte de conversacion multi-turno (etiqueta conversational en el Hub).
- Capacidades bilingues: tailandes e ingles.
- Modo thinking desactivado por diseno; no se ha entrenado ni evaluado con razonamiento explicito.

## Casos de uso
- Digitalizacion de expedientes gubernamentales tailandeses: el modelo transcribe PDF escaneados y formularios a texto plano o Markdown, manteniendo tablas y numeros, sin definir plantillas por tipo de documento; su CER bajo en impreso (0,33 % en Q4_K_M) lo hace adecuado para lotes masivos.
- Procesamiento de recibos y facturas: extraccion de lineas de producto, importes y encabezados a tablas HTML consultables, con la opcion de preguntar por informacion clave en lenguaje natural.
- Lectura de manuscritos y notas: el modelo reduce el CER en manuscrito a 6,13 % con Q4_K_M, lo que permite indexar notas historicas o registros escolares escritos a mano donde los OCR clasicos fallan.
- Clasificacion documental en archivos: mediante preguntas de tipo "que tipo de documento es y que campos contiene", el modelo clasifica paginas escaneadas y alimenta pipelines de gestion documental.
- Asistencia en atencion al ciudadano: despliegue en llama.cpp u Ollama para que un operador consulte y resuma el contenido de un documento aportado por imagen, manteniendo el modo sin thinking para sesiones interactivas.
- Despliegue offline en CPU o Mac: con Q4_K_M (6,7 GB) y `-np 1`, el autor reporta unos 3,0 s por linea de texto impreso en una CPU de servidor sin GPU, suficiente para digitalizacion asincrona de bajo volumen.
- Extraccion de datos de graficos y diagramas: el modelo responde preguntas sobre figuras y diagramas presentes en paginas, util en informes tecnicos y memorias anuales.

## Benchmarks y rendimiento
Datos reportados por el autor con el mismo hardware, prompts y codigo de puntuacion (salvo indicacion contraria). Todos los modelos con thinking desactivado excepto GPT-6.1 Sol, ejecutado con thinking en nivel bajo.

| Metrica | P220X-ThaiOCR-9B BF16 | P220X Q4_K_M | GPT-6.1 Sol (API) | Qwen3.5-9B (base) | Mejores modelos abiertos (Qwen3.6-35B-A3B, OpenThai 2.0 27B, Typhoon OCR 2) |
|---|---|---|---|---|---|
| CER manuscrito (%) | 5,73 | 6,13 | 9,76 | no disponible | inferiores a P220X segun el autor |
| CER impreso (%) | 0,28 | 0,33 | 0,31 | no disponible | inferiores a P220X segun el autor |
| ThaiOCRBench (media) | 0,733 | no disponible | 0,738 | no disponible | inferiores a P220X segun el autor |

- En 4 de las 5 tareas de transcripcion, P220X supera a GPT-6.1 Sol, y tiene menor CER en los 6 conjuntos CER.
- Con mmproj Q8_0 en lugar de F16 junto a Q4_K_M: CER de 6,04 % en manuscrito y 0,34 % en impreso (frente a 6,13 % / 0,33 % con F16).
- Frente a la version anterior P220-ThaiOCR-9B (mismo tamano): 66 % menos errores de caracter en manuscrito, 61 % menos en impreso, 61 % menos en el conjunto openthaigpt y 5 % mas en ThaiOCRBench.
- En ThaiOCRBench, 15 de 2.808 items fueron filtrados por la API de GPT-6 Luna sin respuesta (se puntuan como 0 para Luna).
- El README se corta antes de mostrar la tabla completa de evaluacion; no hay datos de MMLU, GSM8K ni HumanEval en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en GGUF: Q4_K_M ~6,7 GB de pesos mas el mmproj; Q3_K_M y Q2_K por debajo; Q8_0 y BF16 requieren bastante mas (el repo completo pesa 44,2 GB).
- Cabe en GPU de consumo: Q4_K_M con mmproj Q8_0 ocupa poco mas de 6 GB, apto para RTX 3060 8 GB, RTX 4060 Ti 16 GB, RTX 4090 o superiores; en Apple Silicon con memoria unificada, ajustar segun tamano del fichero.
- GPU de datacenter recomendadas: el autor orienta segun plataforma a FP8 (Ada/Hopper), W4A16 (Ampere) y NVFP4 (Blackwell); para GGUF, CUDA con llama.cpp b11913.
- Opciones de despliegue: llama.cpp (`llama-server` con `--mmproj`), Ollama (`hf.co/PorsukR/P220X-ThaiOCR-9B-GGUF:Q4_K_M --think=false`) y, en otras variantes, vLLM (BF16, FP8, W4A16, NVFP4).
- Latencia estimada en CPU de servidor sin GPU: ~3,0 s por imagen de una linea de texto impreso con Q4_K_M (2,9 s con Q3_K_M y 2,9 s con Q2_K), con `-np 1`. No se publican cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento OCR (CER man./imp.) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| P220X-ThaiOCR-9B (GGUF) | ~9,2 B | no disponible | 5,73 / 0,28 % (BF16); 6,13 / 0,33 % (Q4_K_M) | Apache-2.0 | Hugging Face, llama.cpp, Ollama |
| P220-ThaiOCR-9B (generacion anterior) | ~9,2 B | no disponible | ~66 % peor en manuscrito y ~61 % peor en impreso que P220X | no disponible | Hugging Face |
| Qwen3.6-35B-A3B | 35 B | no disponible | inferior a P220X en ThaiOCRBench segun el autor | no disponible | no disponible |
| OpenThai 2.0 27B | 27 B | no disponible | inferior a P220X en ThaiOCRBench segun el autor | no disponible | no disponible |
| Typhoon OCR 2 (ultima version) | no disponible | no disponible | inferior a P220X en ThaiOCRBench segun el autor | no disponible | no disponible |
| GPT-6.1 Sol | cerrado | no disponible | 9,76 / 0,31 % | propietaria | API |

## Limitaciones y advertencias
- Especializado en tailandes e ingles; no se declara soporte para otras lenguas, por lo que su uso fuera de ese par no esta garantizado.
- Pensado para OCR documental; no se han publicado resultados en tareas de razonamiento general, codigo o matematicas.
- El modo thinking esta desactivado por diseno; activarlo sin necesidad puede degradar la calidad, segun advierte el autor.
- Riesgo de alucinacion inherente a modelos de vision-lenguaje: en documentos con calidad baja, escritura compleja o idiomas no cubiertos el modelo puede rellenar texto incorrectamente; conviene postprocesado o revision muestral.
- La cuantizacion Q2_K pierde calidad de forma apreciable segun el propio autor; Q4_K_M es el equilibrio recomendado.
- Cifras de evaluacion reportadas por el autor (tambien para los modelos comparados); la tabla completa de evaluacion en el README esta truncada en la informacion disponible y no incluye desglose por tarea.
- Licencia Apache-2.0 permite uso comercial, pero hereda cualquier restriccion del modelo base Qwen3.5-9B, tambien Apache-2.0.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha y creado el mismo dia de la consulta: es un lanzamiento muy reciente sin validacion comunitaria independiente.

## Enlaces
- Hugging Face (GGUF): https://huggingface.co/PorsukR/P220X-ThaiOCR-9B-GGUF
- Modelo base del proyecto (BF16): https://huggingface.co/PorsukR/P220X-ThaiOCR-9B
- Variante FP8: https://huggingface.co/PorsukR/P220X-ThaiOCR-9B-FP8
- Variante W4A16: https://huggingface.co/PorsukR/P220X-ThaiOCR-9B-W4A16
- Variante NVFP4: https://huggingface.co/PorsukR/P220X-ThaiOCR-9B-NVFP4
- Modelo fundacional: https://huggingface.co/Qwen/Qwen3.5-9B
