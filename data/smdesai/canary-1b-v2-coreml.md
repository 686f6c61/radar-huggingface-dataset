# smdesai/canary-1b-v2-coreml

## Resumen

Canary 1B v2 CoreML es una conversión del modelo de reconocimiento automático del habla (ASR) y traducción de voz `nvidia/canary-1b-v2` al formato CoreML, optimizada para ejecutarse íntegramente en dispositivo sobre silicio de Apple (iOS y macOS). El trabajo lo publica el usuario `smdesai`, que actúa como conversor, mientras que el modelo original es obra del equipo NeMo de NVIDIA. El objetivo es claro: permitir transcripción y traducción de voz multilingüe sin conexión, sin enviar audio a servidores externos, aprovechando el Neural Engine de los chips Apple.

El modelo base es un `EncDecMultiTaskModel` de NeMo con arquitectura FastConformer (encoder) más un decoder Transformer autorregresivo, con 1.000 millones de parámetros y soporte para 25 idiomas europeos. Esta build concreta es la referencia sin comprimir: encoder en FP16 residente en el Neural Engine (1,58 GB), decoder FP16 con KV-cache (271 MB más 34 MB de proyecciones cross-attention) y un preprocesador mel en FP32. La descarga total es de 1,89 GB y el consumo medido en iOS durante la transcripción de un archivo de 6 minutos es de 1,9 GB de RAM.

