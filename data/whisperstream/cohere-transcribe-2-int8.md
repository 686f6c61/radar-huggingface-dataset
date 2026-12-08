# whisperstream/cohere-transcribe-2-int8

## Resumen

Cohere Transcribe 2 (ONNX, INT8) es una exportación a formato ONNX Runtime del modelo de reconocimiento automático de voz CohereLabs/cohere-transcribe-2.0, publicada por el usuario whisperstream. El artefacto está pensado para ejecutarse en CPU con ONNX Runtime 1.23 o superior y sirve de motor de transcripción para la aplicación de dictado Whisperstream. Frente al modelo original, esta versión reduce el peso mediante cuantización dinámica INT8 de los pesos MatMul, lo que rebaja los requisitos de memoria y permite desplegar ASR en entornos sin GPU.

La arquitectura sigue el esquema clásico encoder-decoder de tipo transformer orientado a voz: un preprocesador que convierte la onda de 16 kHz mono en log-mel de 128 bandas, un encoder que genera las claves y valores de atención cruzada, y un decoder autorregresivo con caché KV explícita que produce tokens de texto. El repositorio ocupa 2,9 GB y el encoder concentra la mayor parte del peso (unos 2,7 GB en el fichero de datos externo), mientras que el decoder cuantizado ronda los 202 MB.

El modelo cubre 14 idiomas (árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino) y se distribuye bajo licencia Apache 2.0, la misma del modelo base. Es relevante para quienes necesitan transcripción multilingüe en producción sobre hardware modesto, sin depender de CUDA ni de GPUs dedicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder para ASR (preprocesador log-mel + encoder + decoder autorregresivo con cache KV) |
| Parametros totales | no disponible (el modelo base no declara el recuento en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 dinamica con escalas por canal sobre pesos MatMul |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (encoder.int8.onnx, decoder.int8.onnx, preprocessor.onnx) + tokens.txt |

## Arquitectura y entrenamiento

El grafo se divide en tres componentes ONNX independientes. El preprocesador recibe una forma de onda mono de 16 kHz con forma `(1, L)` y devuelve características log-mel `(1, T, 128)` junto con la longitud de características. El encoder transforma esas características en las claves y valores de atención cruzada apiladas (`cross_k`, `cross_v`) más una máscara aditiva `cross_bias`. El decoder ejecuta un paso de decodificación con caché KV de autoatención explícita y devuelve los logits de la última posición junto con la caché actualizada, lo que permite decodificación incremental token a token.

El prompt del decoder sigue una secuencia fija de tokens especiales: `▁ <|startofcontext|> <|startoftranscript|> <|pnc|>`, seguido de `<|clean|>` o `<|verbatim|>`, después el token de idioma (por ejemplo `<|en|>`) y decodificación greedy hasta `<|endoftext|>`. El vocabulario se distribuye en `tokens.txt` con pares `<piece> <id>` y piezas de byte-fallback `<0xNN>`. La cuantización se aplica solo a los pesos MatMul con escalas por canal, y el archivo `build-receipt.json` documenta la revisión de origen (`48365bd792a8542f8a833ee468c261106a9dc80d`), las versiones de herramientas y los ajustes de cuantización. No se detallan en la información disponible los datos de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Transcripción automática de voz a texto en 14 idiomas, incluidos español, inglés, alemán, francés, italiano, portugués, neerlandés, polaco, griego, árabe, japonés, coreano, vietnamita y chino.
- Control de puntuación y mayúsculas mediante el token `<|pnc|>`.
- Dos modos de salida: `<|clean|>` (texto limpio) y `<|verbatim|>` (transcripción literal).
- Decodificación greedy incremental con caché KV, adecuada para streaming o dictado por segmentos.
- Ejecución en CPU con ONNX Runtime 1.23 o superior, sin necesidad de GPU.
- Preprocesamiento de audio integrado (resampleo a log-mel de 128 bandas a 16 kHz).
- Soporte de byte-fallback para caracteres fuera del vocabulario principal.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Dictado en aplicaciones de escritorio: el modelo se integra en Whisperstream para transcribir voz a texto en tiempo real sobre CPU, aprovechando la cuantización INT8 para mantener un consumo de memoria contenido.
- Subtitulado de reuniones y videollamadas: la decodificación incremental con caché KV permite procesar audio por segmentos y generar subtítulos con puntuación mediante `<|pnc|>`.
- Transcripción multilingüe de contenido audiovisual: al cubrir 14 idiomas, un mismo pipeline puede transcribir vídeos en español, inglés, japonés o árabe sin cambiar de modelo.
- Archivado y búsqueda de audio corporativo: transcripción por lotes en servidores sin GPU, donde el coste de infraestructura es determinante.
- Accesibilidad para personas con discapacidad auditiva: generación de transcripciones en vivo en aplicaciones web o móviles con backend CPU.
- Anonimización y análisis de llamadas de atención al cliente: el modo `<|verbatim|>` conserva muletillas y pausas útiles para análisis de calidad, mientras que `<|clean|>` sirve para resúmenes.
- Investigación lingüística y corpus de voz: generación de transcripciones normalizadas en varios idiomas para estudios comparativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo está diseñado para ejecución en CPU con ONNX Runtime.
- Memoria RAM estimada: el encoder ocupa unos 2,7 GB en pesos INT8, por lo que se recomienda un mínimo de 4 GB de RAM libre para cargar el modelo completo.
- GPU: no es necesaria; el artefacto no está optimizado para CUDA ni para TensorRT.
- CPU: cualquier procesador x86-64 o ARM64 compatible con ONNX Runtime 1.23 o superior; se beneficia de instrucciones AVX2/AVX-512 o NEON.
- Despliegue: ONNX Runtime (Python, C++, C# o Java), integrable en aplicaciones de escritorio y servidores.
- Latencia y throughput: no disponibles en la información proporcionada.
- Almacenamiento: aproximadamente 2,9 GB para el repositorio completo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| whisperstream/cohere-transcribe-2-int8 | no disponible | no disponible | 14 | Apache 2.0 | ONNX INT8 |
| CohereLabs/cohere-transcribe-2.0 (base) | no disponible | no disponible | 14 | Apache 2.0 | no disponible |
| Whisper large-v3 (referencia) | 1.550 M | 30 s de audio | ~99 | MIT | safetensors, GGUF, ONNX |

La comparación con Whisper large-v3 se incluye como referencia de categoría; no se dispone de datos de rendimiento del modelo Cohere en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación por parte de la comunidad.
- Es una exportación de terceros (whisperstream), no oficial de CohereLabs; la calidad de la cuantización INT8 puede degradar ligeramente la precisión frente al modelo original en FP32.
- No se documentan los datos de entrenamiento del modelo base, lo que impide evaluar sesgos de dominio o de idioma.
- Riesgo de alucinación en audio con ruido, música o habla solapada, habitual en modelos ASR.
- El rendimiento puede variar entre los 14 idiomas; no se aportan métricas por idioma.
- La longitud de contexto de audio no está especificada; conviene segmentar audios largos.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso `NOTICE` y la atribución al modelo base.
- Requiere ONNX Runtime 1.23 o superior; versiones anteriores pueden no cargar los grafos correctamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/whisperstream/cohere-transcribe-2-int8
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Revisión de origen del modelo base: `48365bd792a8542f8a833ee468c261106a9dc80d`
- ONNX Runtime: https://onnxruntime.ai/
