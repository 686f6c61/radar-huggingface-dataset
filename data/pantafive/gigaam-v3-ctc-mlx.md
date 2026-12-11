# pantafive/gigaam-v3-ctc-mlx

## Resumen

GigaAM v3 CTC MLX es una conversión del modelo de reconocimiento automático del habla GigaAM v3 de SberDevices (ai-sage), adaptada para ejecutarse sobre Apple Silicon mediante el framework MLX. El modelo original resuelve la transcripción de voz en ruso, y esta versión concreta emplea un decodificador CTC a nivel de carácter que produce texto en minúsculas y sin puntuación. La conversión la mantiene el desarrollador independiente pantafive y está pensada para integrarse en la librería gigaam-swift.

El interés de esta ficha radica en que permite ejecutar un sistema ASR específico para ruso en hardware de consumo de Apple (chips M1 en adelante) sin depender de CUDA ni de infraestructura en la nube. Con 220,7 millones de parámetros y un repositorio de 0,4 GB, es un modelo ligero que cabe holgadamente en memoria unificada de cualquier Mac moderno.

La relevancia actual es doble: por un lado, ofrece una alternativa local y de licencia MIT para transcripción en ruso; por otro, demuestra el patrón de portar modelos ASR de PyTorch a MLX con verificación bit a bit de los tensores, lo que resulta útil para quienes necesitan trazabilidad en la conversión de pesos. No obstante, la información pública disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es muy limitada, por lo que varios apartados de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR con decodificador CTC a nivel de carácter; arquitectura interna no detallada en la información proporcionada) |
| Parametros totales | 220.718.498 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en safetensors conservando el dtype del checkpoint original) |
| Idiomas soportados | ruso (ru) |
| Licencia | MIT |
| Formato de pesos | safetensors (convertidos para MLX) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo más allá de que se trata de un sistema de reconocimiento automático del habla con decodificación CTC a nivel de carácter. El checkpoint de origen es `v3_ctc.ckpt` del repositorio GigaAM de SberDevices, y el modelo incluye además un detector de actividad de voz (VAD) empaquetado en el subdirectorio `vad/`, correspondiente a `vad.ckpt` del mismo proyecto. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o ajuste supervisado adicional.

La innovación técnica destacable de esta publicación no está en el modelo en sí, sino en el proceso de conversión: cada tensor conserva el dtype del checkpoint original y se compara con él bit a bit, y el repositorio incluye un fichero `SOURCE.json` con la URL y el SHA-256 de cada fichero de origen. La librería gigaam-swift descarga la revisión fijada y verifica el tamaño y el SHA-256 de cada fichero antes de cargarlo, lo que aporta garantías de integridad poco habituales en conversiones comunitarias. El código de referencia se ancla al commit 323ca69 del repositorio GigaAM y el conversor al commit 667746a de gigaam-swift.

## Capacidades

- Reconocimiento automático del habla en ruso: transcripción de audio a texto.
- Salida en minúsculas y sin puntuación, consecuencia del decodificador CTC a nivel de carácter.
- Detección de actividad de voz (VAD) integrada mediante el modelo `vad.ckpt` empaquetado en el repositorio.
- Ejecución nativa en Apple Silicon a través de MLX, sin necesidad de GPU NVIDIA.
- Verificación de integridad de pesos (tamaño y SHA-256) al cargar mediante gigaam-swift.
- Soporte de tool calling / function calling: no disponible (no es una capacidad propia de un modelo ASR).
- Soporte de agentes y razonamiento multi-paso: no aplica.
- Capacidades multilingües: limitadas al ruso según la model card.
- Modo thinking, visión o audio de entrada más allá del propio ASR: no disponible.

## Casos de uso

