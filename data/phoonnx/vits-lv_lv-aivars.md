# Phoonnx/vits-lv_lv-aivars

## Resumen

vits-lv_lv-aivars es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, empaquetado por Phoonnx para su biblioteca de inferencia ONNX homonima. El modelo original fue entrenado por RaivisDejus (a partir de su repositorio Piper-lv_LV-Aivars-medium) y esta orientado exclusivamente al leton (lv-LV). No es un modelo de lenguaje generativo: es un sistema acustico neuronal que convierte texto en audio, con una unica voz identificada como `piper_community/RaivisDejus/lv-LV_Aivars`.

La relevancia de este modelo reside en su empaquetado para el ecosistema phoonnx/OVOS: permite ejecutar sintesis de voz letona en ONNX Runtime, tanto en Python como en el navegador mediante phoonnx.js, y dentro de asistentes de voz OVOS a traves del plugin `ovos-tts-plugin-phoonnx`. El repositorio ocupa apenas 0,1 GB, lo que lo hace apto para despliegues ligeros en CPU.

La licencia CC0-1.0 (declarada por el autor upstream) elimina restricciones de uso comercial, lo que resulta poco habitual en modelos de voz y facilita su integracion en productos. El front-end de texto depende de espeak-ng para la fonemizacion en alfabeto IPA, con el consiguiente requisito de instalacion de esa dependencia del sistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end TTS) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en formato ONNX) |
| Idiomas soportados | leton (lv-LV) |
| Licencia | cc0-1.0 |
| Formato de pesos | ONNX (libreria `phoonnx`); repositorio de 0,1 GB |
| Entrada de texto | fonemas espeak en alfabeto IPA |
| Voz incluida | `piper_community/RaivisDejus/lv-LV_Aivars` |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

VITS es una arquitectura end-to-end de sintesis de voz que combina un encoder de texto, un prior variacional condicionado por alineamiento monotono (MAS), un decoder generativo y discriminadores adversariales entrenados con perdidas GAN, junto con una perdida de reconstruccion espectrograma-mel y una perdida de duracion. El resultado es un modelo que genera formas de onda directamente a partir de fonemas, sin vocoder externo en la inferencia.

En este caso, el modelo es un reempaquetado: el entrenamiento original corresponde a RaivisDejus/Piper-lv_LV-Aivars-medium, un checkpoint de la familia Piper para leton. Phoonnx lo convierte a ONNX y lo integra en su pipeline, anadiendo el front-end de fonemizacion via espeak-ng. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO (no procede en un modelo TTS). La innovacion tecnica del empaquetado es la portabilidad: inferencia ONNX en Python, en OVOS y en navegador con phoonnx.js.

## Capacidades

- Sintesis de voz a partir de texto en leton (lv-LV), generando audio WAV mediante `synthesize_wav`.
- Fonemizacion de entrada con espeak-ng (alfabeto IPA); tambien admite el port espyak, con posibles divergencias foneticas.
- Integracion nativa en OVOS como plugin `ovos-tts-plugin-phoonnx`, configurable via `mycroft.conf`.
- Ejecucion en navegador mediante phoonnx.js (demo en tigregotico.pt/demo).
- Normalizacion y conversion de texto mediante scriptconv antes de la sintesis.
- Una unica voz de hablante (`lv-LV_Aivars`); no soporta cambio de hablante ni clonacion.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales: es exclusivamente un modelo TTS.

## Casos de uso

- Asistente de voz en OVOS para usuarios letones: el modelo se selecciona como modulo TTS en `mycroft.conf` y permite respuestas habladas en leton dentro de un asistente domestico, gracias a su integracion como plugin oficial.
- Lectura de contenido web o documentos en leton: se puede integrar en un servicio que reciba texto normalizado por scriptconv y devuelva WAV, con un consumo de recursos bajo (repo de 0,1 GB) apto para CPU.
- Accesibilidad para personas con discapacidad visual: sintesis de noticias, articulos o interfaces en leton con una voz unica y estable, desplegable en local sin dependencia de APIs externas.
- Generacion de audiolibros o podcasts automatizados en leton: el pipeline por frases (`synthesize_wav` sobre cada sentencia) permite concatenar fragmentos y producir audio de forma por lotes.
- Sistemas de anuncios publicos o telemetria por voz en leton: integracion en aplicaciones de escritorio o embedded mediante ONNX Runtime, con latencia baja al no requerir GPU.
- Demos y prototipos en navegador: phoonnx.js permite probar la voz en cliente sin backend, util para validar la calidad de la sintesis antes de integrarla en produccion.
- Investigacion en TTS de bajo recurso: al ser CC0 y estar empaquetado en ONNX, sirve como linea base reproducible para comparar voces Piper/VITS en leton.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en la mayoria de despliegues; el modelo es lo bastante pequeno (repo de 0,1 GB) para ejecutarse en CPU con ONNX Runtime.
- GPU recomendadas: no disponibles; no se documenta requisito de GPU. Cualquier GPU con soporte ONNX Runtime (por ejemplo, RTX 4090, A100, H100) podria acelerar la inferencia, pero no hay datos publicados.
- Cabe en GPU consumer: si, por tamano del repositorio; no se especifica el consumo exacto de memoria.
- Opciones de despliegue: `phoonnx` (Python, con extra `[espeak]` o espeak-ng del sistema), `ovos-tts-plugin-phoonnx` (OVOS), `phoonnx.js` (navegador). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a TTS).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Phoonnx/vits-lv_lv-aivars | VITS | leton (lv-LV) | cc0-1.0 | ONNX | Voz unica, empaquetado phoonnx |
| RaivisDejus/Piper-lv_LV-Aivars-medium | VITS (Piper) | leton (lv-LV) | cc0-1.0 | Piper | Modelo upstream del que deriva |
| Otros modelos VITS de la coleccion Phoonnx | VITS | varios | variable | ONNX | Mismo pipeline, distinto idioma/voz |

No se dispone de datos de rendimiento comparativo (MOS, latencia, WER) en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Una sola voz y un solo idioma (leton); no admite multi-hablante ni otros idiomas.
- La calidad depende de espeak-ng: con el port espyak algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras.
- Requiere instalar espeak-ng en el sistema (o el extra `phoonnx[espeak]`), lo que anade una dependencia externa al despliegue.
- Riesgo de pronunciacion incorrecta en palabras extranas, siglas o numeros no normalizados correctamente por scriptconv.
- No hay datos publicados de benchmarks, MOS ni evaluaciones subjetivas; la calidad real debe validarse en el caso de uso concreto.
- Licencia CC0-1.0 declarada por el upstream: permite uso comercial sin atribucion, pero conviene verificar la cadena de licencias del checkpoint original Piper.
- Modelo TTS, no generativo: no debe emplearse para tareas de razonamiento, codigo o agentes.
- Fecha de creacion del repositorio (2026-11-14) y actualizacion (2026-11-25) segun los metadatos; descargas muy bajas (99) y sin likes, lo que sugiere poca validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-lv_lv-aivars
- Modelo upstream: https://huggingface.co/RaivisDejus/Piper-lv_LV-Aivars-medium
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
