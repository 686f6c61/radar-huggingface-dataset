# nfa04/glm-ocr-onnx

## Resumen

GLM-OCR ONNX es una conversión a formato ONNX del modelo zai-org/GLM-OCR (0,9B parámetros, licencia MIT), un modelo de visión-lenguaje especializado en lectura de texto manuscrito y OCR. El trabajo lo firma el usuario nfa04 y consiste exclusivamente en una exportación a ONNX seguida de una cuantización post-entrenamiento; no se ha reentrenado, ajustado ni destilado el modelo original. El resultado son varios grafos ONNX que permiten ejecutar el modelo con ONNX Runtime en CPU de escritorio, en navegador vía WebGPU e incluso en teléfonos Android mediante QNN.

El modelo resuelve un problema concreto: leer líneas de escritura manual en dispositivos modestos sin necesidad de GPU dedicada ni de infraestructura en la nube. Para ello separa el modelo en dos grafos (codificador visual y modelo de lenguaje con cabeza de salida) y aplica cuantización solo a pesos: 8 bits para el codificador visual y 4 bits para el modelo de lenguaje, manteniendo las activaciones en coma flotante. El repositorio ocupa 2,9 GB e incluye además una variante de 4 bits para WebGPU y una variante fp16 troceada en cinco partes para QNN en Android.

