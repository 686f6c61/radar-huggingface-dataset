# RobertasTa/android-lt

## Resumen

Android LT es un paquete de recursos de voz para Android centrado en el lituano, publicado por el desarrollador RobertasTa. No es un unico modelo de lenguaje, sino una distribucion que agrupa dos sistemas de habla: un motor de sintesis de voz (text-to-speech) basado en Piper, derivado del modelo `lt_LT-ingute-medium`, y un motor de reconocimiento automatico del habla (ASR) basado en Parakeet, derivado de `kristijonas/kmynas-parakeet-lt-v4`. El objetivo es dotar a los telefonos Android de una voz lituana y de dictado lituano que funcionan completamente sin conexion.

El repositorio incluye dos aplicaciones Android ya compiladas (una para lectura en voz alta y otra para dictado por teclado), ademas de los pesos en formato ONNX para su uso con la libreria sherpa-onnx. La voz Ingute se distribuye como un modelo Piper de 63 MB, mientras que el modelo de reconocimiento se empaqueta en un archivo de 955 MB en cuantizacion int8. Todo el material esta orientado a accesibilidad y uso cotidiano en el telefono, no a investigacion de modelos fundacionales.

La relevancia de esta ficha es acotada: se trata de un proyecto de nicho linguistico (lituano) y de despliegue en dispositivo, sin benchmarks publicados ni parametros de arquitectura detallados en la informacion disponible. Su interes radica en la integracion practica de TTS y ASR offline en Android mediante sherpa-onnx, y en las correcciones linguisticas especificas (normalizacion de la letra "s" y diccionario de 189.000 formas con silaba tonica) que el autor anade sobre eSpeak NG.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS: Piper (basado en VITS, segun la convencion de Piper); ASR: Parakeet (arquitectura no detallada en la informacion disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelos de habla, no de texto) |
| Tipos de cuantizacion | ASR en int8 (`parakeet-lt-kmynas-int8.zip`); TTS en ONNX sin cuantizacion indicada |
| Idiomas soportados | lituano (lt) |
| Licencia | newgenltu-openrail-d (licencia personalizada, ver LICENSE-VOICE) |
| Formato de pesos | ONNX (`lt_LT-ingute-medium.onnx`), sherpa-onnx; APK para Android; ZIP para el modelo ASR |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna de los modelos base. El componente de sintesis sigue el formato Piper, que emplea modelos acusticos neuronales exportados a ONNX y un frontend fonetico basado en eSpeak NG; el autor anade un `tokens.txt` corregido y un diccionario `lt_dict` con la silaba tonica de 189.000 formas verbales para corregir la acentuacion. El componente de reconocimiento se basa en Parakeet (version `kmynas-parakeet-lt-v4` de kristijonas) y se distribuye cuantizado a int8 para reducir el tamano y permitir la ejecucion en telefono.

No se especifican en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas mas alla del empaquetado para sherpa-onnx y las correcciones linguisticas del frontend TTS (tratamiento de la letra "s" y sustitucion de escrituras no latinas por lectura lituana o descarte).

## Capacidades

- Sintesis de voz en lituano sin conexion, integrable como motor TTS del sistema Android.
- Reconocimiento automatico del habla en lituano sin conexion, con salida de texto en cualquier campo de texto.
- Correccion de acentuacion mediante diccionario de 189.000 formas con silaba tonica.
- Normalizacion de la letra "s" lituana para evitar pronunciaciones erroneas.
- Manejo de texto cirilico y otros alfabetos no latinos: el cirilico se lee con letras lituanas y otros sistemas se omiten.
- Integracion con lectores de pantalla (TalkBack) y lectores de libros y articulos.
- Sin permiso de internet en la aplicacion de dictado, lo que garantiza procesamiento local.
- No se documentan capacidades de tool calling, agentes, vision, audio de entrada mas alla del ASR ni modo de razonamiento.

## Casos de uso

