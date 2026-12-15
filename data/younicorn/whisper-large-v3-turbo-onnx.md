# Younicorn/whisper-large-v3-turbo-ONNX

## Resumen

`Younicorn/whisper-large-v3-turbo-ONNX` es una conversión a ONNX del modelo de reconocimiento automático del habla `openai/whisper-large-v3-turbo`, publicada por el usuario Younicorn. El repositorio reúne en un único paquete las distintas precisiones del grafo ONNX (fp16, fp8, int16, q4f16 y q8f16), con los pesos externos en ficheros `*.onnx_data` adyacentes, de modo que cualquier programa basado en ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlas directamente.

El interés de esta variante radica en la portabilidad y en la eficiencia: al estar en formato ONNX, el modelo puede ejecutarse en GPU con CUDA, en CPU, en WebGPU/WASM e incluso en NPU o WebNN según la precisión elegida, con tamaños que van de 563 MB (q4f16) a 1.618 MB (fp16). El autor proporciona métricas propias de fidelidad, WER y velocidad medidas en una RTX 4070 Ti de 12 GB y un Intel i7-8700K con ONNX Runtime 1.29.

El modelo base es Whisper large-v3-turbo de OpenAI, la variante acelerada de Whisper large-v3 orientada a transcripción multilingüe con menos capas de decodificador. La licencia declarada es MIT, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo) exportado a grafos ONNX |
| Parametros totales | no disponible (el modelo base Whisper large-v3-turbo ronda los 809 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper, no confirmada en la informacion proporcionada) |
| Tipos de cuantizacion | fp16, fp8 (E4M3 W8A8), int16 (A16W8), q4f16, q8f16 |
| Idiomas soportados | no disponible en la ficha; las metricas del autor cubren ingles y frances (fleurs-en, fleurs-fr) y una prueba de idioma sobre fleurs-5 |
| Licencia | MIT |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |
| Tamano del repositorio | 7,2 GB |
| Libreria | onnx |
| Modelo base | openai/whisper-large-v3-turbo |
| Descargas / likes | 32 descargas, 0 likes |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper large-v3-turbo: un transformer encoder-decoder para reconocimiento automático del habla que procesa audio en ventanas de 30 segundos y genera transcripciones token a token. La variante "turbo" de OpenAI reduce el número de capas del decodificador respecto a large-v3 para acelerar la inferencia manteniendo la calidad de transcripción. Esta ficha no aporta detalles sobre el corpus de entrenamiento, el número de tokens ni si hubo etapas de ajuste fino con RLHF o DPO; esos datos corresponden al modelo original de OpenAI y no se detallan aquí.

La contribución de este repositorio es la exportación a ONNX y la cuantización. El autor indica que los grafos float32 son la referencia a partir de la cual se construyen las demás precisiones y que no se publican. Las variantes que perdían calidad o no aportaban ganancia fueron eliminadas. Cada precisión se distribuye como `onnx/{componente}_{precision}.onnx` con sus pesos externos al lado, y el decodificador puede cargarse fusionado o como par separado, pero no ambos a la vez. Las métricas de fidelidad se calculan como similitud coseno de las salidas frente al grafo float32 sobre entradas reales.

## Capacidades

- Transcripción de audio a texto (speech-to-text) mediante el encoder-decoder de Whisper.
- Detección de idioma: el autor reporta una prueba de idioma sobre fleurs-5 con 100,00 % de acierto en fp16, q4f16 y q8f16.
- Transcripción multilingüe: se reportan métricas para inglés y francés; el conjunto de idiomas completo del modelo base no se detalla en la información proporcionada.
- Ejecución multiplataforma vía ONNX Runtime: GPU con CUDA, CPU, WebGPU, WASM, TensorRT (para fp8), NPU y WebNN (para int16).
- No se mencionan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento; el modelo es exclusivamente de transcripción.

## Casos de uso

- Transcripción de reuniones y llamadas en tiempo casi real: con 32,7x tiempo real en GPU (fp16) o 35,1x en q4f16/q8f16 según las mediciones del autor, el modelo puede transcribir flujos de audio en directo en una estación de trabajo con GPU consumer.
- Subtitulado automático de vídeo en inglés y francés: los WER reportados (6,63 % en fleurs-en para fp16, 4,94 % en fleurs-fr) lo hacen adecuado para generar subtítulos con revisión humana posterior.
- Transcripción de audio largo: la métrica "transcription long-fr" (WER 9,81 % en fp16) indica que el modelo se ha evaluado sobre audio de larga duración, útil para podcasts o grabaciones extensas.
- Despliegue en navegador o aplicaciones web: las variantes q4f16 y q8f16 corren en WebGPU y WASM, lo que permite transcripción local en el cliente sin enviar audio a un servidor.
- Inferencia en dispositivos sin GPU: las variantes int16 (NPU, CPU, WebNN, WASM) y fp16 en CPU permiten ejecutar el modelo en portátiles o equipos embebidos con ONNX Runtime.
- Integración en aplicaciones C++/C#: al ser grafos ONNX estándar, pueden cargarse desde servicios de escritorio o backends empresariales sin dependencias de Python.
- Transcripción en entornos con memoria limitada: q4f16 ocupa 563 MB de pesos y 1.721 MB de memoria de proceso en carga ligera según el autor, lo que facilita su despliegue en GPUs de gama media.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (medidos en una NVIDIA RTX 4070 Ti de 12 GB y un Intel i7-8700K con ONNX Runtime 1.29; la velocidad es la del proceso completo en GPU):

