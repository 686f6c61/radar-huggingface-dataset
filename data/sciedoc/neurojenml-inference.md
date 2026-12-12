# sciedoc/neurojenml-inference

## Resumen

neurojenml-inference es un modelo multimodal de tipo image-text-to-text obtenido al fusionar (merge) el adaptador LoRA `sciedoc/neurojenml` sobre el modelo base `google/medgemma-4b-it`, desarrollado por el usuario sciedoc. El resultado es un checkpoint de 4.300.079.472 parametros (~4,3 B) que hereda la arquitectura Gemma 3 de Google y el ajuste medico de MedGemma, orientado a tareas de conversacion clinica y, segun las etiquetas del autor, a la enfermedad de Alzheimer y la demencia sistemica (systemic AD).

El modelo se distribuye en formato safetensors bajo la libreria transformers y esta preparado para inferencia directa mediante text-generation-inference y el enrutador de Hugging Face. Su relevancia es limitada y muy especializada: se trata de un ajuste fino de nicho con 2.540 ejemplos de entrenamiento y una perdida final de 0,5020, no de un modelo de proposito general.

La informacion publicada es escasa: no se declaran licencia, idiomas soportados ni resultados de benchmarks, y el repositorio ocupa 77,4 GB, un tamano desproporcionado respecto a los 4,3 B de parametros, lo que sugiere la presencia de multiples checkpoints o artefactos adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 3, image-text-to-text) |
| Parametros totales | 4.300.079.472 (~4,3 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el autor menciona conversion local a GGUF para Ollama) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (convertible a GGUF) |

## Arquitectura y entrenamiento

El modelo parte de `google/medgemma-4b-it`, un ajuste medico de Gemma 3 con capacidad de procesar imagen y texto, y sobre el se ha fusionado el adaptador LoRA `sciedoc/neurojenml`. La fusion de pesos produce un checkpoint unico equivalente al modelo base con el ajuste incorporado, de modo que no requiere cargar el adaptador por separado en tiempo de inferencia. La arquitectura subyacente es un transformer decoder-only con torre de vision, aunque el autor no detalla configuracion de capas, dimensiones ni atencion.

Los datos de entrenamiento del adaptador son muy reducidos: 2.540 ejemplos y una perdida de entrenamiento de 0,5020. No se especifica el numero de tokens, la composicion del dataset, si hubo RLHF o DPO, ni la estrategia de ajuste (rango del LoRA, epochs, learning rate). Tampoco se documenta ninguna innovacion tecnica adicional mas alla del propio merge.

## Capacidades

- Generacion de texto conversacional multi-turno en el ambito clinico, heredada de MedGemma.
- Procesamiento de imagen y texto (pipeline image-text-to-text), lo que permite entrada de imagenes medicas junto con texto.
- Razonamiento medico especializado segun el ajuste del modelo base.
- Enfoque declarado en enfermedad de Alzheimer y demencia sistemica mediante el adaptador neurojenml.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, vision adicional o audio: no disponible salvo la entrada de imagen implicita en el pipeline.

## Casos de uso

- Asistencia conversacional en demencia: el modelo puede mantener dialogos de apoyo con pacientes o cuidadores en el ambito de Alzheimer, aprovechando el ajuste especifico del adaptador sobre MedGemma.
- Triaje clinico preliminar: dado su entrenamiento medico, puede generar respuestas orientativas a partir de descripciones textuales de sintomas, siempre como apoyo y no como sustituto del criterio facultativo.
- Analisis de imagenes medicas acompanadas de texto: al ser image-text-to-text, permite describir o contextualizar estudios de imagen junto con la consulta del profesional.
- Investigacion en neurociencia computacional: sirve como punto de partida para experimentos de ajuste fino adicional sobre datos de Alzheimer, dado su bajo numero de parametros.
- Despliegue local ligero: sus 4,3 B permiten ejecucion en hardware de consumo tras conversion a GGUF y cuantizacion, util para prototipos sin infraestructura cloud.
- Generacion de material divulgativo sobre demencia: puede redactar explicaciones para pacientes y familiares a partir de notas clinicas, con supervision humana.
- Integracion en pipelines de TGI: al estar preparado para text-generation-inference y el enrutador de Hugging Face, puede servirse como endpoint en aplicaciones de demostracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en precision completa (fp16/bf16) unos 8,6 GB solo para pesos, mas overhead de activaciones y cache KV; en cuantizacion de 8 bits aproximadamente 4,5-5 GB, y en 4 bits alrededor de 2,5-3 GB.
- GPU recomendadas: A100 o H100 para servicio de produccion con TGI; RTX 4090 o RTX 3090 para inferencia comoda en fp16.
- GPU de consumo: cabe en tarjetas con 8 GB o mas en cuantizacion de 4-8 bits (RTX 3060 Ti, RTX 4060, RTX 3070); en fp16 requiere al menos 12 GB.
- Opciones de despliegue: transformers, text-generation-inference (soportado de forma nativa segun los tags), llama.cpp u Ollama tras conversion a GGUF, y el enrutador de Hugging Face.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| neurojenml-inference | ~4,3 B | no disponible | no disponible | Hugging Face, 12 descargas |
| google/medgemma-4b-it | ~4 B | no disponible | no disponible | Hugging Face (modelo base) |
| Gemma 3 4B (Google) | ~4 B | no disponible | no disponible | Hugging Face |
| Modelos medicos abiertos de ~4 B (p. ej. variantes de Meditron o BioMistral) | 3-7 B | no disponible | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Dataset de entrenamiento muy pequeno (2.540 ejemplos), lo que incrementa el riesgo de sobreajuste y de respuestas poco generalizables.
- Riesgo elevado de alucinacion en contexto clinico; el modelo no debe usarse como herramienta diagnostica sin validacion profesional.
- Sesgos desconocidos: no se documenta la composicion del dataset ni la procedencia de los datos, por lo que no pueden evaluarse sesgos demograficos o clinicos.
- Licencia no declarada: no puede confirmarse el uso comercial ni las restricciones de redistribucion; conviene verificar la licencia del modelo base MedGemma antes de cualquier despliegue.
- Idiomas soportados no especificados; no hay garantia de calidad fuera del ingles.
- Longitud de contexto no documentada, lo que dificulta planificar conversaciones largas o documentos extensos.
- El repositorio ocupa 77,4 GB para 4,3 B de parametros, lo que sugiere artefactos redundantes; conviene revisar los archivos antes de descargar.
- Modelo de nicho con muy baja adopcion (12 descargas, 0 likes) y sin validacion externa conocida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sciedoc/neurojenml-inference
- Adaptador LoRA: https://huggingface.co/sciedoc/neurojenml
- Modelo base: https://huggingface.co/google/medgemma-4b-it
