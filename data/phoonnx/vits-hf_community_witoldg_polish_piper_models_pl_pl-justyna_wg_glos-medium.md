# Phoonnx/vits-hf_community_WitoldG_polish_piper_models_pl_PL-justyna_wg_glos-medium

## Resumen

El modelo `vits-hf_community_WitoldG_polish_piper_models_pl_PL-justyna_wg_glos-medium` es un sistema de síntesis de voz (text-to-speech) en polaco, basado en la arquitectura VITS y empaquetado en formato ONNX por el proyecto Phoonnx. El modelo original fue desarrollado por WitoldG dentro del repositorio `WitoldG/polish_piper_models`, y esta versión lo adapta para su uso con la librería phoonnx, una implementación en Python y OVOS de inferencia TTS. El identificador interno de la voz es `piper_community/WitoldG/pl-PL_justyna`.

La relevancia de este modelo radica en su naturaleza ligera y su licencia MIT, que permite integrarlo en aplicaciones de producción sin restricciones comerciales. El repositorio ocupa apenas 0,1 GB, lo que sugiere un modelo compacto, adecuado para despliegue en dispositivos con recursos limitados. La entrada de texto se realiza mediante fonemas espeak en alfabeto IPA, lo que requiere la instalación de espeak-ng o del puerto espyak incluido en phoonnx.

Se trata de un modelo especializado en una única voz (justyna) y un único idioma (pl-PL), por lo que su utilidad está acotada a la síntesis de voz en polaco. No se dispone de información sobre el número de parámetros, la longitud de contexto ni los datos de entrenamiento en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | polaco (pl-PL) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Tamano del repositorio | 0,1 GB |
| Entrada de texto | fonemas espeak, alfabeto IPA |
| Pipeline | text-to-speech |
| Libreria | phoonnx |

## Arquitectura y entrenamiento

La arquitectura es VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech), un modelo generativo condicional que combina un codificador de texto, un prior variacional, un decodificador basado en normalizing flows y un discriminador adversarial entrenado de forma conjunta. VITS es conocida por producir audio de alta calidad de forma end-to-end sin necesidad de un vocoder externo, y por su eficiencia en inferencia, lo que explica el reducido tamano del repositorio (0,1 GB).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. El modelo proviene del repositorio `WitoldG/polish_piper_models`, orientado a voces polacas para el ecosistema Piper, y ha sido reempaquetado para phoonnx con el identificador de voz `piper_community/WitoldG/pl-PL_justyna`. La entrada de texto se realiza mediante fonemas espeak en alfabeto IPA, procesados por el fonemizador `EspeakPhonemizer` de `scriptconv_copyleft.phonemizers.mul`.

## Capacidades

- Síntesis de voz (text-to-speech) en polaco (pl-PL) a partir de texto escrito.
- Generación de audio en formato WAV mediante la API `synthesize_wav` de phoonnx.
- Fonemización de entrada mediante espeak-ng o el puerto espyak incluido en phoonnx.
- Integración con el ecosistema OVOS a través del plugin `ovos-tts-plugin-phoonnx`.
- Ejecución en navegador mediante phoonnx.js, con entrada espeak o unicode.
- Voz única predefinida (justyna), sin soporte multi-voz en esta versión.
- No soporta tool calling, agentes, razonamiento multi-paso ni visión; es exclusivamente TTS.

## Casos de uso

- Asistentes de voz en polaco: el modelo puede integrarse en sistemas de asistencia por voz como OVOS para leer respuestas en polaco con una voz natural, gracias a su reducido tamano y a la integración nativa con el plugin `ovos-tts-plugin-phoonnx`.
- Lectura de contenido web o documentos: se puede usar para convertir artículos, noticias o documentos en audio para aplicaciones de accesibilidad o consumo pasivo, invocando `synthesize_wav` sobre cada fragmento de texto.
- Sistemas de navegación o anuncios por voz: adecuado para generar avisos hablados en polaco en dispositivos empotrados, dado que el modelo ONNX es ligero (0,1 GB) y puede ejecutarse en hardware modesto.
- Audiolibros y podcasts automatizados: permite generar narraciones en polaco a partir de texto plano, con la limitación de una única voz y sin control de prosodia avanzado.
- Integración en aplicaciones de aprendizaje de idiomas: útil para producir ejemplos de pronunciación en polaco a partir de texto, aunque la calidad depende de la fonemización espeak.
- Despliegue en navegador: mediante phoonnx.js se puede ofrecer síntesis de voz en polaco del lado del cliente sin backend, útil para demos o aplicaciones web ligeras.
- Pruebas de integración en pipelines de CI/CD: el modelo puede emplearse para generar audio de referencia en tests automatizados de sistemas TTS, gracias a su licencia MIT y su formato ONNX portable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,1 GB, lo que sugiere un modelo muy ligero que probablemente cabe en CPU y en GPUs de gama baja, pero no se confirman cifras.
- GPU recomendadas: no disponible; por el tamano del modelo, es plausible que funcione en GPUs consumer como RTX 3060 o inferiores, pero no hay datos oficiales.
- Cabe en consumer GPU: probablemente sí, dado el tamano de 0,1 GB, aunque no se dispone de confirmación.
- Opciones de despliegue: phoonnx (Python y OVOS), phoonnx.js (navegador), plugin `ovos-tts-plugin-phoonnx`; requiere espeak-ng o espyak para la fonemización.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Formato | Tamano repo |
|---|---|---|---|---|---|
| vits-hf_community_WitoldG_polish_piper_models_pl_PL-justyna_wg_glos-medium | VITS | pl-PL | MIT | ONNX | 0,1 GB |
| Otras voces de WitoldG/polish_piper_models | VITS | pl-PL | no disponible | no disponible | no disponible |
| Modelos VITS de la coleccion Phoonnx | VITS | varios | no disponible | ONNX | no disponible |

No se dispone de datos de rendimiento (MOS, latencia) para establecer una comparación cuantitativa con alternativas. La comparación se limita a aspectos estructurales y de licencia.

## Limitaciones y advertencias

- Modelo mono-idioma (polaco) y mono-voz (justyna); no soporta otros idiomas ni cambio de hablante.
- La calidad de la síntesis depende de la fonemización espeak; el uso de espyak en lugar de espeak-ng puede provocar pronunciaciones incorrectas en algunas palabras, según advierte la model card.
- Requiere la instalación de espeak-ng o del extra `phoonnx[espeak]`; sin ello, el modelo no puede procesar texto.
- No se dispone de información sobre sesgos, riesgo de alucinación (en TTS, artefactos o pronunciaciones erróneas) ni datos de entrenamiento que permitan evaluar su robustez.
- Licencia MIT, lo que permite uso comercial sin restricciones adicionales, aunque la model card remite a los términos del release upstream.
- El modelo está empaquetado para phoonnx; su uso fuera de esa librería requeriría adaptar la entrada de fonemas y el formato ONNX.
- No se dispone de información sobre latencia, throughput ni calidad subjetiva (MOS), lo que limita la evaluación para producción.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-hf_community_WitoldG_polish_piper_models_pl_PL-justyna_wg_glos-medium
- Repositorio upstream: https://huggingface.co/WitoldG/polish_piper_models
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
- phoonnx (GitHub): https://github.com/TigreGotico/phoonnx
- scriptconv (GitHub): https://github.com/TigreGotico/scriptconv
- phoonnx.js (GitHub): https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
