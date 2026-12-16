# Phoonnx/pipertts_pt-PT_voice4

## Resumen

Phoonnx/pipertts_pt-PT_voice4 es un modelo de sintesis de voz (text-to-speech) en formato ONNX, publicado por el usuario Phoonnx y orientado al portugues de Portugal (pt-PT). Forma parte del ecosistema Piper, un conjunto de voces neuronales ligeras disenadas para inferencia local y en tiempo real sobre CPU, lo que lo hace adecuado para integrarse en aplicaciones de escritorio, sistemas embebidos o servicios con recursos limitados.

El modelo se ha entrenado sobre un dataset sintetico propio (`Phoonnx/tuga-tts-train-synthetic-voice4`), lo que sugiere una voz generada o clonada de forma sintetica en lugar de grabada con un hablante humano. El repositorio ocupa aproximadamente 0,1 GB, un tamano coherente con los checkpoints ONNX de Piper, que suelen rondar decenas de megabytes.

Es relevante porque cubre una voz concreta de portugues europeo dentro de una familia de modelos abiertos y ligeros, aunque su licencia CC BY-NC 4.0 restringe el uso comercial. La informacion publica disponible es muy escasa: la model card no incluye arquitectura, parametros, contexto ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo ONNX de text-to-speech, familia Piper) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en ONNX; el repositorio ocupa ~0,1 GB) |
| Idiomas soportados | Portugues (pt), variante pt-PT segun el identificador |
| Licencia | CC BY-NC 4.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna en la model card. Por la nomenclatura (`pipertts`) y el formato ONNX, el modelo pertenece a la familia Piper de sintesis neuronal de voz, que habitualmente combina un modelo acustico basado en VITS o variantes similares con un vocoder neuronal, exportado a ONNX para inferencia rapida en CPU. No obstante, estos detalles no estan confirmados en la informacion disponible.

El unico dato de entrenamiento es el dataset referenciado, `Phoonnx/tuga-tts-train-synthetic-voice4`, de naturaleza sintetica segun su nombre. No se indica numero de horas de audio, numero de pasos de entrenamiento, composicion del dataset ni si se aplicaron tecnicas de ajuste como RLHF o DPO (poco habituales en TTS). Tampoco se documentan innovaciones tecnicas especificas.

## Capacidades

- Sintesis de voz (text-to-speech) en portugues de Portugal (pt-PT).
- Generacion de audio a partir de texto, con una voz concreta identificada como `voice4`.
- Inferencia en formato ONNX, pensada para ejecucion local y en CPU.
- No se documenta soporte de control de prosodia, emocion, velocidad o hablante multiple.
- No se documenta soporte de tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso, ya que no es un modelo de lenguaje generativo.
- Capacidades multilingues: no disponibles; el modelo declara unicamente portugues.

## Casos de uso

- Lectura de articulos o noticias en voz alta: el modelo puede convertir texto en audio en portugues europeo para aplicaciones de accesibilidad o lectores de pantalla, con inferencia local en CPU gracias al formato ONNX.
- Asistentes de voz para aplicaciones de escritorio: integracion en clientes ligeros que necesiten respuestas habladas en pt-PT sin depender de servicios en la nube.
- Sistemas de navegacion o avisos por voz: generacion de mensajes cortos y predecibles en portugues de Portugal para dispositivos con recursos limitados.
- Prototipado de interfaces conversacionales: generacion rapida de audio de prueba para validar flujos de voz antes de contratar voces comerciales.
- Contenido educativo o audiovisual no comercial: narracion de materiales didacticos o videos divulgativos, siempre que se respete la restriccion de uso no comercial de la licencia.
- Pruebas de integracion de Piper en pipelines propios: validacion de la cadena texto a fonemas a audio en entornos de desarrollo antes de desplegar otras voces.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al tratarse de un modelo ONNX de unos 0,1 GB en repositorio, es previsible que funcione en CPU sin GPU dedicada, aunque no se confirma.
- GPU recomendadas: no disponibles; no se requiere GPU para la familia Piper en la mayoria de configuraciones.
- Compatibilidad con GPU de consumo: previsiblemente si, dado el tamano reducido, aunque no hay datos oficiales.
- Opciones de despliegue: Piper (runtime oficial basado en ONNX Runtime), ONNX Runtime directamente y wrappers comunitarios de Piper; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos TTS.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phoonnx/pipertts_pt-PT_voice4 | TTS neuronal (Piper) | pt-PT | ONNX | CC BY-NC 4.0 | Hugging Face |
| Voces Piper oficiales para portugues | TTS neuronal (Piper) | pt / pt-BR | ONNX | MIT (segun el proyecto Piper) | Repositorio Piper / Hugging Face |
| Modelos TTS multilingues tipo XTTS o MMS-TTS | TTS neuronal | Multiples | PyTorch / ONNX en algunos casos | Variable (a menudo no comercial) | Hugging Face |

La comparativa detallada con metricas de calidad (MOS, intelligibilidad) no esta disponible porque no se han publicado evaluaciones para este modelo.

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: prohibido el uso comercial sin autorizacion expresa del titular.
- El dataset de entrenamiento es sintetico, lo que puede introducir artefactos o una calidad de voz inferior a la de voces grabadas con hablantes reales.
- No hay informacion sobre sesgos, cobertura de acentos, genero o edad de la voz.
- No se documentan limitaciones de longitud de texto; en Piper suele ser necesario trocear entradas largas, pero no se confirma para este modelo.
- Cobertura limitada al portugues de Portugal; no se garantiza un comportamiento correcto con portugues de Brasil u otros idiomas.
- Ausencia total de benchmarks y de documentacion tecnica: el riesgo de comportamiento inesperado en produccion es alto sin evaluacion propia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un modelo poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/pipertts_pt-PT_voice4
- Dataset de entrenamiento: https://huggingface.co/datasets/Phoonnx/tuga-tts-train-synthetic-voice4
- Proyecto Piper (runtime ONNX para TTS): https://github.com/rhasspy/piper
