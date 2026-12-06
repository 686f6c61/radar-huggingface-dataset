# Phoonnx/vits-hf_community_mbarnig_lb_rhasspy_piper_tts_lb_LU-femaleLOD-medium

## Resumen

El modelo `vits-hf_community_mbarnig_lb_rhasspy_piper_tts_lb_LU-femaleLOD-medium` es un modelo de síntesis de voz (text-to-speech) de arquitectura VITS, empaquetado por Phoonnx para su librería ONNX homónima. El modelo original fue entrenado por mbarnig dentro del proyecto Rhasspy Piper TTS y corresponde a una voz femenina en luxemburgués (lb-LU) con calidad "medium". Phoonnx se limita a convertir y distribuir los pesos en formato ONNX para su uso con su stack de inferencia.

El modelo resuelve el problema de la síntesis de voz en luxemburgués, un idioma con recursos limitados en el ecosistema TTS. Al estar empaquetado para phoonnx, se integra tanto en aplicaciones Python como en el asistente de voz OVOS mediante el plugin `ovos-tts-plugin-phoonnx`. Su relevancia actual radica en que cubre una lengua minoritaria europea con un modelo ligero (0,1 GB de repositorio) y licencia permisiva CC-BY-4.0.

La entrada de texto no es texto plano directo, sino fonemas espeak en alfabeto IPA generados por espeak-ng o por el port espyak incluido en phoonnx. Esto condiciona tanto el pipeline de uso como la calidad de pronunciación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, no generativo de texto) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | lb-LU (luxemburgues) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak en alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Libreria de inferencia | phoonnx (Python y OVOS) |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz end-to-end que combina un encoder de texto condicionado por un prior variacional, un decoder generativo basado en flujos normalizadores y un discriminador adversarial entrenado con pérdidas de reconstrucción. El resultado es un modelo que genera waveforms directamente a partir de fonemas sin necesidad de un vocoder separado, con una calidad percibida alta para su tamaño. La variante "medium" del nombre indica un compromiso entre calidad y velocidad dentro de la familia Piper.

No se dispone de información sobre el número de tokens, la composición del dataset de entrenamiento ni si se aplicaron técnicas de RLHF o fine-tuning adicional. El modelo original forma parte del proyecto Rhasspy Piper TTS de mbarnig, que entrena voces para múltiples idiomas con espeak-ng como front-end fonético. Phoonnx ha realizado únicamente el empaquetado a ONNX y la integración con su pipeline de normalización de texto mediante `scriptconv`.

## Capacidades

- Síntesis de voz a partir de texto en luxemburgués (lb-LU), previa fonemización con espeak-ng.
- Generación de audio WAV mediante `voice.synthesize_wav(text, wav_file)` en Python.
- Integración en OVOS como plugin TTS (`ovos-tts-plugin-phoonnx`) configurable mediante `mycroft.conf`.
- Ejecución en navegador a través de phoonnx.js (con entrada espeak o unicode).
- Voz femenina identificada como `piper_community/mbarnig/lb-LU_femaleLOD`.
- No soporta tool calling, agentes, razonamiento multi-paso ni visión: es exclusivamente un modelo TTS.
- No se documentan capacidades multilingües más allá del luxemburgués.

## Casos de uso

- Asistentes de voz en luxemburgués: integración directa en OVOS mediante el plugin `ovos-tts-plugin-phoonnx`, configurando la voz `piper_community/mbarnig/lb-LU_femaleLOD` en `mycroft.conf` para dar respuesta hablada a comandos del usuario.
- Lectura de contenido en luxemburgués: convertir artículos, noticias o documentación a audio WAV para consumo pasivo o accesibilidad, usando el pipeline Python de phoonnx con normalización de texto mediante `scriptconv`.
- Locuciones para aplicaciones web: desplegar phoonnx.js en el navegador para generar audio en cliente sin depender de un servidor, útil en webs de servicios públicos de Luxemburgo.
- Sistemas de información al ciudadano: kioscos o puntos de atención que necesiten respuestas habladas en luxemburgués con un modelo ligero (0,1 GB) desplegable en hardware modesto.
- Prototipado de interfaces conversacionales: al ser un modelo pequeño y de licencia CC-BY-4.0, sirve para validar flujos de voz en luxemburgués antes de invertir en modelos comerciales de mayor calidad.
- Investigación en TTS para lenguas minoritarias: como referencia reproducible para comparar calidad de síntesis en lb-LU frente a otros sistemas, dado que el modelo original y el empaquetado están públicamente disponibles.
- Generación de audiolibros o material didáctico: síntesis por lotes de textos largos en luxemburgués, troceando el texto y fonemizando cada fragmento con espeak-ng antes de la inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del repositorio (0,1 GB) se espera un consumo muy bajo, apto para CPU.
- GPU recomendadas: no se especifican; al ser un modelo VITS pequeño, no requiere GPU dedicada y puede ejecutarse en CPU.
- Cabe en cualquier GPU consumer e incluso en dispositivos de bajos recursos; el cuello de botella suele ser la fonemización con espeak-ng, no la inferencia neuronal.
- Opciones de despliegue: phoonnx (Python), `ovos-tts-plugin-phoonnx` (OVOS), phoonnx.js (navegador). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos TTS de este tipo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Tamano | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (Phoonnx / mbarnig) | VITS | lb-LU | 0,1 GB repo | CC-BY-4.0 | ONNX | Hugging Face, phoonnx, OVOS |
| mbarnig/lb_rhasspy_piper_tts (upstream) | VITS | lb-LU | no disponible | CC-BY-4.0 | Piper (ONNX original) | Hugging Face |
| Otras voces de la coleccion VITS de Phoonnx | VITS | varios | variable | variable (segun upstream) | ONNX | Hugging Face |
| Modelos TTS multilingues comerciales (p. ej. APIs de voz) | variable | multilingue | no disponible | propietaria | API | servicios en la nube |

La comparación directa con modelos multilingües comerciales no es posible con los datos disponibles; la alternativa más cercana es el modelo upstream de mbarnig, del que este empaquetado deriva y con el que comparte arquitectura y licencia.

## Limitaciones y advertencias

- La entrada debe ser fonemas espeak en IPA; pasar texto plano directamente no funciona sin el front-end de `scriptconv` y espeak-ng.
- Si se usa el port espyak en lugar de espeak-ng, algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras.
- Solo cubre luxemburgués (lb-LU); no es multilingüe.
- Es una voz "medium": la calidad será inferior a modelos TTS de mayor tamaño o voces "high".
- No se documentan sesgos específicos, pero al ser una voz única femenina no ofrece variedad de hablantes.
- Riesgo de alucinación no aplica en el sentido habitual (no genera texto), pero sí puede producir pronunciaciones incorrectas ante fonemización errónea o texto no normalizado.
- Licencia CC-BY-4.0: permite uso comercial con atribución; es necesario citar al autor original (mbarnig) y respetar los términos de la licencia.
- El modelo no incluye garantías de calidad ni se documentan evaluaciones subjetivas (MOS) en la información disponible.
- La fecha de creación indicada (2026) y el bajo número de descargas (91) sugieren un modelo reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-hf_community_mbarnig_lb_rhasspy_piper_tts_lb_LU-femaleLOD-medium
- Modelo upstream: https://huggingface.co/mbarnig/lb_rhasspy_piper_tts/tree/main/lb/lb_LU/femaleLOD/medium
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
