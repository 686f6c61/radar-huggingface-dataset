# Phoonnx/styletts2-kokoro-v1.1-zh

## Resumen

styletts2-kokoro-v1.1-zh es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura StyleTTS2, derivado de hexgrad/Kokoro-82M-v1.1-zh y empaquetado por Phoonnx en formato ONNX para su uso con la libreria phoonnx. El modelo original lo desarrollo hexgrad; Phoonnx se limita a la conversion y al empaquetado para su ecosistema de inferencia. Resuelve la necesidad de disponer de un TTS ligero, multilingue (ingles britanico, ingles estadounidense y chino) y ejecutable en entornos con recursos limitados, con una huella de repositorio de apenas 0,1 GB.

El modelo parte de Kokoro-82M, un TTS de aproximadamente 82 millones de parametros, lo que lo situa en la categoria de modelos muy ligeros y aptos para inferencia en CPU o GPUs de consumo. La entrada de texto no es texto plano directo: phoonnx delega la normalizacion y la fonemizacion en la libreria scriptconv, que convierte el texto en fonemas IPA (misaki_en) para el ingles y en bopomofo (misaki_zh) para el chino.

Es relevante ahora porque ofrece un pipeline completo y reproducible (fonemizador, pesos ONNX y gestion de voces) integrado en el ecosistema OVOS mediante el plugin ovos-tts-plugin-phoonnx, con licencia Apache 2.0 y una amplia bateria de voces predefinidas en ingles y chino (femeninas y masculinas). No obstante, la informacion publicada no incluye datos de rendimiento ni de calidad subjetiva (MOS), por lo que su evaluacion practica requiere pruebas propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS2 (TTS basado en difusion/estilo, derivado de Kokoro-82M) |
| Parametros totales | aproximadamente 82 M (heredados de Kokoro-82M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | en-GB, en-US, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura StyleTTS2, un sistema de sintesis neuronal que combina un generador acustico con control de estilo y un vocoder, orientado a producir voz natural con pocos parametros. En este caso concreto, los pesos provienen de Kokoro-82M-v1.1-zh de hexgrad, convertidos a ONNX por onnx-community y reempaquetados por Phoonnx. La cadena de inferencia incluye un front-end de texto externo (scriptconv) que realiza normalizacion, conversion de script y fonemizacion: MisakiEnPhonemizer para ingles (alfabeto IPA) y MisakiZhPhonemizer para chino (bopomofo).

No se dispone de informacion publicada sobre el volumen de datos de entrenamiento, la composicion del corpus, el uso de RLHF/DPO ni innovaciones tecnicas adicionales mas alla de las propias de StyleTTS2 y del empaquetado ONNX. Tampoco se documentan detalles sobre el vocoder ni sobre el proceso de conversion a ONNX (por ejemplo, opset o metodos de exportacion).

## Capacidades

- Sintesis de voz a partir de texto en ingles britanico (en-GB), ingles estadounidense (en-US) y chino (zh).
- Control de estilo y prosodia propios de la arquitectura StyleTTS2 (heredado del modelo base).
- Soporte de multiples voces predefinidas: 3 voces inglesas (af_maple, af_sol, bf_vale) y decenas de voces chinas femeninas (prefijo zf_) y masculinas (prefijo zm_).
- Front-end de texto integrado mediante scriptconv: normalizacion, conversion de script y fonemizacion a IPA (ingles) y bopomofo (chino).
- Generacion de audio en formato WAV a traves de la API de phoonnx (synthesize_wav).
- Integracion con el asistente OVOS mediante el plugin ovos-tts-plugin-phoonnx.
- No se documentan capacidades de clonacion de voz, control emocional explicito, traduccion, tool calling ni razonamiento multi-paso (no aplica a un modelo TTS).

## Casos de uso

- Asistente de voz para OVOS: el modelo se integra directamente como modulo TTS en mycroft.conf mediante ovos-tts-plugin-phoonnx, permitiendo seleccionar la voz (por ejemplo, kokoro-v11/af_maple) y sintetizar respuestas en ingles o chino sin infraestructura adicional.
- Lectura de contenido en aplicaciones moviles o de escritorio: al ser un modelo de aproximadamente 82 M de parametros y 0,1 GB de repositorio, puede ejecutarse en dispositivos con recursos limitados para narrar articulos, notificaciones o mensajes.
- Localizacion de productos para mercados angloparlantes y chinos: la cobertura de en-GB, en-US y zh permite generar locuciones para interfaces, menus y avisos en los tres idiomas con un unico modelo.
- Generacion de audiolibros y podcasts automatizados: la variedad de voces chinas (femeninas y masculinas) y las tres voces inglesas permiten asignar timbres distintos a narradores o personajes, con sintesis por frase mediante synthesize_wav.
- Accesibilidad y lectura de pantalla: su ligereza y su licencia Apache 2.0 facilitan integrarlo en lectores de pantalla o herramientas de accesibilidad de codigo abierto sin coste de licencia.
- Prototipado rapido de interfaces conversacionales: el pipeline completo (scriptconv + phoonnx + ONNX) permite montar un servicio TTS en Python con pocas lineas, util para validar productos de voz antes de invertir en modelos mayores.
- Generacion de avisos y anuncios dinamicos en sistemas de megafonia o domotica: la sintesis local evita depender de APIs en la nube y reduce la latencia en entornos con conectividad limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del modelo (aproximadamente 82 M de parametros y 0,1 GB de repositorio), la huella de memoria es muy reducida y cabe holgadamente en GPUs de consumo e incluso en CPU.
- GPU recomendadas: no se especifican; cualquier GPU moderna (por ejemplo, RTX 3060 o superior, A100, H100) es mas que suficiente, aunque el modelo esta pensado para ejecucion ligera.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU consumer actual; tambien es viable en CPU.
- Opciones de despliegue: phoonnx (Python) y el plugin ovos-tts-plugin-phoonnx para OVOS; al distribuirse en ONNX, puede ejecutarse con runtimes ONNX compatibles (por ejemplo, onnxruntime), aunque la documentacion solo detalla phoonnx.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| styletts2-kokoro-v1.1-zh (este) | aproximadamente 82 M | en-GB, en-US, zh | ONNX (phoonnx) | Apache 2.0 | Empaquetado por Phoonnx; front-end scriptconv |
| hexgrad/Kokoro-82M-v1.1-zh | aproximadamente 82 M | en, zh | no disponible | Apache 2.0 | Modelo base original de hexgrad |
| onnx-community/Kokoro-82M-v1.1-zh-ONNX | aproximadamente 82 M | en, zh | ONNX | no disponible | Conversion ONNX de referencia |

No se dispone de datos de rendimiento comparativo (MOS, latencia, throughput) en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- No se han publicado datos de calidad subjetiva (MOS) ni de evaluacion objetiva, por lo que la calidad percibida debe validarse con pruebas propias.
- El modelo depende de un front-end externo (scriptconv con el extra misaki) para la fonemizacion; sin el, la entrada de texto no se procesa correctamente.
- La cobertura linguistica se limita a en-GB, en-US y zh; no hay soporte documentado para castellano ni para otros idiomas.
- Riesgo de errores de pronunciacion en palabras fuera de vocabulario, nombres propios, siglas o texto no normalizado; la calidad depende en gran medida de la normalizacion de scriptconv.
- No se documentan sesgos especificos, pero al ser un modelo entrenado con corpus de voz, puede reflejar sesgos de acento, genero o registro presentes en los datos originales.
- La licencia Apache 2.0 del modelo base permite uso comercial, pero conviene verificar las condiciones de los componentes de terceros (scriptconv, misaki, onnxruntime) antes de desplegar en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere poca validacion comunitaria; se recomienda evaluar estabilidad y soporte antes de adoptarlo.
- No se documentan limitaciones de longitud de texto; la sintesis se realiza por frase en los ejemplos, por lo que textos largos requeriran troceado manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/styletts2-kokoro-v1.1-zh
- Modelo base original: https://huggingface.co/hexgrad/Kokoro-82M-v1.1-zh
- Conversion ONNX de referencia: https://huggingface.co/onnx-community/Kokoro-82M-v1.1-zh-ONNX
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion StyleTTS2 de Phoonnx: https://huggingface.co/collections/Phoonnx/styletts2-6af8ea97037f3d7eaf4b89c7
