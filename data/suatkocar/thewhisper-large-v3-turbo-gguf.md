# suatkocar/thewhisper-large-v3-turbo-GGUF

## Resumen

TheWhisper large v3 turbo (GGUF) es una conversión a formato GGUF del modelo de reconocimiento automático del habla TheWhisper large v3 turbo, desarrollado por TheStage AI y derivado a su vez de Whisper large v3 turbo de OpenAI. El paquete lo publica el usuario suatkocar para la librería transcribe.cpp, con el objetivo de que el modelo pueda ejecutarse en local (por ejemplo, en un Mac) sin conexión a internet. Talkzz lo emplea para dictado.

Se trata de un modelo de transcripción de voz a texto que cubre 39 idiomas, con 808.904.208 parámetros según los metadatos del Hub. La única variante publicada en este repositorio es un cuantizado Q4_K de 486 MB, lo que reduce drásticamente el peso respecto al modelo original en safetensors.

Su relevancia actual es práctica: ofrece una transcripción multilingüe de calidad cercana a Whisper large v3 turbo en un único fichero GGUF de menos de 500 MB, ejecutable con transcribe.cpp 0.6.0 en hardware de consumo. No obstante, el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se ha realizado ningún entrenamiento adicional: solo conversión de formato y redondeo a 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base derivado de Whisper large v3 turbo de OpenAI) |
| Parametros totales | 808.904.208 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K (unica variante publicada) |
| Idiomas soportados | 39: en, ar, bg, bn, cs, da, de, el, es, et, fa, fi, fr, hi, hr, hu, id, it, ja, ko, lt, lv, ms, mt, nl, no, pl, pt, ro, ru, sk, sl, sv, th, tl, tr, uk, vi, zh |
| Licencia | CC BY 4.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de detalles arquitectónicos propios en la información proporcionada. El modelo es una conversión directa del modelo base TheStageAI/thewhisper-large-v3-turbo (commit 6990767a de su fichero model.safetensors), que a su vez deriva de Whisper large v3 turbo de OpenAI bajo licencia MIT. La conversión escribió los pesos en formato GGUF y redondeó las matrices grandes a 4 bits (Q4_K).

No hubo entrenamiento adicional ni ajuste fino: el autor indica explícitamente que "nothing was trained further". El script de conversión está publicado en el repositorio GitHub Talkzz-models. Cualquier detalle sobre datos de entrenamiento, composición del dataset o técnicas de optimización debe consultarse en la página del modelo base de TheStage AI, no en este repositorio.

## Capacidades

- Reconocimiento automático del habla (ASR) en 39 idiomas, incluidos español, inglés, francés, alemán, árabe, chino, hindi, japonés, coreano y ruso.
- Transcripción de audio en formato WAV, 16 kHz, un canal, según las instrucciones de uso.
- Ejecución local sin conexión a internet mediante transcribe.cpp 0.6.0.
- Uso previsto para dictado (Talkzz lo emplea con ese fin).
- No se documentan capacidades de tool calling, agentes, visión, audio generation ni modo de razonamiento extendido.

## Casos de uso

- Dictado en escritorio: transcripción de voz a texto en local en un Mac sin conexión, usando transcribe-cli con el fichero Q4_K de 486 MB.
- Subtitulado de grabaciones: conversión de audio WAV de 16 kHz y un canal a texto en cualquiera de los 39 idiomas soportados.
- Transcripción de reuniones offline: procesamiento de grabaciones sin enviar audio a servicios en la nube, útil por privacidad y cumplimiento.
- Aplicaciones de accesibilidad: entrada por voz para usuarios con dificultades motoras en entornos sin red.
- Prototipado rápido de pipelines ASR: el formato GGUF y el tamaño reducido permiten integrar transcripción en scripts y pruebas locales con transcribe.cpp.
- Anotación de corpus multilingües: generación de transcripciones preliminares en 39 idiomas para revisión posterior, siempre teniendo en cuenta que es una cuantización Q4_K.
- Integración en herramientas de notas: transcripción de notas de voz en aplicaciones de productividad local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor remite a la página del modelo base (TheStageAI/thewhisper-large-v3-turbo) para conocer su calidad, y advierte de que la cuantización a 4 bits puede afectar al rendimiento respecto al original.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el fichero Q4_K ocupa 486 MB, por lo que el modelo cabe en memoria de cualquier equipo moderno.
- GPU recomendadas: no se especifican; el autor menciona ejecución en Mac.
- Cabe en GPU de consumo: sí, por el tamaño del fichero (menos de 0,5 GB), aunque no se detallan modelos concretos.
- Opciones de despliegue: transcribe.cpp 0.6.0 (librería indicada en el repositorio); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| TheWhisper large v3 turbo (GGUF, este repo) | 808.904.208 | No disponible | 39 | CC BY 4.0 | GGUF Q4_K | Hugging Face, 0 descargas |
| TheWhisper large v3 turbo (TheStageAI) | No disponible en esta ficha | No disponible | No disponible en esta ficha | No disponible en esta ficha | safetensors (modelo base) | Hugging Face |
| Whisper large v3 turbo (OpenAI) | No disponible en esta ficha | No disponible | No disponible en esta ficha | MIT | No disponible en esta ficha | Referenciado como base por el autor |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Es una cuantización Q4_K: el redondeo a 4 bits de las matrices grandes puede degradar la precisión de transcripción respecto al modelo original; el autor no publica métricas de esa pérdida.
- No se ha realizado entrenamiento adicional, por lo que hereda las limitaciones del modelo base TheStageAI/thewhisper-large-v3-turbo.
- Entrada restringida a WAV, 16 kHz, un canal; otros formatos o frecuencias requieren preprocesado.
- Riesgo de alucinación y errores en audio con ruido, acentos marcados o idiomas de bajos recursos: no se documentan evaluaciones por idioma.
- Licencia CC BY 4.0: permite uso comercial con atribución; es obligatorio conservar los créditos a TheStage AI, a OpenAI (Whisper large v3 turbo, MIT) y la nota de conversión para Talkzz.
- Repositorio sin descargas ni likes en el momento de la consulta: conviene validar la integridad del SHA-256 (`62d2c88fc5f85e536c8dc59a3856f189af14e98594222a23508c17664ecf2dca`) antes de usarlo en producción.
- No se documentan sesgos específicos en la información disponible.
- Los problemas del fichero GGUF deben reportarse en el repositorio de GitHub del autor; las cuestiones del modelo base, a TheStage AI.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/suatkocar/thewhisper-large-v3-turbo-GGUF
- Modelo base: https://huggingface.co/TheStageAI/thewhisper-large-v3-turbo
- Script de conversión: https://github.com/suatkocar/Talkzz-models/tree/main/make
- Issues del repositorio de conversión: https://github.com/suatkocar/Talkzz-models/issues
- Librería transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Aplicación Talkzz: https://talkzz.app
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
