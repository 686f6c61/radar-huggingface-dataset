# prakharkhatri/dvitts

## Resumen

DviTTS es un modelo de síntesis de voz (text-to-speech) con capacidad de clonación de voz zero-shot para inglés y seis lenguas de la India: hindi, marathi, bengalí, punyabí, guyaratí y odia. Lo desarrolla prakharkhatri y se distribuye con licencia Apache 2.0. El modelo parte de Fun-CosyVoice3-0.5B-2512 de FunAudioLLM (Alibaba) y lo reentrena para emitir identificadores del códec IndiCodec y para hablar las seis lenguas indias mencionadas.

El problema que resuelve es la escasez de sistemas TTS abiertos con cobertura real de lenguas indias y clonación de voz a partir de muestras cortas. Con 3 a 10 segundos de audio de referencia y su transcripción, el modelo lee texto nuevo con esa voz; alternativamente ofrece 18 voces predefinidas con nombre. La arquitectura es un pipeline en cascada: una etapa 1 basada en un modelo de lenguaje de 0,5B parámetros (506.148.480 parámetros totales según los pesos safetensors), una etapa de flow de 130M y un decodificador IndiCodec.

Es relevante ahora porque combina clonación zero-shot, cobertura multilingüe india y una licencia permisiva, con un coste de inferencia contenido: según la model card, corre a 0,37x tiempo real en una GPU A10G. Además, el ecosistema incluye una variante Nano de 110M parámetros en ONNX pensada para CPU de móvil y portátil, lo que amplía los escenarios de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cascada TTS: etapa 1 tipo modelo de lenguaje (base Fun-CosyVoice3-0.5B) + flow de 130M + decodificador IndiCodec |
| Parametros totales | 506.148.480 (pesos safetensors del repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, hi, mr, bn, pa, gu, or |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (tamano del repo: 1,3 GB) |

## Arquitectura y entrenamiento

DviTTS es un sistema TTS en cascada. La etapa 1 parte de Fun-CosyVoice3-0.5B-2512, un modelo de lenguaje de 0,5B parámetros que ya genera habla, y se reentrena para producir identificadores de IndiCodec en lugar de los tokens originales y para cubrir las seis lenguas indias además del inglés. A esta etapa le siguen un módulo de flow de 130M parámetros y el decodificador de IndiCodec, que convierte los identificadores en forma de onda. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

Como innovaciones destacables, el modelo emplea clonación de voz zero-shot a partir de 3 a 10 segundos de audio con su transcripción, y todas las salidas incorporan la marca de agua de AudioSeal. La familia incluye una variante Nano (110M de etapa 1, flow de un solo paso y exportación ONNX) que funciona en CPU sin PyTorch. La integración se distribuye como paquete Python (`dvitts`) con CLI, que instala PyTorch 2.6–2.8 y descarga los pesos de este repositorio en el primer uso; el códec se obtiene de IndiCodec.

## Capacidades

- Síntesis de voz a partir de texto en inglés, hindi, marathi, bengalí, punyabí, guyaratí y odia.
- Clonación de voz zero-shot con 3 a 10 segundos de audio de referencia más su transcripción exacta.
- Selección entre 18 voces predefinidas con nombre mediante el parámetro de voz.
- Clonación entre lenguas: la model card muestra un prompt en hindi generando texto en inglés.
- Salida en formato de audio (WAV) con marca de agua AudioSeal en cada generación.
- Interfaz de línea de comandos (`dvitts`) y API Python (`DviTTS.from_pretrained`).
- Variante Nano con las 18 voces predefinidas para ejecución en CPU y en Android.

## Casos de uso

- Audiolibros y contenido editorial en lenguas indias: el modelo lee texto nuevo con una voz de referencia concreta, lo que permite mantener un narrador consistente a lo largo de un libro en hindi, marathi o bengalí sin grabar cada capítulo.
- Localización de vídeos y cursos: con un prompt de 3 a 10 segundos del ponente original se puede doblar el contenido a otra de las lenguas soportadas conservando el timbre, algo útil para formación corporativa multilingüe.
- Asistentes de voz para atención al cliente: las 18 voces predefinidas permiten desplegar un agente telefónico en inglés e hindi sin necesidad de muestras de voz por cada despliegue.
- Accesibilidad: conversión de texto a voz para lectores de pantalla en lenguas indias donde los sistemas TTS abiertos de calidad son escasos, con la ventaja de que la variante Nano puede ejecutarse en el propio dispositivo.
- Prototipado de doblaje y previsualización: generar pistas de voz temporales para animación o publicidad antes de contratar a un actor de doblaje, usando la clonación zero-shot con una muestra del actor objetivo.
- Integración en aplicaciones Android sin servidor: la variante Nano en ONNX cubre los 18 presets en CPU de teléfono, adecuada para apps de aprendizaje de idiomas o avisos hablados offline.
- Generación de material de evaluación lingüística: crear estímulos de habla controlados en varias lenguas indias para pruebas de reconocimiento o de percepción del habla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente aporta el dato de velocidad de inferencia en una GPU A10G: 0,37x tiempo real para el modelo de este repositorio.

## Requisitos de hardware

- GPU CUDA obligatoria para el modelo de este repositorio; el paquete instala PyTorch 2.6–2.8 (las RTX 50-series requieren 2.7 o superior y no se han probado según la model card).
- Velocidad de referencia: 0,37x tiempo real en una GPU A10G.
- Los ejemplos de la model card se generaron en una RTX 3050 de portátil, por lo que cabe en GPU de consumo.
- VRAM estimada: no disponible de forma explícita; el tamaño del repo es de 1,3 GB, lo que sugiere un consumo moderado, pero no se publica una cifra concreta.
- Despliegue: paquete Python `dvitts` con CLI y API; la variante Nano se distribuye en ONNX para CPU y Android, sin PyTorch.
- En Windows es necesario instalar primero la build CUDA de PyTorch desde el índice oficial y después el paquete.
- Throughput y latencia en otras GPU: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Clonacion | Licencia | Notas |
|---|---|---|---|---|---|
| DviTTS | 0,5B etapa 1 + 130M flow | en, hi, mr, bn, pa, gu, or | Zero-shot, 3–10 s | Apache 2.0 | Marca de agua AudioSeal; variante Nano en CPU |
| Fun-CosyVoice3-0.5B-2512 | 0,5B | no disponible en la informacion | no disponible en la informacion | Apache 2.0 | Modelo base del que parte DviTTS |
| DviTTS-Nano | 110M etapa 1, flow de 1 paso | mismos 7 idiomas | Solo 18 presets | no disponible en la informacion | ONNX, CPU de movil y portatil |

No se dispone de datos de benchmarks para comparar el rendimiento objetivo frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- La clonación de voz exige la transcripción exacta del audio de referencia; una transcripción incorrecta degrada el resultado.
- Riesgo de uso indebido de la clonación: la licencia Apache 2.0 no impone restricciones de uso, por lo que la responsabilidad ética y legal recae en quien despliega el modelo. La marca de agua AudioSeal ayuda a identificar audio generado, pero no impide el abuso.
- No se publican datos de sesgos por lengua, acento o género; las seis lenguas indias tienen cobertura desigual en los corpus públicos habituales, lo que puede trasladarse al modelo.
- Riesgo de alucinación acústica: como todo TTS, puede producir pronunciaciones erróneas en palabras poco frecuentes, nombres propios o mezclas de escritura latina y nativa.
- No se especifican límites de longitud de texto por generación ni de duración del prompt de referencia más allá del rango recomendado de 3 a 10 segundos.
- El modelo principal requiere GPU CUDA; el soporte de CPU queda limitado a la variante Nano con voces predefinidas.
- No hay información publicada sobre cuantizaciones, por lo que no se puede confirmar el comportamiento en precisión reducida.
- Uso comercial permitido por la licencia Apache 2.0, sin condiciones adicionales conocidas; conviene verificar igualmente las condiciones del modelo base Fun-CosyVoice3 y del códec IndiCodec.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/prakharkhatri/dvitts
- Modelo base: https://huggingface.co/FunAudioLLM/Fun-CosyVoice3-0.5B-2512
- Codec IndiCodec: https://huggingface.co/prakharkhatri/IndiCodec
- Variante Nano: https://huggingface.co/prakharkhatri/dvitts-nano
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/prakharkhatri/DviTTS-demo
- Repositorio del paquete: https://github.com/codeprakhar25/dvitts
- Repositorio de la variante Nano: https://github.com/codeprakhar25/dvitts-nano
- Página de muestras: https://codeprakhar25.github.io/dvitts/
- Paper referenciado en los tags: arXiv:2505.17589
