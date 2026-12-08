# sumergoconicio/Clairvoyance-2b

## Resumen

Clairvoyance-2b es un modelo multimodal de 2.033 millones de parámetros desarrollado por el usuario sumergoconicio (no vinculado oficialmente a LiquidAI) que unifica entrada de texto, imagen, vídeo y voz en un único modelo any-to-any con salida de texto. Se construye sobre el backbone de razonamiento y visión de LiquidAI/LFM3-VL-2B, al que se le injerta el codificador de audio Conformer de 17 capas de LiquidAI/LFM3-Omni-2B, omitiendo su decodificador de voz. El resultado es un modelo compacto orientado a despliegue en el borde (edge) que acepta cuatro modalidades de entrada y genera texto con modo de razonamiento opcional.

La propuesta técnica es deliberadamente quirúrgica: el 100% de los pesos de lenguaje y visión permanecen congelados y bit-idénticos al modelo base, y solo se entrenan los 6 tensores del proyector de audio (5.772.800 parámetros, el 0,28% del total) sobre el corpus de voz VoxPopuli. Esto garantiza que las capacidades de texto, razonamiento y visión se preserven de forma exacta (diferencia de logits de 0,0) mientras se añade transcripción de voz y razonamiento sobre preguntas habladas. Es relevante ahora porque demuestra que es posible añadir una modalidad completa a un modelo multimodal existente con un coste de entrenamiento mínimo y sin degradar el rendimiento original.

El modelo se distribuye en múltiples formatos (safetensors BF16, GGUF F16/Q8_0, ONNX Q8F16/Q8 y adaptadores LoRA) y soporta 17 idiomas, lo que lo convierte en una opción práctica para prototipado rápido de aplicaciones de captura de conocimiento, transcripción y descubrimiento multimodal en hardware de consumo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (backbone LFM3-VL) + Conformer de audio (17 capas) + proyectores MLP |
| Parámetros totales | 2.033.460.032 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | BF16, FP32 (proyector), F16, Q8_0 (GGUF), Q8F16 y Q8 (ONNX), LoRA |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl |
| Licencia | lfm1.0 (other, ver LICENSE) |
| Formato de pesos | safetensors (BF16), GGUF (F16/Q8_0), ONNX (Q8F16/Q8), LoRA |
| Desglose de parámetros | Lenguaje 1.728,80M (congelado), visión 189,10M (congelado), audio Conformer 115,34M (congelado), proyector de audio 5,77M (entrenado) |
| Tamaño del repo | 13,2 GB |
| Modelo base | LiquidAI/LFM3-VL-2B (finetune) |
| Pipeline | any-to-any |

## Arquitectura y entrenamiento

La arquitectura combina tres bloques heredados y uno entrenado. El backbone de lenguaje (1.728,80M parámetros) y la torre de visión con su proyector (189,10M) provienen de LiquidAI/LFM3-VL-2B y se mantienen congelados y bit-idénticos. El codificador de audio es un Conformer de 17 capas (115,34M parámetros) extraído de LiquidAI/LFM3-Omni-2B, también congelado y sin su decodificador de salida de voz. El único componente entrenado es el proyector MLP de audio (5,77M parámetros en 6 tensores), que alinea las representaciones del Conformer con el espacio del backbone de lenguaje.

El entrenamiento del proyector se realizó durante 2 épocas en FP32 master sobre el dataset facebook/voxpopuli, con pares de transcripción pura. A pesar de que el entrenamiento usó exclusivamente pares de transcripción, el backbone congelado es capaz de razonar sobre preguntas habladas dentro de bloques de etiquetas think, lo que sugiere que la alineación del proyector es suficiente para transferir la capacidad de razonamiento del modelo base al dominio del audio. La verificación confirma divergencia cero en salidas deterministas de texto e imagen entre PyTorch BF16 y llama.cpp Q8_0.

## Capacidades

- Generación de texto y razonamiento paso a paso con modo thinking opcional (etiquetas think).
- Comprensión de imágenes y vídeo (image-text-to-text y video-text-to-text).
- Transcripción de voz y reconocimiento automático del habla (ASR) a 16 kHz mono.
- Razonamiento sobre preguntas habladas dentro de bloques de etiquetas think.
- Entrada any-to-any: acepta texto, imagen, vídeo y audio de 16 kHz, y produce texto.
- Capacidades multilingües en 17 idiomas (en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl).
- Conversación multi-turno.
- Despliegue en el borde (edge) gracias a su tamaño compacto y formatos GGUF/ONNX.
- Soporte de adaptadores LoRA desmontables para personalización.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes multi-step: no disponible en la información proporcionada.

## Casos de uso

- Transcripción de reuniones y notas de voz: el modelo acepta audio de 16 kHz y transcribe con un WER de 12,61% en inglés estándar (VoxPopuli en/test, Q8_0), lo que lo hace adecuado para generar actas automáticas en aplicaciones de productividad.
- Razonamiento sobre consultas habladas: al conservar el backbone de razonamiento intacto, puede responder preguntas formuladas por voz dentro de bloques de etiquetas think, útil en asistentes de manos libres o entornos industriales.
- Análisis multimodal de documentos y capturas: al mantener la torre de visión bit-idéntica, puede describir imágenes, extraer información de capturas y combinar texto e imagen en un mismo flujo, por ejemplo en herramientas de captura de conocimiento.
- Atención al cliente por voz y texto: un único modelo de 2B parámetros puede gestionar conversaciones multi-turno que combinen entrada de audio y texto, reduciendo la necesidad de pipelines separados de ASR y LLM.
- Procesamiento de vídeo para indexación: acepta entrada de vídeo y genera descripciones textuales, útil para etiquetado automático de archivos multimedia o generación de metadatos en bibliotecas de contenido.
- Despliegue en dispositivos de borde: los formatos GGUF Q8_0 y ONNX Q8 permiten ejecutar el modelo en portátiles y dispositivos con recursos limitados mediante llama.cpp u ONNX Runtime, ideal para aplicaciones offline de transcripción y asistencia.
- Prototipado rápido de aplicaciones any-to-any: la disponibilidad de safetensors, GGUF, ONNX y LoRA en un mismo repositorio facilita experimentar con distintas modalidades sin cambiar de modelo.