- Accesibilidad para personas con discapacidad visual: la voz Ingute se integra con TalkBack para leer en voz alta notificaciones, menus y contenido de aplicaciones, funcionando sin conexion y con acentuacion corregida.
- Lectura de libros y articulos: cualquier lector que use el motor TTS del sistema puede reproducir textos lituanos con pronunciacion adecuada gracias al diccionario de silaba tonica.
- Dictado en mensajes y notas: la aplicacion Parakeetype LT permite dictar SMS, notas y correos en lituano sin enviar audio a servidores externos.
- Entrada de texto por voz en asistentes conversacionales: el dictado local puede alimentar campos de texto de aplicaciones como ChatGPT, Claude o Gemini, manteniendo el audio en el dispositivo.
- Educacion y aprendizaje del lituano: la sintesis con acentuacion correcta sirve para practicar pronunciacion y para leer materiales didacticos.
- Uso en entornos con conectividad limitada: al no requerir red, ambos motores son adecuados para zonas rurales, viajes o situaciones de roaming.
- Privacidad en entornos sensibles: el dictado sin permiso de internet es apto para notas medicas o personales que no deben salir del telefono.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- TTS: modelo ONNX de 63 MB; cabe holgadamente en cualquier telefono Android 10 o superior.
- ASR: paquete int8 de 955 MB; requiere Android 12 o superior y espacio de almacenamiento suficiente para el modelo y la aplicacion.
- No se especifican requisitos de VRAM ni GPU, ya que el despliegue es en CPU de telefono mediante sherpa-onnx.
- Opciones de despliegue: sherpa-onnx, aplicaciones Android SherpaTTS y Parakeetype, y el runtime Piper para el modelo TTS.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Android LT (este) | TTS + ASR offline | lituano | 63 MB (TTS) + 955 MB (ASR int8) | no aplica | newgenltu-openrail-d | Hugging Face, APK |
| lt_LT-ingute-medium | TTS Piper | lituano | no disponible | no aplica | no disponible | Hugging Face (modelo base) |
| kmynas-parakeet-lt-v4 | ASR Parakeet | lituano | no disponible | no aplica | no disponible | Hugging Face (modelo base) |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia es personalizada (newgenltu-openrail-d) y no equivale a una licencia open source estandar; es necesario revisar LICENSE-VOICE antes de cualquier uso comercial o redistribucion.
- El modelo esta disenado exclusivamente para lituano; el texto en otros idiomas puede leerse de forma incorrecta o descartarse.
- La voz no esta pensada para ruso ni otras lenguas; el autor recomienda usar una voz nativa para esos casos.
- El reconocimiento puede presentar errores en nombres propios, terminologia tecnica o audio con ruido; no se documentan tasas de error.
- No hay benchmarks publicados que permitan estimar calidad objetiva frente a alternativas.
- El proyecto tiene cero descargas y cero likes en el momento de la consulta, lo que sugiere poca validacion externa.
- La instalacion requiere permitir la instalacion de APK de fuentes externas, lo que implica riesgos de seguridad para usuarios no tecnicos.
- No se documentan sesgos especificos, pero al ser un modelo de habla entrenado con datos no descritos, pueden existir sesgos de pronunciacion o vocabulario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RobertasTa/android-lt
- Pagina del proyecto: https://robertasta.github.io/android-lt/en/
- Repositorio GitHub: https://github.com/RobertasTa/android-lt
- Releases (APK): https://github.com/RobertasTa/android-lt/releases/latest
- Licencia de voz: https://huggingface.co/RobertasTa/android-lt/blob/main/LICENSE-VOICE
- Modelo base TTS: https://huggingface.co/RobertasTa/lt_LT-ingute-medium
- Modelo base ASR: https://huggingface.co/kristijonas/kmynas-parakeet-lt-v4
- SherpaTTS (woheller69): https://github.com/woheller69/ttsEngine
- Parakeetype (theScrabi): https://github.com/theScrabi/Parakeetype
- Fuente SherpaTTS con anadidos lituanos: https://github.com/RobertasTa/ttsEngine/tree/ingute
- Fuente Parakeetype con anadidos lituanos: https://github.com/RobertasTa/Parakeetype/tree/lt-build
