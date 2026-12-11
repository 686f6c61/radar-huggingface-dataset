# no1s-aip-hf/cohere-transcribe-2.0-nano-onnx

## Resumen

Cohere Transcribe 2.0 nano ONNX es una exportación no oficial del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0-nano, publicada por el usuario no1s-aip-hf. El objetivo es permitir la inferencia sin PyTorch, usando únicamente ONNX Runtime en Python, Node.js u otros entornos, lo que simplifica el despliegue en infraestructura de CPU. El paquete separa el modelo en un grafo de encoder (fp32, 1,47 GB) y un grafo de decoder cuantizado a int8 dinámico (143 MB) con caché de clave-valor.

La relevancia de esta conversión radica en su eficiencia en CPU: el autor reporta un factor de tiempo real de aproximadamente 0,075, es decir, unos 4,5 minutos para transcribir una hora de audio en la CPU de un portátil con 4 hilos. La precisión se mantiene prácticamente idéntica a la del modelo original en las pruebas realizadas sobre FLEURS, con un CER del 3,10 % en japonés y del 4,13 % en coreano. Es, por tanto, una opción interesante para transcripción en entornos sin GPU.

La exportación cubre únicamente japonés, coreano e inglés mediante ficheros de prompts, aunque el modelo original soporta 14 idiomas. No incluye las funciones de timestamps ni alineación del modelo original, y solo implementa decodificación greedy. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer para ASR (exportado como dos grafos ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventanas de audio de hasta 30 segundos por segmento |
| Tipos de cuantizacion | Decoder en int8 dinámico (MatMul/Gemm); encoder en fp32 |
| Idiomas soportados | ja, ko, en (la exportación); el modelo original soporta 14 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (encoder.onnx fp32, decoder.int8.onnx) |

## Arquitectura y entrenamiento

El modelo subyacente es un sistema ASR de tipo encoder-decoder transformer. En esta exportación, el encoder recibe la forma de onda en float32 a 16 kHz mono y produce las claves y valores de atención cruzada con forma `[4, 1, 8, frames, 128]`, lo que sugiere 4 capas, 1 cabeza de batch y 8 cabezas de atención con dimensión 128 por cabeza. El extractor de características se ha reimplementado dentro del propio grafo del encoder, de modo que la entrada es directamente el audio. El decoder consume tokens de prompt específicos por idioma (definidos en `prompts.json`), mantiene una caché de clave-valor propia (`past_k`, `past_v` con forma `[4, 1, 4, past, 128]`) y emite logits sobre un vocabulario de 16 384 tokens.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original. Las diferencias introducidas en la conversión son: separación en dos grafos, reimplementación del extractor de características, omisión del dither (1e-5) en el extractor, cuantización int8 del decoder y ausencia de las funciones de timestamps y alineación. La cuantización int8 del encoder se descartó porque degradaba notablemente la precisión en las pruebas del autor.

## Capacidades

- Transcripción de voz a texto en japonés, coreano e inglés con la exportación incluida.
- Procesamiento de audio de hasta 30 segundos por ventana; el script de ejemplo segmenta audio largo en ventanas de 30 segundos.
- Decodificación greedy con caché de clave-valor para generación token a token.
- Inferencia sin PyTorch mediante ONNX Runtime (Python, Node.js y otros lenguajes con bindings).
- Ejecución en CPU con throughput práctico para transcripción por lotes o en tiempo casi real.
- Posibilidad de ampliar a otros idiomas del modelo original editando la lista de idiomas del script de exportación y regenerando los ficheros.
- No incluye tool calling, function calling, capacidades de agente, visión, audio de entrada más allá de la transcripción ni modo de razonamiento extendido.

## Casos de uso

- Transcripción por lotes en servidores sin GPU: el factor de tiempo real de ~0,075 permite procesar horas de audio en CPU con ONNX Runtime, adecuado para archivos de reuniones o podcasts en japonés, coreano o inglés.
- Subtitulado de contenido audiovisual: integrado en un pipeline que segmenta el audio en ventanas de 30 segundos y concatena las transcripciones, útil para plataformas de vídeo con audiencia en esos idiomas.
- Despliegue en edge o entornos embebidos: al no requerir PyTorch y usar un decoder de solo 143 MB en int8, puede ejecutarse en dispositivos con recursos limitados mediante ONNX Runtime.
- Integración en aplicaciones Node.js: los bindings de ONNX Runtime para Node.js permiten incorporar transcripción a servicios web sin depender de Python.
- Análisis de llamadas de atención al cliente: transcripción de grabaciones en japonés o coreano para su posterior procesamiento de texto, con coste de infraestructura reducido al usar CPU.
- Prototipado y evaluación de ASR: el script `transcribe.py` y los ficheros de vocabulario y prompts facilitan pruebas rápidas de precisión y latencia antes de adoptar el modelo original en producción.
- Archivado y búsqueda de audio: transcripción masiva de archivos históricos para indexación y búsqueda textual en los tres idiomas cubiertos.

## Benchmarks y rendimiento

Datos reportados por el autor sobre el conjunto de test de FLEURS, 20 enunciados por idioma, ONNX Runtime en CPU con 4 hilos:

| Idioma | Metrica | Esta exportacion | Modelo original (transformers) |
|---|---|---|---|
| Japones | CER | 3,10 % | 3,22 % |
| Coreano | CER | 4,13 % | 4,13 % |

El factor de tiempo real medido fue de aproximadamente 0,075 en la CPU de un portátil, equivalente a unos 4,5 minutos por hora de audio. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM: no aplica para ejecución en CPU; en GPU, el encoder fp32 de 1,47 GB y el decoder int8 de 143 MB caben holgadamente en cualquier GPU con 4 GB o más.
- GPU recomendadas: no disponibles en la información proporcionada; el autor documenta exclusivamente ejecución en CPU con ONNX Runtime.
- CPU: funciona en la CPU de un portátil con 4 hilos según las mediciones del autor.
- Cabe en GPU de consumo: sí, por tamaño de pesos, aunque no se han publicado pruebas en GPU.
- Opciones de despliegue: ONNX Runtime (Python, Node.js y otros bindings); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: factor de tiempo real ~0,075 en CPU de portátil con 4 hilos; aproximadamente 4,5 minutos por hora de audio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| cohere-transcribe-2.0-nano-onnx (esta exportacion) | no disponible | ventanas de 30 s | ja, ko, en | Apache 2.0 | ONNX |
| CohereLabs/cohere-transcribe-2.0-nano (original) | no disponible | ventanas de 30 s | 14 idiomas | Apache 2.0 | PyTorch/transformers |
| Whisper (variantes de OpenAI) | no disponible en la informacion | ventanas de 30 s | multilingue | MIT (variantes) | PyTorch, ONNX, GGUF |

No se dispone de datos de rendimiento de alternativas en la información proporcionada, por lo que la comparación cuantitativa de precisión y latencia frente a otros modelos ASR no está disponible.

## Limitaciones y advertencias

- Conversión no oficial: no está realizada ni respaldada por Cohere; el soporte y las garantías son limitados.
- Solo cubre japonés, coreano e inglés en los prompts incluidos, frente a los 14 idiomas del modelo original; añadir idiomas requiere reejecutar el script de exportación.
- No incluye timestamps ni alineación, presentes en el modelo original, lo que limita casos que requieran marcas temporales precisas.
- Solo implementa decodificación greedy; no hay búsqueda por haz ni otras estrategias de decodificación.
- El encoder se mantiene en fp32 porque la cuantización int8 degradó mucho la precisión según las pruebas del autor.
- El dither del extractor de características (1e-5) no se aplica, lo que puede introducir diferencias menores frente al original.
- Riesgo de alucinación y errores en audio con ruido, acentos marcados o solapamiento de hablantes; no se documentan evaluaciones en estas condiciones.
- Sesgos: no se documentan sesgos específicos en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero al ser una conversión derivada conviene verificar las condiciones del modelo base.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria ni mantenimiento demostrado.

## Enlaces

- Hugging Face (esta exportación): https://huggingface.co/no1s-aip-hf/cohere-transcribe-2.0-nano-onnx
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- ONNX Runtime: https://onnxruntime.ai/
