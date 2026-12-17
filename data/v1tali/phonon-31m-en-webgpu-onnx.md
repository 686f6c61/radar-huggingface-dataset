# V1tali/phonon-31m-en-WebGPU-ONNX

## Resumen

Phonon-31M English (WebGPU ONNX) es una reedición cuantizada del modelo de síntesis de voz gradium/phonon-31m-en, publicada por el usuario V1tali para su ejecución en navegador mediante WebGPU y ONNX Runtime. El modelo original es un sistema text-to-speech de 31 millones de parámetros que combina un modelo de lenguaje de flujo (flow LM) con el vocoder Mimi de Kyutai, y esta variante reorganiza sus pesos para reducir el tamaño de descarga sin perder calidad de audio.

El problema que resuelve es doble: el vocoder Mimi en FP32 ocupa 41 MB (y la cuantización estándar a FP16 introduce siseo audible), mientras que el modelo de lenguaje en 4 bits suena más áspero que en FP32 en frases con matices. Esta versión aplica almacenamiento de pesos en FP16 con aritmética FP32 (W16A32) al decoder Mimi, reduciéndolo a 21 MB, y ofrece un flow LM en 8 bits de 34 MB que iguala la naturalidad del FP32. El paquete recomendado Q8 + W16A32 pesa 55 MB, menos que el par upstream Q4 + FP32 (67 MB).

Es relevante porque demuestra que es posible ejecutar TTS neuronal de calidad razonable íntegramente en el navegador, con descargas inferiores a 60 MB y sin depender de servidores, algo útil para aplicaciones web con requisitos de privacidad o conectividad limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow LM + vocoder Mimi (Kyutai); inferencia ONNX |
| Parametros totales | 31M (modelo base phonon-31m-en) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8 (flow LM), Q4 (flow LM), W16A32 (vocoder Mimi, pesos FP16 con matematicas FP32) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (archivos unicos .onnx, sin sidecar .onnx_data) |

## Arquitectura y entrenamiento

El modelo base gradium/phonon-31m-en es un sistema de texto a voz de 31 millones de parametros que sigue el esquema de dos etapas habitual en TTS neuronal moderno: un modelo de lenguaje autorregresivo de flujo (flow LM) que genera latentes acusticos a partir del texto, y un vocoder Mimi (desarrollado por Kyutai) que decodifica esos latentes en audio a 24 kHz. Esta variante no reentrena el modelo: solo modifica la representacion de los pesos para inferencia en navegador.

La innovacion tecnica principal de esta reedicion es la cuantizacion W16A32 del decoder Mimi. La cuantizacion completa a FP16 falla en el decoder de Mimi porque sus capas ConvTranspose de sobremuestreo y sus LayerNorms desbordan el rango de 16 bits y anaden ruido de fondo audible; por eso solo se almacenan en FP16 los 19 pesos grandes de tipo Conv, ConvTranspose, MatMul y Gemm, mientras que los calculos se realizan en FP32. Ademas, el flow LM en Q4 se reempaqueta en un unico archivo de 20 MB sin sidecar .onnx_data, y se anade un flow LM en Q8 de 34 MB como variante recomendada. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Sintesis de voz (text-to-speech) en ingles a partir de texto, con salida de audio a 24 kHz.
- Multiples voces: el autor evalua 24 voces en ingles, incluyendo acentos de EE. UU., Reino Unido, voces de personaje, susurro y 6 acentos adicionales.
- Ejecucion en navegador mediante WebGPU y ONNX Runtime, sin servidor.
- Tres variantes de calidad/tamano: Q8 + W16A32 (recomendada, 55 MB), Q4 + W16A32 (la mas pequena, 41 MB) y referencia FP32 upstream (161 MB).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni vision; es un modelo especifico de TTS.
- Soporte de instrucciones por voz (voice selection) mediante identificadores como us-easton, uk-maeve o ch-mortlake.

## Casos de uso

- Narracion de articulos en el navegador: el modelo puede leer contenido web en cliente con una descarga de 55 MB, sin enviar el texto a un servidor, lo que resulta adecuado para aplicaciones de lectura con requisitos de privacidad.
- Accesibilidad web: integracion en lectores de pantalla o extensiones de navegador que convierten texto seleccionado en voz, aprovechando la ejecucion via WebGPU y el tamano reducido del paquete.
- Asistentes conversacionales en el cliente: generacion de respuestas habladas en aplicaciones web interactivas donde la latencia de red al servidor de TTS es un cuello de botella.
- Contenido educativo y e-learning: locucion de lecciones o ejercicios con voces distintas (US, UK, personaje) para variar el tono segun el contexto.
- Prototipado de interfaces de voz: pruebas rapidas de UX de voz en paginas web sin infraestructura de backend, usando la variante Q4 de 41 MB para entornos con ancho de banda limitado.
- Generacion de audio para demos y juegos web: sintesis de lineas de dialogo de personajes con voces de tipo character (por ejemplo ch-mortlake) directamente en el navegador.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye muestras de audio y metricas (UTMOS22, WER de Whisper, STOI, SI-SDR) que sirven para estudiar el impacto de Q8 frente a Q4 y de W16A32 frente a FP32 en un caso real.

