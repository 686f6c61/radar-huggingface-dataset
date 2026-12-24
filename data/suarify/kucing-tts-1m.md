# Suarify/kucing-tts-1m

## Resumen

Kucing TTS 1M es una familia de modelos de síntesis de voz (text-to-speech) en malayo malasio desarrollada por Suarify. Incluye ocho voces sintéticas (Seri, Elena, Omar, Eda, Arif, Danial, Gary y Gita), cada una empaquetada como un único grafo ONNX de menos de 1.000.000 de bytes que genera audio mono a 24 kHz.

El modelo resuelve la síntesis de voz en malayo con una huella en disco inferior a 1 MB por voz, lo que permite su ejecución en entornos muy restringidos: navegador mediante WASM, CPU de un solo hilo o dispositivos con poca memoria. La velocidad medida en CPU con un hilo es de aproximadamente 27x tiempo real.

Su relevancia radica en la combinación de tamano extremadamente reducido, licencia Apache 2.0 y un frontend compartido de normalización de texto malayo con fonemas, además de controles de expresión (estilos emocionales y eventos de audio grabados). El nombre "1M" es una clase de tamano de fichero (menos de 1 MB por grafo), no una cifra oficial de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal compacta con empaquetado de pesos en precisión mixta, predictor compartido de timing y tono (f0) y decodificador específico por voz; inferencia mediante ONNX Runtime |
| Parametros totales | No disponible como cifra oficial; aproximadamente 0,93 M elementos de peso almacenados (recuento local de inicializadores ONNX) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica (TTS); el frontend limita cada fragmento a 402 tokens, incluidas las marcas de frontera |
| Tipos de cuantizacion | Grafo ONNX cuantizado (model_quantized.onnx) con empaquetado de pesos en precisión mixta |
| Idiomas soportados | Malayo malasio (ms) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

Los modelos compactos emplean empaquetado de pesos en precisión mixta, un predictor compartido de timing y tono y un decodificador específico para cada voz. La interfaz de entrada acepta `input_ids` (int64, forma [1,T] con tokens de frontera a cero), junto con controles escalares o por token `speed`, `f0_scale` y `energy` (float32), derivados de contornos de prosodia. La salida es `waveform`, muestras mono en coma flotante a 24 kHz.

El repositorio incluye un frontend compartido (`src/frontend.js`) para normalización de texto malayo y generación de fonemas, además de utilidades WAV y un ejemplo de inferencia en Node.js 22 o superior (`speak.mjs`). No se especifican en la documentación disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

Los controles de expresión aplican reglas diseñadas que ajustan tono, énfasis y timing. Los estilos disponibles son `[gembira]`, `[sedih]`, `[tenang]`, `[keliru]`, `[terkejut]`, `[kecewa]`, `[marah]`, `[takut]` y `[penat]`, además de `[neutral]` y `[reset]` para finalizar un estilo. Los eventos `[ketawa]`, `[hela]`, `[nangis]` y `[tercungap]` insertan audio grabado.

## Capacidades

- Síntesis de voz en malayo malasio con ocho voces diferenciadas (Seri, Elena, Omar, Eda, Arif, Danial, Gary y Gita).
- Generación de audio mono a 24 kHz en formato WAV.
- Normalización de texto malayo y conversión a fonemas mediante frontend compartido.
- Control de prosodia por token: velocidad, escala de tono (f0) y energía.
- Estilos emocionales por etiquetas: gembira, sedih, tenang, keliru, terkejut, kecewa, marah, takut y penat.
- Inserción de eventos de audio grabados: ketawa, hela, nangis y tercungap.
- Ruta específica para preguntas que limita las excursiones de tono; en el estilo keliru, una partícula de confirmación puede recibir un acento ligero.
- Inferencia en streaming por fragmentos (`speak` y `stream` fragmentado).
- Ejecución local en Node.js y en navegador mediante ONNX Runtime WASM.
- No dispone de tool calling, razonamiento multi-paso ni capacidades de visión o audio de entrada.

## Casos de uso

