# ryusei-46/cohere-transcribe-2-ONNX

## Resumen

Cohere Transcribe 2 ONNX es una exportación comunitaria del modelo de reconocimiento automático del habla Cohere Transcribe 2.0 de CohereLabs, adaptada para ejecutarse en el navegador mediante ONNX Runtime Web con aceleración WebGPU. El autor, ryusei-46, ha convertido los pesos originales en bf16 a grafos ONNX en fp32, los ha cuantizado a 4 bits y ha reestructurado la arquitectura para exponer explícitamente las claves y valores de atención cruzada del decodificador, así como la cabeza CTC de marcas temporales a nivel de palabra. El resultado es un paquete de aproximadamente 1,4 GB que permite transcripción con alineación temporal de palabras sin salir del entorno del navegador.

El modelo base es un sistema ASR de 2.000 millones de parámetros con licencia Apache 2.0, entrenado por Cohere para transcripción multilingüe en 14 idiomas. Esta variante no reentrena ni modifica los pesos más allá de la cuantización: se trata de un artefacto de despliegue orientado a aplicaciones web ligeras, herramientas de subtitulado en cliente y prototipos que necesitan privacidad por diseño, ya que el audio no abandona el dispositivo del usuario.

Su relevancia actual radica en que demuestra que un modelo ASR de escala media puede ejecutarse en WebGPU con cuantización de 4 bits y activaciones en fp32, evitando la dependencia de shaders de media precisión. La ficha describe únicamente lo que la model card y los metadatos permiten verificar; los datos no publicados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder para ASR (Cohere ASR v2), exportado a grafos ONNX separados (encoder y decoder con caché KV) |
| Parametros totales | 2B (modelo base Cohere Transcribe 2.0) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Segmentos de audio de hasta 35 segundos por inferencia; el processor original divide audio de más de 30 s |
| Tipos de cuantizacion | 4 bits MatMulNBits (bloque 32, simétrico) sobre pesos MatMul; activaciones fp32 |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnx/encoder_q4.onnx`, `onnx/decoder_q4.onnx`); tokenizer y configs en JSON |
| Tamano del repositorio | 1,4 GB |
| Entrada de audio | Log-mel float32 [1, T, 128], 16 kHz, n_fft 512, ventana 400 (Hann simétrica), hop 160, preénfasis 0.97, 128 bandas slaney, log(x + 2^-24), normalización por media y desviación típica insesgada |
| Salidas del encoder | `cross_k_0..7`, `cross_v_0..7` float32 [1, 8, S, 128]; `timestamp_logprobs` float32 [1, S, 14965] (S ≈ T/8, paso de 80 ms) |
| Salidas del decoder | `logits` float32 [1, 1, 16384]; `present_k_*`, `present_v_*` float32 [1, 4, P+n, 128] |
| Runtime | onnxruntime 1.23.2, onnxruntime-web con WebGPU |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Cohere ASR v2: un encoder que procesa características log-mel y un decodificador autorregresivo con atención cruzada sobre las representaciones del encoder. La exportación divide el sistema en dos grafos ONNX. El encoder recibe `input_features` y devuelve, además de la representación interna, las claves y valores de atención cruzada de las 8 capas del decodificador y los log-probabilidades de la cabeza CTC de marcas temporales de palabra. El decodificador funciona con caché KV explícita: recibe `input_ids`, las K/V propias anteriores (`past_k_*`, `past_v_*`) y las K/V cruzadas, y devuelve solo los logits de la última posición junto con las K/V actualizadas.

La conversión se realizó con transformers 5.28.0.dev0, cargando los pesos bf16 como fp32 y exportando con `torch.onnx.export` (TorchScript, opset 17). No hubo reentrenamiento. Las modificaciones respecto al original son: exposición de las K/V de atención cruzada y de la cabeza CTC en la salida del encoder; conversión del decodificador a un grafo con entradas y salidas de caché KV; reescritura de las convoluciones pointwise (kernel 1) del encoder y de la cabeza temporal como MatMul para poder cuantizarlas; y cuantización de los pesos MatMul a 4 bits con MatMulNBits (bloque 32, simétrico) manteniendo activaciones fp32. La decodificación es greedy con prompt de contexto (`<|startofcontext|>`, `<|startoftranscript|>`, `<|pnc|>`, `<|verbatim|>`, código de idioma) hasta `<|endoftext|>`. La alineación temporal de palabras usa el camino CTC de `CohereAsrV2Processor.align_word_timestamps`, con blank en el token 14964 del `alignment_tokenizer`. No se dispone de datos sobre composición del dataset de entrenamiento original, número de tokens ni etapas de RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla multilingüe en 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Transcripción con puntuación y formato verbatim, controlados mediante los tokens de prompt `<|pnc|>` y `<|verbatim|>`.
- Marcas temporales a nivel de palabra mediante la cabeza CTC expuesta por el encoder, aptas para alineación forzada y subtitulado.
- Decodificación greedy con caché KV explícita, adecuada para generación incremental token a token en el navegador.
- Ejecución en cliente con ONNX Runtime Web y WebGPU, sin necesidad de shaders de media precisión (shader-f16).
- Procesamiento por segmentos de hasta 35 segundos de audio por llamada.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión ni audio más allá de la transcripción.

## Casos de uso

- Subtitulado en el navegador: la cabeza CTC de marcas temporales por palabra permite generar subtítulos sincronizados directamente en la web, sin subir el audio a un servidor, usando los `timestamp_logprobs` del encoder.
- Herramientas de transcripción con privacidad por diseño: periodistas, investigadores o personal sanitario pueden transcribir grabaciones sensibles en el propio dispositivo con WebGPU, evitando el envío de audio a servicios externos.
- Actas y notas de reuniones multilingües: el soporte de 14 idiomas y el control de puntuación mediante `<|pnc|>` permiten transcribir reuniones en varios idiomas y obtener texto legible para revisión posterior.
- Accesibilidad web: integrar el modelo en aplicaciones de videollamada o reproducción de vídeo para generar subtítulos en tiempo real en el cliente, aprovechando la caché KV para decodificación incremental.
- Prototipado rápido de pipelines ASR: el paquete ONNX con encoder y decoder separados facilita experimentar con decodificación greedy, alineación CTC y distintas políticas de segmentación sin depender de PyTorch.
- Evaluación comparativa de cuantización: sirve como referencia para medir la degradación de WER/CER al pasar de fp32 a 4 bits en el mismo modelo, ya que la model card publica los valores fp32 del original.
- Aplicaciones educativas y de investigación en entornos restringidos: al ejecutarse en el navegador, permite desplegar transcripción en equipos sin GPU dedicada ni permisos de instalación de software.

## Benchmarks y rendimiento

La model card publica los resultados del modelo original en PyTorch fp32 sobre CPU, medidos sobre 100 enunciados por idioma de FLEURS, con normalización de Whisper (CER para ja, ko y zh; WER para el resto):

| Idioma | ja | en | es | ko | zh | fr | pt | it | de | nl | pl |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Tasa de error (%) | 3,1 | 3,6 | 2,8 | 3,8 | 7,6 | 4,9 | 3,4 | 2,1 | 3,9 | 4,5 | 5,1 |

Los valores de la variante q4 en WebGPU no estaban publicados en el momento de redactar esta ficha; la model card indica que se añadirán. No se han publicado resultados de benchmarks de la versión ONNX cuantizada en la información disponible.

## Requisitos de hardware

- VRAM estimada: el encoder cuantizado ocupa aproximadamente 1,27 GB y el decoder unos 151 MB en disco; en memoria, con activaciones fp32 y caché KV, se estima un consumo en el rango de 2 a 3 GB, aunque no se publica una cifra oficial.
- GPU recomendadas: cualquier GPU con soporte WebGPU estable; para uso en servidor, GPU con soporte ONNX Runtime como A100, H100 o L4.
- GPU de consumo: cabe en GPUs de consumo con WebGPU (por ejemplo, series RTX 30/40 y Apple Silicon), aunque no se documentan pruebas específicas.
- Opciones de despliegue: ONNX Runtime Web con WebGPU en navegador; ONNX Runtime nativo en servidor; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que es un modelo ASR y no un LLM de texto.
- Latencia y throughput: no disponibles; dependen del backend WebGPU, del tamaño del segmento y de la GPU del cliente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Cohere Transcribe 2 ONNX (esta ficha) | 2B | hasta 35 s por segmento | 14 | Apache 2.0 | ONNX q4 para WebGPU |
| Cohere Transcribe 2.0 (original) | 2B | segmentos de 30 s (processor) | 14 | Apache 2.0 | safetensors bf16 |
| Whisper large-v3 | 1,55B | 30 s | ~99 | MIT | safetensors, GGUF, ONNX |
| Whisper large-v3-turbo | 809M | 30 s | ~99 | MIT | safetensors, GGUF, ONNX |

La comparación con Whisper se ofrece como referencia de categoría; no se dispone de resultados de benchmarks de esta variante ONNX que permitan una comparación cuantitativa directa. La ventaja diferencial de esta exportación es la ejecución en navegador con WebGPU y la exposición explícita de marcas temporales por palabra.

## Limitaciones y advertencias

- No es una versión oficial de Cohere: es una exportación comunitaria modificada y cuantizada; los resultados pueden diferir de los del modelo original.
- Los valores de precisión de la variante q4 no estaban publicados; se desconoce la degradación real frente a fp32.
- La cuantización de 4 bits puede afectar especialmente a idiomas con escritura no latina (ja, ko, zh), donde el error base ya es más alto.
- Límite de 35 segundos por segmento; el audio más largo requiere segmentación externa, lo que puede introducir errores en las fronteras.
- Riesgo de alucinación en audio con ruido, silencios largos o solapamiento de hablantes, común en modelos ASR encoder-decoder.
- No se documentan sesgos específicos por idioma, acento o dialecto; el rendimiento en variedades no estándar es desconocido.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías y no se documenta soporte.
- Dependencia de WebGPU: navegadores sin soporte estable de WebGPU no podrán ejecutar el modelo con aceleración.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ryusei-46/cohere-transcribe-2-ONNX
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Variante Nano: https://huggingface.co/ryusei-46/cohere-transcribe-2-nano-ONNX
- Herramienta de transcripción del autor: https://transcriber.tools.ryusei.io/
- Documentación de ONNX Runtime Web: https://onnxruntime.ai/docs/tutorials/web/
