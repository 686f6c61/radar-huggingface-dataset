# Saystroke/canary-180m-flash-gguf

## Resumen

Canary 180M Flash es un modelo de reconocimiento automático del habla (ASR) derivado de `nvidia/canary-180m-flash`, redistribuido en formato GGUF por Saystroke para su uso con el runtime transcribe.cpp dentro de la aplicación de transcripción local Saystroke. Con 189 millones de parámetros, resuelve la transcripción de audio en cuatro idiomas (ingles, aleman, espanol y frances) tras la grabacion, incluyendo capacidad de traduccion segun la model card.

Su relevancia practica radica en el despliegue local: el archivo cuantizado Q8_0 ocupa aproximadamente 218,4 MB, lo que permite inferencia en CPU y en equipos de consumo sin GPU dedicada ni conexion a servicios en la nube. La licencia CC-BY-4.0 del modelo base y el bajo coste de computo lo convierten en una opcion atractiva para aplicaciones de dictado, notas de voz y transcripcion de reuniones en entorno de escritorio.

El modelo es una redistribucion sin modificaciones de la conversion GGUF realizada por handy-computer, empaquetada por Saystroke junto con una aplicacion MIT independiente. No se han publicado detalles de arquitectura interna ni de datos de entrenamiento en la informacion disponible, mas alla de los metadatos del Hub y la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo ASR; arquitectura interna del modelo base no detallada en la informacion proporcionada) |
| Parametros totales | 189.083.776 (189M) |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (unico archivo publicado) |
| Idiomas soportados | Ingles (en), aleman (de), espanol (es), frances (fr) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGUF (`canary-180m-flash-Q8_0.gguf`) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base `nvidia/canary-180m-flash` en los datos proporcionados. Se trata de un modelo de reconocimiento automatico del habla con 189 millones de parametros, orientado a transcripcion y traduccion en cuatro idiomas. No se especifican en la informacion disponible detalles sobre tipos de capas, mecanismos de atencion, numero de tokens de entrenamiento, composicion del dataset ni si se emplearon tecnicas de ajuste como RLHF o DPO.

La distribucion de Saystroke es una conversion a GGUF en cuantizacion Q8_0 del modelo original de NVIDIA, realizada originalmente por handy-computer y redistribuida sin cambios, con verificado SHA-256 del archivo (`f942ab746040b531a29ab78ca3afc8dc9564efd8e4c942b5541e53644be9c408`). El objetivo del formato GGUF y del runtime transcribe.cpp es la inferencia local en equipos de consumo.

## Capacidades

- Transcripcion automatica del habla (ASR) en ingles, aleman, espanol y frances con un unico modelo.
- Traduccion segun la lista de caracteristicas de la model card ("Features: translation"), combinada con la transcripcion.
- Inferencia local tras la grabacion de audio, sin dependencia de servicios en la nube ni de GPU dedicada.
- Ejecucion con el runtime transcribe.cpp, integrado en la aplicacion Saystroke (licencia MIT).
- No se documentan en la informacion disponible capacidades adicionales como tool calling, function calling, agentes, razonamiento multi-paso, vision, audio, thinking mode ni etiquetas think.

## Casos de uso

- Dictado y notas de voz en escritorio: el modelo transcribe audio grabado localmente en ingles, aleman, espanol o frances con un archivo de 218,4 MB, lo que permite integrarlo en aplicaciones de productividad sin MB elevados de dependencias ni coste de API.
- Transcripcion de reuniones y entrevistas en local: al ejecutarse con transcribe.cpp en CPU, puede procesar grabaciones en equipos de consumo sin enviar audio a servicios externos, lo que facilita el cumplimiento de requisitos de privacidad.
- Traduccion de contenido hablado entre los cuatro idiomas soportados: la capacidad de translation de la model card permite transcribir y traducir grabaciones para subtitulado o acceso a contenido en otro idioma.
- Subtitulado de videos y podcasts: el bajo coste de computo lo hace adecuado para generar transcripciones de forma masiva fuera de linea, con niveles de error del 5,98% (en) al 8,53% (fr) en FLEURS segun las mediciones del upstream citadas.
- Asistentes de voz embebidos en aplicaciones de escritorio: al ser un modelo de 189M de parametros en formato GGUF, puede incluirse en una aplicacion de escritorio para dictado en campos de texto sin requerir servidor.
- Evaluacion comparativa de cuantizaciones ASR: al estar disponible un unico Q8_0 con mediciones upstream publicadas, sirve como punto de referencia para comparar calidad frente a otras cuantizaciones del modelo base.

