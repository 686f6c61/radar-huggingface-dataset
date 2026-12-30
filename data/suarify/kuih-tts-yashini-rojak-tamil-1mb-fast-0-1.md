# Suarify/kuih-tts-yashini-rojak-tamil-1mb-fast-0.1

## Resumen

Kuih TTS Yashini Rojak Tamil 1MB Fast 0.1 es un modelo de síntesis de voz (text-to-speech) en formato ONNX publicado por Suarify, con un grafo de voz de 987.449 bytes (menos de 1 MB) que genera audio mono a 24 kHz. La voz está derivada de Suarify/kuih-tts-yashini-rojak-tamil-1mb-v0.1 y su nombre remite a un registro lingüístico "rojak" (mezcla) pensado para texto Singlish, Manglish, malayo, mandarín y combinaciones de estos; el tamil es experimental y se procesa mediante romanización con reglas de pronunciación malayas.

La relevancia del modelo está en su tamaño: la variante Fast sustituye el banco armónico explícito de la versión base por una suma en forma cerrada, precalcula la normalización de solapamiento y simplifica la interpolación del limitador, de modo que la inferencia puede ejecutarse en entornos muy restringidos (navegador, dispositivo embebido). El repositorio declara validación sobre 60 comprobaciones de síntesis con salida finita, no silenciosa y por debajo de escala completa, aunque el propio autor aclara que esas comprobaciones no establecen precisión de pronunciación ni equivalencia perceptiva.

La ficha se basa únicamente en la información publicada en la model card y en los metadatos de Hugging Face; los datos de entrenamiento, benchmarks y requisitos de hardware no están disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal generativa de texto a voz exportada como grafo ONNX; incluye banco armónico sustituido por suma en forma cerrada, normalización de solapamiento precalculada y limitador con interpolación simplificada. Arquitectura interna detallada: no disponible |
| Parametros totales | no disponible (el grafo ONNX ocupa 987.449 bytes; no se declara el recuento de parámetros) |
| Parametros activos | no disponible (no se declara que sea MoE) |
| Longitud de contexto | no disponible (modelo de síntesis por texto, sin ventana de contexto declarada) |
| Tipos de cuantizacion | no disponible (se distribuye un único grafo ONNX de 987.449 bytes) |
| Idiomas soportados | en (inglés, con Singlish y Manglish), ms (malayo), zh (mandarín), ta (tamil, experimental mediante romanización con reglas de pronunciación malayas) |
| Licencia | Apache-2.0 (con excepciones de licencias upstream declaradas en el código: CC BY-SA 4.0 para Wiktionary y léxicos hokkien, CC BY 4.0 para fuentes cantonés) |
| Formato de pesos | ONNX (`kuih-tts-yashini-rojak-tamil-1mb-fast-0.1.onnx`) |
| Frecuencia de muestreo de salida | 24 kHz, mono |
| Biblioteca | ONNX Runtime |
| Repositorio | 0.0 GB en Hugging Face (el runtime y los recursos de pronunciación requieren almacenamiento adicional) |

## Arquitectura y entrenamiento

La model card describe el modelo como un grafo ONNX derivado de Suarify/kuih-tts-yashini-rojak-tamil-1mb-v0.1 (revisión concreta: `909ef75b5b3d7df3fe6efbcf781c86d86bdbc6cc`). La variante Fast 0.1 conserva los pesos del hablante y aplica tres cambios orientados a reducir coste computacional: reemplazo del banco armónico explícito por una suma en forma cerrada, precomputación de la normalización de solapamiento en las porciones concatenadas y simplificación de la interpolación del limitador de salida. El número de versión Fast es independiente de la versión de entrenamiento.

No se dispone de información sobre el corpus de entrenamiento, el número de tokens o ejemplos de audio, la composición del dataset, ni sobre si se emplearon técnicas de ajuste alineado (RLHF, DPO). Tampoco se detalla el modelo acústico subyacente ni el vocoder, más allá de la salida a 24 kHz mono. La parte de pronunciación depende de recursos auxiliares no incluidos en el grafo de 987.449 bytes (el repositorio requiere ejecutarse desde su raíz e instalar `requirements.txt` y el modelo de spaCy `en_core_web_sm`).

## Capacidades

- Síntesis de voz a partir de texto en inglés, malayo, mandarín y tamil experimental, incluyendo texto mixto entre idiomas.
- Manejo de registro Singlish y Manglish (inglés de Singapur y Malasia con interjecciones y partículas como "meh", "lah").
- Texto tamil procesado mediante romanización con reglas de pronunciación malayas; no es un módulo de tamil nativo.
- Control de prosodia en tiempo de síntesis: tono en semitonos (`--pitch`), rango de movimiento de tono (`--range`) y velocidad de lectura (`--speed`).
- Salida de audio WAV mono a 24 kHz.
- Demo en navegador con manejo de streaming separado del ejecutable local.
- No se declara soporte de tool calling, function calling, capacidades de agente ni razonamiento multimodal.

## Casos de uso

