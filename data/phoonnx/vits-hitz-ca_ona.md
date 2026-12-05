# Phoonnx/vits-hitz-ca_ona

## Resumen

vits-hitz-ca_ona es un modelo de sintesis de voz (text-to-speech) de arquitectura VITS, desarrollado originalmente por el centro HiTZ (Universidad del Pais Vasco) bajo el identificador HiTZ/TTS-ca_ona y empaquetado en formato ONNX por Phoonnx para su uso con la libreria phoonnx. El modelo convierte texto en catalan (variedad ca-ES) a audio inteligible, tomando como entrada fonemas en alfabeto IPA generados mediante espeak-ng. Su publicacion como paquete ONNX busca facilitar el despliegue en entornos Python y en el asistente de voz OVOS sin necesidad de infraestructura de aprendizaje profundo pesada.

El modelo resuelve el problema de la sintesis de voz en catalan dentro de un ecosistema open source con licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. Al estar empaquetado en ONNX, se puede ejecutar en CPU sin GPU dedicada, lo que lo hace adecuado para asistentes locales, sistemas embebidos y aplicaciones de accesibilidad. El repositorio ocupa aproximadamente 0,1 GB y acumula 118 descargas en Hugging Face, con nula interaccion social (0 likes) en el momento de la consulta.

La relevancia actual radica en la escasez de voces TTS de calidad para lenguas minoritarias como el catalan en formatos ligeros y desplegables localmente. Este modelo cubre ese nicho con una arquitectura consolidada (VITS) y una integracion directa con el plugin ovos-tts-plugin-phoonnx, si bien la informacion publica sobre rendimiento acustico, datos de entrenamiento y evaluacion objetiva es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, no autoregresivo de texto) |
| Tipos de cuantizacion | no disponible (pesos en ONNX; se desconoce si hay variantes cuantizadas) |
| Idiomas soportados | catalan (ca-ES) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

VITS es una arquitectura end-to-end de sintesis de voz que combina un encoder de texto basado en transformers, un prior variacional condicionado por alineamiento monotono (MAS), un decoder generativo basado en flujos normalizadores y un discriminador adversarial multiperiodo para el entrenamiento. El modelo genera directamente la forma de onda a partir de fonemas, sin necesidad de un vocoder separado. La entrada de texto se procesa mediante espeak-ng para obtener fonemas en IPA, que son la representacion que consume el modelo.

No se dispone de informacion publica sobre el numero de tokens de entrenamiento, la composicion del dataset, el corpus utilizado por HiTZ para el modelo original TTS-ca_ona, ni sobre si se aplicaron tecnicas de RLHF o fine-tuning preferencial (no aplicables habitualmente en TTS). Tampoco se documentan innovaciones tecnicas adicionales mas alla de las propias de VITS. El empaquetado por parte de Phoonnx consiste en la conversion del modelo original a ONNX y su integracion con la libreria scriptconv para la normalizacion de texto y la fonemizacion.

## Capacidades

- Sintesis de voz a partir de texto en catalan (ca-ES), con salida en formato WAV.
- Conversion texto a fonemas IPA mediante espeak-ng (o el port espyak, con posibles diferencias foneticas).
- Generacion de audio de un solo hablante (la voz "ona" del modelo original de HiTZ).
- Integracion con el asistente de voz OVOS mediante el plugin ovos-tts-plugin-phoonnx.
- Ejecucion en CPU mediante ONNX Runtime, sin requerir GPU.
- Normalizacion de texto de entrada mediante la libreria scriptconv.
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio de entrada ni modo thinking (es un modelo puramente TTS).

## Casos de uso

- Asistentes de voz locales en catalan: el modelo se integra en OVOS mediante el plugin ovos-tts-plugin-phoonnx, permitiendo respuestas habladas en un asistente domestico sin conexion a servicios en la nube, gracias a la ejecucion en CPU con ONNX.
- Lectura de contenido web o documentos: se puede emplear para convertir articulos, noticias o textos administrativos en catalan a audio, facilitando la accesibilidad a personas con discapacidad visual o dislexia.
- Sistemas de navegacion y avisos por voz: al ser un modelo ligero (0,1 GB) y ejecutable en CPU, es adecuado para dispositivos embebidos que necesiten anuncios hablados en catalan sin latencia de red.
- Automatizacion de locuciones para contenidos educativos: generacion de narraciones para materiales didacticos en catalan de forma reproducible y sin coste por caracter, usando la API de phoonnx en Python.
- Prototipado de interfaces conversacionales: desarrolladores que necesiten una voz catalana rapida para pruebas de usabilidad o demos pueden cargar el modelo con TTSModelManager y sintetizar frases sin infraestructura GPU.
- Accesibilidad en aplicaciones de escritorio: integracion mediante phoonnx en herramientas de lectura de pantalla que requieran una voz catalana local y con licencia permisiva para distribucion comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en modo CPU; en GPU, el modelo ONNX de 0,1 GB requiere menos de 1 GB de VRAM, aunque no se documentan requisitos oficiales.
- GPU recomendadas: cualquier GPU con soporte de ONNX Runtime (por ejemplo, RTX 3060 o superior); el modelo esta disenado para ejecucion en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna, e incluso en CPU sin aceleracion.
- Opciones de despliegue: phoonnx (Python), ovos-tts-plugin-phoonnx (OVOS), phoonnx.js (navegador, demo en tigregotico.pt/demo), ONNX Runtime.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Formato | Contexto / notas |
|---|---|---|---|---|---|
| vits-hitz-ca_ona (este) | VITS | ca-ES | Apache 2.0 | ONNX | Empaquetado para phoonnx; 0,1 GB |
| HiTZ/TTS-ca_ona | VITS | ca-ES | Apache 2.0 | no disponible | Modelo original upstream; mismo autor (HiTZ) |
| Otros modelos VITS de la coleccion Phoonnx | VITS | varias lenguas | segun modelo | ONNX | Mismo empaquetado y libreria de inferencia |

No se dispone de datos de rendimiento objetivo para comparar con alternativas como XTTS, Bark o modelos TTS multilingues, por lo que la comparativa se limita a aspectos de licencia, formato y disponibilidad.

## Limitaciones y advertencias

- La informacion publica sobre el modelo es muy escasa: no hay datos de evaluacion (MOS, WER, similitud de hablante) ni de composicion del corpus de entrenamiento.
- El modelo solo soporta catalan (ca-ES); no es multilingue.
- La fonemizacion depende de espeak-ng; si se usa el port espyak, algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras, segun advierte la propia model card.
- Al ser un modelo TTS de un solo hablante, no permite seleccion de voz ni clonacion.
- Riesgo de prosodia incorrecta o pronunciacion erronea en palabras fuera del dominio de entrenamiento, aunque no se documenta formalmente.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la procedencia del corpus de entrenamiento original de HiTZ para descartar restricciones adicionales no reflejadas en la model card.
- No se documentan sesgos conocidos, pero al ser un modelo entrenado en una variedad concreta del catalan, puede presentar sesgos dialectales.
- La fecha de creacion del repositorio (2026-11-14) es posterior a la fecha actual de consulta, lo que sugiere un posible error en los metadatos de Hugging Face; conviene verificar la vigencia del recurso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-hitz-ca_ona
- Modelo upstream: https://huggingface.co/HiTZ/TTS-ca_ona
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js (navegador): https://github.com/TigreGotico/phoonnx.js
- Demo en vivo: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