Su relevancia actual radica en que demuestra que un modelo ASR de mil millones de parámetros puede ejecutarse de forma local y eficiente en hardware de consumo Apple, con latencia de decodificación muy baja (ventana de 15 segundos en unos 34 ms en caliente en un iPhone 17 Pro) y una fidelidad de marcas de tiempo a nivel de palabra idéntica a la implementación PyTorch de NVIDIA. Es, por tanto, una pieza útil para aplicaciones de dictado, subtitulado y traducción en tiempo real que priorizan privacidad y funcionamiento offline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder, 32 capas, d=1024, subsampling 8) + decoder Transformer autorregresivo (8 capas, LM head de 16384 vías) con KV-cache |
| Parametros totales | 1.000 millones (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 15 s por paso (procesamiento por ventanas) |
| Tipos de cuantizacion | FP16 (esta build); familia con INT8 per-channel, 6-bit palette g=16 e INT8 full en repos derivados |
| Idiomas soportados | 25 idiomas europeos: bg, hr, cs, da, nl, en, et, fi, fr, de, el, hu, it, lv, lt, mt, pl, pt, ro, sk, sl, es, sv, ru, uk |
| Licencia | CC-BY-4.0 (atribución a NVIDIA) |
| Formato de pesos | CoreML (`.mlmodelc`), FP16 en encoder y decoder, FP32 en preprocesador |

## Arquitectura y entrenamiento

La arquitectura sigue el esquema `EncDecMultiTaskModel` de NVIDIA NeMo. El encoder es un FastConformer de 32 capas con dimensión 1024 y factor de subsampling 8, que convierte el audio en representaciones latentes. El decoder es un Transformer autorregresivo de 8 capas con un LM head de 16384 vías y un mecanismo de KV-cache que acelera la decodificación paso a paso. La conversión a CoreML separa el modelo en cuatro componentes: preprocesador mel (128 bins, 16 kHz mono, ventana de 15 s), encoder, proyección cross-KV (8 capas, ejecutada una vez por ventana) y decoder con estado. El bucle de decodificación greedy se ejecuta en el host.

Los detalles de entrenamiento del modelo original (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. La conversión en sí no reentrena pesos: es una traducción de formato que preserva la precisión del modelo base. Como innovación destacable, la build incluye un modelo auxiliar CTC de 24 capas para marcas de tiempo a nivel de palabra con resolución de 80 ms, que se alinea mediante Viterbi contra la transcripción de Canary. En un clip de 15 s en inglés, las 55 palabras coinciden exactamente con la salida `timestamps=True` de NeMo.

## Capacidades

- Reconocimiento automático del habla (ASR) multilingüe en 25 idiomas europeos.
- Traducción automática de voz (speech translation) entre los idiomas soportados.
- Generación de marcas de tiempo a nivel de palabra mediante el modelo CTC auxiliar opcional.
- Procesamiento por ventanas de 15 segundos con decodificación greedy y KV-cache.
- Ejecución totalmente en dispositivo (on-device) en iOS y macOS, sin conexión a red.
- Soporte de cuantización alternativa (INT8, 6-bit palette) para reducir memoria.
- No se menciona soporte de tool calling, function calling, agentes ni modo thinking; estas capacidades no están disponibles en la información proporcionada.

## Casos de uso

- Dictado por voz en aplicaciones iOS: el modelo transcribe audio en local con 1,9 GB de RAM, lo que permite integrarlo en apps de notas sin enviar datos a la nube y cumpliendo requisitos de privacidad.
- Subtitulado automático de vídeo: usando el modelo CTC auxiliar se obtienen marcas de tiempo por palabra con resolución de 80 ms, adecuadas para generar subtítulos sincronizados en 25 idiomas.
- Traducción de voz en reuniones: Canary v2 soporta speech translation, de modo que una conversación en un idioma puede transcribirse y traducirse a otro en el mismo dispositivo.
- Transcripción offline en macOS: para periodistas o investigadores que trabajan en entornos sin conectividad, el modelo cabe en un Mac con Neural Engine y procesa ventanas de 15 s en decenas de milisegundos.
- Accesibilidad: conversión de voz a texto en tiempo real para personas con discapacidad auditiva, con la ventaja de que el procesamiento local evita latencia de red y fugas de datos.
- Aplicaciones de atención al cliente con privacidad reforzada: transcripción de llamadas en el propio dispositivo antes de enviar solo el texto, reduciendo la exposición de audio sensible.
- Investigación en ASR multilingüe: la familia de builds (FP16, INT8, 6-bit) permite comparar precisión y consumo de memoria en hardware Apple para estudios de eficiencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, WER por idioma) en la información disponible. Los únicos datos de rendimiento proporcionados son operativos: en un iPhone 17 Pro (iOS 27.2), el 99,9 % del coste estimado del encoder se planifica en el Neural Engine y una ventana de 15 s en caliente tarda unos 34 ms para los tres modelos (preprocesador, encoder y decoder). En un clip de 15 s en inglés, las 55 palabras generadas con marcas de tiempo coinciden exactamente con la salida de NeMo.

## Requisitos de hardware

- VRAM/RAM estimada: 1,9 GB en iOS durante la transcripción de un archivo de 6 minutos (build FP16 de referencia); 1,2 GB con INT8; 1,0 GB con 6-bit palette o INT8 full; 910 MB con 6-bit + INT8; 470 MB con la variante 180M Flash.
- Hardware recomendado: dispositivos Apple con Neural Engine (iPhone, iPad, Mac con chips serie M). El modelo está diseñado para `MLComputeUnits.cpuAndNeuralEngine`.
- ¿Cabe en GPU de consumo? No aplica: está pensado para el Neural Engine de Apple, no para GPUs NVIDIA o AMD.
- Opciones de despliegue: CoreML en iOS/macOS; descarga mediante `hf download` con inclusión o exclusión de la carpeta `timestamp/`.
- Latencia y throughput: ventana de 15 s en caliente en unos 34 ms en iPhone 17 Pro; el modelo de marcas de tiempo añade 1,1 GB adicionales al paquete si se incluye.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/ventana | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Canary 1B v2 CoreML (esta build) | 1.000 M | 15 s por ventana | 25 europeos | CC-BY-4.0 | Hugging Face, CoreML |
| Canary 1B v2 (NVIDIA, PyTorch) | 1.000 M | 15 s por ventana | 25 europeos | CC-BY-4.0 | Hugging Face, NeMo |
| Canary 180M Flash CoreML | 180 M | 15 s por ventana | no disponible | CC-BY-4.0 | Hugging Face, CoreML |
| Whisper large-v3 (referencia de la categoría) | 1.550 M | 30 s por ventana | ~99 idiomas | MIT (pesos) | Hugging Face, múltiples runtimes |

La comparación con Whisper large-v3 es pertinente por categoría (ASR multilingüe de ~1B parámetros), aunque no se dispone de datos de WER comparativos en la información proporcionada. La ventaja de esta build frente a la versión PyTorch es la ejecución on-device en Apple; su limitación es el ecosistema cerrado de CoreML.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser un modelo entrenado por NVIDIA, hereda los sesgos del dataset original, no documentados aquí.
- Riesgo de alucinación: los modelos ASR pueden generar texto plausible en segmentos de audio ruidoso o silencioso; no se documentan métricas de fiabilidad en esta ficha.
- Limitaciones de contexto: procesa audio en ventanas de 15 s, por lo que audios largos requieren segmentación y gestión de estado entre ventanas.
- Limitaciones de idioma: solo 25 idiomas europeos; no cubre otras lenguas.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución obligatoria a NVIDIA; es necesario conservar el aviso de licencia y créditos.
- Caveat de producción: la build de referencia consume 1,9 GB de RAM en iOS; en dispositivos con poca memoria conviene usar las variantes INT8 o 6-bit, que reducen el consumo pero pueden alterar ligeramente la precisión (no se documenta la degradación exacta).
- El modelo de marcas de tiempo es opcional y añade 1,1 GB; debe cargarse con `MLComputeUnits.cpuAndNeuralEngine` y solo son válidos los frames hasta `encoded_length`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/smdesai/canary-1b-v2-coreml
- Modelo base: https://huggingface.co/nvidia/canary-1b-v2
- Build INT8 encoder: https://huggingface.co/smdesai/canary-1b-v2-int8-coreml
- Build 6-bit palette: https://huggingface.co/smdesai/canary-1b-v2-pal6-coreml
- Build INT8 full: https://huggingface.co/smdesai/canary-1b-v2-int8full-coreml
- Build 6-bit + INT8: https://huggingface.co/smdesai/canary-1b-v2-pal6-int8-coreml
- Build 180M Flash: https://huggingface.co/smdesai/canary-180m-flash-coreml
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/legalcode.en
