# sa45sa4sa5/voicetut-egyptian-tashkeel

## Resumen

voicetut-egyptian-tashkeel es un modelo de síntesis de voz (text-to-speech) para arabe egipcio (masri) desarrollado por el usuario sa45sa4sa5 como ajuste fino de VoiceTut-TTS (OmniVoice 0.6B) de mohammedaly22. Su particularidad es que se ha entrenado con texto parcialmente vocalizado (tashkeel), de modo que acepta tanto texto arabe plano como texto con marcas de vocales cortas y las respeta al generar el audio. El ajuste se realizo sobre el conjunto de datos Rabe3/egyptian-arabic-tts-diacritized, compuesto por 17.546 clips de arabe egipcio (58,6 horas, 9 hablantes) en los que aproximadamente la mitad de las palabras llevan tashkeel.

El modelo resuelve un problema concreto de los TTS arabes: la ambiguedad de pronunciacion del texto sin vocalizar. Al escribir las vocales en la entrada, el modelo las lee, lo que permite controlar la pronunciacion en dialecto egipcio. Conserva el prompt de voz del modelo base, por lo que siguen funcionando las 19 voces integradas de VoiceTut y la clonacion de voz a partir de un clip de referencia. Con 612.577.288 parametros (aprox. 0,6B) y licencia Apache 2.0, es un modelo ligero orientado a despliegue en produccion de sintesis de voz en arabe egipcio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | OmniVoice (modelo base VoiceTut-TTS, 0.6B) |
| Parametros totales | 612.577.288 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | arabe (ar), arabe egipcio (arz) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tarea | text-to-speech |
| Dataset de ajuste | Rabe3/egyptian-arabic-tts-diacritized (17.546 clips, 58,6 horas, 9 hablantes) |
| Tamano del repositorio | 2,5 GB |

## Arquitectura y entrenamiento

El modelo es un ajuste fino (finetune) de mohammedaly22/VoiceTut-TTS, que a su vez se basa en OmniVoice 0.6B para arabe egipcio. No se dispone de informacion detallada sobre la arquitectura interna del backbone OmniVoice en la model card proporcionada, por lo que no se puede confirmar si es un transformer autoregresivo, un modelo de difusion o una arquitectura hibrida. El unico dato estructural disponible es el numero de parametros (612.577.288) y que se trata de un modelo de la familia OmniVoice.

El entrenamiento se realizo sobre Rabe3/egyptian-arabic-tts-diacritized, con 17.546 clips de arabe egipcio que suman 58,6 horas y 9 hablantes, donde aproximadamente la mitad de las palabras del texto llevan vocales cortas (tashkeel). El prompt de voz se mantuvo durante el ajuste, lo que permite conservar las 19 voces integradas del modelo base y la clonacion de voz con un clip de referencia. La model card no detalla si hubo etapas de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Sintesis de voz (text-to-speech) en arabe egipcio (masri) a partir de texto plano o con tashkeel.
- Respeto de las marcas de vocalizacion (diacriticos) cuando se incluyen en el texto de entrada.
- Clonacion de voz a partir de un clip de referencia (voice cloning).
- 19 voces integradas heredadas de VoiceTut-TTS (por ejemplo, las voces Ahmed y Mahmoud que aparecen en los ejemplos de la model card).
- Acepta texto parcialmente vocalizado (vocales en todas las palabras, en la mitad o en ninguna).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio de entrada.

## Casos de uso

