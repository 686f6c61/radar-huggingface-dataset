# WeReCooking/Duo-1.0-Distill-WebGPU-INT8

## Resumen

Duo 1.0 Distill WebGPU INT8 es una conversión experimental del modelo Duo 1.0 Distill de inclusionAI, publicada por el usuario WeReCooking para su ejecución en navegador mediante WebGPU. No se trata de un modelo de lenguaje al uso, sino de un paquete de pesos modificados y activos de runtime que componen un sistema generativo conjunto de vídeo, audio y movimiento facial orientado a la creación de avatares conversacionales. El checkpoint original deriva de la familia Duo de inclusionAI y se distribuye bajo la MiniMax H3 Community License.

El paquete combina un modelo de difusión (DiT) de 50 bloques cuantizados a INT8, un códec causal con decodificador de vídeo y audio, un extractor de características de texto de 50 capas en formato GGUF y un modelo de diálogo separado basado en Qwen2.5-1.5B-Instruct también cuantizado. La conversión está pensada específicamente para el runtime WebGPU del Space Duo-WebGPU del mismo autor, de modo que los ficheros `.duo` solo funcionan con el código y el manifiesto correspondientes.

La relevancia de esta ficha es doble: por un lado, documenta un caso poco habitual de despliegue de un modelo generativo multimodal completo en el navegador; por otro, advierte de las restricciones legales severas de la licencia MiniMax H3, que excluye expresamente de su concesión estándar a la Unión Europea, el Reino Unido, Corea del Sur y Estados Unidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión transformer (DiT) de 50 bloques para vídeo/audio, códec causal con decodificador de vídeo y audio, extractor de texto de 50 capas (GGUF), modelo de diálogo Qwen2.5-1.5B-Instruct cuantizado |
| Parametros totales | 1.777.088.000 (metadatos del Hub sobre los pesos completos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 con productos escalares empaquetados para WebGPU; formatos mixtos en el resto de componentes; GGUF para los extractores de texto y diálogo |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license (con restricciones territoriales y de uso) |
| Formato de pesos | `.duo` (JSON de 16 KiB de directorio más arrays binarios tipados), ONNX, GGUF |
| Tamano del repositorio | 35,9 GB (unidades decimales) |
| Modelos base | inclusionAI/Duo-1.0-distill-quant, inclusionAI/Duo-1.0-causal-base, Qwen/Qwen2.5-1.5B-Instruct |
| Runtime objetivo | WebGPU (navegador), implementación por turnos |

## Arquitectura y entrenamiento

El sistema se compone de varias piezas acopladas. El núcleo generativo es un DiT de 50 bloques (`dit0.duo` a `dit49.duo`) cuyos pesos de proyección en FP8 del checkpoint original se recuantizaron por canal de salida a INT8 para aprovechar los productos escalares empaquetados de WebGPU. Las tablas de modulación están calculadas para un esquema de destilación de cuatro pasos y para la actualización final de caché limpia, lo que indica que la inferencia se realiza en muy pocos pasos de difusión.

El códec (`vae0.duo` a `vae35.duo`, `decoder.duo`, `sound.onnx`, `portrait.onnx`) deriva del códec causal de `Duo-1.0-causal-base`. El decodificador de vídeo usa matrices INT8 empaquetadas, mientras que el decodificador de audio y el codificador visual de fotograma único se exportaron a ONNX con geometría fija; la exportación de retrato reduce la convolución causal a la rebanada temporal activa para una sola imagen. Los ficheros `context.duo`, `intent.duo`, `refine0.duo` y `refine1.duo` contienen datos de contexto, prompt y refinamiento precalculados. El extractor de características de texto es `conditioning.gguf` (50 capas) y el diálogo lo gestiona `chat.gguf`, un Qwen2.5-1.5B-Instruct cuantizado independiente. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el checkpoint original.

## Capacidades

- Generación conjunta de habla y movimiento facial sobre un avatar, con sincronización labial derivada del mismo proceso generativo.
- Generación de vídeo a partir de un retrato de entrada y de condiciones de texto (el codificador visual `portrait.onnx` procesa una sola imagen).
- Generación de audio integrada en el decodificador (`sound.onnx`).
- Diálogo conversacional mediante el modelo auxiliar Qwen2.5-1.5B-Instruct cuantizado.
- Extracción de características de texto con un extractor de 50 capas en GGUF.
- Ejecución en navegador mediante WebGPU, sin servidor dedicado.
- Funcionamiento por turnos: no se ha alcanzado tiempo real en el hardware probado (RTX 5090).
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Creación de avatares conversacionales para demostraciones web: el paquete permite cargar un retrato y generar respuestas habladas con movimiento facial directamente en el navegador, lo que facilita prototipos sin infraestructura de servidor.
- Pruebas de concepto de inferencia generativa en el cliente: útil para evaluar el rendimiento de WebGPU con modelos de difusión cuantizados a INT8 en equipos de gama alta.
- Investigación sobre cuantización INT8 de DiT: los ficheros `.duo` y las notas de conversión documentan la recuantización por canal de salida de pesos FP8, un caso de estudio reproducible para quien investigue compresión de modelos generativos.
- Educación y divulgación técnica: el Space asociado sirve para mostrar de forma tangible cómo se compone un pipeline multimodal (texto, audio, vídeo) en el navegador.
- Evaluación comparativa de runtimes WebGPU: al ser una implementación por turnos con latencias conocidas, permite medir la madurez de WebGPU frente a alternativas nativas.
- Integración en aplicaciones de accesibilidad con avatar parlante: siempre que se respeten las restricciones territoriales de la licencia, puede emplearse para interfaces con síntesis de voz y expresión facial.
- No se recomienda su uso en producción con requisitos de tiempo real, dado que el propio autor indica que no se alcanza en el hardware probado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a un documento de benchmark y limitaciones en el Space, pero no se incluyen cifras en el material proporcionado. El único dato de rendimiento cualitativo es que la implementación es por turnos y no alcanza tiempo real en una RTX 5090.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el paquete completo ocupa 35,9 GB, aunque la ejecución por turnos puede cargar componentes de forma secuencial.
- GPU recomendadas: el autor probó una RTX 5090; no se documentan otras GPU.
- Compatibilidad con GPU de consumo: probable en GPUs de gama alta con soporte WebGPU, pero sin datos confirmados más allá de la RTX 5090.
- Opciones de despliegue: runtime WebGPU propio del Space Duo-WebGPU; los ficheros `.duo` son específicos de esta implementación y no funcionan con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; se sabe que no se alcanza tiempo real en la RTX 5090 probada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Duo 1.0 Distill WebGPU INT8 (este) | 1.777 M | no disponible | Vídeo, audio, avatar, diálogo | minimax-h3-community-license (excluye UE, Reino Unido, Corea del Sur y EE. UU.) | Hugging Face, runtime WebGPU propio |
| Qwen2.5-1.5B-Instruct | 1.500 M | 32.768 tokens (según el modelo original) | Texto | Apache 2.0 (modelo original) | Hugging Face, amplio ecosistema |
| Duo-1.0-distill-quant (original) | no disponible | no disponible | Vídeo, audio, avatar | minimax-h3-community-license | Hugging Face |

La comparación con Qwen2.5-1.5B-Instruct es pertinente porque este último se incluye como componente de diálogo dentro del paquete, pero conviene subrayar que el modelo original de Qwen se distribuye con licencia Apache 2.0, mientras que la conversión aquí descrita queda sujeta a la licencia MiniMax H3. No se dispone de datos de benchmarks para comparar el rendimiento generativo de Duo frente a alternativas.

## Limitaciones y advertencias

- La licencia MiniMax H3 Community License excluye de su concesión estándar a la Unión Europea, el Reino Unido, Corea del Sur y Estados Unidos; verificar la aplicabilidad antes de cualquier uso.
- La licencia exige consentimiento u otros derechos válidos para usar la imagen de una persona, lo que afecta directamente a la generación de avatares a partir de retratos.
- El paquete no es una versión oficial de inclusionAI ni de MiniMax; es una conversión experimental de un tercero.
- Los ficheros `.duo` solo funcionan con el código y el manifiesto del Space correspondiente; no son portables a otros runtimes.
- La implementación es por turnos y no alcanza tiempo real en una RTX 5090, lo que limita su uso interactivo.
- Los ficheros GGUF (`conditioning.gguf` y `chat.gguf`) no ejecutan el avatar por sí solos; requieren el resto del paquete.
- Riesgo de alucinación y sesgos: no documentados en la información disponible, pero aplicables al componente de diálogo Qwen2.5-1.5B-Instruct.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingüe.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- El tamaño del repositorio (35,9 GB) complica su descarga y almacenamiento en entornos con recursos limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WeReCooking/Duo-1.0-Distill-WebGPU-INT8
- Space de demostración: https://huggingface.co/spaces/WeReCooking/Duo-WebGPU
- Benchmark y limitaciones del Space: https://huggingface.co/spaces/WeReCooking/Duo-WebGPU/blob/main/README.md
- Checkpoint original cuantizado: https://huggingface.co/inclusionAI/Duo-1.0-distill-quant
- Códec base original: https://huggingface.co/inclusionAI/Duo-1.0-causal-base
- Modelo de diálogo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
