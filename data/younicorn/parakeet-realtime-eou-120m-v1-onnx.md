# Younicorn/parakeet-realtime-eou-120m-v1-ONNX

## Resumen

Repositorio de grafos ONNX del modelo de reconocimiento de voz en tiempo real `nvidia/parakeet_realtime_eou_120m-v1`, publicado por el usuario Younicorn. Se trata de una conversión a formato ONNX con pesos en `float16` y pesos externos (`*.onnx_data`), pensada para cargarse directamente desde cualquier runtime compatible con ONNX Runtime (Python, C++, C#, transformers.js). El modelo base es un sistema ASR en streaming de aproximadamente 120 millones de parámetros desarrollado por NVIDIA, con detección de fin de enunciado (end-of-utterance, EOU) integrada.

La relevancia de esta conversión es de portabilidad: permite ejecutar el modelo en GPU, CPU, WebGPU y WASM sin depender del stack original, con un peso de 241 MB por programa cargado y una velocidad medida de 4,6 veces tiempo real en GPU. El repositorio ocupa 1,2 GB en total e incluye todos los grafos de precisión en un único lugar (`onnx/{componente}_{precision}.onnx`).

No se dispone de información sobre el pipeline declarado en Hugging Face, los idiomas soportados ni el número exacto de tokens de contexto, ya que el modelo es de audio y no de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR en streaming; arquitectura del modelo base no detallada en la información proporcionada) |
| Parametros totales | aproximadamente 120 millones (según el nombre del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float16 (`fp16`); el float32 de referencia no se publica |
| Idiomas soportados | no disponibles |
| Licencia | other (`base-model-licence`, heredada de `nvidia/parakeet_realtime_eou_120m-v1`) |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |
| Pipeline | no disponible |
| Libreria | onnx |
| Tamano del repo | 1,2 GB |
| Descargas | 47 |
| Likes | 0 |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna del modelo base. Se sabe que `nvidia/parakeet_realtime_eou_120m-v1` es un modelo de reconocimiento automático del habla en tiempo real con detección de fin de enunciado, de unos 120 millones de parámetros. La conversión a ONNX se realizó a partir de grafos `float32` de referencia (no publicados) y se conservó únicamente la variante `fp16`, descartando las precisiones que perdían calidad o no aportaban ganancias.

No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo ajuste con RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas más allá de la propia detección de EOU integrada en el modelo base.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) en modo streaming y en tiempo real.
- Detección de fin de enunciado (EOU) integrada, útil para sistemas de diálogo por turnos.
- Ejecución en múltiples backends mediante ONNX Runtime: Python, C++, C#, WebGPU y WASM.
- Inferencia en GPU con CUDA y en CPU.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de salida.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Transcripción en tiempo real de reuniones y videollamadas: el modelo procesa audio en streaming a 4,6 veces tiempo real en GPU, por lo que puede alimentar subtítulos en directo con latencia baja.
- Asistentes de voz con detección de turno: la detección de EOU integrada permite cerrar el turno del usuario sin un VAD externo, simplificando la lógica de diálogo.
- Atención al cliente telefónica automatizada: la conversión ONNX permite desplegar el modelo en infraestructura heterogénea (servidores con o sin GPU) usando un único artefacto.
- Aplicaciones web en el navegador: el soporte de WebGPU y WASM habilita transcripción local en cliente mediante transformers.js, sin enviar audio a servidores.
- Sistemas embebidos y de borde: el tamaño de 241 MB en `fp16` y el consumo de memoria de 517 MB en carga ligera lo hacen viable en dispositivos con recursos limitados.
- Pipelines de accesibilidad: generación de subtítulos automáticos en aplicaciones de escritorio o móviles mediante ONNX Runtime en C++ o C#.
- Integración en servicios backend con CUDA: despliegue en servidores con GPU NVIDIA usando ONNX Runtime con CUDA para transcripción de alto rendimiento.

## Benchmarks y rendimiento

Datos medidos por el autor en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Ejecucion | Calidad (WER fleurs-en, %) | Velocidad | Memoria |
|---|---|---|---|---|---|
| `fp16` | 241 MB | GPU, CPU, WebGPU, WASM | 16,21 | 4,6 x tiempo real (GPU) | 517 MB |

La fidelidad se mide como similitud coseno frente al grafo `float32` de referencia sobre entradas reales (1 = idéntico). La memoria corresponde al proceso en carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen más. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada: 517 MB de memoria de proceso en carga ligera para `fp16` (medido en RTX 4070 Ti); lotes mayores incrementan el consumo.
- GPU recomendadas: NVIDIA RTX 4070 Ti (medida por el autor); cualquier GPU con soporte CUDA debería funcionar con ONNX Runtime.
- Cabe en GPU de consumo: sí, con 517 MB de memoria en carga ligera es viable en GPUs de gama media y baja.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, WebGPU, WASM), transformers.js.
- Latencia y throughput: 4,6 veces tiempo real en GPU (RTX 4070 Ti); no se reportan cifras para CPU.
- Tamaño por programa cargado: 241 MB (decoder fusionado o su par dividido, no ambos).

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. El modelo base `nvidia/parakeet_realtime_eou_120m-v1` sería la referencia natural, pero no se incluyen sus especificaciones ni resultados de benchmarks en el material disponible.

## Limitaciones y advertencias

- Licencia `other` (`base-model-licence`): las condiciones de uso comercial deben consultarse en la licencia del modelo base de NVIDIA; no se detallan en este repositorio.
- Solo se publica la precisión `fp16`; el grafo `float32` de referencia no está disponible, lo que limita la verificación de fidelidad por parte de terceros.
- El WER de 16,21 % en fleurs-en indica un rendimiento moderado en inglés; no hay datos de otros idiomas.
- No se documentan sesgos conocidos ni riesgos de alucinación específicos, aunque al ser un modelo ASR los errores de transcripción son el riesgo principal.
- La memoria medida (517 MB) corresponde a carga ligera; en producción con lotes mayores el consumo será superior.
- El repositorio tiene muy poca adopción (47 descargas, 0 likes) y fue creado en diciembre de 2026, por lo que no hay validación comunitaria extensa.
- No se especifican los idiomas soportados, lo que impide confirmar cobertura multilingüe.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/parakeet-realtime-eou-120m-v1-ONNX
- Modelo base: https://huggingface.co/nvidia/parakeet_realtime_eou_120m-v1
- Licencia: https://huggingface.co/nvidia/parakeet_realtime_eou_120m-v1
