# Soothsayer-CK/qwen3-asr-1.7b

## Resumen

Qwen3-ASR-1.7B es un modelo de reconocimiento automático del habla (ASR) de 1.700 millones de parámetros desarrollado por Qwen (Alibaba) y redistribuido en este repositorio por Soothsayer-CK. El modelo original está pensado para transcripción de voz, y esta copia se mantiene específicamente para el proyecto Soothsayer Saga, que descarga los pesos desde este repositorio. La model card indica que se emplea para tailandés, turco, indonesio y malayo.

Este repositorio no aporta pesos nuevos: redistribuye el modelo base en dos formatos cuantizados, GGUF (Q8_0) y ONNX con enteros de 8 bits, este último destinado a CPU sin AVX2. La versión GGUF proviene de handy-computer sin modificaciones, mientras que la versión ONNX se exportó desde el mismo modelo redondeando los pesos a 7 bits por canal (algunas capas se mantienen en float de 16 bits) e incorporando el preprocesado de audio, de modo que acepta audio a 16 kHz directamente.

Su relevancia es práctica: permite ejecutar un modelo ASR de 1,7 B en hardware modesto, incluidos equipos sin AVX2, sin depender del repositorio original de Qwen. La licencia Apache-2.0 facilita su uso comercial y su integración en aplicaciones de transcripción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de reconocimiento automático del habla; componentes encoder y decoder según los ficheros ONNX) |
| Parametros totales | 2.038.078.608 (según metadatos del Hub) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q8_0; ONNX int8 (pesos redondeados a 7 bits por canal, algunas capas en float de 16 bits) |
| Idiomas soportados | tailandés, turco, indonesio y malayo (según la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF, ONNX (con ficheros de datos externos), tokens.txt, prompt.tsv |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo original en la documentación proporcionada. Los ficheros ONNX evidencian una estructura de encoder y decoder: `encoder.int8.onnx` (1,2 MB más 0,33 GB de datos) y `decoder.int8.onnx` (4,0 MB más 2,70 GB de datos), junto con `tokens.txt` y `prompt.tsv` para el vocabulario y las indicaciones de decodificación.

Tampoco se detallan los datos de entrenamiento, el número de tokens, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO. La única innovación técnica documentada en esta copia es la exportación ONNX con preprocesado de audio integrado (entrada a 16 kHz) y cuantización a 7 bits por canal, orientada a CPU sin AVX2. La versión GGUF es la de handy-computer, sin cambios.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) en tailandés, turco, indonesio y malayo.
- Ejecución en CPU sin AVX2 mediante la versión ONNX int8, con preprocesado de audio incluido.
- Ejecución con llama.cpp y otros motores compatibles con GGUF Q8_0.
- Integración en flujos conversacionales (etiqueta `conversational` en el Hub).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües más allá de los cuatro idiomas indicados: no disponible.
- Capacidades especiales (modo thinking, visión, audio de entrada adicional): no disponible.

## Casos de uso

- Transcripción de audio en tailandés en aplicaciones de atención al cliente: el modelo convierte grabaciones o llamadas en texto para su posterior análisis, con la ventaja de ejecutarse en CPU sin AVX2 gracias a la exportación ONNX.
- Subtitulado de vídeo en indonesio y malayo: se procesan pistas de audio a 16 kHz directamente con la versión ONNX, sin necesidad de preprocesado externo.
- Dictado por voz en aplicaciones de escritorio para usuarios de turco: el GGUF Q8_0 (2,19 GB) permite distribución local con llama.cpp en equipos de gama media.
- Integración en pipelines de transcripción por lotes: la versión ONNX int8 reduce el consumo de memoria y permite desplegar en servidores sin GPU.
- Sistemas de accesibilidad para personas con discapacidad auditiva: transcripción en tiempo casi real de conversaciones en los idiomas soportados.
- Análisis de contenido multimedia en plataformas regionales del sudeste asiático: transcripción de audio en indonesio y malayo para indexación y búsqueda.
- Prototipado de asistentes de voz en entornos con recursos limitados: el tamaño de 1,7 B y la cuantización permiten pruebas en portátiles y contenedores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,2 GB con GGUF Q8_0 (fichero de 2,19 GB) y alrededor de 3 GB con la versión ONNX int8 (datos de decoder 2,70 GB más encoder 0,33 GB).
- GPU recomendadas: no se especifican; el modelo cabe en GPUs de consumo con 4 GB o más de VRAM, como RTX 3050, RTX 4060 o superiores.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 4 GB de VRAM para la versión GGUF Q8_0.
- Opciones de despliegue: llama.cpp y motores compatibles con GGUF; runtime de ONNX para la versión int8 (orientada a CPU sin AVX2).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. La comparación se limita a los datos estructurales del propio repositorio:

| Modelo | Parametros | Contexto | Licencia | Formatos |
|---|---|---|---|---|
| Soothsayer-CK/qwen3-asr-1.7b | 2.038.078.608 | no disponible | Apache-2.0 | GGUF Q8_0, ONNX int8 |
| Qwen/Qwen3-ASR-1.7B (base) | 2.038.078.608 | no disponible | Apache-2.0 | no disponible en esta ficha |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la documentación.
- Riesgo de alucinación: no documentado; como todo modelo ASR, puede producir transcripciones incorrectas en audio ruidoso o con acentos no representados.
- Limitaciones de idioma: la model card solo menciona tailandés, turco, indonesio y malayo; no se garantiza el rendimiento en otros idiomas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero Qwen no respalda esta copia y el proyecto Soothsayer Saga no es responsable del modelo original.
- La versión ONNX usa pesos redondeados a 7 bits por canal, lo que puede introducir una ligera pérdida de precisión frente al modelo original.
- La versión GGUF proviene de handy-computer sin modificaciones; su procedencia y verificación dependen de ese repositorio.
- El repositorio no incluye información sobre el contexto máximo ni sobre requisitos de audio más allá de los 16 kHz de la versión ONNX.
- Para producción, conviene verificar los checksums de `SHA256SUMS` antes de desplegar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Soothsayer-CK/qwen3-asr-1.7b
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Ficheros del repositorio: `Qwen3-ASR-1.7B-Q8_0.gguf`, `onnx/decoder.int8.onnx`, `onnx/encoder.int8.onnx`, `onnx/prompt.tsv`, `onnx/tokens.txt`, `SHA256SUMS`, `LICENSE`
