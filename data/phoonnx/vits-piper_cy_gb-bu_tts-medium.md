# Phoonnx/vits-piper_cy_GB-bu_tts-medium

## Resumen

vits-piper_cy_GB-bu_tts-medium es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, entrenado para el gales septentrional (cy-GB). El modelo original fue desarrollado por Rhasspy como parte del proyecto Piper y esta empaquetado por Phoonnx para su uso con la libreria ONNX homonima, que permite ejecutar la inferencia en Python y en el ecosistema OVOS.

El modelo resuelve la conversion de texto a audio en gales, un idioma con recursos limitados en sintesis de voz. Su relevancia actual radica en que ofrece una voz neural de tamano medio (repo de 0,1 GB) bajo licencia MIT, lo que facilita su integracion en asistentes de voz, sistemas de accesibilidad y aplicaciones de lectura en entornos de bajos recursos.

La entrada de texto se realiza mediante fonemas espeak en alfabeto IPA, lo que exige instalar espeak-ng o el extra `phoonnx[espeak]`. El modelo se distribuye en formato ONNX y no dispone de datos publicos sobre numero de parametros, contexto ni benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | gales septentrional (cy-GB) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Tamano del repositorio | 0,1 GB |
| Entrada de texto | fonemas espeak en alfabeto IPA |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura VITS, un modelo generativo de sintesis de voz que combina un codificador de texto, un prior variacional y un decodificador basado en flujos normalizadores y un discriminador adversarial para generar audio de forma end-to-end. Esta arquitectura permite sintesis de alta calidad sin necesidad de un vocoder externo.

El modelo original procede de Rhasspy, dentro del repositorio piper-voices, en la ruta `cy/cy_GB/bu_tts/medium`. No se dispone de informacion sobre el numero de horas de audio de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO (no aplicables habitualmente en TTS). Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Sintesis de voz a partir de texto en gales septentrional (cy-GB).
- Generacion de audio en formato WAV mediante la API `synthesize_wav`.
- Conversion de texto a fonemas espeak en alfabeto IPA mediante la libreria scriptconv.
- Integracion con el ecosistema OVOS a traves del plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion en navegador mediante phoonnx.js con entrada espeak o unicode.
- No soporta tool calling, agentes, vision, audio de entrada ni modo de razonamiento.
- Capacidad multilingue limitada exclusivamente al gales; no se documentan otros idiomas.

## Casos de uso

- Asistentes de voz en gales: el modelo puede integrarse en OVOS configurando el plugin `ovos-tts-plugin-phoonnx` con la voz `piper/cy_GB-bu_tts-medium`, permitiendo respuestas habladas en gales septentrional en dispositivos domoticos.
- Accesibilidad y lectura de pantalla: aplicaciones que necesiten leer texto en gales para usuarios con discapacidad visual pueden invocar `synthesize_wav` sobre el texto normalizado y reproducir el WAV resultante.
- Aplicaciones educativas de aprendizaje de idiomas: generacion de pronunciaciones de referencia en gales para ejercicios de escucha y repeticion, con calidad de voz media y bajo coste computacional.
- Sistemas de anuncios publicos o transporte: sintesis de mensajes dinamicos en gales para paneles informativos, aprovechando el reducido tamano del modelo (0,1 GB) para despliegue en dispositivos embebidos.
- Integracion web mediante phoonnx.js: demostraciones y aplicaciones en navegador que requieran TTS en gales sin backend, usando la demo en tigregotico.pt/demo como referencia.
- Prototipado de pipelines TTS: investigadores que necesiten una voz galesa de referencia para comparar con otros sistemas pueden usar este modelo como linea base por su licencia MIT y su formato ONNX estandar.
- Generacion de contenido audiovisual localizado: doblaje o narracion de material en gales para podcasts, audiolibros o videos, siempre que se acepte la calidad de una voz de tamano medio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamano del repositorio (0,1 GB) se espera un consumo bajo, aunque no se documenta una cifra concreta.
- GPU recomendadas: no disponible; el modelo esta pensado para ejecucion en CPU mediante ONNX Runtime.
- Cabe en GPU consumer: previsiblemente si, dado el reducido tamano, aunque no se confirma en la documentacion.
- Opciones de despliegue: phoonnx (Python y OVOS), phoonnx.js (navegador), ONNX Runtime.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| vits-piper_cy_GB-bu_tts-medium | VITS | cy-GB | MIT | ONNX | Hugging Face (Phoonnx) |
| Otras voces Piper en piper-voices | VITS | multiples | MIT (segun upstream) | ONNX | Hugging Face (Rhasspy) |
| Modelos TTS multilingues genericos | no disponible | varios | variable | variable | no disponible |

No se dispone de datos de rendimiento comparativo (MOS, latencia, WER) en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- El modelo solo soporta gales septentrional (cy-GB); no es util para otros idiomas o variantes dialectales.
- La entrada debe ser texto fonemizado con espeak-ng; sin esta dependencia el modelo no funciona correctamente.
- El uso de espyak en lugar de espeak-ng puede provocar pronunciaciones incorrectas en algunas palabras, segun advierte la model card.
- No se documentan sesgos especificos, pero al ser una voz entrenada con un corpus limitado puede presentar sesgos de pronunciacion o prosodia en vocabulario poco frecuente.
- Riesgo de alucinacion acustica: como todo modelo generativo de audio, puede producir artefactos o pronunciaciones erroneas en entradas atipicas.
- La licencia MIT permite uso comercial, pero se recomienda verificar la licencia del modelo upstream en rhasspy/piper-voices.
- No se especifican limitaciones de longitud de texto; textos muy largos pueden requerir fragmentacion manual.
- No hay datos publicos de calidad subjetiva (MOS) ni de rendimiento en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-piper_cy_GB-bu_tts-medium
- Modelo upstream (Rhasspy): https://huggingface.co/rhasspy/piper-voices/tree/main/cy/cy_GB/bu_tts/medium
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
