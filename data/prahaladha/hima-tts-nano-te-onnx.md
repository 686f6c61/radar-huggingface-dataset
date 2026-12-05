# Prahaladha/hima-tts-nano-te-ONNX

## Resumen

hima-tts-nano-te-ONNX es la conversión a formato ONNX del modelo de síntesis de voz hima-tts-nano-te, desarrollado por el autor Prahaladha. Se trata de un sistema text-to-speech especializado en telugu (con soporte adicional de inglés) que consta de 62 millones de parámetros y que ha sido exportado a ONNX para permitir inferencia en CPU sin dependencia de PyTorch, en plataformas Windows, Linux y macOS.

El modelo resuelve el problema del despliegue de TTS en entornos sin GPU y sin stack de PyTorch: al estar en ONNX, puede ejecutarse con onnxruntime en cualquier CPU e incluso en navegador mediante onnxruntime-web. Incluye seis voces integradas (tres femeninas y tres masculinas) y permite clonar voces a partir de grabaciones, así como generar voces aleatorias reproducibles mediante semilla.

La relevancia actual del modelo reside en su eficiencia: la cuantización int8 reduce el tamaño de los ficheros de 273 MB a 84 MB y acelera la inferencia aproximadamente 1,4 veces en CPU manteniendo una precisión de transcripción prácticamente idéntica a fp32, según la evaluación del propio autor sobre 1.202 frases. El repositorio ocupa 0,7 GB e incluye código, grafos ONNX, tokenizador y ficheros de voces.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS con cabecera de flujo y decodificador de audio; detalles no especificados) |
| Parametros totales | 62 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 e int8 (pesos de matriz del modelo de voz en 8 bits, salvo capas pequeñas de entrada y salida del flow head en float32; pesos de atención del decodificador de audio en 8 bits, convoluciones en float32) |
| Idiomas soportados | telugu (te), inglés (en) |
| Licencia | other (no especificada en detalle) |
| Formato de pesos | ONNX (grafos), safetensors (prefix.safetensors, voices.safetensors) |
| Frecuencia de muestreo de salida | 24 kHz, audio float32 |
| Voces integradas | Bhavana, Lakshmi, Sravani (femeninas); Srinivas, Karthik, Pranay (masculinas) |
| Tamano del repositorio | 0,7 GB |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna completa del modelo más allá de su estructura de inferencia: el sistema se compone de un modelo de voz principal (grafos en `onnx/base/` y `onnx/voices/`), un decodificador de audio (`onnx/decoder.onnx` y su variante `decoder_int8.onnx`) que convierte la salida del modelo en audio, y un conjunto reducido de pesos previos (`prefix.safetensors`) que el código utiliza antes de los grafos. El modelo base hima-tts-nano-te tiene 62 millones de parámetros y está orientado a síntesis de voz en telugu.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas de RLHF o DPO. La model card únicamente documenta el proceso de conversión a ONNX y la cuantización int8, indicando que la versión `voices/` está ajustada específicamente para las seis voces integradas. La clonación de voces requiere ejecutar una vez el repositorio principal con PyTorch (`python -m hima_tts --save-voice me.safetensors --from me.wav`) y reutilizar después el fichero resultante en la versión ONNX.

## Capacidades

- Síntesis de voz (text-to-speech) en telugu, con soporte de inglés mezclado en el texto de entrada.
- Seis voces integradas: Bhavana, Lakshmi, Sravani (femeninas) y Srinivas, Karthik, Pranay (masculinas).
- Generación de voces aleatorias cuando no se especifica voz, con posibilidad de fijar semilla (`seed=`) para obtener el mismo resultado en cada ejecución.
- Clonación de voz a partir de una grabación, mediante fichero de voz en formato safetensors generado con el repositorio principal.
- Normalización de texto: el directorio `text/` convierte números, fechas y cantidades en palabras.
- Salida de audio float32 a 24 kHz, guardable en WAV.
- Inferencia en CPU sin PyTorch, en Windows, Linux y macOS, y también en navegador mediante onnxruntime-web.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni visión.

## Casos de uso

- Lectura de contenido en telugu para aplicaciones de accesibilidad: el modelo convierte artículos o notificaciones en audio a 24 kHz con voces naturales, y su reducido tamaño permite integrarlo en aplicaciones de escritorio sin GPU.
- Asistentes de voz locales en dispositivos sin acelerador: al ejecutarse con onnxruntime en CPU y con la variante int8 de 84 MB por conjunto de voz, cabe en equipos modestos y en entornos embebidos con Windows o Linux.
- Síntesis de voz en el navegador: mediante onnxruntime-web (una hebra WASM) el modelo funciona a 2,9x tiempo real en fp32 y 2,3x en int8, lo que habilita lectores web o demos interactivas sin backend.
- Generación de audiolibros o boletines en telugu: la posibilidad de fijar semilla permite producir tomas consistentes y encadenar frases con la misma voz a lo largo de un documento largo.
- Localización de contenidos mixtos telugu-inglés: el soporte de ambos idiomas y la normalización de números, fechas y cantidades facilitan doblar material divulgativo que mezcla terminología inglesa.
- Prototipado de voces personalizadas: la clonación de voz a partir de una grabación permite crear una voz de marca propia y reutilizarla en la versión ONNX para producción ligera.
- Pruebas automatizadas de pipelines de audio: la API `say` con semilla y la salida WAV facilitan la generación de fixtures reproducibles en tests de integración.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card. Velocidad medida en CPU Apple M4 Pro sobre 48 frases:

