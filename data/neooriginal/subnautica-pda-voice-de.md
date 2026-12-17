# neooriginal/subnautica-pda-voice-de

## Resumen

`neooriginal/subnautica-pda-voice-de` es un modelo de síntesis de voz (text-to-speech) en alemán basado en Piper, un sistema TTS neuronal ligero que exporta a ONNX para inferencia en CPU. Lo publica el usuario `neooriginal` como proyecto de fan no oficial, pensado para reproducir la voz de la PDA del videojuego Subnautica en alemán.

El modelo se obtiene por fine-tuning de la voz CC0 "kerstin" (dataset de Rhasspy) sobre grabaciones convertidas a la voz PDA en inglés mediante Seed-VC, preservando la melodía de la voz original. El repositorio ocupa unos 0,1 GB y se distribuye en formato ONNX para su uso con la librería `piper-tts`.

Su relevancia es acotada: no es un modelo generalista de TTS, sino un recurso concreto para doblaje de fans, mods o demos relacionadas con Subnautica. La licencia restringe el uso a fines personales y no comerciales, y la propia model card advierte de que algunas palabras largas presentan errores de pronunciación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Piper (TTS neuronal basado en VITS, exportado a ONNX); detalles exactos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS; longitud de entrada no especificada) |
| Tipos de cuantizacion | no disponible (pesos ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | alemán (de) |
| Licencia | other (uso personal y no comercial únicamente; sin licencia concedida para la voz) |
| Formato de pesos | ONNX (`de_pda.onnx`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de Piper, el motor TTS de Rhasspy, que emplea modelos neuronales tipo VITS exportados a ONNX para permitir inferencia rápida en CPU. No se documentan en la información disponible el número de parámetros, la composición del dataset de entrenamiento ni el número de pasos o épocas de fine-tuning.

El proceso de creación descrito en la model card parte de la voz CC0 "kerstin" (dataset de Rhasspy) y aplica un fine-tuning sobre grabaciones convertidas a la voz PDA en inglés mediante Seed-VC, manteniendo la melodía de la voz de referencia. El módulo Go `subnautica-voice-sdk` añade por encima pausas, tono y efectos de estilo PDA. No se menciona el uso de RLHF, DPO ni otras técnicas de alineación, algo esperable en un modelo TTS.

## Capacidades

- Síntesis de voz (text-to-speech) en alemán a partir de texto plano.
- Generación de audio en formato WAV mediante la CLI de `piper-tts` o la librería Piper.
- Estilo de voz "PDA" de Subnautica, con pausas y efectos añadidos por el SDK en Go.
- Inferencia en CPU gracias al formato ONNX, sin necesidad de GPU.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales.
- No es un modelo multilingüe: únicamente alemán.
- No dispone de control explícito de emociones, hablante o prosodia más allá de los efectos del SDK.

## Casos de uso

- Mods y doblajes de fans de Subnautica en alemán: el modelo permite generar avisos de la PDA para mods o traducciones no oficiales del juego, usando el SDK en Go para aplicar pausas y efectos característicos.
- Prototipado de interfaces de voz en alemán: útil para pruebas rápidas de TTS en CPU en aplicaciones locales donde no se requiere voz comercial ni alta fidelidad.
- Videos y contenido de fan: generación de narraciones con estética PDA para vídeos, streams o material divulgativo sobre el juego.
- Accesibilidad en proyectos personales: lectura de texto en alemán en herramientas locales sin conexión, aprovechando la inferencia ONNX en CPU.
- Integración en pipelines de audio con `piper-tts`: generación por lotes de clips WAV desde scripts o desde el SDK en Go para escenas concretas.
- Demos técnicas de conversión de voz: como ejemplo reproducible de fine-tuning de Piper con conversión de timbre vía Seed-VC, útil para investigar técnicas de clonación y transferencia de voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; Piper está diseñado para inferencia en CPU con modelos ONNX de pequeño tamaño (el repositorio completo ocupa 0,1 GB).
- GPU recomendadas: no son necesarias; el modelo puede ejecutarse íntegramente en CPU.
- Compatibilidad con GPU de consumo: irrelevante para el caso de uso previsto, aunque podría ejecutarse en cualquier GPU si el runtime ONNX lo permite.
- Opciones de despliegue: `piper-tts` (CLI y librería Python), runtime ONNX y el SDK en Go `subnautica-voice-sdk`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| neooriginal/subnautica-pda-voice-de | TTS Piper | Alemán | ONNX | other (no comercial) | Voz PDA de Subnautica en alemán, fine-tuned desde kerstin |
| Aquaaa123/piper-tts-pda-subnautica | TTS Piper | Inglés | no disponible | no disponible | Voz PDA original en inglés citada como referencia |
| Voz kerstin (Rhasspy) | TTS Piper | Alemán | ONNX | CC0 | Voz base sobre la que se hizo el fine-tuning |
| Piper voces estándar en alemán (p. ej. thorsten) | TTS Piper | Alemán | ONNX | según voz (MIT/CC0 en muchos casos) | Alternativas generalistas sin estética PDA |

## Limitaciones y advertencias

- Licencia restrictiva: no se concede licencia para la voz; uso personal y no comercial únicamente.
- Proyecto de fan no oficial, sin afiliación con Unknown Worlds Entertainment.
- La model card advierte de que algunas palabras largas se pronuncian de forma ligeramente incorrecta.
- Solo alemán; no hay soporte multilingüe.
- Al ser un modelo TTS, no razona ni genera texto; cualquier expectativa de modelo de lenguaje es inaplicable.
- No se documentan parámetros, dataset ni métricas de calidad objetivas, lo que dificulta evaluar su fidelidad frente a otras voces Piper.
- El repositorio tiene muy poca tracción (19 descargas, 0 likes), por lo que el soporte y mantenimiento no están garantizados.

## Enlaces

- Hugging Face: https://huggingface.co/neooriginal/subnautica-pda-voice-de
- SDK en Go: https://github.com/neooriginal/subnautica-voice-sdk
- Dataset de voz kerstin (Rhasspy): https://github.com/rhasspy/dataset-voice-kerstin
- Voz PDA en inglés de referencia: https://huggingface.co/Aquaaa123/piper-tts-pda-subnautica