- Avisos de voz en aplicaciones web en malayo: el grafo ONNX pesa menos de 1 MB y puede cargarse en el navegador mediante WASM, permitiendo mensajes hablados sin servidor de TTS.
- Sistemas embebidos y dispositivos con poca memoria: la huella en disco inferior a 1 MB por voz y la velocidad de aproximadamente 27x tiempo real en CPU de un hilo lo hacen adecuado para dispositivos sin GPU.
- Lectura de texto en aplicaciones móviles o de escritorio con soporte offline: cada voz se descarga por separado y la síntesis se ejecuta localmente con ONNX Runtime.
- Locuciones de demostración o prototipado en malayo: los controles de expresión permiten variar el tono emocional en guiones cortos sin necesidad de grabaciones adicionales.
- Generación de audio para contenidos formativos o de accesibilidad en malayo: el streaming por fragmentos facilita reproducir frases largas a medida que se generan.
- Pruebas de integración en pipelines de desarrollo: el repositorio incluye `npm test` para validar el frontend, todas las voces, los estilos y los ficheros de eventos, lo que permite verificar regresiones de forma automatizada.
- Aplicaciones de bajo consumo con requisitos de licencia permisiva: la licencia Apache 2.0 permite uso comercial e integración en productos derivados.

## Benchmarks y rendimiento

| Metrica | Kucing 1M (este repositorio) | Kucing 8M (serie 0.2) |
|---|---|---|
| Tamano por voz | ~0,999 MB (999.379-999.510 bytes) | ~8,46 MB (8,06 MiB) |
| Elementos de peso almacenados | ~0,93 M (recuento local de inicializadores ONNX) | 3,65 M parámetros de inferencia publicados; ~7,87 M elementos almacenados incluyendo constantes |
| CER publicado (Elena, Whisper large-v3, 40 frases reservadas) | No publicado | 8,43 % media / 4,0 % mediana |
| CER comprobación local (11 frases, Elena y Omar) | 12,6 % media / 10,8 % mediana | 7,8 % media / 7,2 % mediana |
| WER comprobación local (mismo conjunto) | 26,7 % media / 25,0 % mediana | 17,8 % media / 14,3 % mediana |
| Velocidad en CPU, 1 hilo (mediana local, Elena/Omar/Seri) | ~27x tiempo real | ~24x tiempo real |
| WASM en navegador | Depende del dispositivo | ~4,4x tiempo real (publicado, Elena) |

El método de comprobación local emplea 11 frases generales en malayo (se excluyó la frase con formato de moneda porque Whisper convierte RM12.50 en dígitos), las voces Elena y Omar y faster-whisper large-v3 en int8, con CER y WER normalizados para mayúsculas y puntuación. Por voz en la comprobación local: 1M Elena CER 9,7 %/9,1 % y WER 20,8 %/14,3 %; 1M Omar CER 15,5 %/15,6 % y WER 32,7 %/28,6 % (media/mediana). CER publicado por voz de 8M (40 frases): Omar 16,78 %/12,60 % y Gary 24,97 %/19,55 %.

En las comprobaciones locales no se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K u similares) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo se ejecuta en CPU con ONNX Runtime y la memoria de inferencia es superior al tamano del fichero en disco, que se excluye de ONNX Runtime, del frontend compartido y de los clips de eventos.
- Arquitectura de ejecución: no requiere GPU; funciona en CPU de un solo hilo a aproximadamente 27x tiempo real (mediana local para Elena, Omar y Seri).
- GPU recomendadas: no se especifican; al ser un grafo ONNX de menos de 1 MB no se documenta ninguna GPU concreta.
- Compatibilidad con GPU consumer: no aplica de forma necesaria, ya que la ejecución en CPU ya cumple requisitos de tiempo real con amplio margen.
- Opciones de despliegue: ONNX Runtime (Node.js 22 o superior y navegador mediante WASM); el repositorio proporciona `speak.mjs` como ejemplo y un frontend en `src/frontend.js`.
- Latencia y throughput: aproximadamente 27x tiempo real en CPU con un hilo; en navegador mediante WASM depende del dispositivo y la demo muestra el tiempo de render en vivo. No se publican cifras de latencia absoluta ni de throughput en otras configuraciones.
- Tamaño en repositorio: 0,0 GB (los grafos se descargan individualmente por voz).

## Comparativa con modelos similares

