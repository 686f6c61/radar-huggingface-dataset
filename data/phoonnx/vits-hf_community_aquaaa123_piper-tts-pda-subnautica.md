# Phoonnx/vits-hf_community_Aquaaa123_piper-tts-pda-subnautica

## Resumen

`vits-hf_community_Aquaaa123_piper-tts-pda-subnautica` es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, empaquetado por Phoonnx para su libreria ONNX homonima. El modelo original procede de `Aquaaa123/piper-tts-pda-subnautica`, un checkpoint de Piper TTS creado por el usuario Aquaaa123, y Phoonnx lo ha reempaquetado en formato ONNX para integrarlo en su ecosistema de voces (phoonnx, scriptconv y phoonnx.js).

Se trata de un modelo de voz especifico para ingles estadounidense (`en-US`) con una tematica concreta: el doblaje o la estetica sonora de "PDA Subnautica", probablemente inspirada en la asistente PDA del videojuego Subnautica. No es un modelo de lenguaje general ni un TTS multilingue de proposito general, sino una voz especializada empaquetada para pipelines de sintesis.

Su relevancia es acotada: sirve para integrar una voz concreta en aplicaciones OVOS (Open Voice OS) o en demos web mediante phoonnx.js. El repo ocupa 0,1 GB, lo que sugiere un checkpoint compacto típico de VITS, adecuado para inferencia en CPU o GPU modesta. No hay informacion publica sobre el dataset de entrenamiento, el numero de parametros ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica a TTS; la entrada es texto/fonemas) |
| Tipos de cuantizacion | no disponible (pesos ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | ingles estadounidense (`en-US`) |
| Licencia | MIT |
| Formato de pesos | ONNX (empaquetado para la libreria `phoonnx`) |

## Arquitectura y entrenamiento

VITS es una arquitectura end-to-end de sintesis de voz que combina un encoder de texto (sobre fonemas), un prior variacional, un decoder basado en flujos normalizadores y un discriminador adversarial entrenado con perdidas de reconstruccion y adversarias, ademas de un discriminador de espectrograma. El modelo original es un checkpoint de Piper TTS, el proyecto de sintesis ligera orientado a inferencia rapida en dispositivos modestos, y Phoonnx lo ha reempaquetado en ONNX para su runtime.

La entrada de texto no es texto crudo: se convierte a fonemas mediante `espeak-ng` (a traves de `EspeakPhonemizer` de `scriptconv_copyleft.phonemizers.mul`), en alfabeto IPA. Esto implica que la calidad de la sintesis depende de la fidelidad del fonemizador: la propia model card advierte que el port `espyak` puede diferir de `espeak-ng` y producir errores de pronunciacion en algunas palabras. No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o fine-tuning adicional.

## Capacidades

- Sintesis de voz a partir de texto en ingles estadounidense (`en-US`).
- Generacion de audio en formato WAV mediante `voice.synthesize_wav(text, wav_file)`.
- Entrada basada en fonemas IPA generados por `espeak-ng`, lo que permite control fino de la pronunciacion si se preprocesa el texto.
- Integracion como plugin de OVOS (`ovos-tts-plugin-phoonnx`) para asistentes de voz.
- Ejecucion en navegador mediante phoonnx.js (entrada espeak o unicode).
- No soporta tool calling, agentes, vision ni razonamiento multi-paso: es exclusivamente un modelo TTS.
- Capacidad multilingue: limitada a `en-US`; no se documentan otras lenguas.

## Casos de uso

- Asistente de voz en OVOS: seleccionar la voz `piper_community/Aquaaa123/en-US_pda-subnautica` en `mycroft.conf` permite dotar a un asistente local de una voz concreta con estetica de PDA de videojuego, sin dependencia de servicios en la nube.
- Doblaje de contenido fan de Subnautica: generar locuciones con la estetica sonora de la PDA para mods, videos o podcasts, aprovechando que el modelo esta entrenado especificamente para ese registro.
- Prototipado rapido de interfaces de voz: al ser un checkpoint compacto (0,1 GB) en ONNX, se puede integrar en demos web con phoonnx.js y probar la experiencia de usuario antes de invertir en un TTS comercial.
- Generacion de avisos y notificaciones en aplicaciones de escritorio: sintetizar mensajes cortos en `en-US` con baja latencia en CPU, sin GPU dedicada.
- Accesibilidad: lectura de texto en pantalla para usuarios angloparlantes en entornos con recursos limitados, gracias al bajo coste de inferencia de VITS.
- Pruebas de regresion de pipelines TTS: usar esta voz como caso de prueba en CI para validar la integracion de phoonnx, scriptconv y espeak-ng antes de desplegar otras voces.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del repo (0,1 GB) y la naturaleza de VITS, se espera que quepa holgadamente en GPU consumer e incluso en CPU.
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1060 o superior, RTX 2060/3060/4090) es suficiente; tambien es viable en CPU.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con al menos 2-4 GB de memoria, y en CPU para uso en tiempo real.
- Opciones de despliegue: `phoonnx` (Python), `ovos-tts-plugin-phoonnx` (OVOS), `phoonnx.js` (navegador). No se documenta soporte nativo para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS de este tipo.
- Latencia y throughput estimados: no disponibles; dependen del hardware y de la longitud del texto.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (Phoonnx / Aquaaa123) | VITS | en-US | MIT | ONNX | Voz tematica PDA Subnautica, empaquetada para phoonnx |
| Piper TTS (voces genericas) | VITS | Multiples | MIT (segun voz) | ONNX | Proyecto upstream del que deriva este checkpoint |
| Coqui TTS (XTTS v2) | GPT + VITS-like | Multilingue | Coqui Public Model License | PyTorch | Clonacion de voz zero-shot, mas pesado |
| Bark | Transformer autorregresivo | Multilingue | MIT | PyTorch | Generacion con efectos no verbales, mas lento |

No se dispone de datos de rendimiento comparativo (MOS, RTF) en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles estadounidense (`en-US`); no es util para otros idiomas sin reentrenamiento.
- La calidad de pronunciacion depende de `espeak-ng`; el port `espyak` puede introducir errores en algunas palabras, segun advierte la propia model card.
- No hay informacion sobre el dataset de entrenamiento, por lo que no se puede evaluar el sesgo de la voz (genero, acento, prosodia) ni su cobertura fonetica.
- Riesgo de alucinacion acustica: como todo TTS, puede producir artefactos, prosodia incorrecta o pronunciaciones erroneas en palabras fuera de dominio (nombres propios, siglas, terminos tecnicos).
- Licencia MIT: permite uso comercial, pero la model card remite a los terminos del release upstream; conviene verificar la licencia original de `Aquaaa123/piper-tts-pda-subnautica` antes de un despliegue comercial.
- El modelo esta empaquetado para la libreria `phoonnx` (en pre-release, `pip install --pre phoonnx`); la API puede cambiar y no hay garantia de estabilidad para produccion.
- Dependencia externa de `espeak-ng` instalado en el sistema; sin el, la sintesis falla o requiere el extra `phoonnx[espeak]`.
- Sin benchmarks publicos ni metricas MOS: no se puede comparar objetivamente su calidad con otras voces.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-hf_community_Aquaaa123_piper-tts-pda-subnautica
- Modelo upstream: https://huggingface.co/Aquaaa123/piper-tts-pda-subnautica
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo web: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
