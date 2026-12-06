# Phoonnx/coqui-vits-pt-cv-vits

## Resumen

`Phoonnx/coqui-vits-pt-cv-vits` es un modelo de sintesis de voz (text-to-speech) de la familia VITS, desarrollado originalmente por Coqui y empaquetado en formato ONNX por Phoonnx para su uso con la libreria `phoonnx`. Resuelve el problema de generar audio hablado en portugues a partir de texto, con un enfoque ligero (repo de 0,1 GB) y desplegable en entornos Python y en el asistente OVOS.

El modelo procede del checkpoint `tts_models--pt--cv--vits` de Coqui TTS v0.8.0, entrenado sobre el corpus Common Voice en portugues. La entrada de texto se realiza a nivel de grafemas (caracteres), sin fonemizacion compleja, lo que simplifica el pipeline de inferencia. Es relevante para proyectos que necesitan TTS en portugues con licencia permisiva (BSD-3-Clause) y despliegue ONNX sin dependencias pesadas de PyTorch.

No se dispone de informacion sobre el numero de parametros, la longitud de contexto ni la composicion exacta del dataset de entrenamiento en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (end-to-end TTS, Coqui TTS v0.8.0) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (TTS por frase, sin ventana de contexto definida) |
| Tipos de cuantizacion | no disponible (pesos ONNX; el repo ocupa 0,1 GB) |
| Idiomas soportados | portugues (`pt`) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz end-to-end que combina un encoder de texto, un prior variacional, un decoder basado en normalizing flows y un discriminador adversarial multi-periodo durante el entrenamiento. Genera audio directamente desde texto sin necesidad de un vocoder separado, lo que reduce la latencia y la complejidad del pipeline. La entrada de texto se realiza a nivel de grafemas mediante `GraphemePhonemizer` de `scriptconv`.

El modelo fue entrenado por Coqui sobre el corpus Common Voice en portugues, segun la model card. No se especifican en la informacion disponible el numero de horas de audio, el numero de pasos de entrenamiento ni si se aplicaron tecnicas de RLHF o fine-tuning adicional. El empaquetado en ONNX lo realiza Phoonnx para su libreria homonima.

## Capacidades

- Sintesis de voz (text-to-speech) en portugues a partir de texto plano.
- Entrada a nivel de grafemas: no requiere fonemizacion manual ni diccionario de pronunciacion.
- Generacion de audio en formato WAV mediante `voice.synthesize_wav(text, wav_file)`.
- Integracion con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Normalizacion y conversion de texto delegada a `scriptconv`.
- No soporta tool calling, agentes, vision, audio de entrada ni modo de razonamiento.

## Casos de uso

- Asistentes de voz en portugues: el modelo puede integrarse en OVOS como modulo TTS para leer respuestas del asistente, gracias al plugin `ovos-tts-plugin-phoonnx` y a la configuracion en `mycroft.conf`.
- Lectura de articulos o notificaciones: sintetizar texto plano en audio WAV para aplicaciones de accesibilidad o lectura por voz en portugues, sin necesidad de GPU.
- Sistemas de megafonia o avisos automatizados: generar mensajes hablados en portugues para transporte publico, aeropuertos o comercios, con despliegue ONNX ligero en CPU.
- Prototipado rapido de TTS: al ser un repo de 0,1 GB y requerir solo `pip install --pre phoonnx`, sirve para validar pipelines de voz en portugues antes de invertir en modelos mayores.
- Integracion en aplicaciones Python: la API `TTSModelManager` permite cargar la voz `coqui/pt-cv-vits` y sintetizar frases dentro de scripts o servicios web.
- Generacion de audiolibros o contenido educativo en portugues: sintetizar parrafos por frases y concatenar los WAV resultantes, dado que el modelo opera por frase y no con contexto largo.
- Pruebas de regresion en CI: verificar que el pipeline de sintesis produce audio valido en cada build, usando el modelo como referencia ligera.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repo ocupa 0,1 GB, por lo que cabe holgadamente en memoria de cualquier equipo.
- GPU recomendadas: no disponible; al ser ONNX y de tamano reducido, es viable en CPU.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: `phoonnx` (Python) y el plugin `ovos-tts-plugin-phoonnx` para OVOS. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a TTS.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| `Phoonnx/coqui-vits-pt-cv-vits` | VITS | pt | BSD-3-Clause | ONNX | Hugging Face (Phoonnx) |
| Otros VITS de la coleccion Phoonnx | VITS | varios | segun modelo | ONNX | Hugging Face (coleccion VITS de Phoonnx) |
| Checkpoint original Coqui `tts_models--pt--cv--vits` | VITS | pt | BSD-3-Clause | PyTorch | GitHub releases de Coqui TTS |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo unicamente en portugues; no soporta otros idiomas.
- Entrada a nivel de grafemas: la pronunciacion depende de las reglas del `GraphemePhonemizer` y puede fallar en palabras extranjeras, siglas o numeros no normalizados.
- No se dispone de informacion sobre sesgos del corpus Common Voice ni sobre la calidad subjetiva (MOS) del audio generado.
- Riesgo de alucinacion acustica: como todo TTS, puede producir prosodia incorrecta o artefactos en frases largas o mal puntuadas.
- Licencia BSD-3-Clause: permisiva para uso comercial, pero requiere mantener el aviso de copyright y la clausula de no endorsement.
- El modelo se distribuye como ONNX para `phoonnx`; no se garantiza compatibilidad directa con otros runners sin conversion.
- No hay informacion sobre el numero de parametros ni sobre el rendimiento en produccion a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/coqui-vits-pt-cv-vits
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
- Checkpoint original Coqui: https://github.com/coqui-ai/TTS/releases/download/v0.8.0_models/tts_models--pt--cv--vits.zip
- Repositorio Coqui TTS: https://github.com/coqui-ai/TTS