## Benchmarks y rendimiento

Resultados de tasa de error de palabra (WER) citados en la model card, procedentes de mediciones upstream de handy-computer para esta cuantizacion. Saystroke indica no haber reproducido estos resultados de forma independiente.

| Evaluacion | WER |
|---|---:|
| FLEURS - aleman (de) | 7,33% |
| FLEURS - ingles (en) | 5,98% |
| FLEURS - espanol (es) | 6,54% |
| FLEURS - frances (fr) | 8,53% |
| LibriSpeech test-clean | 1,93% |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) ni comparativas con modelos similares.

## Requisitos de hardware

- Tamano en disco: 218,4 MB para el archivo Q8_0; la model card indica que se reserve memoria adicional para el motor y los buffers de audio.
- VRAM estimada: no disponible en la informacion proporcionada; por el tamano del modelo (189M de parametros, Q8_0), la memoria necesaria es del orden de centenas de MB y es compatible con inferencia en CPU.
- GPU recomendadas: no documentado en la informacion disponible; el runtime transcribe.cpp esta pensado para inferencia local en equipos de consumo.
- Compatibilidad con GPU de consumo: no disponible como confirmacion explicita, aunque el tamano de archivo sugiere que cabe en cualquier GPU de consumo contemporanea.
- Opciones de despliegue: transcribe.cpp (runtime indicado en la model card) y la aplicacion Saystroke; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos comparables para establecer una tabla comparativa fiable.

## Limitaciones y advertencias

- La cuantizacion Q8_0 puede degradar el rendimiento frente al modelo original `nvidia/canary-180m-flash`; solo se ofrece un tipo de cuantizacion publicado.
- Los resultados de WER son mediciones upstream (handy-computer) y Saystroke declara no haberlos reproducido de forma independiente; conviene volver a evaluarlos en el conjunto de datos del caso de uso concreto.
- Cobertura limitada a cuatro idiomas (en, de, es, fr); no se documenta el manejo de otros idiomas ni de mezcla de idiomas en una misma grabacion.
- No se dispone de datos sobre sesgos conocidos, robustez ante ruido ni comportamiento en acentos no representados.
- Riesgo de alucinacion propio de los sistemas ASR; no se aportan tasas de alucinacion ni metricas de sustitucion/insercion.
- La licencia CC-BY-4.0 exige atribucion al modelo base y al proceso de cuantizacion; la aplicacion Saystroke es MIT y tiene licencia independiente del modelo, segun la model card.
- No hay informacion sobre longitud maxima de audio procesable, contexto ni requisitos exactos de memoria del runtime.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Saystroke/canary-180m-flash-gguf
- Descarga del GGUF Q8_0: https://huggingface.co/Saystroke/canary-180m-flash-gguf/resolve/main/canary-180m-flash-Q8_0.gguf?download=true
- Licencia del modelo: https://huggingface.co/Saystroke/canary-180m-flash-gguf/blob/main/LICENSE
- Creditos y avisos: https://huggingface.co/Saystroke/canary-180m-flash-gguf/blob/main/NOTICE
- Modelo base original: https://huggingface.co/nvidia/canary-180m-flash
- Conversion GGUF upstream (handy-computer): https://huggingface.co/handy-computer/canary-180m-flash-gguf/blob/46b86384d1db59108d6e060a0fc00924cb58499f/README.md
- Perfil del autor en Hugging Face: https://huggingface.co/Saystroke
- Catalogo de modelos de voz de Saystroke: https://huggingface.co/Saystroke/speech-models
