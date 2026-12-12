# Younicorn/moonshine-base-zh-ONNX

## Resumen

Moonshine-base-zh-ONNX es una distribucion en formato ONNX del modelo de reconocimiento automatico del habla (ASR) UsefulSensors/moonshine-base-zh, especializado en chino mandarin. Lo publica el usuario Younicorn y su aportacion principal no es un modelo nuevo, sino un paquete de grafos ONNX ya convertidos y cuantizados en multiples precisiones, de modo que cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlos directamente sin pasar por el proceso de exportacion.

El modelo base pertenece a la familia Moonshine de Useful Sensors, disenada para transcripcion de audio con una arquitectura encoder-decoder de tipo transformer y una orientacion clara a eficiencia en dispositivos de borde. La variante "base-zh" adapta esa familia al chino, y este repositorio anade el empaquetado ONNX con pesos externos (`*.onnx_data`) y diez variantes de precision que van desde fp16 (284 MB) hasta int16 para NPU (115 MB).

La relevancia practica del repositorio esta en la matriz de precisiones: incluye cuantizaciones propias del autor etiquetadas como "Youni Dynamic" (yd-q4mf16, yd-q4sf16, yd-q4xf16, yd-q8mf16, yd-q8xf16) con medias de 4,5 a 9,0 bits y fidelidad declarada frente a float32 de entre 0,967 y 1,000, medida como similitud coseno sobre entradas reales. El repositorio ocupa 2,0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (familia Moonshine, modelo base moonshine-base-zh) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, int16 (A16W8), q4, q4f16, q8f16, yd-q4mf16, yd-q4sf16, yd-q4xf16, yd-q8mf16, yd-q8xf16 |
| Idiomas soportados | chino mandarin (variante zh del modelo base) |
| Licencia | other (base-model-licence, heredada de UsefulSensors/moonshine-base-zh) |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Moonshine: un encoder que procesa el audio de entrada y un decoder autorregresivo que genera la transcripcion, dentro del paradigma transformer encoder-decoder habitual en ASR. La familia Moonshine esta optimizada para inferencia de baja latencia en hardware modesto, lo que explica que el paquete ONNX incluya variantes para CPU, GPU, WebGPU, wasm y NPU.

Este repositorio no entrena ni ajusta el modelo: solo publica los grafos ONNX derivados de UsefulSensors/moonshine-base-zh. Los grafos float32 de referencia no se publican; el resto de precisiones se construyen a partir de ellos. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. Las cuantizaciones "Youni Dynamic" aplican precisiones medias entre 4,5 y 9,0 bits con computo en float16, y el autor indica que las variantes que perdian calidad se eliminaron en lugar de listarse.

## Capacidades

- Reconocimiento automatico del habla en chino mandarin: transcripcion de audio a texto.
- Inferencia multiplataforma via ONNX Runtime: Python, C++, C#, transformers.js.
- Ejecucion en GPU, CPU, WebGPU, wasm y NPU segun la precision elegida.
- Variantes de muy bajo peso (desde 115 MB en int16) aptas para entornos con memoria limitada.
- Fidelidad controlada frente a float32, con similitud coseno declarada por variante.
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla del propio ASR.

## Casos de uso

- Transcripcion de reuniones en chino: el modelo convierte audio de voz en texto para actas y resumenes posteriores, con la variante q8f16 o yd-q8mf16 si se busca maxima fidelidad en GPU.
- Subtitulado de video en mandarin: integrado en un pipeline que extrae audio con ffmpeg y llama al grafo ONNX, permite generar subtitulos sin depender de servicios en la nube.
- Dictado en aplicaciones de escritorio: la variante q4f16 (160 MB) o yd-q4mf16 (169 MB) cabe en equipos de gama media y permite dictado local con baja huella de memoria.
- Asistentes de voz en el navegador: la compatibilidad con WebGPU y wasm de las variantes q4f16, q8f16 y yd-* permite ejecutar la transcripcion en el cliente sin backend.
- Procesamiento por lotes de archivos de audio: el uso de ONNX Runtime en C++ o Python facilita transcripciones masivas de archivos historicos en servidores sin GPU dedicada.
- Despliegue en dispositivos de borde con NPU: la variante int16 (115 MB, A16W8) esta pensada para aceleradores de inferencia en hardware empotrado.
- Preprocesado de voz para pipelines de analitica: transcripcion previa a indexacion o busqueda sobre grabaciones de call center en chino.

