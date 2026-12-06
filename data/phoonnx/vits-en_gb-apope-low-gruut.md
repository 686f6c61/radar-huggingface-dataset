# Phoonnx/vits-en_gb-apope-low-gruut

## Resumen

vits-en_gb-apope-low-gruut es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Mycroft AI como parte de su proyecto de voces para Mimic 3. El modelo se distribuye empaquetado para phoonnx, la libreria de TTS basada en ONNX mantenida por TigreGotico, lo que permite ejecutarlo en Python y en el asistente de voz OVOS. La voz concreta corresponde al identificador `mimic3/en_UK/apope_low` y produce habla en ingles britanico (en-GB).

El modelo resuelve la sintesis de voz offline de baja latencia: al estar exportado a formato ONNX, puede ejecutarse sin GPU y sin dependencias de frameworks de deep learning pesados, lo que lo hace adecuado para dispositivos embebidos, asistentes de voz locales y sistemas con requisitos estrictos de privacidad. La entrada de texto no es texto plano directo, sino fonemas generados por el fonemizador gruut en alfabeto IPA, lo que exige un front-end de conversion de texto a fonemas antes de la inferencia.

Es relevante para desarrolladores que necesitan una voz TTS ligera, con licencia CC-BY-SA-4.0, integrable en pipelines de OVOS o en aplicaciones Python mediante phoonnx. El repositorio ocupa aproximadamente 0,1 GB y acumula 97 descargas, lo que refleja un uso de nicho dentro del ecosistema de asistentes de voz open source.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto) |
| Tipos de cuantizacion | no disponible (pesos exportados a ONNX) |
| Idiomas soportados | en-GB (ingles britanico) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas gruut en alfabeto IPA |
| Autor original | Mycroft AI |
| Empaquetado | phoonnx (TigreGotico) |
| Tamano del repositorio | ~0,1 GB |
| Libreria | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz de extremo a extremo que combina un codificador de texto, un prior variacional, un decodificador basado en flujos normalizadores y un discriminador adversarial multiperiodo para el entrenamiento. El modelo genera formas de onda directamente a partir de fonemas, sin necesidad de un vocoder separado, lo que simplifica el despliegue. En este caso, el modelo se distribuye en formato ONNX, lo que permite ejecucion con ONNX Runtime en CPU y en una amplia variedad de plataformas.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas adicionales mas alla de las propias de VITS. El modelo original fue entrenado por Mycroft AI para el proyecto mimic3-voices y posteriormente empaquetado por phoonnx. La voz `apope_low` corresponde a una variante de baja calidad o tamano reducido dentro del catalogo de voces de Mimic 3, orientada a eficiencia en dispositivos con recursos limitados.

## Capacidades

- Sintesis de voz en ingles britanico (en-GB) a partir de fonemas gruut en alfabeto IPA.
- Generacion de audio en formato WAV mediante la API `voice.synthesize_wav` de phoonnx.
- Ejecucion offline sin dependencias de servicios en la nube.
- Integracion con el asistente de voz OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Conversion de texto a fonemas delegada a scriptconv con el fonemizador gruut.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo TTS, no un LLM).
- No soporta vision, audio de entrada ni modo thinking.
- Capacidad multilingue limitada al ingles britanico.

## Casos de uso

- Asistentes de voz locales en OVOS: el modelo se selecciona mediante `mycroft.conf` con el plugin `ovos-tts-plugin-phoonnx` y la voz `mimic3/en_UK/apope_low`, permitiendo respuestas habladas sin conexion a internet y con privacidad total.
- Lectura de notificaciones y alertas en dispositivos embebidos: al ejecutarse en ONNX Runtime sobre CPU, puede integrarse en Raspberry Pi u otros dispositivos de bajo consumo para anunciar eventos del sistema.
- Accesibilidad para personas con discapacidad visual: sintesis de texto a voz en aplicaciones de escritorio o moviles que requieran una voz en ingles britanico con licencia permisiva para uso no comercial y compartir igual.
- Generacion de audiolibros o contenido narrado en ingles britanico: el modelo puede sintetizar parrafos completos convirtiendo previamente el texto a fonemas IPA con gruut, adecuado para proyectos de contenido abierto.
- Pruebas automatizadas de pipelines de voz: al ser un modelo ligero (~0,1 GB) y determinista en formato ONNX, sirve para validar integraciones de TTS en CI/CD sin coste de GPU.
- Prototipado de interfaces conversacionales: desarrolladores que construyen asistentes en Python pueden usar phoonnx para generar respuestas de voz rapidamente antes de migrar a voces de mayor calidad.
- Educacion e investigacion en TTS: el modelo sirve como referencia de una voz VITS de baja calidad para comparar con voces de mayor fidelidad dentro del mismo ecosistema phoonnx.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica de forma estricta; al ser ONNX y un modelo de ~0,1 GB, puede ejecutarse en CPU sin GPU dedicada.
- GPU recomendadas: no disponibles; el modelo esta pensado para inferencia en CPU mediante ONNX Runtime.
- Cabe en GPU consumer: si, en cualquier GPU con al menos unos cientos de MB de memoria libre, aunque no es necesario.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, ONNX Runtime.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Formato | Licencia | Contexto |
|---|---|---|---|---|---|
| vits-en_gb-apope-low-gruut | VITS | en-GB | ONNX | CC-BY-SA-4.0 | no aplica |
| Otras voces VITS de la coleccion Phoonnx | VITS | varios | ONNX | variable (segun voz) | no aplica |
| Piper TTS | VITS | varios | ONNX | MIT (mayoria) | no aplica |
| Coqui TTS (XTTS) | VITS/Transformer | multilingue | PyTorch | MPL-2.0 / Coqui CPML | no aplica |

La comparativa se limita a categorias generales porque no se dispone de datos de rendimiento ni de parametros de los modelos alternativos en la informacion proporcionada. Piper TTS es el competidor mas directo en el espacio de TTS ONNX ligero, pero no se dispone de datos comparativos concretos.

## Limitaciones y advertencias

- El modelo solo soporta ingles britanico (en-GB); no es multilingue.
- Requiere un front-end de fonemizacion (gruut) antes de la inferencia; no acepta texto plano directamente.
- La voz `apope_low` es una variante de baja calidad/tamano reducido, por lo que la fidelidad y naturalidad seran inferiores a voces de mayor tamano.
- Riesgo de alucinacion no aplica en el sentido de LLM, pero si puede producir pronunciaciones incorrectas ante fonemas mal generados por el front-end.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser una voz sintetica de un unico hablante, no representa diversidad de acentos o generos.
- Licencia CC-BY-SA-4.0: permite uso comercial pero exige atribucion y compartir igual las obras derivadas, lo que puede ser restrictivo para productos propietarios.
- No se dispone de informacion sobre latencia, throughput ni calidad subjetiva (MOS) en la documentacion proporcionada.
- El modelo depende del ecosistema phoonnx y scriptconv; cambios en estas librerias pueden afectar la compatibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-en_gb-apope-low-gruut
- Repositorio upstream (Mycroft AI): https://github.com/MycroftAI/mimic3-voices/tree/master/voices/en_UK/apope_low
- phoonnx (libreria): https://github.com/TigreGotico/phoonnx
- scriptconv (front-end de texto): https://github.com/TigreGotico/scriptconv
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
