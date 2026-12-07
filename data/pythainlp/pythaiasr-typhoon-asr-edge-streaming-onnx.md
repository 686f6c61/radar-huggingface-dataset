# pythainlp/pythaiasr-typhoon-asr-edge-streaming-onnx

## Resumen

PyThaiASR-typhoon-asr-edge-streaming-onnx es una version en formato ONNX del modelo de reconocimiento automatico del habla (ASR) Typhoon ASR Edge Streaming, desarrollado por Typhoon AI y empaquetado por el equipo de PyThaiASR (pythainlp) para su uso en la libreria pythaiasr. El modelo esta especializado en transcripcion de voz en tailandes (codigo de idioma `th`) y esta disenado para inferencia en streaming sobre dispositivos de borde (edge), lo que implica un enfoque en baja latencia y requisitos de recursos reducidos.

La publicacion en el Hub de Hugging Face se realizo el 7 de diciembre de 2026 y el repositorio ocupa aproximadamente 0,2 GB, un tamano coherente con un modelo compacto orientado a despliegue en produccion. Se distribuye bajo licencia CC BY-SA 4.0, lo que permite uso comercial con atribucion y obliga a compartir las obras derivadas bajo la misma licencia.

El modelo base es `typhoon-ai/typhoon-asr-edge-streaming`, un sistema ASR de Typhoon AI. La model card publicada en el Hub es minima: solo contiene metadatos YAML (licencia, idioma, modelo base, libreria y pipeline tag) sin documentacion tecnica adicional, por lo que gran parte de los detalles de arquitectura y entrenamiento no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR base: typhoon-ai/typhoon-asr-edge-streaming; el detalle arquitectonico no consta en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos exportados a ONNX; el detalle de precision no consta) |
| Idiomas soportados | tailandes (th) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base `typhoon-ai/typhoon-asr-edge-streaming` en la model card proporcionada. Por el nombre del modelo y su proposito (ASR en streaming para edge), se trata de un sistema de reconocimiento del habla optimizado para inferencia en tiempo real con baja latencia, pero no consta si emplea un encoder de tipo transformer, convolucional o hibrido, ni el detalle del decodificador.

Tampoco se dispone de datos sobre el volumen de entrenamiento, la composicion del dataset, el uso de tecnicas de ajuste (RLHF, DPO u otras) ni innovaciones tecnicas especificas. Esta publicacion es una conversion a ONNX del modelo base realizada por el equipo de PyThaiASR; la model card no documenta el proceso de conversion (herramientas usadas, opsets, optimizaciones aplicadas) ni las diferencias de comportamiento respecto al modelo original.

## Capacidades

- Reconocimiento automatico del habla (ASR) en tailandes.
- Inferencia en modo streaming, adecuada para transcripcion en tiempo real.
- Orientacion a dispositivos de borde (edge), con requisitos de recursos reducidos.
- Exportacion a ONNX, lo que permite ejecucion con runtimes ONNX (ONNX Runtime, etc.) en multiplataforma.
- Integracion con la libreria pythaiasr (library_name: pythaiasr).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no aplica (modelo ASR).
- Capacidades multilingues: limitadas al tailandes segun los metadatos.
- Capacidades especiales (vision, audio generativo, thinking mode): no disponible.

## Casos de uso

- Transcripcion en tiempo real de reuniones y llamadas en tailandes: el modo streaming permite emitir texto parcial a medida que llega el audio, lo que resulta adecuado para subtitulado en directo.
- Subtitulado automatico de contenido audiovisual en tailandes: el modelo puede procesar el audio de videos y generar subtitulos sincronizados, con la ventaja del formato ONNX para despliegue en servidores sin GPU dedicada.
- Asistentes de voz en dispositivos de borde: al estar optimizado para edge y exportado a ONNX, puede ejecutarse en dispositivos con recursos limitados (por ejemplo, mini-PC o moviles) para comandos de voz en tailandes.
- Atencion al cliente telefonica: transcripcion de llamadas entrantes en tailandes para su analisis posterior o para alimentar sistemas de resumen automatico, aprovechando el modo streaming para reducir la latencia percibida.
- Accesibilidad: generacion de transcripciones en vivo para personas con discapacidad auditiva en entornos de habla tailandesa, desplegable en navegador o aplicacion de escritorio mediante ONNX Runtime Web.
- Analisis de audio en pipelines de datos: procesamiento por lotes de archivos de audio en tailandes para indexacion, busqueda o mineria de contenido, con la ventaja de que el formato ONNX simplifica el empaquetado en contenedores y servicios.
- Integracion en aplicaciones moviles nativas: el runtime ONNX permite incrustar el modelo en apps iOS/Android para dictado o transcripcion sin conexion, siempre que el hardware del dispositivo lo permita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,2 GB, lo que sugiere un modelo compacto que probablemente quepa en GPU de consumo, pero no se confirma en la model card.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: probable por el tamano del repositorio, aunque no confirmado.
- Opciones de despliegue: ONNX Runtime (CPU y GPU), y por la libreria indicada, pythaiasr. No se documentan otras opciones (vLLM, llama.cpp, TGI no aplican a un modelo ASR).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La model card no incluye comparaciones con otros modelos ASR en tailandes, y no se dispone de datos de rendimiento para establecer una comparativa rigurosa.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en tailandes; no soporta otros idiomas segun los metadatos.
- La model card es minima y no documenta sesgos, tasas de error ni condiciones de evaluacion.
- Riesgo de alucinacion y errores de transcripcion inherente a los sistemas ASR, especialmente con ruido de fondo, acentos o vocabulario especializado; no se dispone de datos de WER.
- Licencia CC BY-SA 4.0: permite uso comercial con atribucion, pero obliga a que las obras derivadas se distribuyan bajo la misma licencia (copyleft). Es preciso revisar las obligaciones antes de integrarlo en productos propietarios.
- El proceso de conversion a ONNX no esta documentado; conviene validar la equivalencia de salidas respecto al modelo base antes de usarlo en produccion.
- No se dispone de informacion sobre el contexto maximo de audio procesable ni sobre el tamano de ventana en streaming.
- Sin descargas ni likes en el momento de la consulta, lo que sugiere poca validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/pythainlp/pythaiasr-typhoon-asr-edge-streaming-onnx
- Modelo base: https://huggingface.co/typhoon-ai/typhoon-asr-edge-streaming
- Organizacion PyThaiASR en Hugging Face: https://huggingface.co/pythainlp
- Organizacion Typhoon AI en Hugging Face: https://huggingface.co/typhoon-ai
