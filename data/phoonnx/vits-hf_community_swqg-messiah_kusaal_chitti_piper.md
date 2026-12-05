# Phoonnx/vits-hf_community_swqg-messiah_kusaal_chitti_piper

## Resumen

El modelo `vits-hf_community_swqg-messiah_kusaal_chitti_piper` es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura VITS, empaquetado por Phoonnx para su uso con la librería ONNX `phoonnx`. El modelo original procede de `swqg-messiah/kusaal_chitti_piper`, desarrollado por el autor swqg-messiah, y ha sido adaptado al formato ONNX para facilitar su despliegue en Python y en el ecosistema OVOS.

Se trata de un modelo específico para inglés estadounidense (`en-US`) que recibe como entrada fonemas en alfabeto IPA generados mediante espeak-ng. Su relevancia radica en que forma parte de la colección de voces VITS empaquetadas por Phoonnx, lo que permite integrarlo en asistentes de voz open source y en el ecosistema OVOS con una configuración mínima.

El repositorio es de pequeño tamaño (aproximadamente 0,1 GB), lo que refleja la ligereza típica de los modelos VITS orientados a inferencia en tiempo real. La licencia es MIT, lo que facilita su uso comercial y su integración en productos derivados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto) |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | ingles estadounidense (`en-US`) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak en alfabeto IPA |
| Tamano del repositorio | ~0,1 GB |
| Libreria | phoonnx |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura VITS, un modelo generativo de extremo a extremo para síntesis de voz que combina un codificador de texto, un prior variacional y un decodificador basado en flujos normalizadores y un generador adversarial (GAN). Esta arquitectura permite generar audio de forma directa a partir de fonemas sin necesidad de un vocoder separado, lo que reduce la latencia y simplifica el despliegue.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO (no aplicables habitualmente en TTS). El modelo original fue entrenado por swqg-messiah y posteriormente empaquetado por Phoonnx en formato ONNX para su uso con la librería `phoonnx`. La entrada de texto se procesa mediante `scriptconv`, que normaliza el texto y lo convierte a fonemas IPA usando `EspeakPhonemizer` del módulo `scriptconv_copyleft.phonemizers.mul`.

## Capacidades

- Síntesis de voz a partir de texto en inglés estadounidense (`en-US`).
- Generación de audio en formato WAV mediante la API de `phoonnx`.
- Fonemización basada en espeak-ng (o en el port espyak como alternativa).
- Integración con el ecosistema OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecución en navegador a través de `phoonnx.js` con entrada espeak o unicode.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales (es un modelo exclusivamente TTS).

## Casos de uso

- Asistentes de voz en OVOS: el modelo se integra directamente mediante el plugin `ovos-tts-plugin-phoonnx` y se selecciona en `mycroft.conf`, permitiendo dotar de voz a un asistente doméstico open source con configuración mínima.
- Síntesis de voz en aplicaciones Python: mediante `TTSModelManager` y el método `synthesize_wav`, se puede generar audio WAV a partir de texto en scripts y servicios backend.
- Lectura de textos en inglés en aplicaciones de accesibilidad: al ser un modelo ligero (~0,1 GB), puede ejecutarse en dispositivos con recursos limitados para convertir texto en voz.
- Generación de avisos y notificaciones habladas: útil en sistemas de automatización del hogar o domótica que necesiten reproducir mensajes cortos en inglés.
- Síntesis de voz en el navegador: mediante `phoonnx.js`, se puede integrar en aplicaciones web sin necesidad de backend, usando la demo disponible en tigregotico.pt/demo.
- Prototipado de interfaces conversacionales: permite validar rápidamente flujos de voz en inglés antes de invertir en modelos TTS comerciales de mayor calidad.
- Pruebas de integración en pipelines de CI/CD para verificar que la cadena texto-fonema-audio funciona correctamente con espeak-ng.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; al tratarse de un modelo ONNX de ~0,1 GB, la inferencia puede ejecutarse en CPU sin GPU dedicada.
- GPU recomendadas: no se especifican; por el tamaño del modelo, cualquier GPU consumer (por ejemplo, RTX 3060 o superior) sería más que suficiente, aunque no es necesaria.
- Cabe en GPU consumer: sí, con holgura, dado el reducido tamaño del repositorio.
- Opciones de despliegue: `phoonnx` (Python), `ovos-tts-plugin-phoonnx` (OVOS), `phoonnx.js` (navegador).
- Latencia y throughput: no disponibles; los modelos VITS suelen ofrecer inferencia en tiempo real o más rápida en CPU, pero no se aportan cifras concretas.
- Requiere espeak-ng instalado en el sistema (por ejemplo, `apt install espeak-ng`) o el extra `phoonnx[espeak]` que incluye el port espyak.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| vits-hf_community_swqg-messiah_kusaal_chitti_piper | VITS | en-US | MIT | ONNX | Hugging Face |
| Otras voces de la coleccion VITS de Phoonnx | VITS | variable (segun voz) | variable | ONNX | Hugging Face (coleccion VITS) |
| Modelos Piper estandar | VITS | varios | MIT (mayoria) | ONNX | Hugging Face / GitHub |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. La comparativa se limita a aspectos estructurales y de licencia.

## Limitaciones y advertencias

- Solo soporta inglés estadounidense (`en-US`); no es multilingüe.
- La calidad de la síntesis depende de la fonemización con espeak-ng; si se usa espyak, algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras.
- Requiere la instalación de espeak-ng o del extra `phoonnx[espeak]` para funcionar correctamente.
- No se dispone de información sobre sesgos en el dataset de entrenamiento ni sobre tasas de alucinación (no aplicable en el mismo sentido que en modelos de lenguaje, pero puede generar pronunciaciones incorrectas).
- La licencia MIT permite uso comercial, pero se recomienda verificar la procedencia de los datos de entrenamiento originales del modelo upstream.
- El modelo es de tamaño reducido y puede no alcanzar la naturalidad de modelos TTS comerciales más grandes.
- No se han publicado métricas objetivas (MOS, WER) en la información disponible.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/Phoonnx/vits-hf_community_swqg-messiah_kusaal_chitti_piper)
- [Modelo upstream: swqg-messiah/kusaal_chitti_piper](https://huggingface.co/swqg-messiah/kusaal_chitti_piper)
- [Repositorio phoonnx](https://github.com/TigreGotico/phoonnx)
- [Repositorio scriptconv](https://github.com/TigreGotico/scriptconv)
- [Repositorio phoonnx.js](https://github.com/TigreGotico/phoonnx.js)
- [Demo en navegador](https://tigregotico.pt/demo)
- [Coleccion VITS de Phoonnx](https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65)