- Atencion al cliente en arabe egipcio: el modelo puede generar respuestas habladas en dialecto masri con una voz coherente (por ejemplo, Ahmed o Mahmoud), usando texto sin vocalizar cuando la pronunciacion no es critica y texto con tashkeel cuando se necesita desambiguar palabras homografas.
- Audiolibros y narracion en dialecto egipcio: al escribir las vocales en palabras ambiguas se controla la lectura correcta, algo util en contenido literario o educativo donde la pronunciacion incorrecta degrada la calidad.
- Clonacion de voz para doblaje o contenido personalizado: el prompt de voz se conserva en el ajuste, por lo que se puede clonar una voz de referencia para generar locuciones en arabe egipcio.
- Asistentes de voz para aplicaciones moviles: con 0,6B de parametros y pesos en safetensors, es un modelo lo bastante pequeno para integrarse en pipelines de sintesis en servidor o en dispositivos con recursos limitados.
- Generacion de avisos y notificaciones habladas: frases cortas en arabe egipcio con voces predefinidas para sistemas de alertas, transporte o comercio electronico.
- Prototipado de interfaces conversacionales en dialecto egipcio: permite comparar rapidamente variantes de pronunciacion (texto plano frente a texto vocalizado) para elegir la mejor configuracion antes de pasar a produccion.
- Investigacion en TTS arabe: el modelo sirve como punto de partida para estudiar el efecto del tashkeel en la calidad de la sintesis, dado que la model card incluye comparaciones de audio con y sin vocales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card incluye comparaciones cualitativas mediante clips de audio (texto sin vocales, con vocales en todas las palabras y con vocales en la mitad de las palabras) para el modelo base y para este ajuste, pero no se proporcionan metricas cuantitativas como MOS, WER ni CER.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 612.577.288 parametros, la inferencia en precision completa (fp32) requeriria aproximadamente 2,5 GB solo para pesos, y en fp16/bf16 alrededor de 1,3 GB, mas el overhead del pipeline de TTS.
- GPU recomendadas: no se especifican en la model card. Por tamano, el modelo es compatible con GPU de consumo (por ejemplo, RTX 3090 o RTX 4090) y con GPU de datacenter (A100, H100) para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: si, por el tamano de 0,6B de parametros, aunque no hay datos oficiales de consumo de memoria.
- Opciones de despliegue: no se documentan en la model card; al estar en safetensors y con pipeline text-to-speech, es compatible con frameworks de inferencia que carguen pesos safetensors, pero no se confirman integraciones concretas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| voicetut-egyptian-tashkeel | 612.577.288 | no disponible | ar, arz | Apache 2.0 | Ajuste con texto parcialmente vocalizado; conserva 19 voces y clonacion |
| VoiceTut-TTS (modelo base) | no disponible | no disponible | ar, arz | no disponible | Base del ajuste; sin entrenamiento especifico en tashkeel |
| Otros TTS arabes | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; el entrenamiento con 9 hablantes puede limitar la diversidad de voces y acentos dentro del arabe egipcio.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero un TTS puede producir pronunciaciones incorrectas o artefactos de audio cuando el texto es ambiguo o contiene palabras fuera del dominio de entrenamiento.
- Limitaciones de contexto o idioma: el modelo solo cubre arabe (ar) y arabe egipcio (arz); no se documenta soporte para otros dialectos arabes ni para otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base VoiceTut-TTS y del dataset Rabe3/egyptian-arabic-tts-diacritized, que no se detallan en la informacion proporcionada.
- Caveats para produccion: no hay metricas cuantitativas de calidad (MOS, WER, CER) ni datos de latencia o throughput; la model card remite a comparaciones de audio para evaluar las limitaciones medidas. El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.
- La model card incluye un aviso sobre el contenido citado como datos de referencia; no se han encontrado instrucciones adicionales del autor fuera de la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sa45sa4sa5/voicetut-egyptian-tashkeel
- Modelo base VoiceTut-TTS: https://huggingface.co/mohammedaly22/VoiceTut-TTS
- Dataset de ajuste: https://huggingface.co/datasets/Rabe3/egyptian-arabic-tts-diacritized
- Muestras de audio (carpeta samples): https://huggingface.co/masterofaudio2077/voicetut-egyptian-tashkeel/resolve/main/samples/tuned/scene0_full.wav
