# ram4dev/argenhex-cleanup-es

## Resumen

ArgenHex Cleanup ES es un modelo de etiquetado de tokens (token classification) desarrollado por ram4dev para limpiar transcripciones de dictado en español rioplatense. Clasifica cada token en una de cuatro categorías —`KEEP`, `FILLER`, `RESTART` o `CUE`— y un postproceso en Rust integrado en la aplicación ArgenHex convierte esas etiquetas en texto limpio: elimina muletillas, repeticiones y autocorrecciones, y aplica reglas de seguridad para no descartar contenido relevante.

El modelo se construye sobre `jhu-clsp/mmBERT-small` (arquitectura ModernBERT para token classification) y ha sido recortado de 256.000 a 65.536 tokens de vocabulario, lo que reduce los parámetros de 140,6 M a 67,5 M. Se distribuye en tres formatos: PyTorch fp32 (safetensors), Core ML int8 para macOS y ONNX int8 para Windows y Linux, con un tamaño de paquete de alrededor de 60-65 MB comprimido.

Su relevancia radica en que resuelve un problema práctico y acotado —la limpieza de dictado en un dialecto concreto— con un modelo pequeño, desplegable en local y con licencia MIT, ideal para aplicaciones de escritorio que necesitan procesamiento offline sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBertForTokenClassification (transformer encoder, 4 clases de salida) |
| Parametros totales | 67.504.900 (67,5 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (`max_seq_len`); ventana deslizante efectiva de 64 tokens en las exportaciones |
| Tipos de cuantizacion | fp32 (PyTorch), int8 por canal (Core ML, cuantizacion lineal asimetrica), int8 dinamica (ONNX Runtime, simetrica por canal) |
| Idiomas soportados | Español (orientado a rioplatense y habla tecnica con spanglish) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch fp32), Core ML (`.mlpackage` en zip), ONNX (opset 17, int8 en zip) |

## Arquitectura y entrenamiento

El modelo parte de `jhu-clsp/mmBERT-small`, un encoder ModernBERT preentrenado multilingue, y se ajusta para token classification con cuatro etiquetas. La innovacion principal de esta version es el recorte de vocabulario: de los 256.000 tokens originales se conservan 65.536 (25,6 %), seleccionados por frecuencia de uso sobre el corpus de entrenamiento (49.740 filas), el corpus de español general CORLEC y un diccionario de palabras inglesas sueltas. Se mantienen los tokens especiales, los 255 tokens de byte y el cierre de merges BPE, de modo que las palabras cubiertas se tokenizan igual que en el modelo original; las palabras que usan tokens descartados se parten en subtokens mas cortos. Este recorte reduce los parametros de 140,6 M a 67,5 M y el paquete Core ML float32 de 502 MB a unos 65 MB en int8.

No se detallan en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. El dataset asociado es `ram4dev/argenhex-cleanup-es-dataset`, con 49.740 filas de entrenamiento y 90 casos de prueba frescos para evaluacion. La cuantizacion se aplica por canal: en Core ML con `linear_quantize_weights` en modo `linear` (asimetrica), y en ONNX con cuantizacion dinamica de ONNX Runtime (simetrica), que el runtime de ArgenHex pliega a `MatMul` en f32 al cargar (solo pesos en int8, activaciones en f32).

## Capacidades

- Etiquetado de tokens en cuatro clases (`KEEP`, `FILLER`, `RESTART`, `CUE`) para limpieza de dictado.
- Eliminacion de muletillas, repeticiones y autocorrecciones mediante postproceso en Rust.
- Aplicacion de reglas de seguridad para no descartar contenido relevante.
- Procesamiento de español rioplatense y habla tecnica con spanglish.
- Ejecucion local en macOS (Core ML), Windows y Linux (ONNX con motor tract).
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni agentes; es un modelo exclusivamente discriminativo de etiquetado.
- Capacidad multilingue limitada al español; no se documentan otros idiomas.

## Casos de uso

