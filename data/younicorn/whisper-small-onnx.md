# Younicorn/whisper-small-ONNX

## Resumen

`Younicorn/whisper-small-ONNX` es una exportación a formato ONNX del modelo de reconocimiento automático de voz `openai/whisper-small`, publicada por el usuario Younicorn. El repositorio reúne en un único espacio los grafos ONNX de tres precisiones distintas (`fp16`, `int16` y `q8f16`), junto con sus pesos externos en ficheros `*.onnx_data`, de modo que cualquier programa compatible con ONNX Runtime (Python, C++, C#, transformers.js, WebNN, WASM) puede cargarlos directamente sin necesidad de convertir el modelo.

El modelo subyacente es Whisper small de OpenAI, un transformer encoder-decoder orientado a transcripción y traducción de voz, con unas 244 millones de parámetros en su versión original. Esta exportación no añade capacidades nuevas: su valor está en ofrecer variantes cuantizadas listas para producción con métricas de fidelidad, velocidad y memoria medidas por el autor sobre una RTX 4070 Ti y un Intel i7-8700K.

Es relevante porque simplifica el despliegue de Whisper en entornos donde no se quiere depender de PyTorch, incluyendo inferencia en navegador (WebGPU/WASM), dispositivos con NPU y servidores ligeros, manteniendo una calidad muy cercana al grafo float32 de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper small de OpenAI) |
| Parametros totales | No disponible en la informacion proporcionada (el modelo base whisper-small tiene ~244 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (Whisper opera sobre ventanas de audio de 30 s) |
| Tipos de cuantizacion | `fp16` (float16 pesos y computo), `int16` (activaciones int16, pesos int8, A16W8), `q8f16` (pesos 8 bits, computo float16) |
| Idiomas soportados | No disponibles en la informacion proporcionada (el modelo base es multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |
| Libreria | onnx |
| Tamano del repositorio | 2.8 GB |
| Modelo base | openai/whisper-small |
| Descargas / likes | 35 descargas, 0 likes |

## Arquitectura y entrenamiento

La arquitectura corresponde a Whisper small: un transformer encoder-decoder entrenado por OpenAI para tareas de reconocimiento automático de voz, traducción de voz y detección de idioma. El encoder procesa espectrogramas log-Mel y el decoder genera tokens de texto de forma autorregresiva. Esta ficha no incluye información sobre el dataset de entrenamiento original, el número de tokens ni si hubo etapas de ajuste fino con RLHF o DPO; esos datos pertenecen a la model card de `openai/whisper-small` y no se reproducen aquí.

La aportación de este repositorio es exclusivamente de despliegue: el autor exporta el modelo a ONNX en tres precisiones y publica métricas comparativas. Según la model card, las variantes que perdían calidad o no aportaban ganancias fueron eliminadas, y los grafos float32 de referencia no se publican. Las precisiones disponibles son `fp16` (485 MB), `int16` (637 MB, orientada a NPU/CPU/WebNN/WASM) y `q8f16` (299 MB).

## Capacidades

- Transcripción de audio a texto (speech-to-text) en varios idiomas, heredada de Whisper small.
- Detección de idioma: la model card reporta un 100,00 % de acierto en `fleurs-5` para `fp16` y `q8f16`.
- Traducción de voz y transcripción de audio largo (se reporta WER en `fleurs-en`, `fleurs-fr` y `long-fr`).
- Ejecución en múltiples backends mediante ONNX Runtime: GPU con CUDA, CPU, WebGPU, WASM, WebNN y NPU.
- No se documenta soporte de tool calling, agentes, visión ni audio generativo; el modelo es exclusivamente de reconocimiento de voz.

## Casos de uso

- Transcripción de reuniones y llamadas: el modelo convierte audio en texto con un WER de 7,27 % en inglés (`fleurs-en`) y 11,94 % en francés (`fleurs-fr`) en la variante `fp16`, suficiente para actas automáticas y búsqueda sobre grabaciones.
- Subtitulado de vídeo en tiempo casi real: la variante `q8f16` alcanza 19,6 veces el tiempo real en GPU (RTX 4070 Ti), lo que permite generar subtítulos de un vídeo de una hora en unos pocos minutos.
- Inferencia en navegador: los grafos ONNX pueden cargarse con transformers.js o WebGPU/WASM, habilitando transcripción local en aplicaciones web sin enviar audio a servidores.
- Despliegue en dispositivos con NPU: la precisión `int16` (A16W8) está pensada para NPU, CPU, WebNN y WASM, útil en portátiles o equipos embebidos con aceleradores de IA.
- Servicios de transcripción en servidores ligeros: al no requerir PyTorch, el modelo se integra en servicios C++, C# o Python con ONNX Runtime, reduciendo el tamaño de la imagen de contenedor (299 MB en `q8f16`).
- Procesado por lotes de archivos de audio largos: la variante `fp16` reporta un WER de 14,95 % en `long-fr`, adecuada para pipelines de archivado y análisis de grabaciones extensas.
- Detección automática de idioma en contenido multimedia: el 100 % de acierto en `fleurs-5` permite enrutar audios multilingües antes de aplicar el modelo de transcripción correspondiente.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (medidos con ONNX Runtime 1.29 sobre RTX 4070 Ti de 12 GB e Intel i7-8700K):

| Precision | Tamano | Calidad | Velocidad | Memoria |
|---|---|---|---|---|
| `fp16` | 485 MB | Idioma fleurs-5: 100,00 % · WER fleurs-en: 7,27 % · WER fleurs-fr: 11,94 % · WER long-fr: 14,95 % | 18,5x tiempo real (GPU) | 1.591 MB |
| `int16` | 637 MB | Fidelidad a float32: 1,000 (coseno) | No medido | No medido |
| `q8f16` | 299 MB | Idioma fleurs-5: 100,00 % · WER fleurs-en: 7,27 % · WER fleurs-fr: 11,83 % · WER long-fr: 15,22 % | 19,6x tiempo real (GPU) | 1.215 MB |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: entre 1,2 GB (`q8f16`) y 1,6 GB (`fp16`) en carga ligera según las mediciones del autor; un batch mayor o el pool de memoria por defecto de ONNX Runtime incrementa el consumo.
- GPU recomendadas: el autor midió sobre una NVIDIA RTX 4070 Ti (12 GB); cualquier GPU con CUDA y al menos 2 GB de VRAM debería ser suficiente para las variantes cuantizadas.
- Cabe en GPU de consumo: sí, en tarjetas con 2 GB o más de VRAM (por ejemplo, RTX 3050, RTX 4060, RTX 4070 Ti). En CPU también es viable gracias a las variantes `int16` y `q8f16`.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), transformers.js, WebGPU, WASM, WebNN y NPU.
- Latencia y throughput: 18,5x tiempo real en GPU para `fp16` y 19,6x para `q8f16`. No se reportan cifras de CPU ni de `int16`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/whisper-small-ONNX | No disponible (~244 M en el base) | No disponible (ventanas de 30 s) | WER 7,27 % en fleurs-en (`fp16`/`q8f16`) | Apache 2.0 | ONNX, 3 precisiones |
| openai/whisper-small | ~244 M | Ventanas de 30 s | WER de referencia de Whisper small | Apache 2.0 | PyTorch/safetensors en Hugging Face |
| openai/whisper-base | ~74 M | Ventanas de 30 s | Inferior a small en precisión | Apache 2.0 | PyTorch/safetensors |

La comparativa con otros modelos cuantizados de Whisper en ONNX no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no publica los grafos float32 de referencia, por lo que no es posible reproducir las métricas de fidelidad desde este espacio.
- Las mediciones de velocidad y memoria se realizaron en un único entorno (RTX 4070 Ti + ONNX Runtime 1.29); en otras GPU o versiones de runtime los valores pueden variar.
- La variante `int16` no tiene mediciones de velocidad ni memoria publicadas, solo fidelidad coseno de 1,000.
- El modelo hereda los sesgos y errores de Whisper small: puede alucinar texto en segmentos de silencio o ruido y tiene peor rendimiento en idiomas con pocos datos.
- El WER en francés (11,83-11,94 %) y en audio largo (14,95-15,22 %) es notablemente superior al de inglés (7,27 %), lo que debe tenerse en cuenta en producción multilingüe.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base `openai/whisper-small`.
- El repositorio tiene 35 descargas y 0 likes, por lo que no hay evidencia comunitaria de validación en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/whisper-small-ONNX
- Modelo base: https://huggingface.co/openai/whisper-small
