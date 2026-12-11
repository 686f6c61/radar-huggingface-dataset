# TheStageAI/cohere-transcribe-2.0-nano

## Resumen

Cohere Transcribe 2.0 Nano (on-device) es una distribucion empaquetada y comprimida del modelo de reconocimiento automatico del habla Cohere Transcribe 2.0 Nano, desarrollado originalmente por Cohere Labs y adaptado por TheStage AI para ejecucion local en dispositivos Apple (macOS e iOS) y Android. El modelo realiza transcripcion de voz a texto con 456 millones de parametros, cubre 14 idiomas (arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino) y acepta audio mono a 16 kHz.

La relevancia de este paquete reside en su enfoque on-device: TheStage AI ha convertido los pesos originales a formato Core ML, con archivos precompilados por chip para aprovechar el Neural Engine de Apple Silicon, y ofrece tambien una compilacion Hexagon NPU para Android. Esto permite inferencia totalmente local, sin enviar audio a la nube, algo critico para aplicaciones de dictado, accesibilidad o asistentes de voz con requisitos de privacidad.

El modelo soporta dos modos de transcripcion: verbatim (conserva muletillas y palabras repetidas) y clean (las elimina), ademas de marcas de tiempo por palabra derivadas de las cabeceras de alineacion propias del modelo. El audio de cualquier duracion se procesa en ventanas de 10 y 30 segundos que el SDK cose automaticamente. La licencia del modelo base es Apache-2.0, aunque los motores empaquetados en este repositorio estan cifrados y requieren un token de acceso de TheStage AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de Cohere Labs; empaquetado Core ML y Hexagon NPU) |
| Parametros totales | 456M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio procesado en ventanas de 10 s y 30 s) |
| Tipos de cuantizacion | no disponible (motores comprimidos y cifrados; Core ML pack y archivos precompilados por chip) |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh, mas modo `auto` |
| Licencia | apache-2.0 (modelo base); motores del repo cifrados y sujetos a token de acceso |
| Formato de pesos | Core ML (`.thestage`) para Apple; build Hexagon NPU para Android |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Cohere Transcribe 2.0 Nano en la informacion proporcionada. La model card indica que el modelo incorpora cabeceras de alineacion propias para generar marcas de tiempo por palabra, y que el procesamiento de audio largo se realiza mediante ventanas de 10 y 30 segundos cosidas por el SDK. El paquete de TheStage AI es una conversion cuantizada y comprimida del modelo original, con artefactos Core ML precompilados por chip para Apple Silicon y una compilacion para el NPU Hexagon de Qualcomm en Android.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Transcripcion de voz a texto en 14 idiomas, con deteccion automatica de idioma mediante el valor `auto` (aunque no informa de que idioma ha detectado).
- Dos modos de transcripcion: `.VERBATIM` (por defecto, conserva muletillas y palabras repetidas) y `.CLEAN` (las elimina).
- Marcas de tiempo por palabra generadas a partir de las cabeceras de alineacion del propio modelo.
- Procesamiento de audio de cualquier duracion mediante ventanas de 10 y 30 segundos cosidas por el SDK.
- Entrada de audio mono a 16 kHz en formato Float.
- Inferencia completamente local en dispositivo (Neural Engine en Apple Silicon, Hexagon NPU en Android).
- No soporta texto previo ni listas de palabras clave como contexto (los campos correspondientes no tienen efecto).

## Casos de uso

- Dictado por voz en aplicaciones iOS y macOS: el modelo se integra mediante `CohereTranscribePipeline` del SDK de TheStage y transcribe en local, sin enviar audio a servidores, lo que resulta adecuado para apps de productividad con requisitos de privacidad.
- Subtitulado y transcripcion de reuniones en Android: la build Hexagon NPU permite transcribir audio de cualquier duracion en ventanas cosidas, con marcas de tiempo por palabra utiles para generar subtitulos sincronizados.
- Accesibilidad para personas con discapacidad auditiva: la transcripcion en tiempo real en el dispositivo y el modo `.CLEAN` facilitan la lectura de conversaciones sin ruido de muletillas.
- Asistentes de voz sin conexion: al ejecutarse enteramente en el dispositivo, el modelo es adecuado para entornos sin red o con connectividad intermitente, como aplicaciones de campo o industria.
- Notas de voz y actas automaticas: el modo `.VERBATIM` conserva el contenido literal de la grabacion, mientras que `.CLEAN` genera texto listo para publicar en documentos o correos.
- Transcripcion multilingue en centros de atencion al cliente: con 14 idiomas y modo `auto`, el modelo puede transcribir llamadas de usuarios en distintos idiomas sin configuracion manual por llamada.
- Aplicaciones de aprendizaje de idiomas: las marcas de tiempo por palabra y la transcripcion literal permiten comparar la pronunciacion del usuario con el texto esperado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en dispositivo Apple: Neural Engine de Apple Silicon (macOS e iOS), con archivos Core ML precompilados por chip. Requiere SDK 1.6.3 o superior y revision `v1.6.3`.
- Inferencia en Android: NPU Hexagon de Qualcomm, mediante la build `subscription/android/hexrt`.
- VRAM estimada: no disponible (el modelo se ejecuta en NPU, no en GPU discreta).
- GPU recomendadas: no aplica; el despliegue esta orientado a Neural Engine y Hexagon NPU.
- No se proporcionan opciones de despliegue con vLLM, llama.cpp, Ollama o TGI; el unico mecanismo soportado es el SDK de TheStage AI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni comparaciones con otros modelos de reconocimiento automatico del habla.

## Limitaciones y advertencias

- Los motores de este repositorio estan cifrados y no estan pensados para cargarse directamente; requieren un token de acceso de TheStage AI y el SDK correspondiente.
- El paquete no es una release oficial de Cohere; esta producido por TheStage AI.
- Con `language: "auto"` el modelo sigue el audio pero no informa del idioma detectado, lo que limita la trazabilidad en aplicaciones multilingues.
- No admite texto previo ni listas de palabras clave como contexto; esos campos de configuracion no tienen efecto.
- No se han publicado datos sobre sesgos, riesgo de alucinacion o limitaciones de contexto en la informacion disponible.
- La licencia Apache-2.0 aplica al modelo base; el uso de los motores empaquetados puede estar sujeto a las condiciones del SDK de TheStage AI.
- La disponibilidad en Android depende de la version del SDK y de los modelos ASR que esta soporte.

## Enlaces

- [TheStageAI/cohere-transcribe-2.0-nano en Hugging Face](https://huggingface.co/TheStageAI/cohere-transcribe-2.0-nano)
- [Modelo base: CohereLabs/cohere-transcribe-2.0-nano](https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano)
- [Plataforma TheStage AI](https://app.thestage.ai)
- [TheStage Apple SDK](https://github.com/TheStageAI/AppleSDK)
- [TheStage Android SDK](https://github.com/TheStageAI/AndroidSDK)
- [Documentacion de TheStage AI](https://docs.thestage.ai)
- [Coleccion iOS_Android_SDK en Hugging Face](https://huggingface.co/collections/TheStageAI/ios-android-sdk-69a17f4744db23e25ab48be5)
- [TheStageAI en X](https://x.com/TheStageAI)
- Contacto: contact@thestage.ai
