# Netra-Lab/karna-base

## Resumen

karna-base es un modelo de reconocimiento automático del habla (ASR) especializado en jemer (khmer) e inglés, desarrollado por Netra-Lab. Se trata de un modelo CTC de 71 millones de parámetros construido a partir de un proceso de poda estructural sobre el encoder de Omnilingual ASR `omniASR_CTC_300M` de Facebook, con una esparsidad de aproximadamente el 80 % en el encoder. Su propuesta diferencial es ser "nativo para streaming": los mismos pesos funcionan tanto en modo offline (contexto completo) como en modo streaming por fragmentos de 160 ms a 1,28 s, sin reescritura del texto ya emitido y con coste computacional constante por fragmento.

El modelo resuelve el problema de desplegar ASR de baja latencia en jemer, un idioma con relativamente pocos recursos y escasa cobertura en modelos ASR comerciales, manteniendo además un rendimiento razonable en inglés. Está entrenado con chunk training dinámico sobre unas 2.200 horas de audio en jemer e inglés con aumento de ruido, reverberación y telefonía. En modo offline alcanza un 1,7 % de CER en el conjunto DDD y un 10,0 % de WER en LibriSpeech test-clean.

Es relevante ahora porque se distribuye en formato ONNX y se ejecuta sobre ONNX Runtime en CPU sin necesidad de PyTorch, lo que facilita su integración en aplicaciones locales y en dispositivos sin GPU. El paquete `netra-karna` (versión 1.4.0 o superior) ofrece streaming nativo y un servidor compatible con `/v1/stream`. La licencia es Apache 2.0, aunque el autor advierte de que dos de los corpus de entrenamiento tienen términos legales sin resolver.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer CTC con poda estructural del encoder (base: facebook/omniASR-CTC-300M), esparsidad del encoder ~80 % |
| Parametros totales | 71.261.424 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Contexto completo en modo offline; en streaming, fragmento de 160 ms a 1,28 s (640 ms por defecto) con contexto izquierdo de hasta 5,12 s (2,56 s en tiempo de ejecución) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | jemer (km), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

El modelo es un sistema CTC sobre un encoder transformer derivado de `omniASR_CTC_300M` de Facebook, al que se le aplicó poda estructural hasta reducir el encoder en torno al 80 %, resultando en 71 millones de parámetros totales. La innovación central es el entrenamiento con chunk training dinámico: cada lote de entrenamiento se presenta en contexto completo o fragmentado, con tamaños de fragmento entre 160 ms y 1,28 s y contexto izquierdo aleatorio de ninguno, 1,28, 2,56 o 5,12 s. En los lotes fragmentados, la atención, la convolución de posición y la normalización dejan de usar audio posterior al fragmento, de modo que los mismos pesos aprenden a operar con y sin visión del futuro de la señal.

El entrenamiento se realizó sobre aproximadamente 2.200 horas de audio en jemer e inglés con aumento de ruido, reverberación y telefonía. Se empleó una pérdida CTC combinada con un término KL hacia el modelo base congelado sobre clips limpios de contexto completo, para mantener estable el rendimiento en inglés. Los corpus utilizados incluyen DDD (Digital-Divide-Data/khmer-speech-dataset), FLEURS, LibriSpeech, nxkmer-tts-450, khm-asr-open, grkpp, iany-khmer-voice, km-speech-corpus y OpenSLR. En tiempo de ejecución, el streaming codifica cada fragmento de 640 ms contra una caché acotada de 2,56 s, descartando el audio anterior, lo que mantiene el coste por fragmento plano independientemente de la duración de la emisión. Opcionalmente, `asr.stream(final="rescore")` vuelve a decodificar cada emisión cerrada en contexto completo para mejorar la precisión a costa de permitir reescrituras.

## Capacidades

- Reconocimiento de voz en jemer e inglés con un único conjunto de pesos.
- Decodificación CTC greedy sin modelo de lenguaje externo.
- Streaming nativo con latencia de aproximadamente medio segundo tras el habla, sin reescritura del texto ya emitido.
- Modo offline de contexto completo para archivos completos.
- Modo de rescoring por emisión cerrada (`final="rescore"`) que mejora la precisión a cambio de posibles reescrituras.
- Normalización de entrada adaptativa a cambios de nivel (`norm_tau_s=20`).
- Ejecución sobre ONNX Runtime en CPU sin PyTorch.
- Servidor compatible con `/v1/stream` mediante `karna serve`.
- Entrada de audio a 16 kHz mono float32 con cualquier tamaño de bloque.
- No dispone de tool calling, capacidades de agente, visión ni audio más allá del propio ASR.

## Casos de uso

- Subtitulado en directo de contenido en jemer: el modelo puede transcribir audio en streaming con fragmentos de 640 ms y latencia de unos 500 ms, adecuado para emisiones, entrevistas o eventos donde el texto debe aparecer casi en tiempo real y no puede reescribirse.
- Transcripción offline de archivos de audio: usando contexto completo, un archivo completo se transcribe con la máxima precisión (1,7 % CER en DDD), útil para archivado, indexación o generación de actas.
- Atención al cliente en jemer: integración en centralitas o chatbots de voz que necesitan reconocimiento en tiempo real en CPU, sin GPU, con el paquete `netra-karna` y el servidor `/v1/stream`.
- Aplicaciones locales o en el borde: al ejecutarse sobre ONNX Runtime en CPU, puede desplegarse en portátiles, servidores modestos o dispositivos sin acelerador para dictado o comandos de voz.
- Investigación lingüística y creación de corpus: la transcripción de grabaciones de campo en jemer con distintos acentos y condiciones de ruido permite generar corpus anotados o estudiar variación dialectal.
- Sistemas de subtitulado bilingüe jemer-inglés: el soporte de ambos idiomas con los mismos pesos permite transcribir contenido mixto o comparar rendimiento entre idiomas en un mismo pipeline.
- Evaluación y prototipado de ASR de bajo coste: su tamaño de 71 M y su formato ONNX lo hacen adecuado para experimentar con decodificación CTC, chunk training y streaming en entornos con recursos limitados.

