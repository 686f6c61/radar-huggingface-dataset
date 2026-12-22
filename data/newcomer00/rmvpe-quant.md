# NewComer00/rmvpe-quant

## Resumen

RMVPE Quantized ONNX Variants es un conjunto de versiones cuantizadas y compactadas del modelo RMVPE (Robust Model for Vocal Pitch Estimation in Polyphonic Music), orientadas a la estimación de pitch fundamental (F0) en audio musical y voz. Lo publica el usuario NewComer00 como derivado del modelo base de lj1995/VoiceConversionWebUI, y su proposito principal es llevar la inferencia de RMVPE a entornos con recursos limitados, incluyendo navegador mediante ONNX Runtime Web y WASM, o CPU sin GPU.

Frente al RMVPE original en FP32 (361,69 MB), estas variantes reducen el tamano hasta 2,34 MB mediante cuantizacion INT1/INT2/INT4/INT8 y, en algunos casos, poda estructural de bloques residuales con poca contribucion. La interfaz de entrada y salida se mantiene identica a la del `rmvpe.onnx` original: caracteristicas log-mel de entrada y salida de 360 clases por frame, con decodificacion estandar de cents.

Es relevante ahora porque permite ejecutar estimacion de pitch en tiempo casi real dentro del navegador o en hardware modesto, algo util para aplicaciones de conversion de voz, afinacion, transcripcion melodica y analisis musical que antes requerían el modelo completo en servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional/recurrente tipo RMVPE (U-Net con GRU), exportada a ONNX; variantes con poda estructural en algunos bloques |
| Parametros totales | No disponible de forma explicita; el bloque `/unet/intermediate` representa el 82,4 % de los parametros y `encoder.layers.4` + `decoder.layers.0` el 94,6 % en las variantes podadas |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada variable `T_pad`, multiplo de 32 frames) |
| Tipos de cuantizacion | INT1, INT2, INT4, INT8 (QDQ estatico QUInt8/QInt8), GRU en FP32, INT8 o INT4 segun variante |
| Idiomas soportados | zh, en (segun metadatos; la tarea es de audio, no de texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 21 para variantes cuantizadas) |

Variantes publicadas y tamano:

| Tag | Archivo | Tamano | Esquema |
|---|---|---:|---|
| orig | upstream `rmvpe.onnx` | 361,69 MB | FP32 de referencia |
| pureq18 | models/rmvpe-q18-pure.onnx | 18,65 MB | Cuantizacion pura sin poda |
| int8qdq | models/rmvpe-int8-qdq-bypass.onnx | 19,36 MB | INT8 QDQ estatico + bypass intermedio |
| w4bigg8 | models/rmvpe-w4-w8-gru8.onnx | 9,01 MB | INT4/INT8 + bypass intermedio |
| mixg8 | models/rmvpe-w2-w4-w8-gru8.onnx | 6,30 MB | INT2/INT4/INT8 + bypass intermedio |
| selg4 | models/ultra/rmvpe-pruned3-w4-w8-gru4.onnx | 2,92 MB | Poda triple + INT4/INT8 + GRU INT4 |
| nanog2 | models/experimental/rmvpe-nano-g2.onnx | 2,34 MB | Poda triple + INT4 + GRU 2 bits (experimental) |

## Arquitectura y entrenamiento

El modelo base RMVPE es una red disenada para estimar F0 en musica polifonica y voz, con una arquitectura de tipo U-Net que combina bloques convolucionales, un bloque intermedio y capas recurrentes GRU. La entrada son caracteristicas log-mel de forma `[1, 128, T_pad]` y la salida es `[1, T_pad, 360]`, que se decodifica con el metodo estandar de promedio local en cents y un umbral de confianza/voicing de 0,03.

