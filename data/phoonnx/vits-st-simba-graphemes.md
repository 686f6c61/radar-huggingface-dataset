# Phoonnx/vits-st-simba-graphemes

## Resumen

vits-st-simba-graphemes es una voz de síntesis de voz (text-to-speech) para el idioma sesoto (código ISO `st`), empaquetada para la librería phoonnx. El modelo original, Simba-TTS-sot, fue entrenado por UBC-NLP y publicado en Hugging Face; TigreGotico Lda lo convirtió a formato ONNX sin alterar los pesos y lo publica bajo el identificador Phoonnx/vits-st-simba-graphemes. Resuelve la necesidad de disponer de una voz TTS ligera y ejecutable en CPU para una lengua de bajos recursos, algo poco habitual en el ecosistema open source.

La arquitectura es VITS en su variante para transformers, con entrada directa de grafemas (sin fonemizador) y una frecuencia de muestreo de 16 kHz. El repositorio ocupa 0,2 GB e incluye tanto el grafo fp32 (114,3 MB) como una copia int8 (38,5 MB) generada con cuantización dinámica de onnxruntime. Es un modelo mono-hablante, sin control de prosodia explícito ni etiquetas de estilo.

Su relevancia actual es doble: por un lado, cubre el sesoto en un ecosistema TTS dominado por inglés y grandes lenguas europeas; por otro, su formato ONNX y su reducido consumo de memoria (335,8 MB de RSS en fp32) lo hacen apto para despliegues en dispositivos modestos. La contrapartida es una licencia efectivamente no comercial, derivada del modelo base MMS-TTS de Meta, y un control de calidad interno que reporta fallos de tokenización en parte de los textos de prueba.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variante transformers) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (TTS por frase; sin ventana de contexto declarada) |
| Tipos de cuantizacion | fp32 y int8 (cuantización dinámica con onnxruntime 1.32.0, pesos QInt8) |
| Idiomas soportados | sesoto (`st`) |
| Licencia | CC BY 4.0 en el repositorio, pero uso comercial no permitido por herencia de MMS-TTS (CC BY-NC 4.0) |
| Formato de pesos | ONNX (`.onnx` fp32 e `_int8.onnx`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura VITS, un sistema TTS de extremo a extremo que combina un codificador de texto, un prior variacional, un decodificador generativo y un discriminador adversarial durante el entrenamiento. En esta variante para transformers, la entrada es directamente la secuencia de caracteres (grafemas) del texto, sin fonemizador intermedio: el modelo aprende la correspondencia entre grafemas y audio de forma implícita. La salida es audio mono a 16 kHz.

El entrenamiento lo realizó UBC-NLP sobre el conjunto de datos SimbaBench, orientado a lenguas africanas. El modelo original (Simba-TTS-sot) parte de un ajuste fino de MMS-TTS de Meta (facebook/mms-tts). No se dispone en la información proporcionada del número de tokens, horas de audio, composición exacta del dataset ni del uso de RLHF o DPO; en TTS estos términos rara vez aplican y habitualmente se emplean pérdidas adversariales y de reconstrucción. La conversión a ONNX no modifica los pesos; solo cambia el formato de serialización y añade la variante cuantizada.

## Capacidades

- Síntesis de voz mono-hablante en sesoto a partir de texto en grafemas.
- Lectura directa de caracteres sin fonemización previa, lo que simplifica el pipeline de inferencia.
- Generación de audio a 16 kHz en formato WAV mediante la API de phoonnx.
- Ejecución en CPU: el modelo está pensado para inferencia sin GPU, con un RTF de 0,108 en fp32 sobre un AMD Ryzen 5 7600.
- Integración con el ecosistema OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es exclusivamente un modelo TTS.
- No dispone de control de estilo, emoción, velocidad ni hablante; es una voz única y fija.
- No soporta otros idiomas distintos del sesoto.

## Casos de uso

- Accesibilidad para hablantes de sesoto: convertir texto escrito (noticias, documentos, interfaces) en audio para personas con discapacidad visual o dificultades lectoras, aprovechando que el modelo funciona en CPU y no requiere infraestructura GPU.
- Asistentes de voz locales en OVOS: integrar la voz mediante `ovos-tts-plugin-phoonnx` en un asistente doméstico que responda en sesoto, con latencia baja gracias al RTF de 0,108 en fp32.
- Lectura de contenidos educativos: generar audiolibros o materiales de aprendizaje en sesoto para escuelas y plataformas de e-learning, dado el bajo coste de inferencia y el tamaño reducido del grafo (114,3 MB en fp32).
- Sistemas de anuncios públicos: síntesis de mensajes en estaciones, transporte o servicios municipales en regiones donde se habla sesoto, desplegando el modelo en hardware de bajo consumo.
- Prototipado de aplicaciones de voz para lenguas de bajos recursos: servir como base para experimentos de TTS en sesoto dentro de proyectos de investigación, con la posibilidad de comparar fp32 e int8 y medir el impacto de la cuantización.
- Integración en pipelines de preprocesado de datos: generar audio sintético en sesoto para aumentar datasets de ASR o de traducción de voz, siempre que el uso sea no comercial.
- Demos y pruebas de concepto de TTS multilingüe: incorporar la voz a un catálogo de phoonnx que cubra varias lenguas y evaluar la calidad subjetiva frente a otras voces del mismo framework.

## Benchmarks y rendimiento

La model card incluye métricas internas de control de calidad medidas sobre un AMD Ryzen 5 7600 de 6 núcleos, con 4 hilos y mediana de 3 ejecuciones. No son benchmarks estándar de TTS (MOS, WER) sino pruebas de integridad y velocidad.

| Metrica | fp32 | int8 |
|---|---|---|
| Resultado del id check | falla | falla (hereda el fallo de fp32) |
| Caracteres por segundo | 10,0 a 12,7 | no disponible |
| Longitud int8 / fp32 | no aplica | 0,93 a 1,05 |
| Tamano del grafo | 114,3 MB | 38,5 MB |
| RSS pico | 335,8 MB | 269,1 MB |
| RTF (mediana de 3, 4 hilos) | 0,108 | 0,353 |

El id check compara los identificadores de token que phoonnx entrega al modelo con los del tokenizer de transformers del repositorio upstream, sobre 7 textos de FLORES-200. Falla en 3 de 7 textos por tres motivos documentados: un `;` dentro de una frase divide la llamada en dos (scriptconv PR 293); en textos que empiezan por `h` el tokenizer genera un espacio en blanco menos porque su token de padding es `h`; y un guion dentro de una palabra llega al modelo como espacio (scriptconv PR 292). Además, phoonnx elimina un apóstrofo al inicio de palabra (por ejemplo en `'Mè`) que el tokenizer conserva. La cuantización int8 multiplica por más de tres el RTF (0,353 frente a 0,108), por lo que fp32 es la opción recomendada si la latencia importa.

No se han publicado resultados de benchmarks estandar (MOS, WER, MCD) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica, el modelo se ejecuta en CPU. En GPU, el grafo fp32 ocupa 114,3 MB y el int8 38,5 MB, por lo que cabría en cualquier GPU con más de 1 GB de memoria.
- GPU recomendadas: no son necesarias; cualquier GPU moderna (RTX 4090, A100, H100) podría ejecutarlo, pero el diseño está orientado a CPU.
- Cabe en cualquier ordenador de consumo: el RSS pico medido es de 335,8 MB en fp32 y 269,1 MB en int8, sobre un AMD Ryzen 5 7600.
- Opciones de despliegue: phoonnx (librería nativa), onnxruntime directamente y el plugin `ovos-tts-plugin-phoonnx` para OVOS. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS.
- Latencia y throughput: RTF de 0,108 en fp32 y 0,353 en int8 con 4 hilos, es decir, el modelo tarda entre una décima y un tercio del tiempo de audio generado. El rendimiento en fp32 es claramente superior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Phoonnx/vits-st-simba-graphemes | no disponible | no aplica | sesoto | CC BY 4.0 con restricción no comercial heredada | ONNX |
| UBC-NLP/Simba-TTS-sot (upstream) | no disponible | no aplica | sesoto | CC BY 4.0 con restricción no comercial heredada | pesos originales (transformers) |
| facebook/mms-tts (base de MMS) | no disponible | no aplica | más de 1000 lenguas | CC BY-NC 4.0 | varios |
| VITS estándar (p. ej. voces de Coqui TTS) | no disponible | no aplica | según entrenamiento | varía (a menudo MPL 2.0 o CC) | varios |

La comparación más directa es con el modelo upstream Simba-TTS-sot, del que este repositorio es una conversión a ONNX: misma calidad de pesos, distinto formato y con una copia int8 adicional. Frente a MMS-TTS, este modelo es un ajuste fino específico para sesoto, lo que debería mejorar la pronunciación en esa lengua a costa de perder cobertura multilingüe. Frente a voces VITS de Coqui TTS, la diferencia principal es la licencia: muchas voces de Coqui permiten uso comercial, mientras que esta no.

## Limitaciones y advertencias

- Uso comercial no permitido: aunque el repositorio declara CC BY 4.0, el modelo deriva de MMS-TTS de Meta, que es CC BY-NC 4.0, por lo que la model card indica explícitamente que esta voz no es para uso comercial.
- Fallos de tokenización documentados: el id check falla en 3 de 7 textos de prueba por el tratamiento de `;`, `h` inicial, guiones internos y apóstrofos iniciales. Esto puede producir pronunciaciones incorrectas en frases con esos patrones.
- Sin fonemizador: al leer grafemas directamente, la pronunciación depende de la ortografía del texto de entrada y puede degradarse con abreviaturas, números o signos no vistos en entrenamiento.
- Modelo mono-hablante y sin control de estilo: no permite cambiar voz, emoción, velocidad ni entonación.
- Cobertura lingüística limitada al sesoto; no es multilingüe.
- Riesgo de alucinación acústica: como todo TTS generativo, puede producir artefactos, ruidos o silencios anómalos en entradas fuera de distribución. La model card reporta comprobaciones de longitud y silencio, pero no una evaluación perceptual con MOS.
- La cuantización int8 degrada la latencia (RTF 0,353 frente a 0,108) aunque reduce el tamaño; conviene validar la calidad del audio int8 antes de usarlo en producción.
- No hay información sobre sesgos demográficos o dialectales del corpus SimbaBench; la calidad puede variar según la variedad de sesoto del texto.
- La licencia exige atribución a UBC-NLP al usar la voz.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Phoonnx/vits-st-simba-graphemes
- Modelo upstream: https://huggingface.co/UBC-NLP/Simba-TTS-sot
- Dataset de entrenamiento: https://huggingface.co/datasets/UBC-NLP/SimbaBench
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- TigreGotico: https://tigregotico.pt
- Pull request de scriptconv sobre el tratamiento de `;`: https://github.com/TigreGotico/scriptconv/pull/293
- Pull request de scriptconv sobre guiones internos: https://github.com/TigreGotico/scriptconv/pull/292
- Modelo base MMS-TTS de Meta: https://huggingface.co/facebook/mms-tts
