# RamsesCamas/TinyOmni-ES-0.8B-ONNX

## Resumen

TinyOmni-ES-0.8B-ONNX es el paquete de inferencia en formato ONNX Runtime del modelo multimodal TinyOmni-ES-0.8B, desarrollado por RamsesCamas. Se trata de un transformer unico que procesa audio, imagen y texto de forma conjunta, disenado para ejecutarse integramente en CPU de dispositivos moviles Android sin necesidad de GPU ni de conectividad en tiempo de inferencia.

El paquete resuelve dos tareas concretas en espanol: describir una imagen y responder preguntas habladas sobre una imagen, donde el audio entra directamente al modelo sin un sistema ASR separado. Es relevante porque demuestra que un modelo multimodal de ~0.8B de parametros puede caber en un telefono (variante q8 de ~1.37 GB, variante q4 de ~0.84 GB) con calidad medida frente a la referencia en PyTorch.

La arquitectura del decoder sigue el diseno Qwen3.5 (18 capas Gated DeltaNet y 6 de atencion), con encoder de imagen ViT (448x448, 196 tokens), encoder de audio tipo Whisper (30 s a 16 kHz, 1500 tokens) y vocabulario byte-level de 248.320 tokens. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido multimodal: ViT (imagen) + Whisper (audio) + decoder Qwen3.5 con 18 Gated DeltaNet y 6 capas de atencion |
| Parametros totales | 0.8B (segun nombre del modelo; no se detalla desglose por componente) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (prefill de 216 tokens en modo Describir y 1725 tokens en modo Preguntar; max_new_tokens = 200) |
| Tipos de cuantizacion | q8 (MatMulNBits 8 bits, accuracy_level=4) y q4 (MatMulNBits 4 bits); image_encoder en fp16 o q4; audio_encoder con pesos de 8 bits + proyector fp32; embed_tokens en q4 |
| Idiomas soportados | es (espanol) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (con archivos .onnx_data asociados) para ONNX Runtime 1.32.0 |

## Arquitectura y entrenamiento

El modelo se despliega como cuatro grafos ONNX independientes: `image_encoder.onnx` (entrada uint8 NHWC 448x448x3, salida float32 [196,1024]), `audio_encoder.onnx` (entrada PCM float32 [1,480000] a 16 kHz, salida float32 [1,1500,1024]), `embed_tokens.onnx` (input_ids int64 [1,S] a inputs_embeds float32 [1,S,1024]) y `decoder.onnx` (inputs_embeds, attention_mask, position_ids [3,1,S] y 48 estados recurrentes/KV, salida logits [1,1,248320] y 48 estados). El decoder combina 18 capas Gated DeltaNet con 6 capas de atencion, segun el diseno Qwen3.5.

El ensamblado multimodal copia las filas de features de imagen y audio sobre los placeholders `<|image_pad|>` y `<|audio_pad|>` en la secuencia de embeddings. Los modos estan congelados en `prompts.json`: el modo Describir usa plantilla de chat con M-RoPE (next_position = 34, prefill de 216 tokens) y el modo Preguntar usa posiciones 1D secuenciales (prefill de 1725 tokens), reproduciendo el orden de entrenamiento de la Phase 2, donde los ejemplos de audio + imagen entraron solo como inputs_embeds con posiciones 1D. La decodificacion es greedy con max_new_tokens = 200 y parada en `<|im_end|>` (248046) o `<|endoftext|>` (248044).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona una Phase 2 de entrenamiento con ejemplos de audio + imagen, pero sin detallar volumen ni metodologia completa.

## Capacidades

- Descripcion de imagenes en espanol: foto (448x448 RGB) a texto descriptivo.
- Preguntas habladas sobre imagenes: audio de 30 s maximo a 16 kHz entra directamente al modelo sin ASR intermedio, junto con la imagen, y produce respuesta en espanol.
- Procesamiento multimodal conjunto de audio, imagen y texto en un unico transformer.
- Detokenizacion byte-level con bufer UTF-8 para manejar caracteres multibyte del espanol.
- Ejecucion en CPU via ONNX Runtime 1.32.0, orientada a dispositivos Android.
- Modos de inferencia congelados (Describir y Preguntar) con plantillas y posiciones predefinidas.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta modo thinking ni capacidades de vision mas alla de la descripcion y el QA sobre imagen.

## Casos de uso