Las variantes de este repositorio no se han reentrenado: son derivadas del modelo base `lj1995/VoiceConversionWebUI`. Las variantes `pureq18`, `int8qdq`, `w4bigg8` y `mixg8` aplican cuantizacion (y en las tres ultimas un bypass del bloque intermedio, que concentra el 82,4 % de los parametros). Las variantes `selg4` y `nanog2` anaden poda de `encoder.layers.4` y `decoder.layers.0`, lo que elimina el 94,6 % de los parametros, y sustituyen esos bloques por tensores cero. El autor advierte explicitamente que estas ultimas son arquitecturas modificadas, no reemplazos bit a bit del original, y que `nanog2` es experimental y no recomendado para produccion. Todas las variantes cuantizadas usan opset 21, con `DequantizeLinear` nativo para INT4 y grafos personalizados con `BitShift`/`BitwiseAnd` para desempaquetar bits.

## Capacidades

- Estimacion de pitch fundamental (F0) en audio vocal y musical.
- Deteccion de voz/no voz mediante umbral de confianza (0,03 por defecto).
- Salida en 360 clases por frame, decodificable a cents y Hz.
- Inferencia en navegador mediante ONNX Runtime Web / WASM.
- Inferencia en CPU sin necesidad de GPU.
- Compatible con pipelines de conversion de voz y afinacion.
- Interfaz de entrada/salida identica al RMVPE original, lo que facilita sustituir el modelo en codigo existente.
- No soporta tool calling, agentes ni generacion de texto; es un modelo de clasificacion de audio.

## Casos de uso

- Conversion de voz en el navegador: el modelo puede ejecutarse con ONNX Runtime Web y WASM para extraer F0 del audio del usuario en tiempo casi real, sin enviar audio a servidor, usando la variante `w4bigg8` (9,01 MB) como equilibrio entre precision y tamano.
- Afinacion de voz en aplicaciones de edicion musical: la salida de 360 clases por frame permite reconstruir la curva de pitch y corregir desviaciones de cents en grabaciones vocales.
- Transcripcion melodica ligera: en un pipeline de analisis musical en cliente, el modelo extrae F0 para alimentar un transcriptor de notas sin requerir GPU.
- Deteccion de voz/no voz en grabaciones: el umbral de confianza de 0,03 permite segmentar y filtrar frames no vocalizados en audio polifonico.
- Prototipado de modelos de conversion de voz: las variantes compactas permiten iterar en local y en entornos sin GPU antes de pasar al modelo FP32 completo.
- Integracion en extensiones o aplicaciones web: el tamano de 2,92 MB de `selg4` permite empaquetar el modelo en un bundle web para demos o herramientas educativas.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio incluye scripts reproducibles de benchmark sobre un subconjunto de MIR-1K, util para estudiar el impacto de INT1/INT2/INT4/INT8 en una tarea de audio.

## Benchmarks y rendimiento

El autor publica resultados sobre MIR-1K-mini-8 (8 clips, 47,9 s, 8 cantantes), con dos protocolos: Vocal (canal derecho aislado) y Mix (mezcla 0 dB de acompanamiento y voz). Metricas: RPA y RCA (precision con error <= 50 cents, con y sin plegado de octava), OA (precision global), VR (recall de voz), VFA (falsas alarmas de voz), GPE (error grave) y FPE (error medio en cents).

| Modelo | Tamano (MB) | Vocal RPA | Vocal RCA | Vocal OA | Vocal VR | Vocal VFA | Vocal GPE | Vocal FPE (c) | Mix RPA | Mix RCA | Mix OA | Mix GPE | Mix FPE (c) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| orig | 361,69 | 0,9569 | 0,9569 | 0,9228 | 0,9994 | 0,1408 | 0,0425 | 10,12 | 0,9189 | 0,9227 | 0,7437 | 0,0792 | 10,79 |
| pureq18 | 18,65 | 0,9569 | 0,9569 | 0,9237 | 0,9994 | 0,1384 | 0,0425 | 10,21 | 0,9202 | 0,9240 | 0,7429 | 0,0779 | 10,81 |
| int8qdq | 19,36 | 0,9575 | 0,9575 | 0,9249 | 0,9994 | 0,1360 | 0,0418 | 10,34 | 0,9214 | 0,9260 | 0,7395 | 0,0766 | 10,93 |
| w4bigg8 | 9,01 | 0,9569 | 0,9569 | 0,9228 | 0,9994 | 0,1408 | 0,0425 | 10,21 | 0,9189 | 0,9234 | 0,7399 | 0,0792 | 10,85 |
| mixg8 | 6,30 | 0,9575 | 0,9575 | 0,9232 | 0,9994 | 0,1408 | 0,0418 | 10,25 | no disponible | no disponible | no disponible | no disponible | no disponible |

