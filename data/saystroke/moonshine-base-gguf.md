# Saystroke/moonshine-base-gguf

## Resumen
Saystroke/moonshine-base-gguf es una redistribución en formato GGUF del modelo de reconocimiento automático del habla Moonshine Base, desarrollado originalmente por UsefulSensors (la familia Moonshine procede de Moonshine AI). Está pensado para transcripción de audio en inglés (ASR) con inferencia local, y se publica como conversión cuantizada en Q8_0 para el runtime transcribe.cpp.

El modelo tiene 61.513.920 parámetros (unos 62 millones) y una licencia MIT, lo que lo hace muy ligero y adecuado para ejecutarse en CPU o GPU de gama baja. La conversión proviene de la conversión GGUF de Handy, redistribuida sin cambios; Saystroke la integra en su aplicación de transcripción tras grabar.

Es relevante porque demuestra la tendencia a empaquetar modelos de voz pequeños en GGUF para transcripción offline en dispositivos de consumo, con un peso en disco de unos 77,5 MB y un WER declarado de 3,26 % en LibriSpeech test-clean (según mediciones upstream, no reproducidas por el publicador).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de reconocimiento automático del habla de la familia Moonshine; detalles de arquitectura no incluidos en la información proporcionada) |
| Parametros totales | 61.513.920 (~62M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (única incluida en el repositorio) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (archivo moonshine-base-Q8_0.gguf, ~77,5 MB en disco) |

## Arquitectura y entrenamiento
No se dispone de detalles de arquitectura en la información proporcionada más allá de que se trata de un modelo de reconocimiento automático del habla de la familia Moonshine, con 61.513.920 parámetros, derivado de UsefulSensors/moonshine-base. El modelo publicado es una cuantización Q8_0 en GGUF obtenida mediante la conversión de Handy y redistribuida sin cambios por Saystroke.

Tampoco se documentan en la model card los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) ni innovaciones técnicas específicas. El runtime indicado es transcribe.cpp, lo que condiciona el formato de pesos y el flujo de inferencia.

## Capacidades
- Reconocimiento automático del habla (ASR) en inglés: transcripción de audio a texto tras la grabación.
- Ejecución local: inferencia en el propio equipo mediante transcribe.cpp, sin depender de servicios en la nube.
- Integración en una aplicación de escritorio: el modelo se descarga y selecciona desde la interfaz de Saystroke ("Models", buscar "Moonshine Base", "Download", "Use").
- Modelo ligero (62M de parámetros, ~77,5 MB en Q8_0): apto para equipos con recursos limitados.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no; solo inglés.
- Otras capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso
- Transcripción de reuniones y notas de voz en local: el modelo convierte grabaciones en inglés a texto sin enviar audio a la nube, lo que reduce riesgos de privacidad y costes de API.
- Dictado por voz en aplicaciones de escritorio: integrado vía transcribe.cpp, permite transcribir después de grabar con un consumo de memoria mínimo gracias a los 62M de parámetros.
- Subtitulado de grabaciones cortas en inglés: útil para generar borradores de subtítulos en flujos de edición de vídeo ligeros.
- Accesibilidad en herramientas ofimáticas: entrada de texto por voz en inglés para personas con dificultades motoras, ejecutándose íntegramente en el equipo del usuario.
- Procesamiento por lotes de archivos de audio en servidores modestos: al ocupar ~77,5 MB en disco y ser un modelo pequeño, se pueden transcribir muchos archivos en CPU sin GPU dedicada.
- Prototipado de pipelines ASR antes de escalar a modelos mayores: sirve como línea base rápida en inglés para validar la integración de transcribe.cpp y el formato GGUF.

## Benchmarks y rendimiento

| Evaluacion | Word error rate |
|---|---:|
| LibriSpeech test-clean | 3,26 % |

Datos tomados de las mediciones upstream citadas en la model card (conversión de Handy); Saystroke indica que no ha reproducido independientemente estas puntuaciones. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: muy baja; el archivo Q8_0 pesa ~77,5 MB, por lo que cabe holgadamente en cualquier GPU de consumo (se debe sumar memoria para el motor y los búferes de audio, según indica la model card).
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU moderna sirve y la inferencia en CPU es viable.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo actual (no se detallan modelos concretos).
- Opciones de despliegue: transcribe.cpp (runtime indicado); también existe la conversión GGUF de Handy como origen. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Saystroke/moonshine-base-gguf | 62M | no disponible | WER 3,26 % en LibriSpeech test-clean (upstream) | MIT | GGUF en Hugging Face |
| UsefulSensors/moonshine-base | 62M | no disponible | modelo base del anterior | no disponible en la información | Hugging Face (modelo original) |
| handy-computer/moonshine-base-gguf | 62M | no disponible | conversión GGUF de referencia | no disponible en la información | Hugging Face (conversión origen) |

No se dispone de datos de otros modelos ASR comparables en la información proporcionada.

## Limitaciones y advertencias
- Solo admite inglés (código de idioma "en"); no es multilingüe.
- Orientado a transcripción tras grabar, no a transcripción en streaming en tiempo real (según la descripción de la aplicación).
- El WER de 3,26 % procede de mediciones upstream y el publicador no lo ha reproducido; puede variar según el audio y el hardware.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación en transcripciones: no cuantificado en la información disponible; cabe esperar errores en audio ruidoso o con acentos no representados en los datos de entrenamiento (no documentado).
- Licencia MIT: permite uso comercial, pero la model card advierte de que el modelo tiene su propia licencia, separada de la licencia MIT de la aplicación Saystroke.
- Se redistribuye sin cambios respecto a la conversión de Handy; conviene verificar el SHA-256 publicado (`7f0027dfd857d310b63a85ef57cadf183da712cc374f85a648f8bc18aaa2efc8`).
- La model card indica que hay que reservar memoria adicional para el motor y los búferes de audio, más allá del tamaño en disco.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Saystroke/moonshine-base-gguf
- Descarga directa del GGUF: https://huggingface.co/Saystroke/moonshine-base-gguf/resolve/main/moonshine-base-Q8_0.gguf?download=true
- Licencia: https://huggingface.co/Saystroke/moonshine-base-gguf/blob/main/LICENSE
- Créditos: https://huggingface.co/Saystroke/moonshine-base-gguf/blob/main/NOTICE
- Modelo original: https://huggingface.co/UsefulSensors/moonshine-base
- Conversión GGUF de Handy (origen): https://huggingface.co/handy-computer/moonshine-base-gguf/blob/3ef112378a8cf46ac8b278d9bfa2d15c846704b8/README.md
- Catálogo de voz de Saystroke: https://huggingface.co/Saystroke/speech-models
- Perfil de Saystroke: https://huggingface.co/Saystroke
