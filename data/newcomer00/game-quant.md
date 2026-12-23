# NewComer00/GAME-quant

## Resumen

GAME-quant es un conjunto de variantes cuantizadas de los modelos ONNX de GAME (Generative Adaptive MIDI Extractor) v1.0.3 en su version "small", publicadas por el usuario NewComer00 a partir del modelo base bdsqlsz/GAME-1.0-small-ONNX. GAME es un sistema de transcripcion musical automatica (AMT) que extrae fronteras de notas y alturas continuas a partir de canto o voz hablada, y este repositorio redistribuye tres modelos (`encoder.onnx`, `segmenter.onnx` y `estimator.onnx`) en versiones cuantizadas para inferencia en CPU y en navegador mediante ONNX Runtime Web / WASM.

La relevancia de esta ficha radica en que las variantes mantienen exactamente las mismas interfaces de entrada y salida que los modelos originales, por lo que son sustituciones directas sin poda de arquitectura ni reentrenamiento. La variante recomendada (`int8_dq`) reduce el tamano de 50,82 MB a 14,85 MB (un 70,8 % menos), y la variante experimental de 4 bits (`q4a_b32`) llega a 10,92 MB (78,5 % menos). El repositorio ocupa 0,1 GB y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de tres modelos ONNX (encoder, segmenter, estimator) con bucle D3PM; embedding_dim 128 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de audio a 44,1 kHz mono, timestep de 0,01 s) |
| Tipos de cuantizacion | INT8 por canal simetrico con DequantizeLinear (MatMul axis=1, Conv axis=0); INT8 solo en pesos FFN; 4 bits asimetrico MatMulNBits con block_size=32 (experimental) |
| Idiomas soportados | zh, en (config: en:1, ja:2, yue:3, zh:4; usar zh / language_id=4 para mandarin) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 20, ai.onnx); la variante de 4 bits usa ademas com.microsoft::MatMulNBits (opset 1) |

## Arquitectura y entrenamiento

El modelo base GAME (Generative Adaptive MIDI Extractor) procesa audio a 44,1 kHz mono con un timestep de 0,01 s y un embedding de dimension 128. La inferencia tipica emplea 8 pasos D3PM con `t = step / 8`, `threshold = 0.2`, `radius = 2` y `language = 4` para mandarin. El pipeline se compone de tres etapas: un encoder que convierte la forma de onda en caracteristicas `x_seg` y `x_est`; un segmenter que predice fronteras de nota a partir de `x_seg`, el idioma y fronteras conocidas; y un estimator que calcula presencia y puntuaciones de nota a partir de `x_est` y las fronteras.

Este repositorio no entrena modelos nuevos: aplica cuantizacion solo de pesos sobre los ONNX de GAME-1.0-small. La variante `int8_dq` cuantiza pesos de MatMul y Conv a INT8 simetrico por canal de salida, manteniendo en FP32 `input_proj`, `output_proj`, `spectrogram_projection` y `time_embedding`. La variante `int8_ffn` solo cuantiza los pesos MatMul de las capas FFN, dejando atencion, Conv, embeddings y cabezas de E/S en FP32. La variante experimental `q4a_b32` usa MatMulNBits asimetrico de 4 bits con block_size=32 para los MatMul (excepto cabezas de E/S) y Conv en INT8 por canal. El segmenter incluye un paso estocastico D3PM `RandomUniformLike`, por lo que los modelos de produccion no llevan semilla fija.

## Capacidades

- Extraccion de fronteras de notas (onset y offset) en canto y voz hablada.
- Estimacion de altura continua (pitch) en cents para notas detectadas.
- Transcripcion musical automatica (AMT) con extraccion de notas y generacion de MIDI.
- Segmentacion de silencios mediante el componente `Slicer` de GAME.
- Reajuste local de tokens perdidos (local missed-token retuning) en la aplicacion web.
- Procesamiento de audio a 44,1 kHz mono float32 sin normalizacion.
- Soporte multilingue limitado a zh y en en la configuracion, con identificadores para en, ja, yue y zh.
- Inferencia en navegador mediante ONNX Runtime Web / WASM y en CPU.
- Ejecucion con bucle D3PM de 8 pasos y parametros configurables de umbral y radio.

## Casos de uso