Los datos de `selg4` y `nanog2` no aparecen en la informacion disponible. En las variantes con datos, la degradacion respecto al original es minima en el protocolo Vocal (diferencias de decimas de punto en RPA y OA, y de decimas de cent en FPE) y algo mayor en el protocolo Mix, donde la precision global cae de 0,7437 a 0,7395-0,7429.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por tamano de archivo, las variantes de 2-20 MB caben holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: no requiere GPU; funciona en CPU. En GPU, cualquier modelo consumer (por ejemplo RTX 3060 o superior) es mas que suficiente.
- Cabe en GPU consumer: si, en todas las variantes, incluidas las de 18-19 MB.
- Opciones de despliegue: ONNX Runtime (CPU y Web/WASM), ONNX Runtime Web, y cualquier runtime compatible con ONNX opset 21 (incluido el soporte de `DequantizeLinear` INT4).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RMVPE original (FP32) | 361,69 MB | No aplica | Vocal RPA 0,9569; Mix OA 0,7437 | MIT (modelo base) | Hugging Face (lj1995/VoiceConversionWebUI) |
| pureq18 | 18,65 MB | No aplica | Vocal RPA 0,9569; Mix OA 0,7429 | MIT | Hugging Face (NewComer00/rmvpe-quant) |
| w4bigg8 | 9,01 MB | No aplica | Vocal RPA 0,9569; Mix OA 0,7399 | MIT | Hugging Face (NewComer00/rmvpe-quant) |
| selg4 | 2,92 MB | No aplica | No disponible | MIT | Hugging Face (NewComer00/rmvpe-quant) |

No se dispone de datos de otros estimadores de F0 (por ejemplo CREPE o pYIN) en la informacion proporcionada, por lo que la comparativa se limita a las variantes del propio RMVPE.

## Limitaciones y advertencias

- Las variantes `selg4` y `nanog2` son arquitecturas modificadas con poda estructural (94,6 % de parametros eliminados); no son reemplazos bit a bit del original y pueden degradarse en casos fuera de la distribucion de validacion.
- `nanog2` es experimental y el autor no lo recomienda para produccion.
- El benchmark se ha realizado sobre un subconjunto pequeno (8 clips, 47,9 s); los resultados pueden no generalizar a otros generos, idiomas o condiciones de grabacion.
- El umbral de voicing de 0,03 es un valor por defecto; ajustarlo puede cambiar el equilibrio entre recall y falsas alarmas.
- La salida es una distribucion de 360 clases por frame; el consumidor debe aplicar correctamente la decodificacion de cents y el recorte de `T * 360` valores.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base `lj1995/VoiceConversionWebUI` por si hubiera restricciones adicionales.
- No es un modelo de texto ni de generacion; no debe usarse para tareas de lenguaje, tool calling o agentes.
- Riesgo de alucinacion no aplica en el sentido habitual, pero si existe riesgo de estimaciones de pitch erroneas en audio polifonico denso o con ruido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NewComer00/rmvpe-quant
- Modelo base: https://huggingface.co/lj1995/VoiceConversionWebUI
- Paper de referencia (arXiv 2306.15412): https://arxiv.org/abs/2306.15412
- Repositorio de scripts de benchmark: incluido en el propio repositorio (`benchmarks/scripts/fetch_mir1k_mini.py` y `benchmarks/manifests/mir1k_mini_8.json`)
