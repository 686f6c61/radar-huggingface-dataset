# ttsfree/mirror-openvoiceos-model-exports-vits-gl_es-paulo-hitz_center-cotovia

## Resumen

`ttsfree/mirror-openvoiceos-model-exports-vits-gl_es-paulo-hitz_center-cotovia` es un espejo (mirror) sin modificaciones del repositorio `OpenVoiceOS-Model-Exports/vits-gl_es-paulo-hitz_center-cotovia`, publicado por el usuario `ttsfree` para que las voces que consume TTSFree4U sigan funcionando si el repositorio original se mueve o desaparece. Contiene un unico fichero de pesos, `model.onnx` (60 333 923 bytes, unos 60 MB), verificado por SHA-256 contra la revision fijada del origen.

El modelo subyacente es un sintetizador de voz VITS entrenado por HiTZ Center (Universidad del Pais Vasco) a partir de `HiTZ/TTS-gl_paulo`, empaquetado para la libreria ONNX de text-to-speech `phoonnx` de OpenVoiceOS Model Exports. Genera habla en gallego (`gl-ES`, voz `hitz/gl_paulo-vits`) y espera como entrada fonemas en el alfabeto Cotovia, el sistema de pronunciacion desarrollado por la Universidade de Santiago de Compostela.

Su relevancia es de infraestructura mas que de investigacion: es un artefacto pequeno (60 MB), en formato ONNX listo para navegador, con licencia Apache-2.0, pensado para sintetizar voz gallega en asistentes y aplicaciones web. Conserva las atribuciones originales y no anade ninguna licencia nueva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (text-to-speech end-to-end, variable inference with stochastic duration prediction) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS; sin ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible (se distribuye un unico `model.onnx`) |
| Idiomas soportados | Gallego (`gl-ES`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model.onnx`, 60 333 923 bytes, SHA-256 `e3f7093ba0e0b3d7abeb7996541544a106807a4930e533f0f71299e143dc8401`) |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz end-to-end que combina un codificador de texto, un prior variacional condicionado por duraciones, un bloque de normalizing flows y un decoder generativo (HiFi-GAN) para producir audio directamente a partir de fonemas. Incluye prediccion estocastica de duraciones y alineamiento monotono, lo que permite sintetizar con una sola pasada y sin pipeline externo de vocoder.

El modelo original es `HiTZ/TTS-gl_paulo`, desarrollado por HiTZ Center; el export ONNX para `phoonnx` lo realiza OpenVoiceOS Model Exports. La entrada de texto no se procesa con un tokenizador aprendido, sino con el fonemizador `CotoviaPhonemizer` de `scriptconv` (extra `scriptconv[gl]`), que normaliza el texto y lo convierte a fonemas Cotovia. No se dispone de datos sobre volumen de corpus, horas de audio de entrenamiento, composicion del dataset ni uso de tecnicas de ajuste como RLHF/DPO, dado que el autor no los publica en esta ficha. El frontend de pronunciacion esta portado de `pycotovia`/Cotovia (GPL-3.0-or-later), lo que conviene tener en cuenta al integrarlo.

## Capacidades

- Sintesis de voz (text-to-speech) en gallego `gl-ES` con la voz `hitz/gl_paulo-vits`.
- Conversion texto a fonemas Cotovia mediante `scriptconv` (extra `scriptconv[gl]`).
- Generacion de audio WAV mediante `phoonnx` en Python y en OVOS (plugin `ovos-tts-plugin-phoonnx`).
- Ejecucion con ONNX (orientada a navegador y a entornos ligeros, segun el propio empaquetado de OpenVoiceOS Model Exports).
- Integracion como modulo TTS en asistentes OVOS/Mycroft mediante configuracion en `mycroft.conf`.
- No dispone de: tool calling, function calling, razonamiento multi-paso, generacion de texto, vision ni audio de entrada; no es un LLM.

## Casos de uso

- Asistentes de voz en gallego sobre OVOS/Mycroft: se selecciona `hitz/gl_paulo-vits` en `mycroft.conf` y el asistente responde oralmente a las consultas del usuario con voz gallega.
- Aplicaciones web con TTS en el navegador: al ser un ONNX de 60 MB, puede cargarse y ejecutarse con el runtime de ONNX Runtime Web para leer textos dinamicos sin depender de un backend de sintesis.
- Lectura de noticias o articulos en gallego: se normaliza el texto con `scriptconv` y se sintetiza frase a frase en WAV para un reproductor o podcast generado.
- Accessibilidad para personas con discapacidad visual: lectura en voz alta de menus, avisos y contenidos de una aplicacion en gallego usando la API de `phoonnx`.
- Generacion de avisos y locuciones para sistemas de megafonia y transporte en Galicia: con un modelo de 60 MB y una dependencia Python ligera se puede desplegar en hardware modesto.
- Prototipos de investigacion sobre TTS gallego: sirve como linea base VITS frente a la que comparar otros modelos o ajustes finos de la voz `paulo`.
- Preservacion de artefactos: al ser un espejo con hashes SHA-256 documentados, permite reproducir y auditar el audio generado por TTSFree4U frente a una revision fijada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la ficha; por el tamano del fichero (60 MB) cabe en CPU y en GPU de gama baja sin problema.
- GPU recomendadas: cualquier GPU con soporte ONNX Runtime; no hay requerimientos especificos publicados. Cabe en CPU.
- Cabe en GPU de consumo: si, en cualquier GPU consumer (incluso integradas con ONNX Runtime CPU).
- Opciones de despliegue: `phoonnx` (Python y OVOS), ONNX Runtime (incluido entorno web); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo TTS).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este mirror (`vits-gl_es-paulo-hitz_center-cotovia`) | VITS (ONNX) | no disponible (fichero 60 MB) | `gl-ES` | Apache-2.0 | Hugging Face |
| `HiTZ/TTS-gl_paulo` (origen) | VITS | no disponible | `gl-ES` | Apache-2.0 | Hugging Face |
| `OpenVoiceOS-Model-Exports/vits-gl_es-paulo-hitz_center-cotovia` | VITS (ONNX) | no disponible (fichero 60 MB) | `gl-ES` | Apache-2.0 | Hugging Face |
| Otros modelos TTS en gallego | no disponible | no disponible | `gl-ES` | no disponible | no disponible |

## Limitaciones y advertencias

- Es un espejo no modificado: el mantenimiento depende del origen; si el repositorio origen cambia, este mirror no se actualiza automaticamente.
- El modelo trabaja con fonemas Cotovia, no con texto plano: sin el fonemizador `scriptconv[gl]` la entrada no es utilizable.
- El frontend de pronunciacion Cotovia esta portado de `pycotovia`/Cotovia bajo GPL-3.0-or-later, mientras que los pesos se declaran Apache-2.0; conviene revisar la compatibilidad de licencias si se redistribuye la cadena completa.
- La unica voz disponible es `hitz/gl_paulo-vits`; no hay variacion de hablantes ni control de estilo.
- Sin informacion sobre sesgos, calidad subjetiva (MOS), cobertura de dominio ni comportamiento ante texto fuera de dominio; al ser un modelo TTS, el riesgo de alucinacion se traduce en pronunciaciones incorrectas o prosodia atipica, no en contenido inventado.
- La licencia de los pesos es Apache-2.0 segun la model card, pero el mirror anade la advertencia de que los derechos permanecen con los autores originales y no se concede licencia nueva.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso productivo publicado por terceros.

## Enlaces

- Hugging Face (este mirror): https://huggingface.co/ttsfree/mirror-openvoiceos-model-exports-vits-gl_es-paulo-hitz_center-cotovia
- Repositorio origen: https://huggingface.co/OpenVoiceOS-Model-Exports/vits-gl_es-paulo-hitz_center-cotovia
- Modelo upstream HiTZ: https://huggingface.co/HiTZ/TTS-gl_paulo
- Coleccion VITS de PhoOnnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Servicio TTSFree4U: https://ttsfree4u.vercel.app