| Metrica | fp32 | int8 |
|---|---|---|
| 4 hebras (tiempo real) | 10,7x | 15,0x |
| 1 hebra (tiempo real) | 6,7x | 10,5x |
| Tamano de ficheros por conjunto de voz | 273 MB | 84 MB |

En navegador (onnxruntime-web 1.23, una hebra WASM, mismos grafos): fp32 2,9x tiempo real e int8 2,3x tiempo real; en WASM los kernels de matriz int8 son mas lentos que los de coma flotante, por lo que allí fp32 es mas rapido e int8 solo aporta menor tamano.

Precision de lectura sobre 1.202 frases (1.002 con las seis voces, 200 con voces aleatorias), misma frase y semilla en ambas versiones, evaluadas con dos reconocedores de voz (Sarvam saaras v4 y Hima ASR). Metrica: porcentaje de letras erroneas (menor es mejor):

| Letras erroneas | fp32 | int8 |
|---|---|---|
| Voces integradas, Sarvam saaras v4 | 3,15% | 3,39% |
| Voces integradas, Hima ASR | 4,15% | 4,07% |
| Voces aleatorias, Sarvam saaras v4 | 4,74% | 3,76% |
| Voces aleatorias, Hima ASR | 5,16% | 4,16% |

La diferencia linea a linea entre int8 y fp32 es de +0,04 puntos en Sarvam (intervalo de confianza del 95% de -0,42 a +0,49), lo que el autor interpreta como la misma precision. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a un modelo TTS.

## Requisitos de hardware

- VRAM: no aplica en el caso principal, ya que el modelo esta disenado para inferencia en CPU. No se especifica requisito de VRAM para una hipotetica ejecucion en GPU.
- CPU: funciona en Windows, Linux y macOS. Velocidad de referencia en Apple M4 Pro: 15,0x tiempo real con int8 a 4 hebras y 10,5x a 1 hebra.
- GPU: no se documentan GPU recomendadas ni soporte GPU especifico; el foco del modelo es CPU.
- Cabe en cualquier equipo de consumo: los ficheros por conjunto de voz son de 84 MB en int8 y 273 MB en fp32, mas el decodificador y el resto de artefactos del repositorio (0,7 GB en total).
- Despliegue: onnxruntime en Python (API `OnnxTTS` del paquete `hima_onnx`) y onnxruntime-web 1.23 en navegador con WASM. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: expresados en factor de tiempo real segun la tabla anterior; no se publican valores absolutos de latencia en milisegundos.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia interna, la unica comparacion disponible es entre las dos precisiones del propio modelo (fp32 frente a int8) en las tablas de rendimiento y precision anteriores.

| Modelo | Parametros | Idiomas | Formato | Licencia | Contexto |
|---|---|---|---|---|---|
| hima-tts-nano-te-ONNX | 62 M | te, en | ONNX | other | no disponible |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia es "other" y no se detallan sus terminos; es imprescindible revisar las condiciones antes de un uso comercial.
- El modelo esta especializado en telugu; el soporte de ingles se limita a texto mezclado y no se documenta como sintesis completa en ingles.
- No se documentan sesgos conocidos, pero al ser un modelo de voz entrenado con datos no especificados puede reproducir sesgos de acento, genero o prosodia de dichos datos.
- Riesgo de alucinacion en la pronunciacion: la evaluacion del autor reporta entre un 3,15% y un 5,16% de letras erroneas segun reconocedor y tipo de voz, por lo que la fidelidad no es perfecta.
- La clonacion de voz requiere el repositorio principal con PyTorch al menos una vez; la version ONNX por si sola no permite extraer voces de grabaciones.
- En navegador, int8 es mas lento que fp32 con WASM; la eleccion de precision debe hacerse segun el entorno de despliegue.
- No se especifican la longitud de contexto ni el limite de texto por llamada; los textos largos probablemente deban dividirse en frases.
- No dispone de tool calling, agentes ni capacidades multimodales, por lo que no debe plantearse como sustituto de un LLM.
- El uso de clonacion de voz conlleva riesgos de suplantacion; conviene aplicar controles de consentimiento en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Prahaladha/hima-tts-nano-te-ONNX
- Modelo base: https://huggingface.co/Prahaladha/hima-tts-nano-te
