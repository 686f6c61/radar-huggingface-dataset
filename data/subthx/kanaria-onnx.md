# subthx/kanaria-onnx

## Resumen

Kanaria v1.0 ONNX es una exportación empaquetada del modelo de reconocimiento automático del habla (ASR) `Parakeet-Inc/kanaria`, publicada por el usuario subthx para su uso con la herramienta SubThx. Se trata de un modelo RNN-T sin estado (stateless) de 262 millones de parámetros, especializado en transcripción de audio en japonés y distribuido bajo licencia Apache-2.0. El repositorio no contiene pesos nuevos ni reentrenamiento: es un reempaquetado de los pesos originales de Parakeet-Inc en formato ONNX.

La relevancia de esta ficha reside en que ofrece una vía de despliegue en producción mediante ONNX Runtime, con variantes de precisión FP16 para GPU (CUDA y DirectML) e INT8 para CPU. El tamaño total del repositorio es de aproximadamente 0,8 GB, lo que facilita su distribución e integración en aplicaciones de escritorio o servicios ligeros de transcripción en japonés.

La arquitectura es un transductor recurrente neuronal (RNN-T) con decodificador sin estado de contexto de dos tokens y joiner con ArgMax fusionado, lo que simplifica el grafo de inferencia. El vocabulario consta de 5.238 tokens. No se dispone de información sobre la longitud de contexto de audio máxima ni sobre los datos de entrenamiento originales en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNN-T (transductor recurrente neuronal) sin estado, exportado a ONNX |
| Parametros totales | 262 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (encoder GPU), INT8 (encoder CPU, q8) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (encoder.fp16.onnx, encoder.q8.onnx, decoder.onnx, joiner.argmax.onnx) |

## Arquitectura y entrenamiento

El modelo base es un RNN-T sin estado de 262 millones de parámetros. La exportación ONNX separa el grafo en cuatro componentes: un encoder (disponible en FP16 de 516 MB para CUDA/DirectML y en INT8 de 252 MB para CPU), un decodificador sin estado con contexto de dos tokens, un joiner con operación ArgMax fusionada que devuelve directamente el token como entero de 64 bits con forma `[B]`, y un fichero `tokens.txt` con el vocabulario de 5.238 tokens. El repositorio incluye además un `manifest.json` con tamaños de fichero y sumas de verificación SHA-256 para descargas verificadas.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas de RLHF, DPO u otras fases de ajuste. Todos los pesos y el entrenamiento pertenecen a Parakeet-Inc bajo licencia Apache-2.0; subthx únicamente realiza el reempaquetado y la exportación. La variante FP16 presenta, según la model card, una variación de CER inferior al 0,06 % respecto a FP32.

## Capacidades

- Reconocimiento automático del habla en japonés (transcripción de audio a texto).
- Decodificación RNN-T con decodificador sin estado de contexto de dos tokens.
- Inferencia en GPU mediante CUDA o DirectML con el encoder FP16.
- Inferencia en CPU con el encoder cuantizado a INT8.
- Salida de tokens directamente como enteros mediante el joiner con ArgMax fusionado.
- Verificación de integridad de descargas mediante SHA-256 en el manifest.
- No se documentan capacidades de traducción, diarización, puntuación automática, tool calling ni agentes.

## Casos de uso

- Transcripción de reuniones en japonés: el modelo convierte audio de voz a texto en aplicaciones de notas, adecuado por su tamaño contenido (262 M) y su disponibilidad en ONNX para integrarse en herramientas de escritorio.
- Subtitulado automático de vídeo en japonés: la variante FP16 permite procesar audio en GPU con CUDA o DirectML, reduciendo la latencia en pipelines de generación de subtítulos.
- Asistentes de voz locales en japonés: el encoder INT8 de 252 MB permite ejecutar la transcripción en CPU sin GPU dedicada, útil para aplicaciones de privacidad que no envían audio a la nube.
- Integración en la herramienta SubThx: el repositorio está empaquetado específicamente para este cliente, con manifest y checksums que facilitan la descarga y verificación automática.
- Servicios de transcripción por lotes: el formato ONNX permite desplegar el modelo con ONNX Runtime en servidores sin dependencias de frameworks de deep learning pesados.
- Investigación en ASR japonés: sirve como referencia reproducible de un RNN-T sin estado en ONNX para comparar latencia y precisión entre FP16 e INT8.
- Aplicaciones de accesibilidad: transcripción en tiempo real de conversaciones en japonés en dispositivos de gama media gracias al bajo consumo del encoder INT8.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente indica que la variante FP16 presenta una variación de CER inferior al 0,06 % respecto a FP32, sin cifras absolutas de CER ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada: el encoder FP16 ocupa 516 MB; con el decodificador y el joiner, la huella total en GPU ronda los 0,6-0,8 GB, aunque no se especifica el pico de memoria durante la inferencia.
- GPU recomendadas: cualquier GPU compatible con CUDA o DirectML; no se detallan modelos concretos. Por el tamaño, cabe holgadamente en GTX 1650, RTX 3050, RTX 4090, A100 o H100.
- Consumer GPU: sí, cabe en cualquier GPU de consumo con al menos 1-2 GB de VRAM libre.
- CPU: la variante INT8 de 252 MB permite inferencia en CPU sin GPU.
- Opciones de despliegue: ONNX Runtime (CUDA, DirectML o CPU) y la herramienta SubThx; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo ASR.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones publicadas en la información proporcionada. Como referencia estructural, se puede comparar con el modelo base del que deriva:

| Modelo | Parametros | Formato | Idioma | Licencia |
|---|---|---|---|---|
| subthx/kanaria-onnx | 262 M | ONNX (FP16/INT8) | ja | Apache-2.0 |
| Parakeet-Inc/kanaria | 262 M | no disponible | ja | Apache-2.0 |
| Whisper (variantes) | no disponible en esta ficha | no disponible | multilingue | MIT |

No se han publicado resultados de benchmarks que permitan una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- El modelo solo soporta japonés; no se documentan otros idiomas.
- No se dispone de información sobre sesgos, datos de entrenamiento ni evaluación de robustez ante acentos o ruido.
- Riesgo de alucinación inherente a los modelos ASR: posibles transcripciones incorrectas en audio con ruido, solapamiento de hablantes o vocabulario técnico.
- No se documenta la longitud máxima de audio procesable ni el comportamiento con audios largos.
- La licencia Apache-2.0 permite uso comercial, pero los derechos de los pesos pertenecen a Parakeet-Inc; conviene conservar la atribución.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del empaquetado.
- La fecha de creación indicada (2026-12-13) es futura respecto a la redacción habitual de fichas; conviene verificar la vigencia del repositorio.
- El uso está orientado a la herramienta SubThx; la integración con otros runtimes ONNX no está documentada explícitamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/subthx/kanaria-onnx
- Modelo base: https://huggingface.co/Parakeet-Inc/kanaria
- Herramienta SubThx: https://github.com/Kellenok/SubThx