## Benchmarks y rendimiento

El autor publica metricas medidas sobre 24 voces en ingles con UTMOS22-Strong (escala 1 a 5 de naturalidad) y WER de Whisper base.en:

| Variante | Archivos | Tamano total | Naturalidad (UTMOS22) | WER Whisper | CPU ms/frame |
|---|---|---:|---:|---:|---:|
| Q8 + W16A32 (recomendada) | flow_lm_q8.onnx (34 MB) + mimi_decoder.onnx (21 MB) | 55 MB | 4.39 | 1.0% | 1.0 ms |
| Q4 + W16A32 (la mas pequena) | flow_lm_q4.onnx (20 MB) + mimi_decoder.onnx (21 MB) | 41 MB | 4.22 | 2.3% | 0.8 ms |
| Referencia FP32 upstream | flow_lm.onnx (120 MB) + Mimi FP32 (41 MB) | 161 MB | 4.36 | 1.4% | 2.1 ms |

En latentes identicos de flow_lm_q4 sobre las 24 voces, el Mimi W16A32 iguala al FP32 con UTMOS22 sin cambios (4.26 frente a 4.26), STOI de inteligibilidad de 1.00 en todos los clips, el mismo WER de Whisper del 2.1%, SI-SDR medio de 65 dB (60 dB en la peor voz) y 0.1 dB de distancia log-espectral. No se han publicado resultados de benchmarks adicionales (por ejemplo MMLU o HumanEval), ya que el modelo no es de texto generativo.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; el modelo se ejecuta en navegador via WebGPU, con un peso total de 41 a 55 MB en las variantes cuantizadas (161 MB en la referencia FP32).
- GPU recomendadas: cualquier GPU con soporte WebGPU en el navegador (Chrome, Edge); no se especifican modelos concretos en la informacion disponible.
- Cabe en GPU de consumo y en GPU integradas, dado el tamano de 41-55 MB; tambien se reportan tiempos de CPU de 0.8 a 1.0 ms por frame en las variantes cuantizadas, lo que sugiere viabilidad en CPU.
- Opciones de despliegue: ONNX Runtime con backend WebGPU en navegador; los archivos .onnx unicos facilitan su carga en el cliente. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo TTS de este tipo).
- Latencia y throughput: el autor reporta 1.0 ms/frame en CPU para Q8 + W16A32 y 0.8 ms/frame para Q4 + W16A32; no se publican cifras de latencia extremo a extremo ni throughput en WebGPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| V1tali/phonon-31m-en-WebGPU-ONNX (Q8 + W16A32) | 31M | no disponible | UTMOS22 4.39, WER 1.0%, 55 MB | Apache 2.0 | Hugging Face, ONNX para navegador |
| gradium/phonon-31m-en (FP32 upstream) | 31M | no disponible | UTMOS22 4.36, WER 1.4%, 161 MB | Apache 2.0 | Hugging Face |
| onnx-community/phonon-31m-en-ONNX (Q4 + FP32) | 31M | no disponible | Referencia del autor: 67 MB, calidad inferior a Q8 + W16A32 en fraseo con matices | Apache 2.0 | Hugging Face |
| Otros TTS en navegador (p. ej. Piper, Kokoro) | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a las variantes del mismo modelo base, ya que la informacion disponible no incluye datos de otros sistemas TTS comparables.

## Limitaciones y advertencias

- Solo soporta ingles; no hay soporte multilingue documentado.
- Es un modelo TTS, no un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes.
- La cuantizacion Q4 reduce la naturalidad (UTMOS22 4.22 frente a 4.39 en Q8) y aumenta el WER (2.3% frente a 1.0%); para produccion se recomienda Q8 + W16A32.
- La cuantizacion completa a FP16 del vocoder Mimi produce siseo audible; no debe sustituirse W16A32 por FP16 estandar.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion (en TTS, errores de pronunciacion o prosodia) ni sobre el dataset de entrenamiento del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base gradium/phonon-31m-en y del vocoder Mimi de Kyutai, cuyas licencias no se detallan en la informacion proporcionada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; es una publicacion reciente y poco validada por la comunidad.
- La ejecucion en navegador depende de WebGPU, que no esta disponible en todos los navegadores ni en todos los sistemas operativos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/V1tali/phonon-31m-en-WebGPU-ONNX
- Modelo base: https://huggingface.co/gradium/phonon-31m-en
- Version ONNX de la comunidad: https://huggingface.co/onnx-community/phonon-31m-en-ONNX
- Exportacion ONNX de UTMOS usada en la evaluacion: https://huggingface.co/OpenVoiceOS-Model-Exports/utmos-onnx
- Muestras de audio (MP3) en el repositorio: https://huggingface.co/V1tali/phonon-31m-en-WebGPU-ONNX/resolve/main/samples/us-easton-q8-w16a32.mp3 (y analogos para uk-maeve, ch-mortlake y comparativas Q4/FP32)
