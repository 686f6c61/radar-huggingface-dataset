# nuhmanpk/mozhi-tts-v1

## Resumen

Mozhi TTS v1 es un modelo de síntesis de voz (text-to-speech) en malabar (malayalam) desarrollado por el usuario nuhmanpk, obtenido mediante ajuste fino del modelo base hexgrad/Kokoro-82M. Su objetivo es ofrecer síntesis de voz expresiva y de calidad para malabar en dispositivos locales, incluyendo CPU, sin necesidad de conexión a internet ni de GPUs dedicadas.

El modelo está diseñado para ejecutarse en inferencia local y offline, con formatos de pesos ONNX y safetensors, lo que facilita su despliegue en aplicaciones de escritorio, móviles o servidores ligeros. Además del malabar nativo, las etiquetas indican soporte para manglish (malabar escrito con alfabeto latino), un caso de uso frecuente en redes sociales y mensajería en la región.

Su relevancia actual radica en cubrir un hueco de modelos TTS de código abierto para una lengua con más de 35 millones de hablantes y recursos limitados en herramientas de voz de calidad. La licencia CC-BY-SA 4.0 permite uso comercial con atribución y compartir-al-igual, y el acceso restringido (gated) exige aceptar las condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base es Kokoro-82M, arquitectura no detallada en la informacion proporcionada) |
| Parametros totales | no disponible (el recuento de parametros no esta verificado; el modelo base se denomina Kokoro-82M) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se ofrecen pesos en ONNX y safetensors) |
| Idiomas soportados | malabar (ml); manglish segun etiquetas |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | ONNX, safetensors |
| Tamano del repositorio | 2,3 GB |
| Modelo base | hexgrad/Kokoro-82M |
| Acceso | restringido (gated) |
| Libreria | transformers |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la documentacion proporcionada. Se sabe que deriva de hexgrad/Kokoro-82M mediante ajuste fino, y que el repositorio incluye pesos en safetensors (compatible con la libreria transformers) y en ONNX, lo que sugiere que se ha optimizado para inferencia en CPU y despliegue on-device.

En cuanto a los datos de entrenamiento, las etiquetas del repositorio referencian dos conjuntos: nuhmanpk/mozhi-malayalam-speech (dataset propio) y ai4bharat/Rasa (dataset de voz en idiomas indios). No se especifican el numero de horas de audio, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas concretas como decodificacion especulativa o atencion lineal.

## Capacidades

- Sintesis de voz (text-to-speech) en malabar a partir de texto.
- Soporte de manglish segun las etiquetas del repositorio (texto malabar transliterado al alfabeto latino).
- Inferencia offline y on-device, con enfasis en ejecucion en CPU y en tiempo real.
- Voz expresiva segun las etiquetas del modelo.
- No se documentan capacidades de clonacion de voz, control de emociones, tool calling, agentes ni vision.

## Casos de uso

- Lectura de noticias y articulos en malabar: el modelo convierte texto malabar en audio para aplicaciones de accesibilidad o consumo de contenido en movilidad, aprovechando su ejecucion offline en CPU.
- Asistentes de voz locales para aplicaciones moviles: al ejecutarse on-device sin conexion, permite integrar respuestas habladas en apps para usuarios malabarparlantes con conectividad limitada.
- Audiolibros y narracion de contenido educativo: sintetiza materiales de aprendizaje en malabar para escuelas o plataformas de e-learning, con la licencia CC-BY-SA 4.0 permitiendo uso comercial con atribucion.
- Accesibilidad para personas con discapacidad visual: lectura en voz alta de interfaces, mensajes y documentos en malabar en sistemas operativos o lectores de pantalla.
- Atencion al cliente automatizada en malabar: combinado con un sistema de dialogo, puede generar respuestas habladas en centros de atencion telefonicos o chatbots de voz para el mercado de Kerala.
- Traduccion y doblaje de contenido: generacion de pistas de voz en malabar para videos, tutoriales o anuncios, incluyendo texto en manglish para redes sociales.
- Sistemas de megafonia y avisos publicos: generacion de anuncios hablados en malabar para transporte, comercios o servicios publicos con despliegue en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al ofrecer pesos ONNX y estar orientado a CPU, es plausible que la inferencia pueda ejecutarse sin GPU, pero no se proporcionan cifras de memoria.
- GPU recomendadas: no disponible. El modelo esta disenado para ejecucion en CPU y on-device, por lo que no requiere GPU dedicada.
- Cabe en GPU de consumo: no disponible como dato explicito; el enfoque on-device y CPU sugiere que si, pero no hay confirmacion en la informacion.
- Opciones de despliegue: transformers (libreria declarada), runtime ONNX para ejecucion en CPU; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible, aunque las etiquetas indican soporte para tiempo real en CPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo base hexgrad/Kokoro-82M es el punto de partida del ajuste fino, pero no se ofrecen cifras comparativas de calidad, latencia ni cobertura de idiomas.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Acceso |
|---|---|---|---|---|---|
| mozhi-tts-v1 | no disponible | no disponible | malabar (ml) | cc-by-sa-4.0 | restringido |
| hexgrad/Kokoro-82M (base) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; al entrenarse con datasets de voz en malabar (mozhi-malayalam-speech y ai4bharat/Rasa), puede heredar sesgos de acento, genero o registro presentes en esas grabaciones.
- Riesgo de alucinacion: en TTS el riesgo se manifiesta como pronunciacion incorrecta, entonacion atipica o artefactos en texto fuera de dominio; no se aportan evaluaciones al respecto.
- Limitaciones de contexto o idioma: el soporte se limita a malabar y manglish; no se documenta cobertura de otros idiomas ni de variantes dialectales.
- Restricciones de licencia: CC-BY-SA 4.0 exige atribucion y compartir-al-igual; las obras derivadas deben publicarse bajo la misma licencia, lo que puede afectar a productos propietarios.
- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de la descarga.
- Caveats para produccion: no hay datos publicados de latencia, throughput, calidad MOS ni estabilidad en textos largos; conviene realizar evaluaciones propias antes de desplegar en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nuhmanpk/mozhi-tts-v1
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M
- Dataset propio: https://huggingface.co/datasets/nuhmanpk/mozhi-malayalam-speech
- Dataset ai4bharat/Rasa: https://huggingface.co/datasets/ai4bharat/Rasa
