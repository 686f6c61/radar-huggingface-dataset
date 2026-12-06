# Phoonnx/vits-en_us-vctk-low-gruut

## Resumen

vits-en_us-vctk-low-gruut es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Mycroft AI para su proyecto Mimic 3 y empaquetado posteriormente por Phoonnx en formato ONNX para su libreria de TTS homonima. El modelo convierte texto en ingles estadounidense a audio, tomando como entrada fonemas generados por el fonemizador gruut en alfabeto IPA.

La relevancia de este modelo radica en su caracter ligero (el repositorio ocupa aproximadamente 0,1 GB) y su integracion con el ecosistema OVOS (Open Voice OS), lo que lo hace adecuado para asistentes de voz embebidos y despliegues con recursos limitados. No se trata de un modelo de lenguaje generativo, sino de un sistema TTS condicionado por texto fonemizado, por lo que sus capacidades se limitan a la sintesis de voz.

La licencia CC-BY-SA-4.0 permite uso comercial con atribucion y compartir bajo la misma licencia, lo que condiciona su redistribucion en productos derivados. El modelo solo soporta ingles estadounidense y no dispone de datos publicos de benchmarks objetivos de calidad de sintesis en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end TTS) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto) |
| Tipos de cuantizacion | no disponible (pesos en ONNX; la model card no detalla variantes) |
| Idiomas soportados | en-US (ingles estadounidense) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX |
| Entrada de texto | Fonemas gruut en alfabeto IPA |
| Autor original | Mycroft AI |
| Empaquetado | Phoonnx |
| Tamano del repositorio | aproximadamente 0,1 GB |

## Arquitectura y entrenamiento

VITS es una arquitectura end-to-end para sintesis de voz que combina un codificador de texto, un prior variacional, un decodificador basado en flujos normalizadores y un discriminador adversarial entrenado con perdidas de reconstruccion y adversariales. Este diseno permite generar audio de forma directa a partir de fonemas sin necesidad de un vocoder separado, lo que reduce la latencia y simplifica el despliegue.

El modelo concreto deriva de la voz `en_US/vctk_low` del repositorio mimic3-voices de Mycroft AI, entrenada sobre el corpus VCTK (Voice Cloning Toolkit). No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de audio, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o ajuste fino adicional. La etiqueta "low" sugiere una variante de menor calidad o tamano dentro de la coleccion de voces de Mimic 3, aunque no se especifica la diferencia tecnica concreta respecto a otras variantes.

## Capacidades

- Sintesis de voz a partir de texto en ingles estadounidense, con salida en formato WAV.
- Conversion de texto a fonemas IPA mediante el fonemizador gruut integrado en la libreria scriptconv.
- Integracion con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Uso programatico en Python a traves de `TTSModelManager` de la libreria phoonnx.
- Ejecucion sobre ONNX Runtime, lo que facilita el despliegue en entornos con CPU y sin GPU dedicada.
- No soporta tool calling, agentes, razonamiento multi-paso ni vision; es un modelo exclusivamente TTS.
- Capacidad multilingue limitada al ingles estadounidense.

## Casos de uso

- Asistentes de voz embebidos en dispositivos con recursos limitados: el modelo, con un repositorio de aproximadamente 0,1 GB y formato ONNX, puede ejecutarse en Raspberry Pi u otros dispositivos de bajo consumo dentro del ecosistema OVOS para leer respuestas del asistente.
- Lectura de notificaciones y alertas en aplicaciones de escritorio: la integracion con phoonnx permite sintetizar mensajes cortos en tiempo real sin depender de servicios en la nube.
- Accesibilidad para personas con discapacidad visual: sintesis de texto de interfaz de usuario o contenido web en ingles estadounidense con latencia baja al ejecutarse localmente.
- Prototipado rapido de interfaces conversacionales: el plugin de OVOS permite seleccionar la voz mediante configuracion JSON en `mycroft.conf`, lo que agiliza la experimentacion con flujos de voz.
- Generacion de avisos pregrabados en sistemas de domotica: el modelo puede sintetizar frases fijas que se reproducen en altavoces conectados, con la ventaja de no requerir conectividad.
- Pruebas de integracion en pipelines de CI para aplicaciones de voz: al ser un modelo ONNX ligero, puede ejecutarse en contenedores sin GPU para validar la sintesis en pruebas automatizadas.
- Educacion y demos de TTS: sirve como ejemplo funcional de un pipeline VITS con fonemizacion gruut para quienes aprenden sobre sintesis de voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del repositorio (aproximadamente 0,1 GB) se espera un consumo de memoria muy reducido, apto para CPU.
- GPU recomendadas: no se especifican; el modelo esta pensado para ejecucion en CPU mediante ONNX Runtime.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano reducido, aunque no se confirma en la model card.
- Opciones de despliegue: libreria phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, y ONNX Runtime como backend.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos que permitan una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Solo soporta ingles estadounidense; no es multilingue.
- Requiere texto fonemizado con gruut en alfabeto IPA; el texto crudo debe pasar por scriptconv para su normalizacion.
- La licencia CC-BY-SA-4.0 obliga a atribuir y a compartir las obras derivadas bajo la misma licencia, lo que puede ser restrictivo para productos comerciales cerrados.
- Al ser un modelo TTS, no genera texto ni razona; no debe evaluarse como modelo de lenguaje.
- No se dispone de informacion sobre sesgos acusticos, calidad subjetiva (MOS) ni robustez ante entradas fuera de dominio.
- La etiqueta "low" sugiere una variante de calidad reducida; se recomienda validar la calidad de sintesis en el caso de uso concreto antes de produccion.
- No se documentan limitaciones de longitud de texto de entrada en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-en_us-vctk-low-gruut
- Repositorio original de la voz: https://github.com/MycroftAI/mimic3-voices/tree/master/voices/en_US/vctk_low
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
