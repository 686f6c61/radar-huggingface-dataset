# Younicorn/distil-medium.en-ONNX

## Resumen

`Younicorn/distil-medium.en-ONNX` es una redistribución en formato ONNX del modelo de reconocimiento automático de voz `distil-whisper/distil-medium.en`, publicado por el usuario Younicorn. El modelo original es una versión destilada de Whisper medium (solo ingles) desarrollada por el equipo Distil-Whisper de Hugging Face, disenada para transcripcion rapida con una huella de memoria mucho menor que el Whisper medium completo.

Este repositorio empaqueta los grafos ONNX en tres precisiones (`fp16`, `q4f16` y `q8`) con pesos externos, de modo que cualquier programa basado en ONNX Runtime (Python, C++, C#, transformers.js, WebGPU, WASM) puede cargarlos directamente sin conversion previa. La relevancia practica reside en que permite ejecutar transcripcion en tiempo casi real tanto en GPU de consumo como en CPU, con tamanos que van de 490 MB a 1,2 GB por programa cargado.

El repositorio tiene 32 descargas y 0 likes en el momento de la consulta, con licencia MIT heredada del modelo base. No se proporciona informacion sobre arquitectura interna, parametros ni longitud de contexto mas alla de lo que implica ser una destilacion de Whisper.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper destilado (encoder-decoder transformer) en grafos ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, q4f16 (4 bits con computo fp16), q8 (int8 dinamico) |
| Idiomas soportados | ingles unicamente (sufijo `.en` del modelo base) |
| Licencia | MIT |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

Precisiones publicadas:

| Precision | Tamano | Ejecuta en | WER fleurs-en (%) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 1.168 MB | GPU, CPU, WebGPU, WASM | 8,00 | 70,8x tiempo real (GPU) | 1.825 MB |
| q4f16 | 490 MB | GPU, CPU, WebGPU, WASM | 7,79 | 73,9x tiempo real (GPU) | 1.309 MB |
| q8 | 590 MB | CPU, WASM | 8,40 | 3,0x tiempo real | 892 MB |

## Arquitectura y entrenamiento

El modelo base `distil-whisper/distil-medium.en` es una destilacion de Whisper medium orientada a ingles, entrenada por el equipo Distil-Whisper de Hugging Face. La destilacion reduce el numero de capas del decoder respecto al Whisper medium original manteniendo el encoder, lo que acelera la inferencia y reduce el uso de memoria con una degradacion minima de WER. No se detallan en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

Este repositorio no reentrena el modelo: exporta los grafos a ONNX y genera variantes cuantizadas. Segun la model card, las variantes que perdian calidad o no aportaban ganancia se eliminaron, y los grafos en float32 (referencia a partir de la cual se construyen las demas precisiones) no se publican. Las mediciones se realizaron en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29; la fidelidad se evaluo como similitud coseno frente al grafo float32 sobre entradas reales.

## Capacidades

- Transcripcion de voz a texto en ingles (ASR).
- Ejecucion en GPU, CPU, WebGPU y WASM mediante ONNX Runtime.
- Multiples precisiones para equilibrar tamano, memoria y calidad (fp16, q4f16, q8).
- Carga directa desde Python, C++, C#, transformers.js y otros runtimes compatibles con ONNX.
- No se documentan capacidades de traduccion, identificacion de hablante, diarizacion, tool calling ni agentes.

## Casos de uso

- Transcripcion de reuniones y notas de voz en local: el modelo puede transcribir audio en tiempo casi real (hasta 73,9x tiempo real en GPU con q4f16) sin depender de servicios en la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Subtitulado de video en pipelines de edicion: la precision q8 (590 MB, 3,0x tiempo real en CPU) permite generar subtitulos en maquinas sin GPU dedicada dentro de un flujo automatizado.
- Procesamiento por lotes de llamadas o podcasts en servidores: con fp16 en GPU se obtiene el mejor equilibrio de calidad (WER 8,00%) y velocidad (70,8x tiempo real), adecuado para ingesta masiva de audio en ingles.
- Aplicaciones web en el navegador: las variantes fp16 y q4f16 indican soporte para WebGPU y WASM, lo que permite transcripcion del lado del cliente sin backend.
- Integracion en aplicaciones de escritorio multiplataforma: los grafos ONNX se cargan desde C++, C# o Python, encajando en herramientas nativas que necesitan ASR embebido.
- Prototipado rapido de asistentes de voz en ingles: el tamano reducido de q4f16 (490 MB) y su bajo consumo de memoria (1.309 MB) facilitan pruebas en portatiles con GPU de consumo.

## Benchmarks y rendimiento

| Precision | WER fleurs-en (%) | Velocidad | Memoria | Plataforma medida |
|---|---|---|---|---|
| fp16 | 8,00 | 70,8x tiempo real | 1.825 MB | RTX 4070 Ti (12 GB) |
| q4f16 | 7,79 | 73,9x tiempo real | 1.309 MB | RTX 4070 Ti (12 GB) |
| q8 | 8,40 | 3,0x tiempo real | 892 MB | CPU (i7-8700K) |

No se han publicado resultados de benchmarks adicionales (por ejemplo, MMLU, HumanEval o GSM8K, que no aplican a un modelo ASR) en la informacion disponible. Las cifras de velocidad y memoria corresponden a carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,8 GB con fp16, 1,3 GB con q4f16 y 0,9 GB con q8 (memoria del proceso a carga ligera).
- GPU recomendadas: cualquier GPU con CUDA capaz de alojar las cifras anteriores; las mediciones se hicieron en una RTX 4070 Ti (12 GB).
- Cabe en GPU de consumo: si, en tarjetas con al menos 2 GB de VRAM para fp16/q4f16; q8 esta orientado a CPU y WASM.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, WebGPU, WASM), transformers.js y cualquier runtime compatible con ONNX.
- Latencia y throughput estimados: 70,8x tiempo real (fp16, GPU), 73,9x tiempo real (q4f16, GPU) y 3,0x tiempo real (q8, CPU). No se proporcionan cifras de latencia absoluta.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/distil-medium.en-ONNX | Whisper destilado (ONNX, 3 precisiones) | Ingles | ONNX | MIT | Hugging Face |
| distil-whisper/distil-medium.en | Whisper destilado (modelo base) | Ingles | PyTorch/safetensors (no confirmado) | MIT | Hugging Face |
| Whisper medium (openai/whisper-medium) | Whisper completo | Multilingue | PyTorch/safetensors | MIT | Hugging Face |

No se dispone de datos comparativos de parametros, contexto ni WER frente a estas alternativas en la informacion proporcionada, salvo el WER de fleurs-en del propio repositorio.

## Limitaciones y advertencias

- Solo soporta ingles; no es adecuado para transcripcion multilingue.
- Es una destilacion, por lo que su calidad puede ser inferior a la de Whisper medium completo en audio dificil o con ruido.
- Riesgo de alucinacion en segmentos de silencio o audio ambiguo, comportamiento conocido en la familia Whisper.
- Los grafos float32 de referencia no se publican, lo que dificulta reproducir las mediciones de fidelidad.
- Las cifras de memoria y velocidad se midieron a carga ligera; en produccion con lotes grandes el consumo aumenta.
- El repositorio tiene muy poca adopcion (32 descargas, 0 likes), por lo que no hay validacion comunitaria extensa.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base `distil-whisper/distil-medium.en`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/distil-medium.en-ONNX
- Modelo base: https://huggingface.co/distil-whisper/distil-medium.en
