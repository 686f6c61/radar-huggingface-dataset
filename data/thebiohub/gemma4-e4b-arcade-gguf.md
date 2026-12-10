# TheBioHub/gemma4-e4b-arcade-gguf

## Resumen

gemma4-e4b-arcade-gguf es un ajuste fino por LoRA del modelo google/gemma-4-e4b-it, publicado por TheBioHub en formato GGUF y orientado a una tarea muy concreta: operar la pipeline de preprocesamiento de lecturas de nanoporos Griffin (basecalling con Dorado, demultiplexado, conversion a FASTQ y control de calidad con FastQC, NanoPlot y MultiQC) sobre el cluster HPC ARC de la Universidad de Calgary mediante conversacion en lenguaje natural. El modelo actua como el motor conversacional de la herramienta ARCade, que lo descarga y lo sirve localmente a traves de llama.cpp.

El modelo base es un Gemma 4 de la variante E4B, con 7.463.013.674 parametros totales segun los pesos en safetensors, y esta especializado en tool calling: emite llamadas a funciones con el formato propio de ARCade para proponer pipelines, lanzar trabajos SLURM, consultar su estado y explicar resultados. No es un modelo de proposito general, sino un asistente de dominio restringido a bioinformatica de nanoporos y gestion de trabajos en HPC.

Su relevancia practica radica en la validacion publicada por el autor: 22 de 22 turnos superados tanto con las preguntas literales como con reformulaciones, primero con resultados de herramientas simulados y despues con trabajos SLURM reales (12 de 12 completados). La licencia Apache 2.0 heredada del modelo base facilita su integracion en entornos academicos y comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 4, variante E4B); detalles internos no disponibles |
| Parametros totales | 7.463.013.674 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K (unico fichero publicado); el autor menciona haber evaluado Q4_K_M y descartarlo |
| Idiomas soportados | en |
| Licencia | apache-2.0 (heredada de google/gemma-4-e4b-it) |
| Formato de pesos | GGUF (llama.cpp); conversion intermedia a f16 desde safetensors |

## Arquitectura y entrenamiento

El modelo parte del checkpoint google/gemma-4-e4b-it (snapshot fee6332c1abaafb77f6f9624236c63aa2f1d0187) y se ajusta con LoRA usando mlx-lm 0.31.3 con rango 16, aplicado a 16 capas, batch de 4 y tasa de aprendizaje 1e-4. El entrenamiento consistio en 320 iteraciones sobre el primer dataset y tres continuaciones posteriores de 80 iteraciones cada una sobre datos corregidos. El dataset son 1.992 conversaciones sinteticas multi-turno que cubren el flujo de una sola orden, la ejecucion de los cuatro pasos por separado, consulta de estado de trabajos, interpretacion de resultados, uso de recursos y las preguntas tipicas de los participantes en el taller.

Tras el entrenamiento, el adaptador se fusiono con el modelo base, se convirtio a f16 con convert_hf_to_gguf.py y se cuantizo con llama-quantize a Q6_K. La eleccion de Q6_K frente a Q4_K_M esta justificada por una evaluacion sobre 60 turnos retenidos: Q6_K igualo practicamente al modelo f16 (48 aciertos exactos frente a 47), mientras que Q4_K_M cayo a 37. El formato de llamada a herramientas es especifico del proyecto: etiquetas tool_call con la sintaxis call:NOMBRE{{"arg": "value"}}. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generacion de texto conversacional en ingles orientada a tareas de bioinformatica de nanoporos.
- Tool calling y function calling con el formato propio de ARCade (propose_pipeline, job_status y otras herramientas del sistema).
- Razonamiento multi-paso dentro de un flujo de trabajo: encadenar basecalling, demultiplexado, conversion a FASTQ y QC en una sola conversacion.
- Consulta e interpretacion de estado de trabajos SLURM y de los recursos consumidos (incluida la justificacion del uso de GPU).
- Explicacion de conceptos del dominio, como que es un fichero POD5 o que hace cada etapa de la pipeline.
- Localizacion y descripcion de los scripts de trabajo generados y de los ficheros de resultados.
- Manejo de confirmaciones conversacionales breves ("yes", "ok go ahead", "yep") como autorizacion para ejecutar acciones.
- Capacidad multilingue: limitada al ingles segun la model card.

## Casos de uso