Es relevante ahora porque demuestra un patrón de despliegue de modelos VLM pequeños en el borde: cuantización extrema sin datos de calibración, exportación ONNX con reescritura de operaciones (Conv3d/Conv2d como multiplicaciones matriciales) y variantes por hardware objetivo. La contrapartida es una degradación medible de precisión (13,3 % CER con el codificador de 4 bits frente a 10,9 % con la pareja recomendada).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (codificador visual + modelo de lenguaje), exportado como dos grafos ONNX |
| Parametros totales | 0,9B (según model card del modelo base) |
| Parametros activos | no disponible (no es MoE según la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos vision: 8 bits (MatMulNBits, bloque 128) o 4 bits (bloque 32, variante web); pesos LM y cabeza: 4 bits (bloque 128); embeddings: int8 con escala por fila; activaciones fp32; variante GPU: fp16 sin cuantizar |
| Idiomas soportados | no disponible (el autor evaluó con escritura en alemán e inglés) |
| Licencia | MIT |
| Formato de pesos | ONNX (onnxruntime), más `embeddings.bin` y `vocab.txt` |
| Tamano del repositorio | 2,9 GB |
| Compatibilidad probada | ONNX Runtime 1.24 (Python) y 1.28 (plugin Flutter) en CPU de escritorio; onnxruntime-web 1.30 con WebGPU en Chromium; QNN en Android (sin probar en teléfonos por el autor) |

## Arquitectura y entrenamiento

El modelo base es un VLM de 0,9B parámetros con un codificador visual y un modelo de lenguaje autorregresivo. La conversión no altera el cómputo: reescribe el código de `transformers` sustituyendo los objetos de caché y los bucles de Python por entradas tensoriales planas, convierte las capas de parches `Conv3d`/`Conv2d` en multiplicaciones matriciales y omite la cabeza de predicción multi-token (no usada para lectura). El export fp32 reproduce token a token la salida del modelo PyTorch original, según comprobación del autor sobre líneas de test.

No hubo ningún entrenamiento, ajuste fino, destilación ni datos de calibración en la conversión. La cuantización es post-entrenamiento, solo de pesos, con redondeo al más cercano (`MatMulNBits` de onnxruntime). El codificador visual se cuantiza a 8 bits con bloque 128; el modelo de lenguaje y la cabeza de salida a 4 bits con bloque 128; la tabla de vectores de palabra a int8 con una escala por fila (59392 × 1536 valores int8 más 59392 escalas float32). La variante `vision-web.onnx` cuantiza las 126 matrices de pesos del codificador a 4 bits con bloque 32, simétrico y sin calibración, porque el proveedor WebGPU de ONNX Runtime solo admite `MatMulNBits` de 2 o 4 bits. La variante para teléfono mantiene el codificador en fp16 sin cuantizar, troceado en cinco grafos porque compilar los 868 MB completos para QNN superaba los 3,3 GB en un dispositivo de 6 GB de memoria.

## Capacidades

- Lectura de líneas de escritura manual (OCR de manuscrito), objetivo principal del modelo.
- Reconocimiento de texto impreso (OCR genérico), implícito en la base GLM-OCR.
- Generación de texto condicionada a imagen (pipeline image-to-text).
- Ejecución en CPU de escritorio con ONNX Runtime.
- Ejecución en navegador con onnxruntime-web y WebGPU (variante de 4 bits).
- Ejecución en Android con QNN mediante la variante fp16 troceada.
- Tokenizador byte-level BPE original (59246 tokens ordinarios en `vocab.txt`).
- No se documentan en la información disponible capacidades de tool calling, agentes, modo thinking, audio ni visión general más allá del OCR.

## Casos de uso

- Digitalización de notas manuscritas en una app de toma de notas: es el uso real del autor (su app Notation); el modelo lee líneas de escritura manual en local, sin enviar imágenes a la nube.
- OCR en el navegador: con `vision-web.onnx` y WebGPU se puede procesar una imagen en Chromium sin backend; medido en 3,1 s por línea de 10 × 100 parches en una Radeon 780M integrada.
- Procesamiento por lotes en servidor CPU: con `vision.onnx` (8 bits) y `text.onnx` (4 bits) se obtiene 1,8 s por línea con 8 hilos en un Ryzen, adecuado para pipelines de digitalización sin GPU.
- OCR en Android con aceleración QNN: la variante troceada permite ejecutar el codificador en teléfonos de 6 GB de RAM cargando cada parte por separado.
- Extracción de texto de formularios y documentos escaneados con escritura manual, integrándolo en flujos de archivo y gestión documental.
- Prototipado e investigación en VLM de borde: los scripts de exportación y cuantización incluidos sirven de referencia para convertir otros modelos pequeños a ONNX.
- Aplicaciones de accesibilidad que transcriban notas escritas a mano en tiempo casi real en hardware de consumo.

## Benchmarks y rendimiento

El autor publica tasas de error de carácter (CER) sobre 68 líneas de su propia escritura (alemán e inglés, puntuación estricta, codificador visual variado y modelo de lenguaje a plena precisión):

| Configuracion | CER |
|---|---|
| `vision-web.onnx` (4 bits, bloque 32) + LM fp | 13,3 % |
| Codificador 8 bits mismo bloque + LM fp | 11,5 % |
| `vision.onnx` (8 bits) + `text.onnx` (4 bits), pareja recomendada | 10,9 % |

Tiempos de una pasada visual sobre una línea de 10 × 100 parches (Ryzen con Radeon 780M):

| Ejecucion | Tiempo |
|---|---|
| `vision.onnx`, ONNX Runtime Python CPU, 8 hilos | 1,8 s |
| `vision-web.onnx`, ONNX Runtime Python CPU, 8 hilos | 1,5 s |
| `vision-web.onnx`, onnxruntime-web 1.30, WebGPU (Chromium, Radeon 780M) | 3,1 s |
| `vision.onnx`, onnxruntime-web, wasm, 1 hilo | 36,5 s |

La salida de WebGPU coincide con la de CPU con una diferencia de aproximadamente 1e-3. No hay resultados de MMLU, HumanEval ni GSM8K, que no aplican a este modelo.

## Requisitos de hardware

- VRAM/RAM para inferencia: el conjunto recomendado (`vision.onnx` 430 MB + `text.onnx` 297 MB + `embeddings.bin` 88 MB) ronda 815 MB de pesos, más activaciones fp32; cabe en equipos con 2-4 GB de RAM libre.
- Variante navegador: `vision-web.onnx` 261 MB + `text.onnx` 297 MB + `embeddings.bin` 88 MB, unos 646 MB de pesos.
- Variante Android: cinco partes fp16 que suman 870 MB, pensada para dispositivos con 6 GB de RAM; compilar todo el codificador de una vez superó 3,3 GB y fue abortado por Android.
- GPU: no requiere GPU dedicada; probado en CPU de escritorio y en GPU integrada Radeon 780M vía WebGPU. No hay datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo, pero el autor no documenta pruebas en ellas; el cuello de botella es el codificador visual.
- Despliegue: ONNX Runtime (Python), onnxruntime-web 1.30 con WebGPU o wasm, plugin Flutter de ONNX Runtime 1.28, QNN en Android. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 1,5-1,8 s por línea de 10 × 100 parches en CPU de 8 hilos; 3,1 s en WebGPU integrada; 36,5 s en wasm a un hilo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/despliegue | Licencia | Notas |
|---|---|---|---|---|---|
| nfa04/glm-ocr-onnx | 0,9B | no disponible | ONNX cuantizado (8/4 bits) | MIT | Conversion del siguiente, sin entrenamiento |
| zai-org/GLM-OCR | 0,9B | no disponible | PyTorch | MIT | Modelo original, base de esta conversion |
| Otros OCR/VLM pequenos | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- No es un modelo nuevo: cualquier limitación del GLM-OCR original se hereda; consultar su model card.
- La cuantización introduce diferencias de salida frente al original; el CER sube del 10,9 % al 13,3 % al usar el codificador de 4 bits.
- El CER de referencia se midió sobre 68 líneas de la escritura del propio autor, en alemán e inglés; no es una evaluación representativa de otros idiomas ni de otros estilos de letra.
- El autor no probó el modelo en teléfonos; la variante QNN está sin validar en dispositivo real.
- La variante de 4 bits para WebGPU no se evaluó emparejada con `text.onnx`; su precisión como pareja es desconocida.
- No hay datos de sesgos, alucinación ni rendimiento multilingüe en la información disponible.
- La licencia MIT permite uso comercial, pero las preguntas sobre la conversión corresponden al autor de la conversión, no a zai-org.
- El repositorio tiene 0 descargas y 0 likes; es un artefacto reciente sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nfa04/glm-ocr-onnx
- Modelo base: https://huggingface.co/zai-org/GLM-OCR
- Código del modelo original: https://github.com/zai-org/GLM-OCR
