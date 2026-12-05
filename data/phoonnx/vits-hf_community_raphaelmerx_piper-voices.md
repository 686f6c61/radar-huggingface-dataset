# Phoonnx/vits-hf_community_raphaelmerx_piper-voices

## Resumen

El modelo `Phoonnx/vits-hf_community_raphaelmerx_piper-voices` es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura VITS, empaquetado por Phoonnx en formato ONNX para su uso con su librería de TTS. El modelo original procede de `raphaelmerx/piper-voices`, concretamente de la voz `tdt_TL/joao/medium`, y ha sido adaptado para funcionar dentro del ecosistema phoonnx, que lo integra tanto en Python como en el asistente de voz OVOS.

La relevancia de este modelo radica en su empaquetado específico: convierte una voz Piper del ecosistema original a un formato ONNX consumible por phoonnx, una librería de TTS centrada en inferencia ligera. El modelo está pensado para síntesis de voz en la lengua `tdt-TL` (tetun-dili, la variante de Timor Oriental), un idioma de bajos recursos para el que existen pocos recursos de TTS disponibles.

El repositorio es de pequeño tamaño (0,1 GB), lo que refleja que se trata de una voz individual y no de un modelo fundacional de gran escala. La licencia es MIT y el pipeline declarado es text-to-speech. No se dispone de información sobre el número de parámetros, la longitud de contexto ni los datos de entrenamiento en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | `tdt-TL` (tetun-dili, Timor Oriental) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak, alfabeto IPA |
| Tamaño del repositorio | 0,1 GB |
| Libreria | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura VITS, un modelo generativo de síntesis de voz de extremo a extremo que combina un codificador de texto, un prior variacional y un decodificador generativo basado en flujos normalizadores y un vocoder HiFi-GAN integrado. VITS se caracteriza por generar audio de forma directa a partir de fonemas sin necesidad de un vocoder separado en tiempo de inferencia, lo que reduce la latencia y simplifica el despliegue.

El modelo procede de la voz `joao` de calidad `medium` del proyecto `raphaelmerx/piper-voices`, dentro de la rama `tdt/tdt_TL`. La entrada de texto se convierte a fonemas mediante espeak-ng (o su port espyak) y se representa en alfabeto IPA. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO, ya que la model card no los detalla. El empaquetado para phoonnx consiste en la exportación a ONNX y la integración con la librería `scriptconv` para la normalización de texto y la fonemización.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto en `tdt-TL`, convirtiendo el texto a fonemas espeak en alfabeto IPA.
- Generación de audio en formato WAV mediante la API `synthesize_wav` de phoonnx.
- Integración con el asistente de voz OVOS a través del plugin `ovos-tts-plugin-phoonnx`.
- Ejecución en Python mediante `TTSModelManager` y en el navegador mediante `phoonnx.js` con entrada espeak o unicode.
- Soporte de fonemización mediante espeak-ng o el port espyak (con posibles diferencias fonéticas que pueden provocar errores de pronunciación).
- No se dispone de información sobre tool calling, agentes, razonamiento multi-paso ni capacidades multimodales, ya que es un modelo exclusivamente de TTS.

## Casos de uso

- Síntesis de voz para la lengua tetun-dili en aplicaciones de accesibilidad: el modelo permite convertir texto escrito en `tdt-TL` a audio, lo que resulta adecuado para lectores de pantalla y herramientas de accesibilidad dirigidas a hablantes de Timor Oriental, un idioma con escasos recursos de TTS.
- Asistente de voz en OVOS: mediante el plugin `ovos-tts-plugin-phoonnx`, el modelo se integra en el asistente de voz OVOS configurando la voz `piper_community/raphaelmerx/tdt-TL_joao` en `mycroft.conf`, lo que permite respuestas habladas en tetun-dili.
- Generación de audiolibros y contenido educativo: al ser un modelo ligero (0,1 GB) y ejecutable en CPU mediante ONNX, puede procesar lotes de texto para producir narraciones en `tdt-TL` sin necesidad de GPU.
- Síntesis de voz en el navegador: a través de `phoonnx.js`, el modelo puede ejecutarse en el cliente con entrada espeak o unicode, lo que habilita aplicaciones web de TTS sin backend dedicado.
- Localización de contenidos digitales: organizaciones que traducen materiales a tetun-dili pueden generar versiones en audio de documentos, noticias o guías mediante la API de phoonnx.
- Pruebas de pronunciación y lingüística computacional: investigadores del idioma pueden usar el modelo para generar muestras de voz y evaluar la fonemización espeak frente a espyak, detectando discrepancias fonéticas en palabras concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al tratarse de un modelo de 0,1 GB en ONNX, es probable que quepa en memoria de CPU sin GPU, pero no se confirma en la información.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño del repositorio sugiere que podría ejecutarse en hardware modesto, pero no se aportan datos.
- Opciones de despliegue: phoonnx (Python y OVOS), `phoonnx.js` (navegador). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos TTS de este tipo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Phoonnx/vits-hf_community_raphaelmerx_piper-voices | VITS | `tdt-TL` | MIT | ONNX | Hugging Face |
| raphaelmerx/piper-voices (voz original joao medium) | VITS | `tdt-TL` | no disponible en la informacion | Piper | Hugging Face |
| Otras voces VITS de la coleccion Phoonnx | VITS | variables | MIT (segun coleccion) | ONNX | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada. La comparativa se limita a aspectos de arquitectura, licencia y formato.

## Limitaciones y advertencias

- El modelo solo soporta la lengua `tdt-TL`; no es multilingüe y no se debe esperar calidad en otros idiomas.
- La fonemización depende de espeak-ng; si se usa el port espyak, algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras, según advierte la model card.
- No se dispone de información sobre sesgos, riesgo de alucinación (en TTS se traduce en pronunciaciones incorrectas) ni evaluación de calidad subjetiva (MOS).
- La licencia es MIT, lo que permite uso comercial, pero la model card indica que la licencia del release upstream rige sus propios términos; conviene verificar la licencia de la voz original en `raphaelmerx/piper-voices`.
- El modelo tiene 0 descargas significativas y 0 likes, lo que sugiere poca validación por parte de la comunidad; no hay evidencia de uso en producción.
- Al ser un modelo de TTS, no admite tool calling, agentes ni razonamiento; cualquier expectativa en ese sentido es inadecuada.
- La fecha de creación indicada (2026-11-14) es posterior a la fecha actual, lo que puede indicar un error en los metadatos del repositorio; conviene tratarla con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-hf_community_raphaelmerx_piper-voices
- Upstream (voz original): https://huggingface.co/raphaelmerx/piper-voices/tree/main/tdt/tdt_TL/joao/medium
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en vivo: https://tigregotico.pt/demo
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
