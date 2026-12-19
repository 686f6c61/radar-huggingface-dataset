# no1s-aip-hf/cohere-transcribe-2.0-nano-onnx

## Resumen

Cohere Transcribe 2.0 nano ONNX es una exportación no oficial del modelo de reconocimiento automático del habla (ASR) `CohereLabs/cohere-transcribe-2.0-nano` al formato ONNX, preparada por el usuario `no1s-aip-hf` para su ejecución con ONNX Runtime sin dependencia de PyTorch. El modelo original está desarrollado por Cohere Labs y esta conversión mantiene la licencia Apache 2.0 del original, aunque no está respaldada ni avalada por Cohere.

La exportación divide el modelo en dos grafos: un encoder en fp32 de 1,47 GB que procesa la forma de onda de entrada (16 kHz mono, hasta 30 segundos) e incluye el extractor de características dentro del grafo, y un decoder cuantizado dinámicamente a int8 de 143 MB que ejecuta un paso de decodificación con caché de clave-valor. El paquete incluye además Silero VAD v6.3 para segmentar audio largo, un script de decodificación greedy de ejemplo y los archivos de vocabulario y prompts.

Es relevante porque permite desplegar ASR en CPU sin stack de PyTorch, con un factor de tiempo real de aproximadamente 0,075 (unos 4,5 minutos para una hora de audio en un portátil) y una precisión prácticamente idéntica a la del modelo original en japonés y coreano. La conversión cubre únicamente japonés, coreano e inglés, frente a los 14 idiomas del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer para ASR, exportado a dos grafos ONNX (atención cruzada con 4 cabezas y dimensión 128) |
| Parametros totales | No disponible (el repo ocupa 1,6 GB; encoder fp32 de 1,47 GB y decoder int8 de 143 MB) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | Ventana de audio de hasta 30 segundos por segmento; audio largo se segmenta con Silero VAD |
| Tipos de cuantizacion | Decoder en int8 dinámico (MatMul/Gemm); encoder en fp32 (int8 degrada la precisión según el autor) |
| Idiomas soportados | Japonés, coreano e inglés (el modelo original soporta 14 idiomas) |
| Licencia | Apache 2.0 (Silero VAD bajo MIT) |
| Formato de pesos | ONNX (`encoder.onnx`, `decoder.int8.onnx`, `silero_vad.onnx`) |

## Arquitectura y entrenamiento

La exportación corresponde a un modelo ASR de tipo encoder-decoder con atención cruzada. El encoder recibe la forma de onda float32 `[1, samples]` a 16 kHz mono y produce claves y valores de atención cruzada con forma `[4, 1, 8, frames, 128]`, es decir, 4 cabezas y dimensión de cabeza 128. El extractor de características se ha reimplementado dentro del grafo del encoder, con la salvedad de que el dither de 1e-5 del extractor original no se aplica. El decoder opera paso a paso con caché de clave-valor propio (`past_k`, `past_v`) y cruzado (`cross_k`, `cross_v`), y emite logits de tamaño 16384 por paso.

El decoder está cuantizado dinámicamente a int8 en las operaciones MatMul y Gemm, mientras que el encoder se mantiene en fp32 porque, según las pruebas del autor, cuantizarlo a int8 degrada notablemente la precisión. La decodificación mostrada es greedy; las funciones de timestamps y alineamiento del modelo original no están incluidas. Los prompts de decodificación se organizan en `prompts.json` bajo `modes.{verbatim,clean}.{ja,ko,en,auto}`, donde `verbatim` conserva muletillas y reinicios, `clean` los elimina y `auto` permite la detección automática de idioma. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Reconocimiento automático del habla en japonés, coreano e inglés, con detección automática de idioma mediante el modo `auto`.
- Dos modos de transcripción: `verbatim` (conserva muletillas y reinicios) y `clean` (los elimina).
- Segmentación de audio largo mediante Silero VAD v6.3 incluido en el repositorio.
- Ejecución en CPU con ONNX Runtime, sin necesidad de PyTorch, en Python, Node.js y otros entornos compatibles.
- Decodificación greedy con caché de clave-valor para reducir el coste por paso.
- No incluye soporte de timestamps, alineamiento, tool calling, agentes ni capacidades multimodales más allá del audio de entrada.

## Casos de uso

