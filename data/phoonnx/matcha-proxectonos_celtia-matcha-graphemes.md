# Phoonnx/matcha-proxectonos_celtia-matcha-graphemes

## Resumen

Matcha-proxectonos_celtia-matcha-graphemes es un modelo de sintesis de voz (text-to-speech) de arquitectura Matcha-TTS, desarrollado originalmente por Proxecto Nos y empaquetado por Phoonnx en formato ONNX para su uso con la libreria phoonnx. El modelo genera audio a partir de texto en gallego (gl-ES) y forma parte de una coleccion de modelos Matcha-TTS adaptados para el ecosistema phoonnx y OVOS.

El modelo resuelve el problema de la sintesis de voz en gallego, un idioma con menos recursos que el castellano o el ingles, ofreciendo una via de integracion sencilla en asistentes de voz y aplicaciones de lectura. Se distribuye como un unico fichero ONNX de aproximadamente 0,1 GB, lo que lo hace ligero y apto para despliegue en entornos con recursos limitados.

La relevancia actual radica en su licencia Apache 2.0 (permisiva para uso comercial), su integracion con el plugin ovos-tts-plugin-phoonnx y su enfoque en un front-end basado en grafemas, que simplifica el pipeline al no requerir un fonemizador externo complejo. No se dispone de informacion sobre el tamano en parametros ni sobre el contexto, ya que se trata de un modelo acustico TTS y no de un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Matcha-TTS (modelo acustico de sintesis de voz) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX; no se documentan variantes) |
| Idiomas soportados | gallego (gl-ES) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (empaquetado para phoonnx) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Matcha-TTS, un modelo acustico de sintesis de voz basado en flow matching condicionado por texto, que genera mel-espectrogramas a partir de la entrada textual y posteriormente se convierte en audio mediante un vocoder. El empaquetado para phoonnx convierte los pesos originales a formato ONNX para permitir inferencia sin dependencias de PyTorch en produccion.

El front-end de texto utiliza `GraphemePhonemizer` de la libreria scriptconv, lo que implica que el modelo opera directamente sobre caracteres del texto (grafemas) en lugar de requerir una conversion fonetica previa. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre el uso de tecnicas de RLHF o DPO, ya que la model card no los detalla. El modelo upstream es `proxectonos/Nos_TTS-celtia-matcha-graphemes`.

## Capacidades

- Sintesis de voz a partir de texto en gallego (gl-ES).
- Generacion de audio en formato WAV mediante la API `synthesize_wav` de phoonnx.
- Entrada basada en grafemas, sin necesidad de fonemizacion manual por parte del usuario.
- Integracion con el ecosistema OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Normalizacion de texto delegada a scriptconv (conversion de script y normalizacion).
- No soporta tool calling, function calling ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de modo thinking, vision ni audio de entrada.
- Capacidad multilingue limitada al gallego; no se documentan otros idiomas.

## Casos de uso

- Asistentes de voz en gallego: el modelo se integra en OVOS mediante el plugin `ovos-tts-plugin-phoonnx`, permitiendo respuestas habladas en gallego en asistentes domesticos o de escritorio.
- Lectura de textos y articulos: se puede usar para convertir contenido escrito en gallego a audio, por ejemplo en aplicaciones de accesibilidad o podcasts automatizados, gracias a su formato ONNX ligero.
- Sistemas de navegacion o avisos por voz: al ser un modelo pequeno (0,1 GB) y ejecutable con ONNX, es adecuado para dispositivos embebidos que necesiten locuciones en gallego.
- Atencion al cliente telefonica automatizada: se puede emplear como capa de sintesis en IVR en gallego, combinado con un sistema de reconocimiento de voz y un motor de dialogo.
- Educacion y aprendizaje de idiomas: permite generar ejemplos de pronunciacion en gallego para materiales didacticos o aplicaciones de aprendizaje.
- Integracion en pipelines de CI/CD para pruebas de audio: al ser un modelo ONNX reproducible, se puede usar para generar audios de referencia en tests automatizados de sistemas de voz.
- Prototipado rapido de interfaces de voz: la instalacion via `pip install --pre phoonnx` y la API de `TTSModelManager` permiten incorporar sintesis en gallego en pocas lineas de codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,1 GB, por lo que la huella de memoria es reducida y probablemente inferior a 1 GB en la mayoria de configuraciones.
- GPU recomendadas: no se especifican; al ser un modelo ONNX ligero, puede ejecutarse en CPU y en GPUs de gama baja.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del repositorio, aunque no se documentan requisitos oficiales.
- Opciones de despliegue: phoonnx (Python y OVOS), con inferencia ONNX; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo TTS de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| proxectonos/celtia-matcha-graphemes (este) | Matcha-TTS | gallego | Apache 2.0 | ONNX | Hugging Face, phoonnx |
| Otros modelos Matcha-TTS de la coleccion Phoonnx | Matcha-TTS | varios | segun upstream | ONNX | Hugging Face |
| Modelos TTS multilingues genericos | no disponible | varios | variable | variable | variable |

No se dispone de datos de rendimiento comparativo ni de parametros de modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta gallego (gl-ES); no se documentan otros idiomas.
- Al ser un modelo TTS, no realiza razonamiento ni generacion de texto; no debe evaluarse como un LLM.
- Riesgo de alucinacion no aplicable en el sentido de texto, pero puede producir pronunciaciones incorrectas ante entradas fuera de dominio o caracteres no normalizados.
- No se documentan sesgos especificos, pero al derivar de un corpus upstream podria heredar sesgos de pronunciacion o de hablantes del dataset original.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo upstream (`proxectonos/Nos_TTS-celtia-matcha-graphemes`) y de los datos de entrenamiento.
- La calidad depende del front-end de grafemas de scriptconv; textos con abreviaturas, numeros o simbolos pueden requerir normalizacion adicional.
- No se documentan requisitos de hardware oficiales ni latencias, lo que dificulta planificar despliegues en produccion.
- El modelo tiene pocas descargas (126) y ningun like, lo que sugiere una validacion comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/matcha-proxectonos_celtia-matcha-graphemes
- Modelo upstream: https://huggingface.co/proxectonos/Nos_TTS-celtia-matcha-graphemes
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion Matcha-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/matcha-tts-6af8ea8f6a5b1af4d985d2ad
