# PageEcho/kitten-tts-0.8

## Resumen

Kitten TTS 0.8 es una familia de modelos de sintesis de voz (text-to-speech) en ingles disenada para ejecutarse en CPU, sin necesidad de GPU. La desarrolla KittenML y este repositorio concreto, `PageEcho/kitten-tts-0.8`, es un espejo (mirror) que agrupa las cuatro variantes oficiales de la version 0.8: mini, micro, nano-fp32 y nano-int8. El espejo lo mantiene PageEcho, una aplicacion de lectura offline para iOS e iPadOS, con el objetivo de preservar los ficheros exactos con los que se verifico su integracion.

El modelo resuelve el problema de la sintesis de voz de baja latencia y bajo consumo en dispositivos, un escenario donde los modelos TTS grandes basados en GPU no son viables. Su arquitectura se basa en StyleTTS 2 y produce audio mono a 24 kHz. Incluye ocho voces predefinidas (Bella, Jasper, Luna, Bruno, Rosie, Hugo, Kiki y Leo) empaquetadas en ficheros `voices.npz`.

La relevancia actual reside en su huella reducida: la variante nano-int8 ocupa solo 24,4 MB y el repositorio completo 213,9 MB, lo que permite embeberlo en aplicaciones moviles y de escritorio. La licencia Apache 2.0 facilita su uso comercial. No se dispone de datos publicos sobre tamano en parametros ni sobre la longitud de contexto, ya que en TTS estos conceptos no aplican de la misma forma que en modelos de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS 2-based |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (sintesis por frases) |
| Tipos de cuantizacion | fp32 (nano-fp32), int8 (nano-int8); mini y micro en su formato original ONNX |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`.onnx`), voces en `.npz` |
| Frecuencia de salida | 24 kHz, mono |
| Runtime | ONNX Runtime, CPU |
| Voces | 8 (Bella, Jasper, Luna, Bruno, Rosie, Hugo, Kiki, Leo) |
| Tamano del repositorio | 213,9 MB (12 ficheros) |

## Arquitectura y entrenamiento

La familia se basa en StyleTTS 2, una arquitectura de sintesis de voz que combina un modelo acustico con un decodificador y un vocoder, y que emplea estilo y prosodia para generar habla natural. Los pesos se distribuyen en formato ONNX para su ejecucion con ONNX Runtime sobre CPU, lo que elimina la dependencia de CUDA y facilita el despliegue en dispositivos moviles y entornos sin GPU.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF o ajuste fino con preferencias. Tampoco se detallan innovaciones tecnicas adicionales mas alla del uso de StyleTTS 2 y la exportacion a ONNX. La model card del espejo no incluye estos datos; habria que consultar los repositorios originales de KittenML para obtenerlos.

## Capacidades

- Sintesis de voz en ingles a partir de texto, con salida de audio mono a 24 kHz.
- Ocho voces predefinidas seleccionables mediante los ficheros `voices.npz`.
- Ejecucion en CPU mediante ONNX Runtime, sin GPU.
- Procesamiento por frases: el texto se divide en oraciones y se sintetiza una a una, lo que permite streaming parcial y gestion de textos largos.
- Entrada basada en tokens de fonemas: el modelo recibe fonemas, no texto crudo; el consumidor debe aportar su propio conversor texto-a-fonema.
- Cuatro variantes con distinto equilibrio tamano/precision: mini (78,3 MB), micro (41,4 MB), nano-fp32 (56,8 MB) y nano-int8 (24,4 MB).
- No soporta tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso; es exclusivamente un modelo TTS.

## Casos de uso

