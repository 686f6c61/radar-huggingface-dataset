# safwan-o/supertonic-3-int8

## Resumen

Supertonic 3 int8 es una versión cuantizada del modelo de síntesis de voz Supertone/supertonic-3, publicada por el usuario safwan-o. Se trata de un export a ONNX con pesos en int8 diseñado específicamente para ejecución en el navegador mediante onnxruntime-web (WASM) y en dispositivos con recursos limitados. El repositorio ocupa 0,2 GB y los cuatro grafos ONNX suman 111,3 MB, frente a los 398 MB de la versión original en fp32.

La cuantización mantiene la misma estructura de cuatro grafos (duration_predictor, text_encoder, vector_estimator y vocoder), los mismos nombres de fichero, las mismas entradas y salidas, y los mismos ficheros auxiliares (`tts.json`, `unicode_indexer.json` y estilos de voz) que el modelo original, de modo que cualquier cargador compatible con los ficheros oficiales funciona sin cambios. El modelo base es un sistema de text-to-speech multilingüe con arquitectura de estimación de flujo por pasos de denoising.

Su relevancia radica en que permite síntesis de voz de calidad cercana a fp32 en entornos sin GPU y en el navegador, con una huella de memoria mucho menor y sin necesidad de adaptar el pipeline de inferencia existente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema TTS de cuatro grafos ONNX (duration_predictor, text_encoder, vector_estimator, vocoder) con estimacion por pasos de denoising |
| Parametros totales | No disponible (el repo pesa 0,2 GB; los pesos ONNX suman 111,3 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (Conv weights int8 + per-tensor MatMulInteger en text_encoder y vector_estimator; weight-only int8 en vocoder; duration_predictor en fp32) |
| Idiomas soportados | Multilingue (la model card cita pruebas en aleman e ingles; lista completa no disponible) |
| Licencia | BigScience OpenRAIL-M (heredada del modelo base) |
| Formato de pesos | ONNX (int8 y fp32) |

## Arquitectura y entrenamiento

El modelo es una copia cuantizada del original Supertone/supertonic-3 (revisión `3cadd1ee6394adea1bd021217a0e650ede09a323`). La arquitectura se divide en cuatro grafos ONNX: un `duration_predictor` que estima la duración de cada segmento de texto, un `text_encoder` que codifica el texto, un `vector_estimator` que realiza la estimación por pasos de denoising del latente, y un `vocoder` que convierte el latente en audio. El export mantiene los mismos nombres de fichero, entradas, salidas y ficheros auxiliares que el original.

La cuantización aplica pesos int8 en las convoluciones de `text_encoder` y `vector_estimator` con MatMulInteger por tensor, y cuantización weight-only int8 en el `vocoder`. El `duration_predictor` se deja en fp32 porque, según el autor, la cuantización a int8 desplazaba las duraciones aproximadamente un 5 %. Se evita deliberadamente `ConvInteger` porque onnxruntime-web y onnxruntime-node no lo implementan.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Síntesis de voz (text-to-speech) multilingüe a partir de texto.
- Control de estilo de voz mediante los ficheros de estilos incluidos (voice styles).
- Inferencia en navegador mediante onnxruntime-web (WASM) y en Node mediante onnxruntime-node.
- Ejecución en CPU con 4 hilos, sin requerir GPU.
- Compatibilidad directa con cargadores del modelo oficial (mismos nombres, entradas y salidas).
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada.

## Casos de uso

- Síntesis de voz en aplicaciones web sin backend: el modelo puede cargarse en el navegador con onnxruntime-web (WASM) y generar audio localmente, con un tiempo de carga en frío de 1,2 s y un factor de tiempo real de 0,79 en las pruebas del autor con 4 hilos.
- Lectura de contenido en aplicaciones de accesibilidad: al ocupar 111,3 MB y tener un pico de RSS de 640 MB, es adecuado para dispositivos de gama baja o móviles donde no cabe un modelo fp32 de 398 MB.
- Asistentes de voz en el edge: se puede integrar en dispositivos IoT o embebidos con onnxruntime-node para convertir respuestas de texto en voz sin conexión a la nube.
- Generación de audio para prototipos y demos: al mantener los mismos ficheros auxiliares y estilos de voz que el original, permite sustituir el modelo fp32 por esta versión sin cambiar el pipeline de carga.
- Aplicaciones de aprendizaje de idiomas: la naturaleza multilingüe del modelo base permite generar pronunciaciones en varios idiomas (se documentan pruebas en alemán e inglés) para ejercicios de escucha.
- Narración de textos largos en servidor ligero: el factor de tiempo real de 0,79 con 4 hilos en CPU indica que puede generar audio más rápido que en tiempo real sin GPU dedicada, útil para procesar lotes de texto en un servidor modesto.

## Benchmarks y rendimiento

Datos medidos por el autor frente al original fp32, con 8 frases en alemán y 4 en inglés, ruido inyectado y longitudes latentes idénticas, voz F1, 8 pasos de denoising, onnxruntime-web 1.22 WASM con 4 hilos:

| Metrica | int8 (este modelo) | fp32 original |
|---|---|---|
| Distancia log-mel a fp32 (aleman) | 3,32 | referencia |
| Distancia log-mel a fp32 (ingles) | 3,05 | referencia |
| WER ASR (faster-whisper small) | 0,000 | 0,013 |
| Factor de tiempo real | 0,79 | 0,76 |
| Carga en frio | 1,2 s | 2,2 s |
| Pico de RSS | 640 MB | 1,29 GB |
| Tamano total de pesos | 111,3 MB | 398 MB |

El autor indica que un export int8 comunitario público midió 3,76 / 4,14 en la misma distancia log-mel, y que una comprobación auditiva ciega por una persona no detectó diferencias audibles.

## Requisitos de hardware

- VRAM estimada: no aplica en CPU; el pico de RSS medido es de 640 MB en onnxruntime-web WASM con 4 hilos.
- GPU recomendadas: no se requieren GPU; el modelo está orientado a CPU y navegador.
- Cabe en GPU de consumo: no disponible (no es el objetivo del export).
- Opciones de despliegue: onnxruntime-web (WASM) en navegador y onnxruntime-node en Node.js; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo TTS ONNX).
- Latencia y throughput: factor de tiempo real de 0,79 y carga en frío de 1,2 s con 4 hilos en las pruebas del autor.