- Accesibilidad para personas ciegas o con baja vision: la app Android usa el modo Describir para narrar en espanol el contenido de una foto tomada con la camara del telefono; el modelo se entreno y evaluo con imagenes de VizWiz-val (fotos tomadas por personas ciegas), lo que lo hace adecuado para ese dominio concreto.
- Asistente por voz sobre imagen en el movil: el modo Preguntar permite al usuario grabar una pregunta hablada y recibir respuesta en espanol sobre la foto; al integrar el audio directamente sin ASR separado se reduce la latencia y la complejidad del pipeline en el dispositivo.
- Medicion de rendimiento en smartphones: el paquete se usa como instrumento de medicion en la tesis MCIT, permitiendo comparar latencia y calidad entre variantes q8 y q4 en CPU de telefono.
- Inferencia offline sin red: al ejecutarse integramente en CPU con ONNX Runtime, el modelo funciona sin conexion una vez descargado el paquete, util en entornos con conectividad limitada o por privacidad de datos.
- Prototipado en Python: `reference.py` (solo numpy + onnxruntime) permite validar el pipeline completo y la paridad contra `golden/` antes de portar la implementacion a Kotlin.
- Verificacion de paridad en CI: los 5 casos de `golden/` con entrada y salida esperada por etapa y variante permiten comprobar que una implementacion nueva reproduce 32 tokens identicos en al menos 4 de 5 casos.
- Evaluacion comparativa de cuantizacion: la variante q4 (0.84 GB) frente a q8 (1.37 GB) permite medir el compromiso entre tamano, latencia y calidad en el dispositivo objetivo.

## Benchmarks y rendimiento

| Metrica | q8 (por defecto) | q4 | Referencia PyTorch fp32 |
|---|---|---|---|
| 32 tokens identicos contra PyTorch | 16/20 | 0/20 | - |
| Top-1 del primer paso | 19/20 | 12/20 | - |
| WER en audio (100 clips Common Voice ES) | 21.04 % | igual | 21.24 % |

Las diferencias en q8 son parafrasis; en q4 aparecen errores de contenido (por ejemplo, una playera descrita como «Taza de cerveza»). La evaluacion de imagen se realizo sobre VizWiz-val en los dos modos con greedy de 32 tokens. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: variante q8 ~1.37 GB en disco (decoder 873 MB, image_encoder 205 MB, audio_encoder 127 MB, embed_tokens 163 MB); variante q4 ~0.84 GB (decoder 485 MB, image_encoder 65 MB, audio_encoder 127 MB, embed_tokens 163 MB).
- GPU recomendadas: no aplica; el paquete esta disenado para CPU con ONNX Runtime 1.32.0 y CPU Execution Provider.
- Cabe en dispositivos consumer: si, en smartphones Android con almacenamiento y RAM suficientes para el paquete y los estados de inferencia (48 estados del decoder).
- Opciones de despliegue: ONNX Runtime 1.32.0 (Android via `com.microsoft.onnxruntime:onnxruntime-android:1.32.0`, y Python via `onnxruntime==1.32.0` + numpy + pillow). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se proporcionan cifras concretas de latencia o throughput en la informacion disponible; la model card menciona mediciones por componente pero el texto esta truncado.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. El modelo base en PyTorch (TinyOmni-ES-0.8B) actua como referencia de calidad, pero no se ofrecen comparativas frente a otros modelos multimodales de tamano similar (por ejemplo, variantes de 0.5B-1B con vision y audio). No disponible.

## Limitaciones y advertencias

- Idiomas: solo espanol; no se documenta soporte multilingue.
- Riesgo de alucinacion: la variante q4 produce errores de contenido en descripcion de imagenes (0/20 de 32 tokens identicos contra PyTorch), por lo que no es recomendable para produccion si la fidelidad es critica.
- La variante q8 mantiene 16/20 de paridad con la referencia, con diferencias que son parafrasis; aun asi, la decodificacion es greedy y con max_new_tokens = 200, lo que limita respuestas largas.
- Los modos de inferencia estan congelados en `prompts.json` con plantillas y posiciones fijas; desviarse de esas plantillas puede degradar la calidad porque el orden y las posiciones reproducen el entrenamiento.
- El audio se rellena con ceros hasta 30 s a 16 kHz; clips mas largos no estan soportados segun el contrato.
- La implementacion en Kotlin es parte de una pasantia y no se incluye en el repositorio; solo se proporcionan contrato, pseudocodigo y `reference.py`.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; revisar obligaciones de distribucion de avisos.
- No se documentan sesgos conocidos ni evaluaciones de seguridad; el modelo se entreno y evaluo con VizWiz-val y Common Voice ES, por lo que su comportamiento fuera de esos dominios es incierto.

## Enlaces

- Hugging Face: https://huggingface.co/RamsesCamas/TinyOmni-ES-0.8B-ONNX
- Modelo base: https://huggingface.co/RamsesCamas/TinyOmni-ES-0.8B
- Documentacion del contrato de E/S: `docs/io_contract.md` dentro del repositorio
- Especificacion ejecutable: `reference.py` dentro del repositorio
- Casos de paridad: `golden/` dentro del repositorio
- Manifest de descarga: `manifest.json` dentro del repositorio
