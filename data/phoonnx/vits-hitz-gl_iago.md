# Phoonnx/vits-hitz-gl_iago

## Resumen

vits-hitz-gl_iago es un modelo de síntesis de voz (text-to-speech) en gallego, empaquetado en formato ONNX por Phoonnx a partir del modelo original HiTZ/TTS-gl_iago desarrollado por el HiTZ Center (Universidad del País Vasco). Resuelve la conversión de texto a audio para la variante gl-ES, empleando una arquitectura VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech), un modelo generativo end-to-end que combina un codificador de texto, un prior variacional y un decodificador acústico con discriminadores adversariales.

El modelo no es un LLM ni un transformer de lenguaje: es un sistema TTS neuronal que recibe fonemas en el alfabeto Cotovia y produce una forma de onda de audio. Su relevancia radica en que ofrece una voz gallega lista para producción dentro del ecosistema phoonnx/OVOS, con licencia Apache 2.0 y un empaquetado ONNX que simplifica el despliegue sin necesidad de infraestructura de entrenamiento.

El repositorio pesa aproximadamente 0,1 GB y acumula 111 descargas en el momento de la consulta. La información pública disponible sobre parámetros, contexto y datos de entrenamiento es limitada, por lo que varios campos de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (text-to-speech end-to-end, ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica a TTS) |
| Tipos de cuantizacion | no disponible (pesos ONNX empaquetados) |
| Idiomas soportados | gallego (gl-ES) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz end-to-end que integra un codificador de texto, un prior variacional condicionado por alineamiento monotónico y un decodificador de audio basado en flujos normalizadores y un generador HiFi-GAN, entrenado con pérdidas adversariales y de reconstrucción espectral. Esta combinación permite generar audio de forma directa desde fonemas sin un vocoder separado en tiempo de inferencia.

El modelo procede del HiTZ Center y fue entrenado originalmente como TTS-gl_iago; Phoonnx lo ha convertido a ONNX y lo ha integrado en su librería de inferencia. El front-end de texto no forma parte del modelo: phoonnx delega en scriptconv, que normaliza el texto y aplica el fonemizador CotoviaPhonemizer (extra `scriptconv[gl]`) para producir la secuencia de fonemas en el alfabeto Cotovia que consume el modelo. No se dispone de información pública sobre el número de horas de audio, la composición del corpus ni si se aplicaron técnicas de adaptación o fine-tuning adicionales.

## Capacidades

- Síntesis de voz en gallego (gl-ES) a partir de texto escrito.
- Conversión texto a fonemas mediante el fonemizador Cotovia integrado en scriptconv.
- Generación de audio en formato WAV a través de la API de phoonnx (`synthesize_wav`).
- Integración con el asistente OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecución en Python mediante `TTSModelManager` y la voz `hitz/gl_iago-vits`.
- No soporta tool calling, razonamiento multi-paso, visión ni audio de entrada: es exclusivamente un modelo TTS.
- Capacidad multilingüe limitada al gallego; no se documentan otras lenguas.

## Casos de uso

- Lectura de contenidos en gallego: convertir artículos, noticias o documentación a audio para accesibilidad o consumo pasivo, usando la voz `hitz/gl_iago-vits` desde phoonnx.
- Asistentes de voz locales: integrar el modelo en OVOS mediante `ovos-tts-plugin-phoonnx` para dotar de respuesta hablada en gallego a un asistente doméstico sin depender de servicios en la nube.
- Audiolibros y podcast automatizados: generar narraciones en gallego a partir de texto plano, con la ventaja de la licencia Apache 2.0 para uso comercial.
- Señalización y anuncios públicos: producir mensajes de voz pregrabados para transporte, aeropuertos o comercios en comunidades gallegohablantes.
- Aplicaciones educativas: crear materiales de aprendizaje de gallego con pronunciación sintética consistente y reproducible.
- Sistemas de accesibilidad para personas con discapacidad visual: leer pantallas o documentos en gallego en tiempo de ejecución mediante la API Python de phoonnx.
- Pruebas de integración en pipelines CI/CD: validar la síntesis de voz en pruebas automatizadas sin coste de API externa, gracias al formato ONNX y a la licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio pesa 0,1 GB, por lo que el modelo cabe holgadamente en GPUs de gama baja y probablemente en CPU.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es más que suficiente; también es viable en CPU para cargas moderadas.
- Cabe en GPU consumer: sí, con amplio margen.
- Opciones de despliegue: phoonnx (Python), plugin OVOS (`ovos-tts-plugin-phoonnx`); al ser ONNX, puede ejecutarse con ONNX Runtime.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| vits-hitz-gl_iago (este) | VITS | gl-ES | Apache 2.0 | ONNX | Hugging Face (Phoonnx) |
| HiTZ/TTS-gl_iago | VITS | gl-ES | Apache 2.0 | no disponible | Hugging Face (HiTZ) |
| Otros VITS de la colección Phoonnx | VITS | varios | según upstream | ONNX | Hugging Face (Phoonnx) |

La comparación con alternativas específicas de TTS en gallego no está disponible en la información proporcionada. El modelo upstream HiTZ/TTS-gl_iago es la referencia directa; este empaquetado añade compatibilidad ONNX y la integración con phoonnx/OVOS.

## Limitaciones y advertencias

- Es un modelo TTS, no un modelo de lenguaje: no genera texto, no razona y no responde a instrucciones.
- Solo soporta gallego (gl-ES); el texto en otras lenguas producirá una pronunciación incorrecta o fallará en el front-end.
- Depende del fonemizador Cotovia de scriptconv; errores en la normalización del texto afectan directamente a la calidad del audio.
- No se documentan sesgos específicos, pero al ser un modelo entrenado con un corpus limitado puede presentar sesgos de acento, género o registro.
- Riesgo de artefactos acústicos en palabras fuera del vocabulario o en nombres propios.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo upstream HiTZ/TTS-gl_iago antes de producción.
- No se dispone de información sobre el corpus de entrenamiento, por lo que no se puede evaluar la cobertura dialectal dentro del gallego.
- El número de descargas (111) y la ausencia de likes sugieren una validación comunitaria limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-hitz-gl_iago
- Modelo upstream: https://huggingface.co/HiTZ/TTS-gl_iago
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
