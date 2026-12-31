# Suarify/kuih-tts-yvonneta-singlish-9mb-v0.2

## Resumen

kuih-tts-yvonneta-singlish-9mb-v0.2 es un modelo de sintesis de voz (text-to-speech) publicado por Suarify, con licencia Apache-2.0, que reproduce una voz femenina en singlish (ingles de Singapur, combinado con manglish) con capacidad de alternar entre ingles, malayo, mandarin y tamil a traves de code-switching. El modelo es extremadamente pequeno: 9,3 MB en formato ONNX cuantizado a int8, y esta disenado para ejecutarse en CPU sin GPU, lo que lo hace util para despliegues ligeros y locales.

El problema que resuelve es la sintesis de voz en Singapur y Malasia, regiones donde la convergencia entre ingles, malayo, mandarin y tamil dentro de una misma frase es habitual y donde los modelos TTS genericos producen transiciones artificiales. Yvonneta se construyo a partir del clonado de una voz de referencia sobre lineas en singlish, malayo, mandarin y tamil romanizado, y entrena un pequeno modelo estudiante sobre esos clips. La version v0.2 mejora la decodificacion de voz respecto a v0.1 en singlish y mantiene el mandarin, aunque empeora el tamil.

El modelo es relevante por su tamano (permite inferencia en dispositivos con recursos muy limitados) y por su enfoque especifico en code-switching multilingual real en lugar de voces separadas por idioma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo student TTS derivado de voice cloning; no se especifica la arquitectura interna) |
| Parametros totales | no disponible (tamano de fichero: 9,3 MB, ONNX int8) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica a TTS) |
| Tipos de cuantizacion | int8 (ONNX) |
| Idiomas soportados | ingles (singlish/manglish), malayo, mandarin, tamil (romanizado) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX |

Otros datos: frecuencia de muestreo de 24 kHz, mono. Dependencias declaradas: `onnxruntime`, `soundfile`, `numpy`, `misaki==0.9.4`, `jieba`, `pypinyin`.

## Arquitectura y entrenamiento

El modelo es un "small student model" entrenado sobre clips generados clonando una voz de referencia en frases en singlish, malayo, mandarin y tamil romanizado. No se detalla la arquitectura interna (tipo de red, componentes acusticos o vocoder) ni el numero de parametros, tokens o horas de audio utilizados. La cuantizacion a int8 y la exportacion a ONNX permiten la inferencia en CPU.

La version v0.2 supone un entrenamiento adicional del decodificador de voz respecto a v0.1: reduce los errores en singlish y mantiene el mandarin aproximadamente igual, mientras que el error del tamil aumenta de 0,29 a 0,33. El tamil se aprende desde texto romanizado y la escritura tamil se convierte a forma romanizada antes de la lectura, lo que provoca perdida de diferencias foneticas. No se indica si hubo etapas de RLHF o DPO, ni datos sobre composicion del dataset de entrenamiento (cantidad de horas, voces, acentos).

## Capacidades

- Sintesis de voz en singlish y manglish con alternancia de ingles, malayo, mandarin y tamil dentro de una misma emision.
- Voz femenina (Yvonneta) a 24 kHz en mono.
- Code-switching real en frases mixtas (ejemplos de la model card con "Can or not? Can lah, no problem." o "Meeting改到星期一下午三点，请大家update一下。").
- Ejecucion en CPU sin requerir GPU, gracias al modelo ONNX int8 de 9,3 MB.
- Soporte de texto en romanizacion para tamil y malayo; el mandarin usa `jieba` y `pypinyin` para segmentacion y fonetizacion.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni vision/audio de entrada.

## Casos de uso

