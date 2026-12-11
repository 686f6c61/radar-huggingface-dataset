# twn39/PP-FormulaNet_plus-S-CoreML

## Resumen

PP-FormulaNet_plus-S-CoreML es una conversión a CoreML del modelo PaddlePaddle/PP-FormulaNet_plus-S, orientada a reconocimiento de fórmulas matemáticas en LaTeX directamente en dispositivo (on-device) sobre iOS 18+ y macOS 15+. El autor de la conversión es twn39; el modelo original lo desarrolla PaddlePaddle. La relevancia de esta ficha no está en un nuevo modelo fundacional, sino en un artefacto de despliegue: demuestra cómo comprimir un checkpoint Paddle PIR de 263 MB a 65,6 MB (-75,1 %) manteniendo paridad exacta de tokens (198/198) frente a PyTorch FP32 en el benchmark oficial de PaddleOCR.

El modelo resuelve un problema muy concreto: ejecutar OCR de fórmulas matemáticas con latencia de decenas de milisegundos en hardware Apple sin conexión a red. La arquitectura combina un encoder PPHGNetV2_B4_Formula (CNN) con un decoder MBart de 2 capas en configuración Parallel-3, exportados como dos `.mlmodelc` separados con caché KV estática sin estado. No es un modelo de lenguaje general: es un sistema image-to-text especializado en un único dominio.