## Benchmarks y rendimiento

Resultados en conjuntos de test retenidos, en porcentaje, greedy CTC sin modelo de lenguaje. Menor es mejor. Contexto completo frente a modo fragmento con contexto izquierdo ilimitado.

| Conjunto de test | Enunciados | Métrica | Contexto completo | 1.280 ms | 640 ms | 320 ms | 160 ms |
|---|---:|---|---:|---:|---:|---:|---:|
| DDD | 1.993 | CER | 1,7 | 1,8 | 2,0 | 2,4 | 3,0 |
| FLEURS-km | 771 | CER | 10,7 | 12,2 | 13,2 | 14,9 | 17,4 |
| km-speech-corpus (vídeos retenidos) | 581 | CER | 18,3 | 18,9 | 18,4 | 19,3 | 22,4 |
| iany (hablantes retenidos) | 166 | CER | 9,0 | 8,9 | 11,1 | 12,8 | 15,6 |
| OpenSLR 42 (hablantes retenidos) | 224 | CER | 6,6 | 5,9 | 7,1 | 8,8 | 10,5 |
| khm-asr-open | 753 | CER | 11,2 | 12,8 | 13,9 | 15,3 | 17,8 |
| grkpp | 40 | CER | 5,7 | 6,2 | 7,5 | 8,1 | 9,4 |
| nxkmer | 187 | CER | 6,3 | 4,7 | 5,0 | 5,7 | 7,2 |
| FLEURS-en | 647 | WER | 26,7 | 31,2 | 34,4 | 38,6 | 44,8 |
| LibriSpeech test-clean | 2.620 | WER | 10,0 | 11,8 | 13,0 | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica de forma estricta; el modelo está pensado para CPU mediante ONNX Runtime. Con 71 M de parámetros en float32, los pesos ocupan aproximadamente 285 MB, y el repositorio completo pesa 1,9 GB (incluye varios formatos).
- GPU recomendadas: no disponibles en la información proporcionada; el autor indica ejecución en CPU sin PyTorch.
- Cabe en GPU de consumo: no confirmado en la información disponible; por tamaño de pesos, cualquier GPU con al menos 1 GB de memoria libre podría albergarlo, pero no se documenta un backend GPU.
- Opciones de despliegue: paquete `netra-karna` (pip, extra `[cpu]`, versión 1.4.0 o superior) sobre ONNX Runtime; servidor `karna serve` con endpoint `/v1/stream`; imagen Docker en `ghcr.io/netra-ai-lab/karna` (que, según el autor, todavía no incluye streaming nativo para este modelo).
- Latencia y throughput: latencia de aproximadamente medio segundo tras el habla en streaming con fragmentos de 640 ms; coste por fragmento constante independientemente de la duración de la emisión. No se publican cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / streaming | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| karna-base | 71 M | Streaming nativo (160 ms a 1,28 s) y contexto completo | jemer, inglés | Apache 2.0 | safetensors, ONNX |
| facebook/omniASR-CTC-300M (modelo base) | ~300 M | Contexto completo, sin streaming nativo documentado | multilingüe amplio | no disponible en la información | no disponible en la información |
| karna-large (del mismo autor) | no disponible | no disponible | jemer, inglés | no disponible | no disponible |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que no se puede establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- Dos corpus de entrenamiento tienen términos legales sin resolver: khm-asr-open no declara licencia y grkpp es solo para investigación; el autor advierte de que se usaron bajo riesgo de los mantenedores y recomienda comprobar antes de un uso comercial.
- El rendimiento en inglés es notablemente inferior al de jemer: 26,7 % WER en FLEURS-en frente a 10,7 % CER en FLEURS-km en contexto completo.
- El CER en km-speech-corpus es alto (18,3 % en contexto completo), lo que indica dificultad con vídeos y audio de dominio abierto.
- En streaming, la precisión degrada al reducir el tamaño de fragmento: de 1,7 % a 3,0 % CER en DDD entre contexto completo y 160 ms.
- El modo de rescoring puede reescribir líneas ya emitidas, lo que no es aceptable en todos los flujos de subtitulado en directo.
- No se documentan mecanismos de mitigación de sesgos ni evaluación de sesgos por acento, género o edad.
- Riesgo de alucinación inherente a los modelos CTC sin modelo de lenguaje, especialmente en audio ruidoso o con habla solapada.
- El modelo solo cubre jemer e inglés; no soporta otros idiomas.
- La imagen Docker no incluye todavía streaming nativo para este modelo, según la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Netra-Lab/karna-base
- Repositorio GitHub: https://github.com/netra-ai-lab/Karna
- Paquete PyPI: https://pypi.org/project/netra-karna/
- Imagen Docker: https://github.com/netra-ai-lab/Karna/pkgs/container/karna
- Modelo karna-large: https://huggingface.co/Netra-Lab/karna-large
- Modelo base: https://huggingface.co/facebook/omniASR-CTC-300M
