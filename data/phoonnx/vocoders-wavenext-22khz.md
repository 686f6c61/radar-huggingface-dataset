# Phoonnx/vocoders-wavenext-22khz

## Resumen

`Phoonnx/vocoders-wavenext-22khz` es un vocoder neuronal empaquetado en formato ONNX para su uso con la librería de síntesis de voz phoonnx. El modelo original, `BSC-LT/wavenext-mel`, procede del Barcelona Supercomputing Center - Language Technologies (BSC-LT) y ha sido redistribuido por Phoonnx junto con el resto de su colección de vocoders. Su función es convertir espectrogramas mel en forma de onda de audio a 22 kHz, completando la segunda etapa de un pipeline TTS de dos fases (acústico + vocoder).

El modelo está orientado exclusivamente al catalán (`ca`), ya que se emplea con las voces catalanas empaquetadas en phoonnx, en concreto la voz `matcha-ca-multispeaker_acoustic-espeak` (OpenVoiceOS/matxa-cat-multispeaker-wavenext-2stage). No es un modelo de lenguaje ni un sistema TTS completo: es un componente de inferencia especializado que el usuario final no invoca directamente, sino que phoonnx descarga y ejecuta de forma automática al seleccionar una voz compatible.

Su relevancia radica en su carácter práctico: ofrece un vocoder WaveNeXt listo para producción en ONNX, con licencia Apache 2.0 y un tamaño de repositorio de 0,1 GB, lo que facilita el despliegue en entornos con recursos limitados y en dispositivos de borde dentro del ecosistema OpenVoiceOS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vocoder neuronal WaveNeXt (basado en `BSC-LT/wavenext-mel`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio, no de texto) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | catalan (`ca`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |
| Frecuencia de muestreo de salida | 22 kHz |
| Entrada | espectrogramas mel |
| Tamano del repositorio | 0,1 GB |
| Libreria | phoonnx |

## Arquitectura y entrenamiento

El vocoder se basa en la arquitectura WaveNeXt, un modelo generativo de forma de onda desarrollado por BSC-LT y publicado originalmente como `BSC-LT/wavenext-mel`. La entrada del modelo son espectrogramas mel y su salida es audio a 22 kHz. Phoonnx ha convertido los pesos al formato ONNX para permitir inferencia portable sin dependencias de frameworks de entrenamiento, lo que reduce la huella de despliegue y facilita la ejecución en CPU.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas específicas más allá de la propia arquitectura WaveNeXt. El modelo card original de BSC-LT no se incluye en la información proporcionada, por lo que los detalles de entrenamiento deben consultarse en el repositorio upstream.

## Capacidades

- Conversión de espectrogramas mel a forma de onda de audio a 22 kHz.
- Integración automática en pipelines TTS de dos etapas gestionados por phoonnx.
- Soporte del idioma catalán a través de las voces compatibles.
- Ejecución en formato ONNX, apta para inferencia en CPU y entornos sin GPU.
- Descarga y uso transparente: phoonnx lo obtiene automáticamente al seleccionar una voz compatible, sin paso de configuración propio.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es un componente puramente acústico.

## Casos de uso

- Síntesis de voz en catalán en asistentes domésticos: se usa como etapa final del pipeline TTS de OpenVoiceOS para convertir los espectrogramas generados por la voz `matcha-ca-multispeaker_acoustic-espeak` en audio reproducible, con una ventana de contexto de audio determinada por el modelo acústico.
- Lectura de textos en catalán en aplicaciones de accesibilidad: al integrarse en phoonnx, permite convertir documentos o notificaciones en audio a 22 kHz sin necesidad de servicios en la nube.
- Despliegue en dispositivos de borde: su formato ONNX y su tamaño de 0,1 GB permiten ejecutarlo en hardware modesto (Raspberry Pi, mini-PC) para aplicaciones de voz offline.
- Generación de audiolibros o contenido narrado en catalán: combinado con el modelo acústico correspondiente, produce audio de calidad aceptable para narración automatizada.
- Prototipado de pipelines TTS multietapa: sirve como referencia para desarrolladores que quieran evaluar la calidad de WaveNeXt frente a otros vocoders de la colección Phoonnx.
- Integración en sistemas de respuesta por voz (IVR) en catalán: al ser un componente ligero y de licencia permisiva, puede incorporarse en flujos de atención telefónica automatizada que requieran síntesis local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; al ser un modelo ONNX de 0,1 GB, es previsible que quepa en memoria de CPU y en GPUs de gama baja, pero no se confirman cifras.
- GPU recomendadas: no disponible; el formato ONNX permite ejecución en CPU sin GPU dedicada.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño del repositorio, aunque no se especifican requisitos oficiales.
- Opciones de despliegue: phoonnx (Python y OVOS) como vía principal; el formato ONNX permite su uso con runtimes ONNX estándar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Frecuencia de salida | Idioma | Licencia | Formato |
|---|---|---|---|---|---|
| `Phoonnx/vocoders-wavenext-22khz` | WaveNeXt | 22 kHz | catalán | Apache 2.0 | ONNX |
| `BSC-LT/wavenext-mel` | WaveNeXt | 22 kHz | no disponible | Apache 2.0 | no disponible |
| Otros vocoders de la colección Phoonnx | diversos | no disponible | según voz | según upstream | ONNX |

La comparación con alternativas de la misma categoría (por ejemplo, HiFi-GAN o Parallel WaveGAN) no puede completarse con datos verificables en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en catalán; no es multilingüe.
- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling.
- Depende de un modelo acústico compatible; sin él, no produce audio útil.
- No se dispone de información sobre sesgos, calidad subjetiva (MOS) ni robustez ante entradas ruidosas.
- Riesgo de artefactos acústicos inherente a los vocoders neuronales; no cuantificado en la documentación disponible.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo upstream `BSC-LT/wavenext-mel` y de la voz asociada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación comunitaria.
- La fecha de creación indicada (2026) es posterior a la fecha habitual de consulta; conviene verificar la vigencia del repositorio.

## Enlaces

- [Hugging Face: Phoonnx/vocoders-wavenext-22khz](https://huggingface.co/Phoonnx/vocoders-wavenext-22khz)
- [Modelo upstream: BSC-LT/wavenext-mel](https://huggingface.co/BSC-LT/wavenext-mel)
- [Colección de vocoders de Phoonnx](https://huggingface.co/collections/Phoonnx/vocoders-6af8eab202014765d7fce3c9)
- [Repositorio phoonnx](https://github.com/TigreGotico/phoonnx)
- [Repositorio scriptconv](https://github.com/TigreGotico/scriptconv)
- [Voz compatible: Phoonnx/matcha-ca-multispeaker_acoustic-espeak](https://huggingface.co/Phoonnx/matcha-ca-multispeaker_acoustic-espeak)
