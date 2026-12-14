# neooriginal/subnautica-pda-voice-de

## Resumen

Subnautica PDA voice, German (Piper) es un modelo de síntesis de voz (text-to-speech) desarrollado por el usuario neooriginal bajo el identificador `neooriginal/subnautica-pda-voice-de`. Se trata de un ajuste fino (fine-tuning) de la voz alemana kerstin, publicada bajo licencia CC0 en el repositorio rhasspy/dataset-voice-kerstin, entrenado sobre grabaciones convertidas a partir de la voz PDA en inglés de Subnautica alojada en el repositorio Aquaaa123/piper-tts-pda-subnautica. El objetivo es reproducir el timbre y el estilo de la asistente PDA del videojuego Subnautica en idioma alemán.

El modelo se distribuye en formato ONNX y está pensado para ejecutarse con la librería piper-tts, un motor de síntesis neuronal ligero orientado a inferencia en CPU y dispositivos de bajos recursos. El repositorio ocupa aproximadamente 0,1 GB, lo que lo sitúa en la categoría de modelos TTS compactos, adecuados para integración en aplicaciones de escritorio, mods de videojuegos o asistentes embebidos.

Es relevante ahora por su carácter de proyecto fan no oficial: demuestra cómo la comunidad puede adaptar voces sintéticas con licencias permisivas a estilos muy concretos (en este caso, la estética de un videojuego) y publicarlas con un flujo de trabajo reproducible mediante Piper. No obstante, la licencia del modelo resultante es "other" y restringe el uso a fines personales y no comerciales, lo que limita su adopción en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Piper (VITS, síntesis neuronal extremo a extremo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS; entrada de texto de longitud variable) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX; Piper admite modelos ONNX de precisión fija) |
| Idiomas soportados | alemán (de) |
| Licencia | other (uso personal y no comercial únicamente; sin licencia otorgada para la voz) |
| Formato de pesos | ONNX (`de_pda.onnx`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de Piper, un sistema de síntesis de voz neuronal basado en VITS (Variational Inference for Text-to-Speech) que combina un codificador de texto, un codificador de duración y un decodificador acústico en un único modelo extremo a extremo. Piper está diseñado para inferencia rápida en CPU y produce audio de 22,05 kHz (configuración habitual de la familia). El modelo se distribuye como un archivo ONNX junto con su configuración asociada.

El entrenamiento consistió en un ajuste fino de la voz kerstin (alemán, CC0) sobre grabaciones convertidas a la voz PDA inglesa de Subnautica. La model card no especifica el número de tokens ni la composición exacta del dataset de entrenamiento, ni si se aplicaron técnicas de RLHF o DPO (no aplicables habitualmente en TTS). El autor advierte que "algunas palabras largas salen ligeramente mal", lo que sugiere limitaciones en la fonetización de términos compuestos del alemán. No se documentan innovaciones técnicas adicionales más allá del propio pipeline de Piper.

## Capacidades

- Síntesis de voz en alemán a partir de texto, con salida en formato WAV.
- Reproducción del timbre y estilo de la asistente PDA de Subnautica (voz femenina sintética con cadencia característica).
- Ejecución mediante la CLI de Piper (`piper -m de_pda.onnx -f out.wav -- "texto"`).
- Integración con el SDK en Go `subnautica-voice-sdk` del mismo autor.
- Inferencia ligera en CPU gracias al formato ONNX y al diseño de Piper.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step (no es un modelo de lenguaje).
- No soporta visión, audio de entrada ni modo thinking.
- Capacidad multilingüe limitada exclusivamente al alemán.

## Casos de uso

- Mods de Subnautica en alemán: sustituir o complementar los avisos de la PDA del juego con locuciones sintéticas en alemán, usando el SDK en Go o la CLI de Piper para generar los clips de audio con antelación.
- Doblaje fan de contenido relacionado: generar narraciones o avisos estilo PDA para vídeos, streams o proyectos de la comunidad, siempre dentro del uso personal y no comercial que exige la licencia.
- Prototipado de asistentes de voz temáticos: emplear la voz en aplicaciones de escritorio o demos interactivas que imiten la estética de la PDA, aprovechando la baja huella del modelo (0,1 GB).
- Pruebas de integración TTS en pipelines ligeros: validar flujos de texto a audio con Piper en entornos sin GPU, dado que el modelo corre en CPU.
- Accesibilidad en proyectos personales: convertir texto a voz en alemán para lectores de pantalla o avisos hablados en aplicaciones caseras con estética de videojuego.
- Investigación sobre adaptación de voces: servir como ejemplo reproducible de fine-tuning de una voz CC0 hacia un estilo concreto, útil para estudiar transferencia de estilo en TTS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; Piper está diseñado para ejecutarse en CPU sin GPU dedicada.
- GPU recomendadas: no necesarias; el modelo puede ejecutarse en CPU. Cualquier GPU compatible con ONNX Runtime podría acelerar la inferencia, pero no se documenta.
- Cabe en GPU consumer: sí, aunque su uso previsto es en CPU; el tamaño del repositorio (0,1 GB) es trivial para cualquier GPU moderna.
- Opciones de despliegue: piper-tts (CLI y librería Python), ONNX Runtime, y el SDK en Go `subnautica-voice-sdk`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Idioma | Arquitectura | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| neooriginal/subnautica-pda-voice-de | Alemán | Piper (VITS) | ONNX | other (no comercial) | Hugging Face |
| rhasspy/dataset-voice-kerstin (voz base) | Alemán | Piper (VITS) | ONNX | CC0 | GitHub / Hugging Face |
| Aquaaa123/piper-tts-pda-subnautica (voz origen) | Inglés | Piper (VITS) | ONNX | no disponible | Hugging Face |
| Otras voces Piper en alemán (p. ej. thorsten) | Alemán | Piper (VITS) | ONNX | varía (MIT/CC0 según voz) | Hugging Face / rhasspy |

No se dispone de datos de rendimiento comparativo (MOS, latencia) en la información proporcionada.

## Limitaciones y advertencias

- La licencia es "other" y el autor restringe explícitamente el uso a fines personales y no comerciales; no se otorga licencia sobre la voz.
- Proyecto fan no oficial, sin afiliación con Unknown Worlds Entertainment; posible riesgo de conflicto de marca si se usa comercialmente.
- El autor advierte que algunas palabras largas en alemán se pronuncian de forma ligeramente incorrecta, lo que puede afectar a términos técnicos o compuestos.
- Solo soporta alemán; no hay capacidades multilingües.
- Al ser un modelo TTS, no genera texto ni razona: no es adecuado para tareas de lenguaje, código o agentes.
- No se documentan sesgos específicos, pero al derivar de una única voz base (kerstin) y de grabaciones de un videojuego, el timbre y la prosodia están acotados a ese estilo.
- No hay información sobre el dataset de entrenamiento ni sobre evaluaciones de calidad (MOS), lo que dificulta estimar su robustez en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso comunitario ni validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/neooriginal/subnautica-pda-voice-de
- SDK en Go: https://github.com/neooriginal/subnautica-voice-sdk
- Voz base kerstin (CC0): https://github.com/rhasspy/dataset-voice-kerstin
- Voz PDA en inglés de origen: https://huggingface.co/Aquaaa123/piper-tts-pda-subnautica
- Piper TTS (librería): https://github.com/rhasspy/piper