- Atencion al cliente automatizada en Singapur y Malasia: el modelo genera respuestas habladas que mezclan ingles, malayo o mandarin de forma natural, adecuado porque el code-switching es su funcion principal y reduce la sensacion de voz robotica al cambiar de idioma.
- Anuncios y notificaciones en aplicaciones moviles: al ocupar solo 9,3 MB y correr en CPU, puede embeberse en apps para leer recordatorios o confirmaciones sin depender de servicios en la nube.
- Sistemas IVR telefornicos en entornos con recursos limitados: la inferencia en CPU permite integrar el TTS en servidores sin GPU o en dispositivos edge, generando prompts breves en varios idiomas.
- Contenido multimedia para creadores: sintetizar narraciones en singlish para videos, podcasts o redes sociales que requieran ese registro linguistico concreto.
- Accesibilidad: lectura de texto en voz para usuarios en Singapur y Malasia, incluyendo frases que mezclen los cuatro idiomas soportados.
- Prototipado rapido de asistentes de voz: el modelo permite validar experiencias conversacionales multilingues antes de invertir en un TTS comercial, gracias a su licencia Apache-2.0 y su tamano minimo.
- Locucion de anuncios publicos: la voz femenina y el soporte de mandarin y malayo permiten generar mensajes informativos con pronunciacion local; apto para reproduccion en altavoces o interfaces comunitarias.
- (Para tamil, se recomienda solo con revision de hablantes nativos, dado su mayor tasa de error.)

## Benchmarks y rendimiento

La model card publica metricas sobre 120 frases no usadas en entrenamiento: naturalidad estimada automaticamente con UTMOS22 (escala 1-5) y error de caracteres de ASR (mediana).

| Categoria | Frases | Naturalidad (UTMOS22) | Error de caracteres |
|---|---|---|---|
| Todas | 120 | 3,18 | 0,09 |
| Singlish | 60 | 3,29 | 0,07 |
| Mandarin | 18 | 3,27 | 0,15 |
| Tamil | 23 | 2,95 | 0,33 |

No se han publicado comparativas con otros modelos TTS en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB (ejecucion en CPU mediante ONNX int8; no requiere GPU).
- GPU recomendadas: ninguna imprescindible; puede ejecutarse en CPU. No se documenta rendimiento en GPU.
- Cabe en consumer GPU: si, aunque el modelo no necesita GPU; cabe en cualquier equipo por su tamano de 9,3 MB.
- Opciones de despliegue: `onnxruntime` con Python (ejemplo oficial con `synth.py`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (modelo TTS, no LLM).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de comparativas con modelos similares en la informacion disponible. La alternativa inmediata dentro de la misma familia es kuih-tts-yvonneta v0.1, de la que v0.2 se diferencia por menor error en singlish, mandarin similar y mayor error en tamil (0,29 a 0,33).

| Modelo | Idiomas | Tamano | Licencia | Rendimiento documentado |
|---|---|---|---|---|
| kuih-tts-yvonneta-singlish-9mb-v0.2 | en, ms, zh, ta | 9,3 MB ONNX int8 | Apache-2.0 | UTMOS22 3,18 / CER 0,09 (120 frases) |
| kuih-tts-yvonneta v0.1 | en, ms, zh, ta | no disponible | Apache-2.0 | CER tamil 0,29; resto no disponible |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El tamil es el idioma mas debil: no ha sido revisado por un hablante nativo y tiene un error de caracteres de 0,33 frente a 0,07 en singlish. El tamil se aprende desde texto romanizado, por lo que se pierden diferencias foneticas de la escritura tamil.
- Se pueden producir errores en jerga y nombres propios.
- Existe riesgo de alucinacion acustica o pronunciacion incorrecta en frases fuera del dominio de entrenamiento; no se documentan sesgos especificos.
- La version v0.2 empeora el tamil respecto a v0.1; el autor recomienda comparar ambas versiones para tamil.
- La licencia Apache-2.0 permite uso comercial, pero el autor declara "no warranty": el modelo y sus salidas se proporcionan AS IS, sin garantia de ningun tipo ni cobertura de responsabilidad.
- No se dispone de informacion sobre la arquitectura interna, lo que dificulta replicar el entrenamiento o evaluar el consumo de recursos en detalle.
- El modelo no incluye funcionalidades de tool calling, agentes ni vision; es exclusivamente TTS.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kuih-tts-yvonneta-singlish-9mb-v0.2
- Repositorio GitHub de suarify/kuih-tts: https://github.com/suarify/kuih-tts
- Muestras de audio: https://huggingface.co/Suarify/kuih-tts-yvonneta-singlish-9mb-v0.2/resolve/main/samples/ (ficheros 01.wav a 08.wav)
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
