# yeeyaen/cohere-transcribe-2-nano-onnx-q4

## Resumen

Cohere Transcribe 2.0 Nano (4-bit ONNX) es una conversión del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0-nano, publicado por el usuario yeeyaen. Se trata de un export a formato ONNX con cuantización de pesos a 4 bits, pensado específicamente para ejecutarse en el navegador mediante WebGPU (con WebAssembly como alternativa) usando ONNX Runtime Web. El modelo original tiene 450 millones de parámetros y lo desarrolla CohereLabs.

El problema que resuelve esta conversión es el despliegue de ASR de calidad en el cliente sin depender de servidores: el audio nunca abandona el dispositivo del usuario. Para ello se ha dividido el modelo en grafos ONNX separados (encoder, decoder y cabeceras de alineamiento) y se han cuantizado los pesos con MatMulNBits de 4 bits, manteniendo las activaciones en fp32 o fp16 según la variante.

Es relevante ahora porque demuestra que un modelo ASR de 450M puede caber en una descarga de unos 286 MB y ejecutarse a aproximadamente 83 veces tiempo real en un Apple M4 con Chrome. La licencia Apache 2.0 del modelo base se mantiene, y la conversión incluye scripts reproducibles en el repositorio Earshot. No obstante, se trata de una conversión y no de un fine-tune, con cero descargas y cero likes en el momento de redactar esta ficha.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder con atención por cross-attention y cabeceras CTC de alineamiento (exportada a grafos ONNX con operadores contrib de ONNX Runtime) |
| Parametros totales | 450M (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MatMulNBits (asimétrica, bloque 32 en encoder y bloque 64 en decoder); activaciones fp32 y variante fp16 |
| Idiomas soportados | no disponible en la información proporcionada (el modelo base se evalúa en 14 idiomas en FLEURS) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (encoder.onnx, encoder-fp16.onnx, decoder.onnx, align.onnx) con ficheros .data externos; decoder.bin + decoder.json para el decoder WebGPU artesanal |

## Arquitectura y entrenamiento

El modelo base es un sistema ASR encoder-decoder de 450M parámetros. En esta conversión, el encoder transforma características log-mel en las claves y valores de cross-attention del decoder; el decoder se ha reconstruido como un único paso de decodificación greedy usando operadores contrib de ONNX Runtime (GroupQueryAttention, MultiHeadAttention y MatMulNBits). Además, se incluye un grafo `align.onnx` con las cabeceras CTC y de límites de palabra para generar marcas de tiempo a nivel de palabra.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO en el modelo original. La innovación técnica de esta publicación es el proceso de exportación y cuantización: los scripts `export_onnx.py`, `build_decoder.py`, `quantize.py`, `fuse_rmsnorm.py`, `export_webgpu.py`, `externalize.py` y `manifest.py` del repositorio Earshot documentan la conversión. Se han fusionado las RMSNorm y se ha externalizado el peso a ficheros `.data` para facilitar la carga en el navegador. El tokenizador, los filtros mel y la construcción del prompt no forman parte del repo y viven en la aplicación.

## Capacidades

- Reconocimiento automático del habla (transcripción) a partir de audio.
- Generación de marcas de tiempo a nivel de palabra mediante las cabeceras CTC y de límites de palabra (`align.onnx`).
- Decodificación greedy en un solo paso por token.
- Ejecución en navegador con WebGPU y fallback a WebAssembly mediante ONNX Runtime Web.
- Variante con activaciones fp16 para GPUs con soporte de `shader-f16`.
- Procesamiento local: el audio no se envía a ningún servidor.
- Soporte multilingüe: no confirmado en esta conversión; el modelo base se evalúa en 14 idiomas en FLEURS.
- Tool calling, agentes, visión y audio más allá de ASR: no disponibles.

## Casos de uso

- Transcripción en el navegador con privacidad total: aplicaciones web que transcriben reuniones o notas de voz sin subir el audio a un servidor, gracias a la ejecución local con WebGPU y a la descarga de unos 286 MB.
- Subtitulado con marcas de tiempo: el grafo `align.onnx` permite generar timestamps por palabra, útil para subtítulos sincronizados en reproductores web.
- Dictado en herramientas ofimáticas web: integración en editores o formularios para dictar texto en el propio cliente, con latencia de aproximadamente 0,31 s para un clip de 25 s en un M4.
- Accesibilidad en tiempo real: transcripción de audio para personas con discapacidad auditiva en videollamadas o vídeos, ejecutándose en el dispositivo del usuario.
- Procesamiento por lotes en el edge: transcripción de archivos de audio en dispositivos con WebGPU o WebAssembly, sin coste de infraestructura de servidor.
- Aplicaciones offline o de campo: escenarios con conectividad limitada donde el modelo se cachea en el navegador y funciona sin red.
- Prototipado rápido de pipelines ASR: al estar en ONNX, se puede ejecutar también con ONNX Runtime nativo para validar la conversión antes de desplegar en web.

## Benchmarks y rendimiento

| Metrica | 4-bit ONNX | fp32 (referencia) |
|---|---|---|
| Diferencia de salida respecto a fp32 (28 clips FLEURS, 14 idiomas, verbatim, greedy) | 1,5 % de palabras o caracteres | — |
| Tasa de error frente a referencias humanas (FLEURS, 28 clips) | 17,60 % | 17,76 % |
| Tamano de descarga WebGPU | ~286 MB | no disponible |
| Latencia en clip de 25 s (M4 MacBook, Chrome) | ~0,31 s (~83x tiempo real) | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo ocupa 0,6 GB y la descarga WebGPU es de unos 286 MB, por lo que el consumo de memoria en GPU es moderado.
- GPU recomendadas: cualquier GPU con soporte WebGPU; para la variante fp16 se requiere soporte de `shader-f16`.
- Cabe en GPU de consumo: sí, dado el tamaño reducido del modelo (450M parámetros en 4 bits); validado en un Apple M4.
- Opciones de despliegue: ONNX Runtime Web (WebGPU o WebAssembly) en navegador; ONNX Runtime nativo para escritorio o servidor. No es compatible con runtimes ONNX genéricos por el uso de operadores contrib.
- Latencia y throughput: ~0,31 s para un clip de 25 s en M4 con Chrome, incluyendo características y marcas de tiempo (~83x tiempo real).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano 4-bit ONNX (esta ficha) | 450M | no disponible | ONNX 4-bit | apache-2.0 | Hugging Face, 0 descargas |
| CohereLabs/cohere-transcribe-2.0-nano (base) | 450M | no disponible | safetensors (presumible) | apache-2.0 | Hugging Face |
| Whisper (variantes small/base) | 244M–769M | no disponible | safetensors, GGUF, ONNX | MIT / Apache 2.0 | Amplia |
| Otros ASR ONNX para navegador | no disponible | no disponible | ONNX | variable | variable |

La comparación con Whisper es orientativa por categoría (ASR de tamaño similar); no se dispone de datos de rendimiento comparativos en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión, no un fine-tune: la calidad depende enteramente del modelo base CohereLabs/cohere-transcribe-2.0-nano.
- Los grafos usan operadores contrib de ONNX Runtime, por lo que no funcionan en runtimes ONNX genéricos.
- El tokenizador, los filtros mel y la construcción del prompt no están incluidos en el repo; hay que implementarlos en la aplicación.
- La variante fp16 requiere soporte de `shader-f16` en la GPU; sin él hay que usar la variante fp32 o el fallback WebAssembly.
- Riesgo de alucinación y errores de transcripción inherente a los modelos ASR, especialmente en audio ruidoso o con acentos no representados.
- Sesgos lingüísticos y de dominio del modelo base: no disponibles en detalle.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base.
- Repo con 0 descargas y 0 likes: sin validación comunitaria independiente más allá de las pruebas del autor.
- No se especifican los idiomas soportados en esta conversión.

## Enlaces

- Hugging Face (esta conversión): https://huggingface.co/yeeyaen/cohere-transcribe-2-nano-onnx-q4
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Demo Earshot: https://huggingface.co/spaces/rjwittams/earshot
- Repositorio Earshot con scripts de exportación y cuantización: https://github.com/rjwittams/earshot