La conversión es técnicamente interesante por sus decisiones de ingeniería: plegado FP64 de Conv+BN, encoder en FP16 puro con residencia total en Neural Engine (161/161 operaciones), decoder W8A16 con `lm_head` en INT4 por bloques y embeddings externos cuantizados a INT8 en un fichero binario mapeable en memoria. El resultado son 53,2 ms de latencia total en un iPhone 17 Pro con el modo híbrido recomendado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder CNN PPHGNetV2_B4_Formula + decoder MBart de 2 capas (Parallel-3, `parallel_step=3`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | `MAX_SEQ = 513` tokens de decoder; `max_pos = 1029` posiciones de embedding posicional |
| Tipos de cuantizacion | Encoder FP16 puro (Conv+BN plegados en FP64); decoder Transformer W8A16; `lm_head` INT4 con bloque de 32; embeddings INT8 por fila con escalas FP16 |
| Idiomas soportados | no disponible (la salida es LaTeX, independiente del idioma natural) |
| Licencia | Apache-2.0 (heredada de PaddlePaddle/PP-FormulaNet_plus-S) |
| Formato de pesos | `.mlmodelc` compilado y `.mlpackage` sin compilar (CoreML); `embedding_q8.bin` binario `FMEM` v1 little-endian; `vocab_pieces.json` |
| Dimension de embedding (`d_model`) | 384 |
| Vocabulario | 50.000 tokens (`bos=0`, `pad=1`, `eos=2`, `pos_offset=2`) |
| Entrada de imagen | FP16 `[1, 1, 384, 384]` en escala de grises |
| Tamano del repo | 0,1 GB (65,6 MB el artefacto comprimido principal) |
| Requisitos de plataforma | iOS 18+ / macOS 15+ |

## Arquitectura y entrenamiento

El modelo original es un reconocedor de fórmulas matemáticas de PaddleOCR basado en un encoder visual y un decoder autorregresivo. La conversión preserva esa estructura: `pp_formulanet_plus_s_enc` (30,0 MB) contiene el encoder PPHGNetV2_B4_Formula con capas Conv+BN fusionadas en FP64 y mantenidas en FP16 puro, más las proyecciones `enc_to_dec` y cuatro proyecciones K/V de cross-attention. `pp_formulanet_plus_s_dec` (15,0 MB) es un decoder MBart de 2 capas con `parallel_step=3`, es decir, genera tres tokens por paso de decodificación.

Las innovaciones de la conversión son de despliegue, no de entrenamiento. La caché KV es estática y sin estado (`past_kv` más `new_kv`): cada paso escribe solo 9,2 KB en memoria host (`[4, 16, 3, 24]` FP16) y evita fallos de compilación de `MLState` y `slice_update` en CPU, además de errores del Neural Engine. El `lm_head` de 50.000 clases se divide en cuatro ramas `1×1 Conv2d(384 → 12.500)` para no superar el límite de 16.384 canales del ANE, con `argmax` fusionado y probabilidad top-1 calculada con log-sum-exp exacto. Los embeddings de tokens se sacan del grafo a `embedding_q8.bin` (INT8 por fila, preescalados por √384) con embeddings posicionales FP16 aprendidos, reduciendo la RAM del decoder en unos 75 MB con menos de 1 MB de RSS residente.

No hay información sobre el dataset de entrenamiento original, el número de tokens, ni si hubo RLHF o DPO; esos datos corresponden a la model card de PaddlePaddle/PP-FormulaNet_plus-S, no incluida en la información proporcionada. El preprocesado reproduce `UniMERNetImgDecode` más `UniMERNetTestTransform`: escala de grises, estiramiento min-max a `[0, 255]`, recorte ajustado de píxeles menores que 200, redimensionado con preservación de aspecto a 384×384, padding negro centrado y normalización `(gray/255 - 0,7931)/0,1738`.

## Capacidades

- Reconocimiento de fórmulas matemáticas manuscritas o impresas y conversión a LaTeX.
- Procesamiento de imágenes en escala de grises a 384×384 con padding negro.
- Decodificación autorregresiva con generación de 3 tokens por paso (Parallel-3) y parada en EOS.
- Salida determinista con paridad exacta de tokens respecto a PyTorch FP32 en el benchmark de referencia.
- Ejecución totalmente on-device, sin red, sobre iOS 18+ y macOS 15+.
- Inferencia acelerada por Neural Engine (encoder con el 100 % de las operaciones en ANE).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso general ni modo thinking.
- No soporta visión general (solo reconocimiento de fórmulas), audio ni diálogo multi-turno.

## Casos de uso

- Digitalización de apuntes y libros de texto: una app iOS puede capturar una fórmula con la cámara, preprocesarla según `UniMERNetImgDecode` y obtener LaTeX en unos 53 ms en un iPhone 17 Pro, sin enviar la imagen a ningún servidor.
- Edición de documentos científicos en macOS: integración en un editor Markdown o LaTeX que convierta recortes de pantalla en expresiones editables, aprovechando la latencia de 1,77 ms por paso de decodificación.
- Accesibilidad educativa: transcripción de material matemático impreso a texto estructurado para lectores de pantalla o síntesis de voz, con procesamiento local que evita subir contenido sensible.
- Herramientas de estudio offline: flashcards y bancos de ejercicios que convierten fotos de pizarras o cuadernos en fórmulas indexables, sin depender de conectividad.
- Pipelines de curación de datasets: extracción masiva de fórmulas de PDFs e imágenes escaneadas en un Mac con Apple Silicon, usando el `.mlpackage` para recompilación y evaluación con `coremltools`.
- Prototipado de OCR especializado: base para aplicaciones que necesiten reconocimiento de ecuaciones dentro de un flujo mayor de digitalización de documentos, dado el tamaño reducido del artefacto (65,6 MB) y su licencia Apache-2.0.
- Verificación de calidad en publicación técnica: detección y conversión de fórmulas en revisiones de manuscritos, comparando la salida LaTeX con la fuente original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor reporta únicamente paridad de tokens (198/198) con PyTorch FP32 en el benchmark oficial `general_formula_rec_001.png` de PaddleOCR, y métricas de latencia y de relación señal-ruido.

Rendimiento medido en iPhone 17 Pro físico (29 pasos Parallel-3, ~87 tokens):

| Unidades de computo | Encode en caliente | Decode en caliente | Total en caliente | Notas |
|---|---:|---:|---:|---|
| Hibrido (Enc `.cpuAndNeuralEngine` + Dec `.cpuOnly`) | 1,9 ms | 51,4 ms (1,77 ms/paso) | 53,2 ms | Recomendado; paridad exacta |
| `.cpuOnly` | 8,8 ms | 49,5 ms (1,71 ms/paso) | 58,3 ms | Carga en frio inicial mas rapida (185 ms) |
| `.cpuAndNeuralEngine` | 2,4 ms | 70,9 ms (2,44 ms/paso) | 73,2 ms | Mayor coste de compilacion en frio |
| `.all` | 1,9 ms | 94,4 ms (3,25 ms/paso) | 96,3 ms | +59,5 MB de RAM |
| `.cpuAndGPU` | 7,5 ms | 89,4 ms (3,08 ms/paso) | 96,9 ms | +113,4 MB de RAM |

Calidad numerica del encoder (SNR frente a Paddle FP32 en las proyecciones Cross-KV):

| Version | SNR ANE | SNR GPU |
|---|---:|---:|
| W8A16 (anterior) | 15,9 dB | no disponible |
| FP16 puro con plegado FP64 (actual) | 32,1 dB | 34,3 dB |

## Requisitos de hardware

- Plataforma: iOS 18+ o macOS 15+ con CoreML; el artefacto no funciona fuera del ecosistema Apple.
- Memoria: el repositorio completo ocupa 0,1 GB; el encoder compilado son 30,0 MB, el decoder 15,0 MB y los embeddings 20,1 MB. El modo `.all` anade 59,5 MB de RAM y `.cpuAndGPU` 113,4 MB respecto al modo base.
- GPU/dispositivos recomendados: iPhone 17 Pro es la referencia medida; cualquier dispositivo Apple Silicon con Neural Engine deberia poder ejecutar el encoder en ANE, aunque no se publican cifras para otros modelos.
- Cabe en hardware de consumo Apple (iPhone y Mac con Apple Silicon); no está pensado para GPU NVIDIA ni para servidores x86.
- Despliegue: CoreML nativo (`.mlmodelc`), recompilación desde `.mlpackage` con `coremltools`, o evaluación en macOS. No hay soporte para vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo de lenguaje en formato GGUF/safetensors.
- Latencia: 53,2 ms totales en caliente en iPhone 17 Pro con el modo híbrido; 1,77 ms por paso de decodificación. Throughput estimado de aproximadamente 19 reconocimientos por segundo en ese dispositivo, sin datos para otros.
- Carga en frío: 185 ms en modo `.cpuOnly`.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / secuencia | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| PP-FormulaNet_plus-S-CoreML (este) | Encoder CNN + decoder MBart, CoreML | 513 tokens de decoder | Apache-2.0 | iOS 18+ / macOS 15+, on-device | 65,6 MB, 53 ms en iPhone 17 Pro |
| PaddlePaddle/PP-FormulaNet_plus-S | Mismo modelo en Paddle PIR | no disponible | Apache-2.0 | PaddlePaddle, servidor/escritorio | Checkpoint original de 263 MB; referencia de paridad |
| UniMERNet | Reconocimiento de formulas (referencia del preprocesado) | no disponible | no disponible | PyTorch | El preprocesado de esta conversion deriva de `UniMERNetImgDecode` |
| Otros OCR de formulas LaTeX (p. ej. pix2tex/LaTeX-OCR) | image-to-text | no disponible | no disponible | PyTorch, servidor | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de resultados de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: solo reconoce fórmulas matemáticas y devuelve LaTeX; no es un modelo de propósito general ni acepta instrucciones en lenguaje natural.
- Dependencia total del ecosistema Apple: requiere iOS 18+ o macOS 15+ y no se puede ejecutar en GPU NVIDIA, Linux o Android.
- El decoder no usa Neural Engine en el modo recomendado (`.cpuOnly`), por lo que la latencia depende de la CPU del dispositivo; no hay mediciones fuera del iPhone 17 Pro.
- La cuantización INT4 del `lm_head` y la W8A16 del decoder pueden introducir desviaciones en casos distintos al benchmark de referencia; la paridad reportada (198/198 tokens) corresponde a una única imagen de prueba.
- La caché KV estática impone un límite duro de 513 tokens de decoder; fórmulas muy largas podrían truncarse.
- El preprocesado es fijo (escala de grises, 384×384, padding negro); imágenes en color, con fondo claro o con recortes incorrectos pueden degradar el reconocimiento.
- Riesgo de alucinación en LaTeX: como todo modelo autorregresivo, puede generar comandos o estructuras sintácticamente válidas pero incorrectas para la fórmula de entrada.
- Sesgos: no se documentan sesgos específicos, pero el rendimiento puede variar según tipografía, idioma de notación o calidad de la imagen.
- Licencia Apache-2.0 permite uso comercial, pero se hereda del modelo base; conviene verificar las condiciones del checkpoint original de PaddlePaddle antes de redistribuir.
- El repositorio tiene 20 descargas y 0 likes en el momento de la consulta: es un artefacto poco validado por la comunidad, sin tests independientes publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/twn39/PP-FormulaNet_plus-S-CoreML
- Modelo base: https://huggingface.co/PaddlePaddle/PP-FormulaNet_plus-S
- PaddleOCR (proyecto del modelo original): https://github.com/PaddlePaddle/PaddleOCR
- UniMERNet (referencia del preprocesado): https://github.com/opendatalab/UniMERNet
- CoreML Tools: https://github.com/apple/coremltools
- Documentación de CoreML: https://developer.apple.com/documentation/coreml