| Precision | Tamano | Calidad | Velocidad | Memoria |
|---|---|---|---|---|
| fp16 | 1.618 MB | idioma fleurs-5: 100,00 %; WER fleurs-en: 6,63 %; WER fleurs-fr: 4,94 %; WER long-fr: 9,81 % | 32,7x tiempo real (GPU) | 2.915 MB |
| fp8 | 994 MB | fidelidad a float32: 0,908 | no medida | no medida |
| int16 | 1.397 MB | fidelidad a float32: 0,994 | no medida | no medida |
| q4f16 | 563 MB | idioma fleurs-5: 100,00 %; WER fleurs-en: 5,37 %; WER fleurs-fr: 5,13 %; WER long-fr: 10,22 % | 35,1x tiempo real (GPU) | 1.721 MB |
| q8f16 | 930 MB | idioma fleurs-5: 100,00 %; WER fleurs-en: 4,71 %; WER fleurs-fr: 5,72 %; WER long-fr: 9,79 % | 35,1x tiempo real (GPU) | 2.155 MB |

Notas del autor: la fidelidad es la similitud coseno frente al grafo float32 (1 = idéntico); la memoria corresponde al proceso en carga ligera y aumenta con lotes mayores o con el pool de memoria por defecto de ONNX Runtime; el tamaño es lo que carga un programa (decodificador fusionado o su par separado, no ambos); las celdas vacías no se midieron en las condiciones propias de esa precisión. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: entre 1,7 GB (q4f16) y 2,9 GB (fp16) de memoria de proceso en carga ligera según las mediciones del autor; un lote mayor o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- GPU recomendadas: el autor midió en una RTX 4070 Ti de 12 GB; cualquier GPU con CUDA y al menos 3-4 GB de VRAM debería poder ejecutar fp16 y q8f16, y alrededor de 2 GB para q4f16.
- Cabe en GPU consumer: sí, en tarjetas de gama media con 4 GB o más; q4f16 (563 MB de pesos) es la opción más ligera para GPUs pequeñas.
- CPU: fp16, int16, q4f16 y q8f16 se ejecutan en CPU; el autor midió con un Intel i7-8700K, aunque no reporta velocidad en CPU.
- Aceleradores especiales: fp8 requiere TensorRT o CUDA; int16 está pensado para NPU, CPU, WebNN y WASM.
- Opciones de despliegue: ONNX Runtime en Python, C++, C#, transformers.js, WebGPU, WASM, TensorRT y WebNN.
- Latencia y throughput: 32,7x tiempo real en GPU con fp16 y 35,1x con q4f16 y q8f16, según el autor; no se reportan cifras de latencia absoluta ni de CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/whisper-large-v3-turbo-ONNX | no disponible (base Whisper large-v3-turbo) | ventana de 30 s (Whisper) | WER fleurs-en 4,71-6,63 % según precision; 32,7-35,1x tiempo real en GPU | MIT | Hugging Face, formato ONNX |
| openai/whisper-large-v3-turbo | no disponible en la informacion proporcionada | ventana de 30 s (Whisper) | no disponible en la informacion proporcionada | MIT | Hugging Face, pesos PyTorch/safetensors |
| openai/whisper-large-v3 | no disponible en la informacion proporcionada | ventana de 30 s (Whisper) | no disponible en la informacion proporcionada | MIT | Hugging Face |

La comparación se limita al modelo base y a su predecesor large-v3 porque la información proporcionada no incluye datos de otros modelos de ASR. La ventaja diferencial de esta variante es el formato ONNX con múltiples precisiones y la portabilidad a WebGPU, WASM, NPU y WebNN, que las versiones de OpenAI no ofrecen empaquetadas de esta forma.

## Limitaciones y advertencias

- Los datos de benchmarks son mediciones del autor en un único hardware (RTX 4070 Ti, i7-8700K) y con ONNX Runtime 1.29; no hay validación independiente.
- La fidelidad de fp8 frente a float32 es 0,908, notablemente inferior a la de int16 (0,994); conviene revisar la calidad antes de usar fp8 en producción.
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir las métricas de fidelidad desde el repositorio.
- No se detalla la lista completa de idiomas soportados ni el rendimiento fuera de inglés y francés; la prueba de idioma sobre fleurs-5 no especifica qué cinco idiomas son.
- El repositorio tiene 32 descargas y 0 likes, lo que indica un uso muy limitado y poca validación comunitaria.
- El decodificador debe cargarse fusionado o como par separado, pero no ambos a la vez; cargar los dos incrementa el consumo de memoria.
- La memoria reportada corresponde a carga ligera; en producción con lotes mayores o el pool de memoria por defecto de ONNX Runtime el consumo será superior.
- La licencia MIT se hereda del modelo base; conviene verificar las condiciones de uso de Whisper large-v3-turbo de OpenAI antes de un despliegue comercial.
- No se mencionan mecanismos de mitigación de sesgos ni de alucinación; como todo modelo de ASR, puede producir transcripciones incorrectas en audio ruidoso o con acentos poco representados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/whisper-large-v3-turbo-ONNX
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