- Avisos de megafonía en comercios de Singapur y Malasia: con texto en Singlish o Manglish y control de velocidad, el modelo genera archivos WAV ligeros que pueden precargarse en reproductores y emitirse en tótems o altavoces locales sin conexión a un servicio de TTS en la nube.
- Diccionarios y aplicaciones de aprendizaje de idiomas: la combinación de malayo, mandarín e inglés permite locuciones de ejemplo para palabras y frases mixtas, con la pista de tamil romanizado como apoyo de pronunciación bajo reglas malayas.
- Anuncios de transporte público trilingües: un mismo pipeline puede generar anuncios en en/ms/zh a partir de plantillas, con ajuste de rango y tono para mantener consistencia entre estaciones o líneas.
- Prototipado de asistentes de voz en el navegador: al ser un grafo ONNX de 987.449 bytes, puede cargarse junto al runtime para pruebas de interfaz con streaming, con una huella de descarga mínima frente a modelos neuronales multiparamo.
- Generación de voz para tableros de accesibilidad y pantallas táctiles en dispositivos con memoria limitada: el presupuesto de modelo inferior a 1 MB y la salida a 24 kHz reducen el coste de almacenamiento en firmware o aplicaciones web progresivas.
- Evaluación comparativa de la cadena de pronunciación: el repositorio incluye `validation.json` con transcripciones y hashes exactos de entrada y salida, además de pares de audio (`samples/comparison.wav`), lo que permite auditar cambios de prosodia o de pronunciación en una integración continua.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El único dato de validación disponible es declarativo: 60 comprobaciones de síntesis produjeron salida finita, no silenciosa y por debajo de escala completa, y las longitudes de las demos coincidieron con las de la fuente compacta. La model card aclara expresamente que estas comprobaciones no establecen precisión de pronunciación, equivalencia perceptiva ni velocidad específica por dispositivo. No se publican métricas como MOS, MCD ni WER de transcripción inversa.

## Requisitos de hardware

- VRAM estimada: no disponible para GPU; el grafo ONNX de voz ocupa 987.449 bytes y el consumo total depende del runtime ONNX y de los recursos de pronunciación, que no se detallan.
- GPU recomendadas: no disponible; no se declara ninguna recomendación de GPU.
- Compatibilidad con GPU de consumo: no disponible; por tamaño del grafo es esperable que quepa en cualquier GPU consumer, pero no hay declaración del autor.
- Opciones de despliegue: ONNX Runtime (biblioteca declarada) y ejecución local mediante `python synth.py` con `requirements.txt` y `en_core_web_sm` de spaCy; demo en navegador con streaming. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de texto a voz.
- Latencia y throughput: no disponibles; la model card indica que la velocidad depende del dispositivo y que las pruebas realizadas no establecen velocidad por dispositivo.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano del grafo/pesos | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Suarify/kuih-tts-yashini-rojak-tamil-1mb-fast-0.1 | TTS ONNX, voz compacta | 987.449 bytes (grafo ONNX) | en, ms, zh, ta (experimental) | Apache-2.0 | Hugging Face, descarga abierta |
| Suarify/kuih-tts-yashini-rojak-tamil-1mb-v0.1 | TTS ONNX, versión base compacta | no disponible | en, ms, zh, ta (experimental) | Apache-2.0 | Hugging Face |
| Otros modelos TTS de tamaños comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay datos de rendimiento del autor que permitan comparar calidad subjetiva u objetiva entre la variante Fast y la versión base más allá de que la Fast reduce el coste de cálculo manteniendo los pesos del hablante.

## Limitaciones y advertencias

- El tamil es experimental: depende de romanización y reglas de pronunciación malayas, por lo que no debe asumirse corrección fonética del tamil estándar.
- La validación publicada cubre 60 comprobaciones de salida finita y no silenciosa; no acredita precisión de pronunciación, naturalidad ni equivalencia perceptiva frente a la versión base.
- El tamaño de 987.449 bytes corresponde solo al grafo de voz; el runtime ONNX y los recursos de pronunciación ocupan almacenamiento adicional y deben descargarse junto al repositorio.
- La licencia Apache-2.0 se aplica a pesos y código de runtime, pero hay excepciones upstream: CC BY-SA 4.0 (Wiktionary, léxicos hokkien) y CC BY 4.0 (fuentes cantonés). Las condiciones completas figuran en `LICENSE` y `NOTICE` del repositorio `suarify/kuih-tts`, y deben revisarse para uso comercial con obligaciones de atribución y compartir igual.
- No hay garantías: el modelo y sus salidas se distribuyen "AS IS" sin garantía expresa o implícita, y Suarify no asume responsabilidad por ningún uso.
- No se dispone de información sobre sesgos lingüísticos, alucinación audible, cobertura de variantes dialectales ni comportamiento fuera de los idiomas declarados.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación externa por parte de la comunidad.
- No se detallan requisitos de hardware, latencia ni throughput, de modo que cualquier estimación de producción debe medirse en el dispositivo objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kuih-tts-yashini-rojak-tamil-1mb-fast-0.1
- Modelo base: https://huggingface.co/Suarify/kuih-tts-yashini-rojak-tamil-1mb-v0.1/tree/909ef75b5b3d7df3fe6efbcf781c86d86bdbc6cc
- Repositorio de código y licencias: https://github.com/suarify/kuih-tts
- Grafo ONNX: `kuih-tts-yashini-rojak-tamil-1mb-fast-0.1.onnx` (en la raíz del repositorio)
- Demos de audio: `samples/preview.wav` y `samples/comparison.wav`
- Validación: `validation.json`