- Transcripción de reuniones y notas de voz en ruso en local: el modelo procesa audio en un Mac con Apple Silicon sin enviar datos a servicios externos, lo que resulta adecuado para entornos con requisitos de privacidad.
- Subtitulado automático de vídeo en ruso: dado que la salida es texto en minúsculas sin puntuación, encaja en pipelines que aplican después un modelo de puntuación y capitalización, o que generan subtítulos en estilo continuo.
- Indexación y búsqueda de archivos de audio: transcribir grabaciones y almacenar el texto permite búsqueda por contenido en archivos de entrevistas, pódcast o llamadas.
- Preprocesado para pipelines de NLP en ruso: la transcripción sirve como entrada a sistemas de resumen, clasificación o extracción de entidades que operan sobre texto.
- Aplicaciones de accesibilidad: dictado y transcripción en tiempo real para usuarios rusohablantes en macOS, aprovechando la ejecución local y la baja huella de memoria del modelo (0,4 GB de pesos).
- Segmentación previa con VAD: el detector de actividad de voz incluido permite trocear audio largo en fragmentos con habla antes de pasarlos al reconocedor, reduciendo cómputo en grabaciones con silencios.
- Prototipado e investigación en ASR sobre MLX: sirve como referencia para estudiar conversiones de PyTorch a MLX con verificación bit a bit de tensores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: los pesos ocupan aproximadamente 0,4 GB en el repositorio; con overhead de ejecución en MLX, el consumo esperado es de alrededor de 1 GB de memoria unificada, aunque no se dispone de cifras oficiales.
- GPU recomendadas: chips de Apple Silicon (serie M1, M2, M3, M4 y variantes Pro/Max/Ultra). No está diseñado para GPU NVIDIA ni CUDA.
- Cabe en hardware de consumo: sí, en cualquier Mac con Apple Silicon; el tamaño de 220,7 millones de parámetros es reducido para los estándares actuales.
- Opciones de despliegue: la vía prevista es la librería gigaam-swift sobre MLX. No se indica soporte para vLLM, llama.cpp, Ollama o TGI, que además no son adecuados para un modelo ASR de este tipo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| pantafive/gigaam-v3-ctc-mlx | 220,7 M | no disponible | ruso | MIT | safetensors (MLX) | Hugging Face |
| ai-sage/GigaAM-v3 (original) | no disponible | no disponible | ruso | MIT | checkpoint PyTorch | Hugging Face / GitHub de SberDevices |
| Whisper (variantes small/medium de OpenAI) | no disponible en esta ficha | no disponible | multilingüe | MIT (variantes abiertas) | safetensors, GGUF | Hugging Face |

La comparación con Whisper es solo orientativa a nivel de categoría (ASR multilingüe de propósito general frente a ASR especializado en ruso); no se dispone de datos de rendimiento comparables en la información proporcionada. El modelo original de SberDevices es la referencia directa, del que esta publicación es una conversión para MLX.

## Limitaciones y advertencias

- Solo soporta ruso; no está entrenado para otros idiomas según la model card.
- La salida es texto en minúsculas y sin puntuación, lo que requiere postprocesado si se necesita formato natural.
- No se dispone de información sobre sesgos del modelo, tasas de alucinación o robustez ante acentos, ruido de fondo o audio de baja calidad.
- La licencia MIT permite uso comercial, pero conviene revisar el fichero `LICENSE` del repositorio y las condiciones del modelo base ai-sage/GigaAM-v3.
- El modelo está atado a la librería gigaam-swift y al ecosistema MLX; no es portable directamente a otros runtimes sin reconversión.
- Al ser una conversión comunitaria con 0 descargas y 0 likes en el momento de la consulta, no cuenta con validación amplia de la comunidad; la verificación bit a bit de tensores mitiga parte del riesgo, pero no sustituye a una evaluación independiente.
- La información sobre arquitectura interna, datos de entrenamiento y benchmarks es insuficiente para garantizar su comportamiento en producción sin una evaluación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pantafive/gigaam-v3-ctc-mlx
- Librería gigaam-swift: https://github.com/pantafive/gigaam-swift
- Conversor (commit fijado): https://github.com/pantafive/gigaam-swift/tree/667746ae7020385d3a0591089fe2ea8bc5a8962f
- Repositorio GigaAM de SberDevices: https://github.com/salute-developers/GigaAM
- Código de referencia (commit fijado): https://github.com/salute-developers/GigaAM/tree/323ca6982c2238f9a7dd728e769dce09e1bcb908
- Modelo base: https://huggingface.co/ai-sage/GigaAM-v3