- Transcripcion de canto a MIDI en el navegador: la variante `int8_dq` (14,85 MB) permite ejecutar el pipeline completo en cliente con ONNX Runtime Web / WASM, sin servidor, para convertir grabaciones vocales en notas MIDI.
- Aplicacion web de practica vocal: el proyecto `vocal-project-web` usa el mismo pipeline de tres modelos, incluyendo el `Slicer` de GAME y el reajuste local de tokens, por lo que estas variantes se pueden integrar sustituyendo los tres archivos bajo `models/game/`.
- Extraccion de notas en servidores sin GPU: al estar cuantizados a INT8 y usar ONNX Runtime, los modelos se ejecutan en CPU con un coste de memoria reducido (14,85 MB frente a 50,82 MB en FP32).
- Procesamiento por lotes de archivos vocales: el encoder, segmenter y estimator aceptan lotes (`B`) y pueden procesar varias pistas a 44,1 kHz mono en un pipeline automatizado.
- Educacion musical y analisis de entonacion: el estimator devuelve puntuaciones de presencia y errores de pitch medidos en cents (MAE de 0,24 cents en la variante recomendada), util para evaluar afinacion.
- Prototipado en dispositivos con recursos limitados: la variante experimental `q4a_b32` (10,92 MB) permite probar el pipeline en entornos con poca memoria, asumiendo menor precision.
- Investigacion en cuantizacion de modelos de audio: el repositorio incluye un harness reproducible con metricas de error relativo L2, F1 de fronteras y errores de pitch para comparar esquemas de cuantizacion.

## Benchmarks y rendimiento

Los datos disponibles provienen del benchmark `game_mini_8` (8 clips, 53,90 s en total: 4 clips de MIR-1K-mini-4 y 4 clips de voz sintetica Edge TTS), evaluados a 44,1 kHz mono float32 sin normalizacion y comparados contra FP32 con semilla fija `20261223`.

| Variante | Tamano (MB) | Reduccion | x_seg relL2 | x_est relL2 | Boundary frame F1 | Boundary event F1 (30 ms) | Note match F1 (50 ms) | Pitch MAE (cents) | Pitch max (cents) | Onset max (ms) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| int8_dq (recomendada) | 14,85 | 70,8 % (3,42x) | no disponible | no disponible | no disponible | 1,0000 | no disponible | 0,24 | 4,85 | no disponible |
| int8_ffn (conservadora) | 28,01 | 44,9 % (1,81x) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | 0,34 | no disponible |
| q4a_b32 (experimental) | 10,92 | 78,5 % (4,65x) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card indica que `int8_dq` obtiene un recuento exacto de notas en 8/8 clips (117/117 notas coincidentes) y que `int8_ffn` logra coincidencia exacta de fronteras y notas en el benchmark pequeno. El resto de celdas de la tabla completa no se ha reproducido en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; los modelos pesan entre 10,92 MB y 28,01 MB, por lo que caben en memoria muy reducida.
- GPU recomendadas: no disponible; el repositorio esta orientado a CPU y ONNX Runtime Web / WASM.
- Cabe en GPU de consumo: si, dado el tamano (14,85 MB en la variante recomendada), aunque no se especifican requisitos de VRAM.
- Opciones de despliegue: ONNX Runtime (CPU), ONNX Runtime Web / WASM para navegador, y el pipeline de tres modelos con `config.json`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GAME-quant int8_dq | no disponible | no disponible | 14,85 MB; boundary event F1 1,0000 a ±30 ms; pitch MAE 0,24 cents | MIT | Hugging Face |
| GAME-1.0-small-ONNX (FP32) | no disponible | no disponible | 50,82 MB; referencia del benchmark | no disponible | Hugging Face |
| GAME-quant int8_ffn | no disponible | no disponible | 28,01 MB; pitch max 0,34 cents | MIT | Hugging Face |
| GAME-quant q4a_b32 | no disponible | no disponible | 10,92 MB; menor precision segun limitaciones | MIT | Hugging Face |

No se han identificado en la informacion proporcionada otros modelos comparables de transcripcion musical automatica con cuantizacion ONNX para navegador.

## Limitaciones y advertencias

- La variante `q4a_b32` es experimental y menos precisa que las variantes INT8, segun la propia model card.
- El segmenter contiene un paso estocastico D3PM (`RandomUniformLike`), por lo que los modelos de produccion no son deterministas sin fijar semilla.
- El benchmark se limita a 8 clips (53,90 s) y no redistribuye el audio; los resultados pueden no generalizar a otros dominios musicales.
- Los idiomas soportados en la configuracion son zh y en, con identificadores adicionales para ja y yue; no se documenta cobertura de otros idiomas.
- La entrada debe ser audio mono a 44,1 kHz float32 sin normalizacion; no se documenta soporte para otras frecuencias de muestreo.
- La variante de 4 bits requiere soporte de `com.microsoft::MatMulNBits` (opset 1), lo que puede limitar su compatibilidad con algunos runtimes.
- Licencia MIT: permite uso comercial, pero no se documentan garantias ni condiciones adicionales del modelo base.
- Riesgo de alucinacion en la extraccion de notas: no se documenta una evaluacion especifica de falsos positivos o negativos fuera del benchmark pequeno.
- No se documentan sesgos conocidos ni evaluaciones de robustez frente a ruido, reverberacion o estilos musicales distintos.

## Enlaces

- Hugging Face: https://huggingface.co/NewComer00/GAME-quant
- Modelo base: https://huggingface.co/bdsqlsz/GAME-1.0-small-ONNX
- Repositorio GAME: https://github.com/openvpi/GAME
- Aplicacion web vocal-project-web: https://github.com/NewComer00/vocal-project-web