| Modelo | Tamano por voz | Parámetros | Contexto / límite | CER (Elena) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Kucing TTS 1M | ~0,999 MB | ~0,93 M elementos almacenados | T <= 402 tokens por fragmento | 12,6 % local (media, 11 frases) | Apache 2.0 | ONNX, Hugging Face |
| Kucing TTS 8M (serie 0.2) | ~8,46 MB | 3,65 M inferencia publicados | Interfaz distinta (speed escalar) | 8,43 % publicado (40 frases), 7,8 % local | No disponible en la información proporcionada | Hugging Face |
| Otros modelos TTS en malayo | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación documentada en la model card es con la serie 8M del mismo autor. Kucing 1M presenta un tamano aproximado ocho veces menor, una velocidad ligeramente superior en CPU (27x frente a 24x tiempo real) y una tasa de error mayor (CER 12,6 % frente a 7,8 % en la comprobación local). La serie 8M trabaja con una interfaz distinta: los grafos estándar toman `speed` escalar y los grafos de expresión anaden `f0_scale` y `energy` escalares, mientras que 1M acepta controles por token derivados de contornos de prosodia.

## Limitaciones y advertencias

- Precisión limitada: las pruebas de escucha cortas y las comprobaciones automatizadas de transcripción revelan ocasionalmente palabras omitidas o modificadas, especialmente en preguntas cortas.
- Expresividad excesiva: los estilos emocionales pueden sonar exagerados; se recomienda revisar de oído nombres propios, números y avisos dirigidos a clientes.
- Solo valida en malayo malasio: otros idiomas y la síntesis entre idiomas no han sido validados.
- Riesgo de alucinación en TTS: el modelo puede omitir o cambiar palabras, lo que afecta especialmente a nombres y cifras.
- Controles por token: la interfaz requiere valores de 1 para controles escalares neutros; el uso incorrecto de contornos de prosodia puede degradar la calidad.
- Fragmentación: el frontend limita cada fragmento a 402 tokens incluidas las fronteras, lo que obliga a trocear textos largos.
- Tamaño frente a memoria: el tamano del modelo excluye ONNX Runtime, el frontend compartido de malayo y cuatro grabaciones opcionales de eventos por voz; la memoria de inferencia es mayor que el tamano en disco.
- Licencia: Apache 2.0, permisiva para uso comercial; se debe conservar el aviso de licencia y las atribuciones correspondientes.
- Declaración de audio sintético: el autor recomienda divulgar que la voz es sintética cuando los oyentes puedan confundirla con una grabación humana.
- Datos de entrenamiento no documentados: no hay información publicada sobre tokens de entrenamiento, composición del dataset, procesos de alineación ni refuerzo con retroalimentación humana.
- Historial de uso mínimo: el repositorio figura con 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kucing-tts-1m
- Demo en navegador (Space): https://huggingface.co/spaces/Suarify/kucing-tts-1m
- Lista de voces y sumas de comprobación: voices.json (en el repositorio del modelo)
- Ejemplo de inferencia en Node.js: speak.mjs (en el repositorio del modelo)
- Frontend de texto malayo: src/frontend.js (en el repositorio del modelo)
- Grafo ONNX de la voz Seri: https://huggingface.co/Suarify/kucing-tts-1m/resolve/main/voices/seri/onnx/model_quantized.onnx
- Grafo ONNX de la voz Elena: https://huggingface.co/Suarify/kucing-tts-1m/resolve/main/voices/elena/onnx/model_quantized.onnx
- Grafo ONNX de la voz Omar: https://huggingface.co/Suarify/kucing-tts-1m/resolve/main/voices/omar/onnx/model_quantized.onnx
- Grafo ONNX de la voz Eda: https://huggingface.co/Suarify/kucing-tts-1m/resolve/main/voices/eda/onnx/model_quantized.onnx
- Grafo ONNX de la voz Arif: https://huggingface.co/Suarify/kucing-tts-1m/resolve/main/voices/arif/onnx/model_quantized.onnx
- Grafo ONNX de la voz Danial: https://huggingface.co/Suarify/kucing-tts-1m/resolve/main/voices/danial/onnx/model_quantized.onnx
- Grafo ONNX de la voz Gary: https://huggingface.co/Suarify/kucing-tts-1m/resolve/main/voices/gary/onnx/model_quantized.onnx
- Grafo ONNX de la voz Gita: https://huggingface.co/Suarify/kucing-tts-1m/resolve/main/voices/gita/onnx/model_quantized.onnx
