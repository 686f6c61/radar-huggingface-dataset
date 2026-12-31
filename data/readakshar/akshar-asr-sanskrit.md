# readakshar/akshar-asr-sanskrit

## Resumen

akshar-asr-sanskrit es un adaptador LoRA (PEFT) publicado por el usuario readakshar que adapta el modelo base Qwen/Qwen3-ASR-1.7B-hf para reconocimiento automatico del habla (ASR) en sanskrito, con transcripcion en escritura devanagari. El modelo resuelve la falta de cobertura especifica del sanskrito en sistemas ASR generalistas, un idioma clasico con escasa representacion en corpus de voz y una fonologia que requiere una adaptacion cuidadosa.

El modelo se distribuye unicamente como pesos de adaptador en formato safetensors bajo la libreria PEFT, por lo que requiere cargar el modelo base Qwen3-ASR-1.7B (1.700 millones de parametros) y aplicar el adaptador encima. El repositorio se creo y actualizo el 30 de diciembre de 2026 y cuenta con 0 descargas y 0 likes en el momento de la consulta.

La relevancia es limitada pero concreta: es uno de los pocos adaptadores publicados para ASR en sanskrito sobre una base moderna, y permite experimentar con transcripcion de recitaciones, textos vedicos y material oral sanscrito sin entrenar desde cero. Advertencia importante: los metadatos de la model card son incompletos (sin licencia declarada, sin idiomas ni tamano de dataset especificados), lo que limita su evaluacion rigurosa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre modelo base Qwen3-ASR-1.7B; arquitectura del base no disponible en detalle |
| Parametros totales | No disponible para el adaptador; modelo base: 1.7B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo pesos de adaptador en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Sanskrito (sa) como objetivo declarado en tags; cobertura real no verificada |
| Licencia | Apache-2.0 (declarada en tags del repositorio; el campo de licencia de la ficha figura como no disponible) |
| Formato de pesos | Safetensors (adaptador LoRA, libreria PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado mediante PEFT sobre el modelo Qwen/Qwen3-ASR-1.7B-hf, un sistema ASR de 1.700 millones de parametros. No se dispone de informacion sobre el rango de LoRA, los modulos objetivo, la tasa de aprendizaje, el numero de pasos ni la composicion del dataset de entrenamiento en sanskrito utilizado. Tampoco hay datos sobre tokens de entrenamiento, horas de audio, si hubo RLHF o DPO, o si se aplicaron tecnicas de aumento de datos para audio sanscrito.

Las innovaciones tecnicas que se pueden atribuir a este repositorio son, en la practica, la adaptacion eficiente de un modelo ASR generalista a un idioma de bajos recursos mediante LoRA, lo que reduce el coste de entrenamiento frente al fine-tuning completo. No hay informacion sobre decodificacion especulativa, atencion lineal ni otras optimizaciones especificas del adaptador.

## Capacidades

- Reconocimiento automatico del habla en sanskrito, con salida orientada a escritura devanagari (segun tags del repositorio).
- Transcripcion de audio a texto (te tarea automatic-speech-recognition).
- Adaptacion ligera sobre el modelo base Qwen3-ASR-1.7B, por lo que hereda las capacidades del base no documentadas aqui.
- Capacidad multilingue: no disponible (solo se declara sanskrito en tags).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, vision o audio adicional: no disponible.
- Deteccion de idioma, puntuacion, marcas de tiempo: no disponible.

## Casos de uso

- Transcripcion de recitaciones vedicas y textos clasicos: el adaptador permitiria convertir audio de recitacion en sanskrito a texto en devanagari para digitalizacion y busqueda en corpus academicos, siempre que se cargue junto al modelo base Qwen3-ASR-1.7B.
- Creacion de subtitulos y transcripciones para cursos de sanskrito: un equipo docente podria procesar grabaciones de clase y obtener texto base para editar y revisar manualmente, aprovechando el bajo tamano del modelo base (1.7B).
- Archivado linguistico y etnografico: registros de hablantes y recitadores sanscritos podrian transcribirse para preservar la pronunciacion y facilitar analisis fonetico posterior.
- Sistemas de estudio de pronunciacion: integrado en una aplicacion educativa, compararia la transcripcion automatica con el texto esperado por el alumno para dar retroalimentacion sobre diccion y fonetica.
- Busqueda sobre audio historico: transcripcion de colecciones de audio en sanskrito para habilitar busqueda por texto dentro de archivos de audio.
- Experimentacion en investigacion de ASR de bajos recursos: como punto de partida para comparar estrategias LoRA frente a fine-tuning completo en idiomas clasicos con pocos datos.
- Evaluacion de modelos base ASR en idiomas de bajos recursos: sirve como caso de estudio para medir la transferencia de Qwen3-ASR-1.7B a un idioma antiguo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay datos de WER, CER ni comparaciones con modelos similares en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; el modelo base de 1.7B en FP16 requiere aproximadamente 3,4 GB solo de pesos, mas overhead de activaciones, por lo que se recomienda al menos 6-8 GB de VRAM. La precision y cuantizacion del adaptador no estan documentadas.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para el base en FP16; RTX 4090, A100 u H100 sobran para este tamano. En GPUs consumer de gama media (RTX 3060 12 GB, RTX 4060 Ti 16 GB) el base deberia caber en FP16 con margen.
- Cabe en consumer GPU: si, previsiblemente en GPUs con 8 GB o mas, aunque no se confirma con datos de la model card.
- Opciones de despliegue: no disponibles para el adaptador en si; PEFT permite cargarlo sobre el base con Transformers. vLLM, llama.cpp o Ollama requeririan integracion adicional no documentada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ASR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| akshar-asr-sanskrit | Adaptador sobre base 1.7B | No disponible | No disponible | Apache-2.0 (en tags) | Hugging Face, 0 descargas |
| whisper-small | 244M | 30 s (ventana) | No evaluado en sanskrito en esta ficha | MIT | Hugging Face, amplia adopcion |
| MMS (Meta) | 300M-1B | No disponible | Soporte multilingue amplio, sanskrito no confirmado | CC-BY-NC (para algunos modelos) | Hugging Face |
| IndicWhisper | 244M-1.5B | 30 s (ventana) | Enfocado en idiomas indicos, sanskrito no confirmado | MIT | Hugging Face |

No se dispone de datos de rendimiento comparativo en sanskrito en la informacion proporcionada. La comparativa se limita a parametros y disponibilidad.

## Limitaciones y advertencias

- Metadatos incompletos: no hay informacion sobre licencia explicita en la ficha (solo tags), idiomas reales cubiertos, dataset de entrenamiento ni hiperparametros.
- Riesgo de alucinacion en transcripcion: los modelos ASR pueden generar texto plausible cuando el audio es ruidoso o de baja calidad; no hay evaluacion publicada de WER/CER en sanskrito.
- Cobertura idiomatica no verificada: aunque se declara sanskrito, no se especifica si cubre variantes vedicas, clasicas o modernas, ni escritura devanagari vs transliteracion.
- Licencia: Apache-2.0 en tags, pero el campo de licencia de la ficha aparece como no disponible; conviene verificar los terminos del modelo base Qwen3-ASR-1.7B antes de uso comercial.
- Dependencia del modelo base: el adaptador no es autonomo; requiere cargar Qwen/Qwen3-ASR-1.7B-hf y la libreria PEFT, con posibles incompatibilidades de version.
- Sin datos de produccion: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso o validacion externa.
- Posibles sesgos del corpus de entrenamiento no documentado, en particular en pronunciacion, vocabulario y calidad de audio.
- No se documenta soporte para audio largo, segmentacion, marcas de tiempo ni puntuacion.

## Enlaces

- Hugging Face: https://huggingface.co/readakshar/akshar-asr-sanskrit
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B-hf
- Libreria PEFT: https://huggingface.co/docs/peft