- Lectura de libros en voz alta en aplicaciones moviles: PageEcho emplea estos modelos en iOS e iPadOS para narrar libros sin conexion, aprovechando la variante nano-int8 de 24,4 MB para minimizar el espacio en disco y el consumo de bateria.
- Accesibilidad para personas con discapacidad visual: integracion en lectores de pantalla o apps de asistencia que necesitan sintesis local sin depender de servicios en la nube, con latencia baja y funcionamiento offline.
- Asistentes de voz embebidos en dispositivos IoT: al ejecutarse en CPU con ONNX Runtime, puede desplegarse en dispositivos de recursos limitados para dar respuestas habladas en ingles.
- Generacion de audiolibros y contenido narrado por lotes: la variante mini (78,3 MB) ofrece mayor fidelidad y puede procesar textos largos dividiendolos en frases.
- Prototipado rapido de interfaces conversacionales: desarrolladores que necesitan un TTS ligero para pruebas de concepto en ingles pueden integrar el modelo sin infraestructura GPU.
- Aplicaciones de aprendizaje de idiomas: las ocho voces permiten variar el hablante en ejercicios de escucha y repeticion en ingles.
- Sistemas de navegacion o avisos por voz en entornos sin conectividad: la sintesis local garantiza disponibilidad incluso sin red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que PageEcho no ha registrado mediciones de velocidad ni de memoria para estos modelos.

## Requisitos de hardware

- VRAM: no aplica; el modelo esta disenado para ejecutarse en CPU mediante ONNX Runtime.
- Memoria RAM estimada: proporcional al tamano del fichero ONNX (24,4 MB para nano-int8, 41,4 MB para micro, 56,8 MB para nano-fp32, 78,3 MB para mini), mas el overhead del runtime y del buffer de audio.
- GPU recomendadas: ninguna; el modelo no requiere GPU. Puede ejecutarse en CPU de escritorio, movil o embebida.
- Cabe en cualquier dispositivo consumer, incluidos telefonos y tablets, gracias a la variante nano-int8 de 24,4 MB.
- Opciones de despliegue: ONNX Runtime (CPU). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Tamano | Runtime | Licencia |
|---|---|---|---|---|---|
| Kitten TTS 0.8 (nano-int8) | StyleTTS 2-based | Ingles | 24,4 MB | ONNX Runtime, CPU | Apache 2.0 |
| Kitten TTS 0.8 (mini) | StyleTTS 2-based | Ingles | 78,3 MB | ONNX Runtime, CPU | Apache 2.0 |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos TTS de la misma categoria en la documentacion proporcionada, por lo que no es posible establecer una comparativa con alternativas concretas.

## Limitaciones y advertencias

- Solo soporta ingles; no hay soporte multilingue.
- Requiere un conversor texto-a-fonemas externo: el modelo recibe fonemas, no texto crudo. PageEcho usa su propio motor de pronunciacion basado en lexico y no incluye datos de eSpeak.
- Es un espejo, no un modelo nuevo: los ficheros son copias byte a byte de los repositorios originales de KittenML en las revisiones indicadas. Para actualizaciones, soporte o la documentacion completa hay que acudir a los repositorios originales.
- No esta afiliado ni respaldado por KittenML.
- No se han publicado mediciones de velocidad, memoria ni calidad perceptual, lo que dificulta evaluar su idoneidad en produccion sin pruebas propias.
- Riesgo de alucinacion no aplica en el sentido de modelos de lenguaje, pero la calidad de la sintesis depende de la precision del conversor texto-a-fonemas del integrador.
- No se detallan sesgos conocidos ni limitaciones de prosodia o naturalidad mas alla de lo indicado.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar los terminos en los repositorios originales de KittenML, ya que el espejo no es la fuente autorizada.

## Enlaces

- Repositorio espejo en Hugging Face: https://huggingface.co/PageEcho/kitten-tts-0.8
- Repositorio original mini: https://huggingface.co/KittenML/kitten-tts-mini-0.8
- Repositorio original micro: https://huggingface.co/KittenML/kitten-tts-micro-0.8
- Repositorio original nano-fp32: https://huggingface.co/KittenML/kitten-tts-nano-0.8-fp32
- Repositorio original nano-int8: https://huggingface.co/KittenML/kitten-tts-nano-0.8-int8
- Organizacion KittenML en Hugging Face: https://huggingface.co/KittenML
- PageEcho (app de lectura offline para iOS/iPadOS): https://page-echo.com
- PageEcho en App Store: https://apps.apple.com/app/id6755965837