- Transcripción de reuniones y llamadas en CPU: el modelo procesa audio de 16 kHz mono en ventanas de 30 segundos y, con Silero VAD, segmenta grabaciones largas en intervenciones, lo que permite transcribir horas de audio en un portátil a un factor de tiempo real de ~0,075.
- Subtitulado y transcripción de contenido en japonés o coreano: el modo `clean` elimina muletillas y reinicios, adecuado para generar texto limpio de vídeos o pódcasts en esos idiomas.
- Procesamiento por lotes en servidores sin GPU: al no requerir PyTorch ni CUDA, la exportación ONNX se integra en pipelines de CPU compartidos donde el coste de GPU no está justificado.
- Aplicaciones de escritorio y edge computing: el decoder int8 de 143 MB y el runtime ONNX permiten desplegar ASR local en equipos con recursos limitados, con el encoder fp32 como principal consumidor de memoria.
- Transcripción multilingüe con detección automática: el modo `auto` de `prompts.json` permite alimentar audio sin etiqueta de idioma y dejar que el modelo determine si es japonés, coreano o inglés.
- Integración en servicios Node.js: al estar en ONNX, puede cargarse desde Node.js con ONNX Runtime, útil para backends web que ya no usan Python.
- Evaluación y prototipado de ASR: el script `transcribe.py` y el script de exportación permiten reproducir la conversión y añadir otros idiomas del modelo original modificando la lista de idiomas.

## Benchmarks y rendimiento

Datos publicados por el autor de la exportación sobre el conjunto de test de FLEURS (20 enunciados por idioma, ONNX Runtime en CPU con 4 hilos):

| Idioma | Metrica | Esta exportacion | Modelo original (transformers) |
|---|---|---|---|
| Japones | CER | 3,10% | 3,22% |
| Coreano | CER | 4,13% | 4,13% |

El factor de tiempo real medido fue de aproximadamente 0,075 (unos 4,5 minutos para una hora de audio) en la CPU de un portátil. No se han publicado resultados de benchmarks para inglés ni para otros conjuntos en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el encoder fp32 de 1,47 GB y el decoder int8 de 143 MB implican del orden de 1,6-2 GB de memoria en CPU (más el estado del runtime y el audio de entrada); no se especifica el consumo exacto.
- GPU recomendadas: no disponible; la exportación está orientada a CPU con ONNX Runtime.
- Cabe en GPU de consumo: no disponible; el diseño es para ejecución en CPU, aunque ONNX Runtime puede usar proveedores de ejecución GPU si se configuran.
- Opciones de despliegue: ONNX Runtime en Python, Node.js y otros lenguajes; el repositorio incluye `transcribe.py` como ejemplo mínimo. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: factor de tiempo real de ~0,075 en CPU de portátil con 4 hilos, equivalente a unas 13 horas de audio procesadas por hora de cómputo en esas condiciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/ventana | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 nano ONNX (esta exportacion) | No disponible (repo 1,6 GB) | 30 s por segmento | ja, ko, en | Apache 2.0 | ONNX |
| CohereLabs/cohere-transcribe-2.0-nano (original) | No disponible | 30 s por segmento | 14 idiomas | Apache 2.0 | Pesos originales (transformers) |
| Otras alternativas ASR | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación documentada es frente al modelo original: misma precisión en japonés (3,10% frente a 3,22% CER) y coreano (4,13% en ambos), pero con cobertura reducida a 3 de los 14 idiomas y sin timestamps ni alineamiento.

## Limitaciones y advertencias

- Es una conversión no oficial: no está hecha ni avalada por Cohere, por lo que no hay garantía de soporte ni de paridad completa con el modelo original.
- Cobertura de idiomas reducida: solo japonés, coreano e inglés; para otros idiomas del original hay que modificar la lista de idiomas del script de exportación y volver a ejecutarlo.
- Sin timestamps ni alineamiento: estas funciones del modelo original no están incluidas en la exportación.
- Solo decodificación greedy: no se incluye búsqueda por haz ni otras estrategias de decodificación.
- El encoder no puede cuantizarse a int8 sin pérdida notable de precisión según las pruebas del autor, lo que limita la reducción de memoria.
- El dither de 1e-5 del extractor de características original no se aplica, lo que puede introducir diferencias menores frente al modelo original.
- Riesgo de alucinación y sesgos: no se han publicado análisis específicos para esta exportación; se heredan los del modelo original, no disponibles en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero Silero VAD se distribuye bajo MIT con su propio aviso de copyright; hay que conservar ambos archivos de licencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria de la conversión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/no1s-aip-hf/cohere-transcribe-2.0-nano-onnx
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Silero VAD: https://github.com/snakers4/silero-vad
