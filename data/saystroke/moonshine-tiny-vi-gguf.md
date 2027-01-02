# Saystroke/moonshine-tiny-vi-gguf

## Resumen

Moonshine Tiny Vietnamese es una cuantización en formato GGUF (Q8_0) del modelo de reconocimiento automático del habla UsefulSensors/moonshine-tiny-vi, orientado exclusivamente al idioma vietnamita. La publica el usuario Saystroke como redistribución de la conversión GGUF ya existente de handy-computer, pensada para ejecutarse en el runtime transcribe.cpp dentro de la aplicación de dictado local Saystroke.

El modelo resuelve la transcripción de voz a texto en vietnamita con un peso muy reducido: 27.092.736 parámetros y un archivo de 35,5 MB en disco. Su relevancia radica en que permite inferencia local en equipos de consumo sin GPU dedicada, con una tasa de error de palabras del 13,37 % en FLEURS vietnamita según las mediciones upstream citadas.

Es importante señalar que no se trata de un modelo entrenado desde cero por Saystroke, sino de una redistribución sin cambios del GGUF de handy-computer, derivado a su vez del modelo base de UsefulSensors. La licencia es la Moonshine AI Community License, con restricciones para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de reconocimiento automático del habla; arquitectura interna no detallada en la información proporcionada) |
| Parametros totales | 27.092.736 (27M) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (única variante publicada en este repositorio) |
| Idiomas soportados | vietnamita (código vi) |
| Licencia | moonshine-community-license (Moonshine AI Community License) |
| Formato de pesos | GGUF (`moonshine-tiny-vi-Q8_0.gguf`) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base. Se trata de un modelo de reconocimiento automático del habla (pipeline `automatic-speech-recognition`) con 27 millones de parámetros, cuantizado a Q8_0 en formato GGUF para su ejecución con transcribe.cpp. El archivo resultante ocupa 35,5 MB en disco.

No se han proporcionado datos sobre el conjunto de entrenamiento, el número de tokens, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO. El modelo deriva de UsefulSensors/moonshine-tiny-vi y la conversión GGUF fue realizada por handy-computer; Saystroke redistribuye esa conversión sin modificaciones. El hash SHA-256 del archivo publicado es `40729a03b6dc5ceaf51ddab399fc8fc74c1b08c655ea610f4a2f49b0e407bc5d`.

## Capacidades

- Transcripción de voz a texto en vietnamita, orientada a la transcripción posterior a la grabación.
- Ejecución local mediante el runtime transcribe.cpp.
- Integración en la aplicación Saystroke (flujo: Models, buscar "Moonshine Tiny Vietnamese", Download y Use).
- No se documentan capacidades de traducción, diarización de hablantes, puntuación, tool calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades multimodales más allá del audio de entrada.

## Casos de uso

- Dictado local en vietnamita: el modelo transcribe grabaciones de voz en el propio equipo del usuario dentro de Saystroke, sin enviar audio a servicios en la nube, gracias a su tamaño de 35,5 MB y a la inferencia con transcribe.cpp.
- Notas de reuniones en vietnamita: permite convertir grabaciones de voz en texto en portátiles sin GPU dedicada, dado el reducido consumo de memoria del archivo Q8_0.
- Subtitulado de contenido en vietnamita: se puede usar para generar transcripciones de audio grabado que después se revisan y ajustan como subtítulos.
- Aplicaciones de accesibilidad: integración en herramientas de escritura por voz para usuarios vietnamitas, aprovechando que el modelo se ejecuta en local y no requiere conectividad.
- Procesamiento por lotes de archivos de audio en vietnamita: el runtime transcribe.cpp permite procesar grabaciones pregrabadas de forma secuencial en equipos modestos.
- Prototipado de asistentes de voz en vietnamita: sirve como componente ASR ligero en pipelines de experimentación donde el presupuesto de memoria es muy limitado.

## Benchmarks y rendimiento

| Evaluacion | Word error rate |
|---|---:|
| FLEURS · vi | 13,37 % |

Estas mediciones provienen del README upstream de handy-computer para esta cuantización, según cita la model card. Saystroke indica explícitamente que no ha reproducido de forma independiente estas puntuaciones. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el archivo Q8_0 ocupa 35,5 MB en disco y la model card advierte de que hay que reservar memoria adicional para el motor transcribe.cpp y los búferes de audio.
- GPU recomendadas: no disponible; el modelo está pensado para inferencia local en CPU dentro de Saystroke.
- Cabe en GPU de consumo: sí, por el tamaño del archivo (35,5 MB), aunque no se especifican GPU concretas compatibles.
- Opciones de despliegue: transcribe.cpp (runtime declarado) y la aplicación Saystroke.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Saystroke/moonshine-tiny-vi-gguf | 27M | no disponible | WER 13,37 % en FLEURS vi (medición upstream) | moonshine-community-license | GGUF Q8_0 en Hugging Face |
| handy-computer/moonshine-tiny-vi-gguf | 27M | no disponible | WER 13,37 % en FLEURS vi (fuente de la medición) | moonshine-community-license | GGUF Q8_0 en Hugging Face |
| UsefulSensors/moonshine-tiny-vi | 27M | no disponible | no disponible | moonshine-community-license | Pesos originales en Hugging Face |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La licencia Moonshine AI Community License restringe el uso a fines no comerciales; antes de un uso comercial hay que comprobar los requisitos de registro y elegibilidad indicados por Moonshine AI.
- El modelo solo soporta vietnamita (código vi); no se documenta cobertura de otros idiomas.
- La tasa de error de palabras del 13,37 % en FLEURS vi implica que aproximadamente una de cada siete palabras puede transcribirse incorrectamente, lo que exige revisión humana en contextos críticos.
- Saystroke no ha reproducido de forma independiente las métricas de calidad; provienen del README upstream de handy-computer.
- El modelo está orientado a la transcripción posterior a la grabación, no a streaming en tiempo real según la información disponible.
- No se dispone de información sobre sesgos, alucinaciones en ASR, longitud máxima de audio ni límites de contexto.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta y un tamaño de repo de 0,0 GB en los metadatos del Hub, lo que puede indicar una publicación reciente o metadatos incompletos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Saystroke/moonshine-tiny-vi-gguf
- Descarga directa del GGUF: https://huggingface.co/Saystroke/moonshine-tiny-vi-gguf/resolve/main/moonshine-tiny-vi-Q8_0.gguf?download=true
- Licencia: https://huggingface.co/Saystroke/moonshine-tiny-vi-gguf/blob/main/LICENSE
- Créditos: https://huggingface.co/Saystroke/moonshine-tiny-vi-gguf/blob/main/NOTICE
- Modelo base: https://huggingface.co/UsefulSensors/moonshine-tiny-vi
- Conversión GGUF upstream (handy-computer): https://huggingface.co/handy-computer/moonshine-tiny-vi-gguf/blob/4944164bf4fd69452ece61247f4a673de51e5a44/README.md
- Perfil del autor: https://huggingface.co/Saystroke
- Catálogo de modelos de voz de Saystroke: https://huggingface.co/Saystroke/speech-models