- Asistente de taller para participantes nuevos: el modelo guia paso a paso el preprocesamiento de datos POD5 de demostracion, respondiendo a preguntas como donde estan los datos o que es un fichero POD5, con 22 de 22 turnos validados en ese escenario.
- Lanzamiento de basecalling con Dorado desde lenguaje natural: el usuario describe el kit (por ejemplo SQK-RBK114-96) y el modelo emite la llamada de herramienta adecuada para proponer y enviar el trabajo, evitando escribir scripts SLURM a mano.
- Demultiplexado y conversion a FASTQ encadenados: el modelo mantiene el contexto de la conversacion y ejecuta los pasos siguientes sobre los mismos datos sin que el usuario repita rutas ni parametros.
- Control de calidad automatizado: tras el procesamiento, el modelo lanza FastQC, NanoPlot y MultiQC y resume los resultados (en la validacion publicada, 1.006 lecturas con un 77,4% asignado a barcode).
- Monitorizacion de trabajos en HPC: consulta periodica del estado de los jobs, espera a su finalizacion antes de proponer el siguiente paso y explicacion de los recursos consumidos y del motivo del uso de GPU.
- Soporte a administradores y formadores del cluster: el modelo puede reproducir el flujo completo con una sola orden, lo que simplifica demostraciones y sesiones formativas sobre el cluster ARC.
- Integracion en una CLI conversacional: al servirse mediante el endpoint /completion de llama.cpp, encaja en herramientas de linea de comandos que renderizan su propia plantilla de chat, como hace ARCade 0.2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica una evaluacion funcional propia sobre 60 turnos retenidos y sobre dos conjuntos de 22 turnos de conversacion:

| Evaluacion | Resultado |
|---|---|
| Turnos retenidos, f16 (referencia) | 47 exactos de 60 |
| Turnos retenidos, Q6_K | 48 exactos de 60 |
| Turnos retenidos, Q4_K_M | 37 exactos de 60 |
| Preguntas del taller, literales, herramientas simuladas | 22/22 PASS |
| Preguntas del taller, reformuladas, herramientas simuladas | 22/22 PASS |
| Preguntas literales con trabajos SLURM reales | 22/22 PASS, 6 jobs completados |
| Preguntas reformuladas con trabajos SLURM reales | 22/22 PASS, 6 jobs completados |

## Requisitos de hardware

- El unico fichero publicado, gemma4-e4b-arcade-Q6_K.gguf, ocupa 6.172.078.912 bytes (aproximadamente 5,75 GiB), por lo que la VRAM necesaria para cargarlo completo ronda los 6-7 GB mas el espacio de contexto.
- Cabe en GPU de consumo con 8 GB o mas de VRAM; con 12-16 GB se dispone de margen holgado para contextos largos y cache KV.
- El autor lo ejecuta en el cluster ARC sobre CPU (nodo cpu2023, contenedor fijado build 10991) mediante llama.cpp, lo que confirma viabilidad en despliegue solo-CPU.
- Opciones de despliegue: llama.cpp (servidor con endpoint /completion, usado por ARCade), y por formato GGUF es compatible con otros runners basados en llama.cpp; no se documenta soporte verificado en vLLM o TGI.
- No se publican datos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| gemma4-e4b-arcade-gguf | 7.463.013.674 | no disponible | Tool calling para pipeline de nanoporos y SLURM | apache-2.0 | GGUF Q6_K |
| google/gemma-4-e4b-it (base) | 7.463.013.674 | no disponible | Proposito general, conversacional | Gemma 4 license (segun enlace del autor) | safetensors |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros ajustes finos comparables en el ambito de bioinformatica de nanoporos con tool calling, por lo que la comparativa se limita al modelo base.

## Limitaciones y advertencias

- El modelo esta entrenado exclusivamente en ingles; no hay evidencia de calidad en castellano ni en otros idiomas.
- Dominio muy restringido: 1.992 conversaciones sinteticas centradas en la pipeline Griffin y en el cluster ARC. Fuera de ese ambito es probable que el modelo genere llamadas incorrectas o respuestas poco fiables.
- Riesgo de alucinacion en acciones: el autor comprueba explicitamente que el modelo no invente envios de trabajos, lo que indica que es un modo de fallo conocido y vigilado.
- El formato de tool calling es propietario de ARCade; cualquier integracion externa debe replicar la sintaxis de etiquetas tool_call y la plantilla de chat.
- La cuantizacion Q4_K_M degrada notablemente el rendimiento funcional (37 frente a 48 aciertos exactos), por lo que no se recomienda reducir mas la precision sin reevaluar.
- Los datos de validacion son del propio autor y estan acotados a un unico entorno (ARC, una version de ARCade, un build de contenedor y un conjunto de datos de demostracion).
- Aunque la licencia declarada es Apache 2.0, el enlace de licencia apunta a la licencia de Gemma 4 de Google; conviene revisar los terminos aplicables antes de un uso comercial.
- No se documentan sesgos, longitud de contexto ni comportamiento en conversaciones muy largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TheBioHub/gemma4-e4b-arcade-gguf
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Instalador de ARCade: https://thebiohub.ca/install/arcade.sh