## Benchmarks y rendimiento

La model card no publica resultados de WER ni de otros benchmarks de calidad ASR. Solo aporta la fidelidad frente a float32 medida como similitud coseno sobre entradas reales:

| Precision | Tamano | Fidelidad a float32 |
|---|---|---|
| fp16 | 284 MB | 1.000 |
| int16 | 115 MB | 1.000 |
| q4 | 258 MB | 0.967 |
| q4f16 | 160 MB | 0.979 |
| q8f16 | 222 MB | 1.000 |
| yd-q4mf16 | 169 MB | 0.988 |
| yd-q4sf16 | 162 MB | 0.986 |
| yd-q4xf16 | 178 MB | 0.991 |
| yd-q8mf16 | 230 MB | 1.000 |
| yd-q8xf16 | 239 MB | 1.000 |

Las columnas de velocidad y VRAM aparecen vacias en la model card: el autor indica que solo se rellenan cuando se miden en las condiciones propias de cada precision, y no aporta cifras para estas variantes. Las mediciones de referencia se hicieron sobre una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; los tamanos de grafo van de 115 MB (int16) a 284 MB (fp16), por lo que la huella de pesos es reducida y el consumo dominante sera el de activaciones y buffers del runtime.
- GPU recomendadas: cualquier GPU con soporte CUDA para las variantes de GPU; las mediciones del autor se hicieron en una RTX 4070 Ti. Para WebGPU, GPU integradas o dedicadas con soporte de navegador.
- Cabe en GPU de consumo: si, dado el tamano de los grafos (maximo 284 MB en fp16), es viable en practicamente cualquier GPU de consumo reciente e incluso en iGPU con WebGPU.
- Opciones de despliegue: ONNX Runtime en Python, C++, C# y transformers.js; variantes wasm para navegador; int16 para NPU.
- Latencia y throughput: no disponibles; la model card no aporta cifras medidas para este repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| moonshine-base-zh-ONNX (este) | no disponible | no disponible | chino | other (base-model-licence) | ONNX |
| UsefulSensors/moonshine-base-zh | no disponible | no disponible | chino | other (base-model-licence) | safetensors (formato original) |
| Whisper (variantes zh) | no disponible en esta ficha | no disponible | multilingue | no disponible en esta ficha | no disponible en esta ficha |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada, por lo que no es posible establecer una comparacion de rendimiento rigurosa.

## Limitaciones y advertencias

- Solo soporta chino mandarin; no se declaran otros idiomas.
- No se publican cifras de WER ni evaluaciones de calidad ASR, solo fidelidad frente a float32.
- Las variantes q4 (0.967) y q4f16 (0.979) pierden calidad respecto a float32; para produccion conviene validar la precision elegida con datos propios.
- La licencia es "other" con nombre base-model-licence y enlace al modelo base; es imprescindible revisar los terminos de UsefulSensors/moonshine-base-zh antes de un uso comercial.
- Los grafos float32 de referencia no se publican, lo que dificulta reproducir las mediciones de fidelidad.
- El repositorio no registra descargas ni likes, por lo que no hay evidencia de uso en produccion.
- No se documentan sesgos del modelo base ni riesgos de alucinacion especificos; en ASR el riesgo tipico es la transcripcion erronea de nombres propios, numeros y terminos tecnicos.
- La fecha de creacion del repositorio (2026-12-12) es posterior a la fecha habitual de consulta; conviene verificar la vigencia de los artefactos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/moonshine-base-zh-ONNX
- Modelo base: https://huggingface.co/UsefulSensors/moonshine-base-zh
- Licencia del modelo base: https://huggingface.co/UsefulSensors/moonshine-base-zh (seccion de licencia)