## Benchmarks y rendimiento

| Capacidad / Cohorte | Splice sin alinear (Step 0) | Clairvoyance-2b (v1) | Baseline de referencia |
|---|---|---|---|
| Texto y razonamiento con etiquetas think | Preservado | Bit-exacto (0,0 diff de logits) | LiquidAI/LFM3-VL-2B |
| Comprensión de imagen y vídeo | Preservado | Bit-exacto (0,0 diff de logits) | LiquidAI/LFM3-VL-2B |
| VoxPopuli en_accented/test (100 hablantes L2 no vistos, Q8_0) | 119,55% WER | 15,62% WER | 15,34% WER (LFM3-Omni-2B-Q8_0, sin etiquetas think) |
| VoxPopuli en/test (100 clips, Q8_0) | 153,13% WER | 12,61% WER | 6,82% WER (LFM3-Omni-2B-Q8_0, sin etiquetas think) |
| Transcripción de entidades OOD (100 clips, Q8_0) | 55,12% WER | 21,97% WER | 7,22% WER (LFM3-Omni-2B-Q8_0, sin etiquetas think) |
| Suite combinada de 300 clips de voz (llama.cpp Q8_0) | 111,47% WER | 16,52% WER (285/300 victorias) | 10,26% WER (LFM3-Omni-2B-Q8_0, sin etiquetas think) |
| NLL en test held-out (2.141 clips, 58.896 tokens) | 1,8105 (66,58% acc) | 0,4921 (88,37% acc) | No disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, aproximadamente 4,1 GB para los pesos (2.033M parámetros × 2 bytes); en Q8_0, alrededor de 2,1 GB; en Q8F16 ONNX, en torno a 2-3 GB según los componentes cargados.
- GPU recomendadas: A100 o H100 para despliegues de alto throughput en BF16; RTX 4090, RTX 3090 o RTX 4080 para inferencia cómoda en BF16/Q8_0.
- Cabe en GPU de consumo: sí, en tarjetas con 6-8 GB de VRAM o más (RTX 3060, RTX 4060, RTX 2070) usando Q8_0 o Q8F16; en BF16 requiere al menos 6 GB.
- Opciones de despliegue: Transformers (BF16 safetensors), llama.cpp (GGUF F16/Q8_0), ONNX Runtime (Q8F16/Q8), y potencialmente vLLM o TGI si el modelo es compatible (no confirmado en la información disponible).
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidades de entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clairvoyance-2b | 2.033M | No disponible | Texto, imagen, vídeo, audio | lfm1.0 | Hugging Face (safetensors, GGUF, ONNX, LoRA) |
| LiquidAI/LFM3-VL-2B | ~1.917M (lenguaje + visión) | No disponible | Texto, imagen, vídeo | lfm1.0 | Hugging Face |
| LiquidAI/LFM3-Omni-2B | ~2.033M (con decodificador de voz) | No disponible | Texto, imagen, vídeo, audio (entrada y salida) | lfm1.0 | Hugging Face |

Clairvoyance-2b se diferencia de LFM3-VL-2B por añadir entrada de audio sin sacrificar ninguna capacidad previa (verificado bit-exacto), y de LFM3-Omni-2B por omitir el decodificador de voz (salida solo texto) a cambio de un tamaño y unos requisitos de despliegue menores. Frente a Omni-2B, su WER es ligeramente superior en inglés estándar (12,61% vs 6,82%) pero competitivo en hablantes con acento (15,62% vs 15,34%).

## Limitaciones y advertencias

- El WER en inglés estándar (12,61%) es notablemente peor que el de LFM3-Omni-2B (6,82%), y en transcripción de entidades OOD la diferencia es amplia (21,97% vs 7,22%).
- El entrenamiento del proyector de audio usó solo pares de transcripción de VoxPopuli, por lo que el rendimiento en dominios de audio distintos (música, ruido, acentos no cubiertos) no está verificado.
- Riesgo de alucinación inherente a los modelos de lenguaje; el modo thinking puede generar razonamientos incorrectos sobre audio ambiguo.
- Licencia lfm1.0 (other): es necesario revisar el archivo LICENSE para confirmar las restricciones de uso comercial, que pueden no ser permisivas.
- El modelo requiere trust_remote_code=True en Transformers, lo que implica ejecutar código personalizado del autor.
- No se han publicado datos sobre tool calling, capacidades de agente ni longitud de contexto, lo que limita su uso en pipelines de agentes complejos.
- El autor no está afiliado oficialmente a LiquidAI; se trata de un finetune de la comunidad sin garantías de soporte.
- El rendimiento multilingüe en audio solo se ha evaluado en inglés (VoxPopuli), aunque el modelo declara 17 idiomas para texto.

## Enlaces

- Hugging Face: https://huggingface.co/sumergoconicio/Clairvoyance-2b
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Modelo de audio de origen: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/facebook/voxpopuli
- Licencia: https://huggingface.co/sumergoconicio/Clairvoyance-2b/blob/main/LICENSE
- Paper referenciado (arxiv:2612.00514): https://arxiv.org/abs/2612.00514
