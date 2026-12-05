# Phoonnx/vits-pt_br-sage

## Resumen

vits-pt_br-sage es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por el autor srxz bajo el identificador srxz/sage-voice-pt-br y empaquetado por Phoonnx para su librería de inferencia ONNX. El modelo genera audio a partir de texto en portugués de Brasil (pt-BR), tomando como entrada fonemas en alfabeto IPA producidos por espeak-ng. Su relevancia radica en que ofrece una voz TTS ligera y de licencia permisiva (MIT) que puede ejecutarse localmente en entornos Python y en el asistente de voz OVOS.

El repositorio, de apenas 0,1 GB, contiene los pesos en formato ONNX, lo que facilita el despliegue en CPU sin necesidad de GPU dedicada. Está integrado en el ecosistema phoonnx, que gestiona la carga del modelo, la normalización del texto mediante scriptconv y la fonemización con espeak-ng. Es una opción práctica para aplicaciones de lectura en voz alta, asistentes domésticos y generación de audio en portugués brasileño donde el coste computacional y la licencia son factores críticos.

No se dispone de información sobre el número de parámetros, la longitud de contexto ni los datos de entrenamiento en la documentación proporcionada. El modelo se distribuye exclusivamente a través de Hugging Face y su uso principal es la síntesis de voz en tiempo real o por lotes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos ONNX) |
| Idiomas soportados | portugués de Brasil (pt-BR) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) es una arquitectura de síntesis de voz de extremo a extremo que combina un codificador de texto, un prior variacional, un decodificador basado en flujos normalizadores y un discriminador adversarial para el entrenamiento. El modelo genera formas de onda directamente a partir de fonemas, sin necesidad de un vocoder separado. La entrada de texto se convierte a fonemas IPA mediante espeak-ng, y phoonnx se encarga de la normalización previa del texto con scriptconv.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. El modelo card indica que el autor original es srxz y que el modelo se empaquetó para phoonnx, pero no detalla el proceso de entrenamiento ni las innovaciones técnicas más allá de la propia arquitectura VITS.

## Capacidades

- Síntesis de voz a partir de texto en portugués de Brasil (pt-BR).
- Generación de audio en formato WAV mediante la API de phoonnx.
- Fonemización de entrada basada en espeak-ng con alfabeto IPA.
- Integración con el asistente de voz OVOS mediante el plugin ovos-tts-plugin-phoonnx.
- Ejecución en navegador a través de phoonnx.js (con entrada espeak o unicode).
- No soporta tool calling, function calling ni razonamiento multi-paso (es un modelo TTS).
- No dispone de capacidades multimodales más allá del texto a audio.
- No se documentan capacidades multilingües más allá del portugués brasileño.

## Casos de uso

- Lectura de artículos y documentos en portugués de Brasil: el modelo convierte texto plano en audio WAV, adecuado para aplicaciones de accesibilidad y lectura por voz en dispositivos de bajo consumo.
- Asistentes de voz domésticos con OVOS: se integra mediante el plugin ovos-tts-plugin-phoonnx y permite respuestas habladas en portugués brasileño en entornos de domótica.
- Generación de audiolibros y pódcasts: permite sintetizar grandes volúmenes de texto por lotes con una voz consistente y licencia MIT para uso comercial.
- Sistemas de navegación y avisos por voz: la baja latencia esperada de un modelo VITS ligero (0,1 GB) lo hace apto para anuncios en tiempo real en aplicaciones móviles o embebidas.
- Prototipado de interfaces conversacionales: investigadores pueden generar respuestas de voz en portugués sin depender de servicios en la nube, gracias a la ejecución local en CPU.
- Demos web de TTS: mediante phoonnx.js se puede ejecutar el modelo en el navegador para demostraciones interactivas de síntesis de voz en portugués.
- Pruebas de calidad de voz en pipelines de datos: útil para generar muestras de audio en portugués brasileño en experimentos de evaluación de sistemas TTS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo ONNX de 0,1 GB, se espera que funcione en CPU sin GPU dedicada.
- GPU recomendadas: no se especifican; cualquier GPU con soporte ONNX Runtime puede acelerar la inferencia, pero no es un requisito.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer, aunque no se documenta oficialmente.
- Opciones de despliegue: phoonnx (Python), ovos-tts-plugin-phoonnx (OVOS), phoonnx.js (navegador). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo TTS.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Se puede mencionar que existen otros modelos VITS empaquetados para phoonnx en la colección VITS de Hugging Face, pero no se detallan sus especificaciones ni rendimiento.

## Limitaciones y advertencias

- El modelo solo soporta portugués de Brasil (pt-BR); no se documentan otros idiomas.
- La fonemización depende de espeak-ng; si se usa el port espyak, algunos fonemas pueden diferir y provocar pronunciaciones incorrectas.
- No se dispone de información sobre sesgos, riesgo de alucinación (en TTS, errores de pronunciación o entonación) ni limitaciones de contexto.
- La licencia MIT permite uso comercial, pero se recomienda revisar los términos del modelo upstream srxz/sage-voice-pt-br.
- No se documentan métricas de calidad (MOS, WER) ni benchmarks que permitan evaluar su rendimiento frente a alternativas.
- El modelo está empaquetado para phoonnx; su uso fuera de ese ecosistema requeriría adaptar la inferencia ONNX manualmente.
- No se especifican requisitos de hardware ni latencia, lo que limita la planificación de producción.

## Enlaces

- [Hugging Face: Phoonnx/vits-pt_br-sage](https://huggingface.co/Phoonnx/vits-pt_br-sage)
- [Modelo upstream: srxz/sage-voice-pt-br](https://huggingface.co/srxz/sage-voice-pt-br)
- [Repositorio phoonnx](https://github.com/TigreGotico/phoonnx)
- [Repositorio scriptconv](https://github.com/TigreGotico/scriptconv)
- [Repositorio phoonnx.js](https://github.com/TigreGotico/phoonnx.js)
- [Demo en vivo](https://tigregotico.pt/demo)
- [Colección VITS en Hugging Face](https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65)