- Limpieza de dictado por voz en aplicaciones de escritorio: el modelo clasifica cada token de la transcripcion y el postproceso en Rust elimina muletillas y repeticiones, produciendo texto limpio sin depender de la nube. Es adecuado por su tamano reducido (67,5 M de parametros) y su despliegue local en int8 (unos 68 MB).
- Asistentes de escritura offline en macOS: el paquete Core ML int8 (65,1 MB comprimido) se integra en la aplicacion ArgenHex y procesa dictado en local con ventana deslizante de 64 tokens, sin conexion a internet.
- Procesamiento de transcripciones en Windows y Linux: el paquete ONNX int8 (60,7 MB comprimido) se ejecuta con el motor tract en Rust, permitiendo limpieza de dictado multiplataforma con pesos int8 y activaciones f32.
- Normalizacion de notas de voz en espanol rioplatense: el modelo reconoce muletillas y autocorrecciones propias del habla rioplatense y habla tecnica con spanglish, mejorando la legibilidad de transcripciones tecnicas.
- Integracion en pipelines de accesibilidad: convierte dictado con ruido verbal en texto limpio para usuarios con dificultades motoras, con latencia baja gracias a la ventana deslizante de 64 tokens.
- Evaluacion y desarrollo de postprocesadores: el modelo sirve como base para experimentar con reglas de limpieza en Rust, ya que expone etiquetas por token y un evaluador nativo (`hex dev cleanup-eval`) con 90 casos de prueba.

## Benchmarks y rendimiento

Los datos disponibles provienen de la evaluacion con el evaluador nativo de ArgenHex sobre los 90 casos de prueba frescos del dataset `ram4dev/argenhex-cleanup-es-dataset`, comparados con la salida de referencia del modelo original v4 (90/90):

| Modelo | Textos exactos contra la referencia v4 | Notas |
|---|---:|---|
| Original v4, Core ML float32, 256.000 tokens | 90/90 | 502 MB, solo macOS |
| Recortado 65.536 tokens, PyTorch fp32 | 86/90 | 4 diferencias: palabras tecnicas raras (`sprite`, `atlas`, `libopus`, `YAML`) y su contexto |
| Recortado 65.536 tokens, Core ML int8 | 85/90 | suma borrar una "la" en un caso borde |
| Recortado 65.536 tokens, ONNX int8 | 84/90 | suma perder un punto en un caso borde |

En una muestra de 1.000 filas de validacion, el `DELETE_BINARY F1` del modelo recortado en fp32 es 0,9879, identico al del modelo original (0,9879). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 270 MB en fp32 (modelo + tokenizer); unos 68 MB en int8 con tokenizer.
- GPU recomendadas: no se especifican; al ser un modelo de 67,5 M de parametros, cabe en cualquier GPU consumer y tambien en CPU.
- Cabe en GPU consumer: si, en cualquier GPU consumer (RTX 4090, RTX 3060, etc.) e incluso en CPU.
- Opciones de despliegue: Core ML en macOS, ONNX Runtime con motor tract en Rust para Windows y Linux, y PyTorch con `transformers` (`AutoModelForTokenClassification`).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; la ventana deslizante de 64 tokens en las exportaciones sugiere procesamiento por fragmentos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ArgenHex Cleanup ES (recortado, 65.536 tokens) | 67,5 M | 512 tokens (ventana 64 en exportaciones) | 84-86/90 en evaluacion nativa; DELETE_BINARY F1 0,9879 | MIT | Hugging Face, Core ML, ONNX |
| ArgenHex Cleanup ES v4 (original, 256.000 tokens) | 140,6 M | 512 tokens | 90/90 en evaluacion nativa; DELETE_BINARY F1 0,9879 | MIT | Solo Core ML float32 (502 MB, macOS) |
| jhu-clsp/mmBERT-small (base) | 140,6 M | 512 tokens (ModernBERT) | No disponible para esta tarea | MIT | Hugging Face |

No se dispone de datos de otros modelos comparables de limpieza de dictado en espanol rioplatense en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: al ser un modelo de token classification (no generativo), no alucina texto; sin embargo, puede clasificar erroneamente tokens y eliminar contenido relevante, por lo que las reglas de seguridad del postproceso son criticas.
- Limitaciones de contexto o idioma: contexto maximo de 512 tokens y ventana deslizante efectiva de 64 tokens en las exportaciones; orientado exclusivamente a espanol rioplatense y habla tecnica con spanglish.
- Restricciones de licencia: licencia MIT, permite uso comercial sin restricciones significativas.
- Caveats para produccion: el recorte de vocabulario provoca diferencias en palabras tecnicas raras (`sprite`, `atlas`, `libopus`, `YAML`); la cuantizacion int8 introduce pequenas perdidas (85/90 en Core ML, 84/90 en ONNX frente a 86/90 en fp32); el paquete Core ML solo funciona en macOS y el ONNX en Windows/Linux con el motor tract de ArgenHex.

## Enlaces

- Hugging Face: https://huggingface.co/ram4dev/argenhex-cleanup-es
- Dataset: https://huggingface.co/datasets/ram4dev/argenhex-cleanup-es-dataset
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Repositorio ArgenHex: https://github.com/ram4-dev/ArgenHex