## Comparativa con modelos similares

| Modelo | Formato | Tamano de pesos | Precision | Licencia |
|---|---|---|---|---|
| Supertonic 3 int8 (este) | ONNX | 111,3 MB | int8 + fp32 (duration_predictor) | OpenRAIL-M |
| Supertone/supertonic-3 (original) | ONNX | 398 MB | fp32 | OpenRAIL-M |
| Export int8 comunitario citado por el autor | ONNX | no disponible | int8 | no disponible |

No se dispone de datos de otros modelos TTS comparables en la información proporcionada.

## Limitaciones y advertencias

- Es una copia cuantizada: la precisión int8 introduce una distancia log-mel de 3,32 (alemán) y 3,05 (inglés) respecto al fp32, aunque el autor reporta que no se aprecian diferencias audibles.
- El `duration_predictor` se mantiene en fp32 porque la cuantización int8 desplazaba las duraciones aproximadamente un 5 %; no debe cuantizarse sin recalibrar.
- Se evita `ConvInteger` porque onnxruntime-web y onnxruntime-node no lo implementan; otros runtimes podrían tratarlo de forma distinta.
- La licencia BigScience OpenRAIL-M impone restricciones de uso de su Attachment A, que se aplican a esta copia y a cualquier producto derivado, y deben transmitirse al redistribuir.
- Todo el crédito del modelo corresponde a Supertone Inc.; solo la cuantización es obra del autor del repositorio.
- La lista completa de idiomas soportados no está disponible; las pruebas documentadas cubren alemán e inglés.
- No hay datos de sesgos, riesgo de alucinación ni comportamiento en producción más allá de las métricas del autor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/safwan-o/supertonic-3-int8
- Modelo base: https://huggingface.co/Supertone/supertonic-3
