# Phoonnx/vits-hf_community_mbarnig_lb_rhasspy_piper_tts_lb_LU-marylux-medium

## Resumen
El modelo `vits-hf_community_mbarnig_lb_rhasspy_piper_tts_lb_LU-marylux-medium` es un sistema de síntesis de voz (text-to-speech) basado en la arquitectura VITS, empaquetado por Phoonnx a partir del modelo original de mbarnig alojado en el repositorio `lb_rhasspy_piper_tts`. Su función es convertir texto en castellano de Luxemburgo (lb-LU) en audio inteligible, empleando fonemas espeak como entrada y generando formas de onda mediante un decoder neuronal.

El modelo está pensado para integrarse en el ecosistema phoonnx y OVOS (Open Voice OS), lo que permite su uso en asistentes de voz locales y aplicaciones de domótica o accesibilidad. Se distribuye en formato ONNX, lo que facilita su ejecución en CPU y su despliegue en entornos sin GPU dedicada.

La relevancia de esta ficha radica en que cubre un idioma de bajos recursos como el luxemburgués, para el que existen pocos sistemas TTS abiertos. El tamaño del repositorio (0,1 GB) y la licencia CC-BY-4.0 lo hacen adecuado para proyectos comunitarios y prototipos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference for Text-to-Speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no generativo de texto) |
| Tipos de cuantizacion | no disponible (pesos ONNX, presumiblemente FP32/FP16) |
| Idiomas soportados | lb-LU (luxemburgués) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento
VITS es una arquitectura de síntesis de voz de extremo a extremo que combina un encoder de texto, un prior variacional, un decoder basado en flujos normalizadores y un discriminador adversarial (HiFi-GAN) entrenado con pérdidas adversarias y de reconstrucción espectrograma. El modelo original de mbarnig se entrenó sobre datos del corpus Rhasspy Piper TTS para luxemburgués, con entrada de fonemas espeak-ng en alfabeto IPA.

No se dispone de información sobre el número de horas de audio, composición del dataset, ni si se aplicaron técnicas de RLHF o fine-tuning específico. La innovación principal del empaquetado de Phoonnx es la conversión a ONNX y la integración con la librería `scriptconv` para normalización y fonemización, lo que permite inferencia en CPU y en navegador mediante `phoonnx.js`.

## Capacidades
- Síntesis de voz a partir de texto en luxemburgués (lb-LU), con salida en formato WAV.
- Fonemización mediante espeak-ng (o espyak como alternativa), con entrada en alfabeto IPA.
- Integración con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecución en Python (phoonnx) y en navegador (phoonnx.js).
- No soporta tool calling, function calling, agentes ni razonamiento multi-step (no es un modelo de lenguaje).
- No dispone de modo thinking, visión ni audio de entrada.
- Capacidad multilingüe limitada al luxemburgués; no se declaran otros idiomas.

## Casos de uso
- Asistentes de voz locales en luxemburgués: el modelo puede integrarse en OVOS para responder consultas del hogar (clima, temporizadores, noticias) con síntesis en tiempo real en CPU, gracias a su formato ONNX y tamaño reducido.
- Accesibilidad para personas con discapacidad visual: lectura de textos en luxemburgués en aplicaciones de escritorio o móvil mediante la API de phoonnx, sin necesidad de conexión a la nube.
- Domótica y altavoces inteligentes: el plugin de OVOS permite seleccionar la voz `piper_community/mbarnig/lb-LU_marylux` en `mycroft.conf` para anuncios y confirmaciones por voz.
- Aplicaciones educativas de aprendizaje de luxemburgués: generación de audio para ejercicios de pronunciación y dictado, usando la fonemización espeak para controlar la entrada.
- Prototipos de investigación en TTS de bajos recursos: servir como baseline para fine-tuning o comparación con otros modelos VITS en lb-LU.
- Demos web interactivas: mediante `phoonnx.js`, se puede ejecutar el modelo en el navegador (demo en tigregotico.pt/demo) para probar la síntesis sin backend.
- Generación de audiolibros o contenido pregrabado en luxemburgués: síntesis por lotes de textos largos con salida WAV, adecuada para proyectos comunitarios con licencia CC-BY-4.0.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no aplica; el modelo se ejecuta en CPU con ONNX Runtime. El tamaño del repositorio (0,1 GB) sugiere un consumo de memoria RAM inferior a 1 GB.
- GPU recomendadas: no necesarias; opcionalmente cualquier GPU compatible con ONNX Runtime (CUDA, DirectML) para acelerar la inferencia.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1 GB de memoria, aunque no es necesario.
- Opciones de despliegue: phoonnx (Python), OVOS con `ovos-tts-plugin-phoonnx`, phoonnx.js (navegador), ONNX Runtime directamente.
- Latencia y throughput: no disponibles; en CPU se espera síntesis en tiempo real o cercano a tiempo real para frases cortas, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| vits-hf_community_mbarnig_lb_rhasspy_piper_tts_lb_LU-marylux-medium | VITS | lb-LU | no aplica | CC-BY-4.0 | ONNX | Hugging Face (Phoonnx) |
| mbarnig/lb_rhasspy_piper_tts (original) | VITS | lb-LU | no aplica | CC-BY-4.0 | Piper (ONNX) | Hugging Face |
| Piper TTS voces en otros idiomas (p. ej. es_ES) | VITS | varios | no aplica | MIT/CC-BY | ONNX | Hugging Face / Rhasspy |

No se dispone de datos de rendimiento comparativo (MOS, latencia) en la información proporcionada.

## Limitaciones y advertencias
- El modelo solo soporta luxemburgués (lb-LU); no es multilingüe.
- La fonemización depende de espeak-ng; si se usa espyak, algunos fonemas difieren y pueden producir palabras mal pronunciadas.
- Riesgo de alucinación no aplica (no es un modelo de lenguaje), pero puede generar pronunciaciones incorrectas en palabras fuera del vocabulario de entrenamiento.
- No se han documentado sesgos específicos, pero al ser un modelo entrenado con un corpus limitado, puede reflejar sesgos de los hablantes del dataset original.
- Licencia CC-BY-4.0 permite uso comercial con atribución; es necesario citar al autor original (mbarnig) y a Phoonnx.
- El modelo está empaquetado para phoonnx; su uso fuera de ese ecosistema requiere convertir o cargar el ONNX manualmente.
- No hay información sobre el número de parámetros ni sobre la calidad subjetiva (MOS) del audio generado.

## Enlaces
- [Hugging Face: Phoonnx/vits-hf_community_mbarnig_lb_rhasspy_piper_tts_lb_LU-marylux-medium](https://huggingface.co/Phoonnx/vits-hf_community_mbarnig_lb_rhasspy_piper_tts_lb_LU-marylux-medium)
- [Modelo original: mbarnig/lb_rhasspy_piper_tts/lb/lb_LU/marylux/medium](https://huggingface.co/mbarnig/lb_rhasspy_piper_tts/tree/main/lb/lb_LU/marylux/medium)
- [Repositorio phoonnx](https://github.com/TigreGotico/phoonnx)
- [Repositorio scriptconv](https://github.com/TigreGotico/scriptconv)
- [Repositorio phoonnx.js](https://github.com/TigreGotico/phoonnx.js)
- [Demo en vivo](https://tigregotico.pt/demo)
- [Colección VITS de Phoonnx](https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65)
