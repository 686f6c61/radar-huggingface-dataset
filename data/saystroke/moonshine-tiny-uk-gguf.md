# Saystroke/moonshine-tiny-uk-gguf

## Resumen

Moonshine Tiny Ukrainian es una cuantización GGUF del modelo de reconocimiento automático del habla (ASR) Moonshine Tiny en ucraniano, desarrollado originalmente por Moonshine AI (distribuido en Hugging Face bajo la organización UsefulSensors). Este repositorio de Saystroke empaqueta el modelo en formato GGUF Q8_0 para su uso con el runtime transcribe.cpp dentro de la aplicación de dictado local Saystroke. El modelo cuenta con 27 millones de parámetros y está especializado exclusivamente en transcripción de audio en ucraniano (`uk`), lo que lo convierte en una opción muy ligera para inferencia local en dispositivos de consumo.

La relevancia de esta ficha radica en que permite transcripción de voz offline en ucraniano con un peso en disco de apenas 35,5 MB, sin depender de servicios en la nube. El modelo no es de propósito general: no genera texto libre, no razona ni ejecuta código; su única tarea es convertir voz en texto.

La cuantización está redistribuida sin cambios desde la conversión GGUF realizada por handy-computer, y no ha sido verificada de forma independiente por Saystroke.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR de Moonshine AI; arquitectura concreta no detallada en la información proporcionada) |
| Parametros totales | 27.092.736 (≈27 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 |
| Idiomas soportados | ucraniano (uk) |
| Licencia | moonshine-community-license (uso no comercial; requisitos de registro y elegibilidad para uso comercial) |
| Formato de pesos | GGUF (archivo `moonshine-tiny-uk-Q8_0.gguf`) |

## Arquitectura y entrenamiento

No se ha publicado en la información proporcionada el detalle arquitectónico del modelo base Moonshine Tiny Ukrainian (tipo de transformer, mecanismos de atención o datos de entrenamiento). Se conoce que el modelo original es `UsefulSensors/moonshine-tiny-uk` y que esta versión es una cuantización a Q8_0 redistribuida sin modificaciones desde la conversión de handy-computer.

El runtime de destino es transcribe.cpp, un motor de inferencia de transcripción de voz; el modelo está emparejado con la aplicación Saystroke para dictado local. No consta información sobre datos de entrenamiento, composición del corpus, uso de RLHF/DPO ni innovaciones técnicas específicas.

## Capacidades

- Reconocimiento automático del habla (ASR) en ucraniano.
- Transcripción después de la grabación (transcription after recording): el audio se procesa una vez finalizada la captura.
- Inferencia local en el ordenador del usuario mediante el runtime transcribe.cpp.
- Integración con la aplicación Saystroke: búsqueda del modelo en el catálogo, descarga y uso desde la interfaz.
- No soporta generación de texto libre, razonamiento, código, matemáticas, visión ni tool calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada a un único idioma (`uk`).

## Casos de uso

- Dictado personal en ucraniano: el usuario graba una nota o texto oral y obtiene la transcripción localmente con un modelo de 35,5 MB, sin enviar audio a la nube.
- Actas de reuniones en ucraniano: grabación de reuniones para transcripción posterior mediante el flujo "transcription after recording" de Saystroke.
- Accesibilidad para personas con discapacidad motriz: sustitución de la entrada por teclado mediante voz en aplicaciones de escritura.
- Documentación de campo sin conectividad: periodistas, investigadores o trabajadores en zonas sin red que necesitan transcribir entrevistas en ucraniano en un portátil.
- Integración en pipelines de transcripción por lotes: conversión de archivos de audio en ucraniano a texto usando transcribe.cpp en servidores con CPU.
- Prototipos de aplicaciones de voz para el mercado ucraniano: embargo de un componente ASR ligero y cuantizado antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Los únicos datos disponibles son las mediciones de reconocimiento del modelo original publicadas por handy-computer, no reproducidas de forma independiente por Saystroke.

| Evaluacion | Word error rate |
|---|---:|
| FLEURS · uk | 18,76 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. En tareas de ASR, un WER más bajo es mejor; los resultados deben compararse sobre el mismo idioma y conjunto de prueba.

## Requisitos de hardware

- El archivo GGUF Q8_0 ocupa 35,5 MB en disco; requiere memoria adicional para el motor transcribe.cpp y los búferes de audio.
- Con 27 M de parámetros, la inferencia puede ejecutarse en CPU; no es imprescindible GPU.
- GPU recomendadas: no disponible (al ser un modelo tan pequeño, cualquier GPU moderna, incluida una RTX 4090, sería sobredimensionada).
- Cabe en cualquier GPU de consumo, en iGPU e incluso en dispositivos móviles; el límite práctico lo marca el soporte del runtime transcribe.cpp.
- Opciones de despliegue: transcribe.cpp (runtime de destino) y la aplicación Saystroke; no consta soporte específico para vLLM, llama.cpp, Ollama o TGI en la información proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Saystroke/moonshine-tiny-uk-gguf | ≈27 M | no disponible | WER 18,76 % en FLEURS · uk | moonshine-community-license | Hugging Face (GGUF Q8_0) |
| UsefulSensors/moonshine-tiny-uk | ≈27 M | no disponible | no disponible | moonshine-community-license | Hugging Face (modelo base) |
| handy-computer/moonshine-tiny-uk-gguf | ≈27 M | no disponible | WER 18,76 % en FLEURS · uk (fuente de las mediciones) | moonshine-community-license | Hugging Face (GGUF) |

No se dispone de datos de otros modelos ASR comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no disponible; en ASR, el WER de 18,76 % en FLEURS · uk implica errores de sustitución, inserción o borrado en la transcripción que conviene revisar en producción.
- Limitación de idioma: únicamente ucraniano (`uk`).
- Licencia: moonshine-community-license, de uso no comercial; para uso comercial es necesario consultar los requisitos de registro y elegibilidad.
- Los resultados de calidad no han sido reproducidos de forma independiente por Saystroke; provienen de la conversión de handy-computer.
- La cuantización Q8_0 puede introducir pequeñas diferencias respecto al modelo base de precisión completa.
- Es un modelo exclusivamente ASR: no debe emplearse en tareas de generación de texto, razonamiento o código.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Saystroke/moonshine-tiny-uk-gguf
- Descarga del GGUF: https://huggingface.co/Saystroke/moonshine-tiny-uk-gguf/resolve/main/moonshine-tiny-uk-Q8_0.gguf?download=true
- Licencia: https://huggingface.co/Saystroke/moonshine-tiny-uk-gguf/blob/main/LICENSE
- Créditos: https://huggingface.co/Saystroke/moonshine-tiny-uk-gguf/blob/main/NOTICE
- Modelo base: https://huggingface.co/UsefulSensors/moonshine-tiny-uk
- Conversión GGUF original: https://huggingface.co/handy-computer/moonshine-tiny-uk-gguf
- Catálogo de modelos de voz de Saystroke: https://huggingface.co/Saystroke/speech-models
- Perfil del autor: https://huggingface.co/Saystroke
