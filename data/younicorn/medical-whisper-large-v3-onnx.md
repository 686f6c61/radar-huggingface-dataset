# Younicorn/Medical-Whisper-Large-v3-ONNX

## Resumen

Medical-Whisper-Large-v3-ONNX es una distribucion en formato ONNX del modelo de reconocimiento automatico del habla Na0s/Medical-Whisper-Large-v3, publicado por el usuario Younicorn. Se trata de un fine-tuning de Whisper Large v3 orientado al dominio medico, exportado a grafos ONNX con pesos externos para permitir su carga directa en cualquier runtime compatible con ONNX Runtime (Python, C++, C#, transformers.js). El repositorio agrupa varias precisiones en un unico paquete bajo la convencion `onnx/{component}_{precision}.onnx`.

El modelo base parte de la arquitectura transformer encoder-decoder de Whisper Large v3, con aproximadamente 1550 millones de parametros y una ventana de audio de 30 segundos por inferencia. La contribucion de este repositorio es la conversion a ONNX y la cuantizacion a fp16 y fp8, lo que reduce el peso de 6,9 GB en fp16 a 2,6 GB en fp8 y permite desplegar el modelo en GPUs de consumo y en entornos con requisitos de memoria ajustados.

Es relevante para equipos que necesitan transcripcion de audio medico en produccion con independencia del framework: al estar en ONNX, el modelo se puede integrar en pipelines nativos sin depender de PyTorch, y las metricas publicadas de WER en frances e ingles (8,24 % en fleurs-en, 5,77 % en fleurs-fr) ofrecen una referencia concreta de calidad. El repositorio es pequeno en adopcion (11 descargas, 0 likes) y la informacion publicada es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Large v3) |
| Parametros totales | no disponible (el modelo base Whisper Large v3 tiene aproximadamente 1550 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por inferencia, propia de Whisper) |
| Tipos de cuantizacion | fp16, fp8 (FP8 E4M3, W8A8); se mencionan mxfp4 e int16 como variantes sin metricas publicadas |
| Idiomas soportados | no disponibles (metricas publicadas solo para frances e ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base es un fine-tuning de Whisper Large v3 sobre dominio medico, realizado por el autor Na0s. Whisper Large v3 es un transformer encoder-decoder entrenado originalmente por OpenAI sobre cientos de miles de horas de audio multilingue con supervision debil; el fine-tuning medico ajusta los pesos para vocabulario y acustica clinica, aunque la model card no detalla el dataset, el numero de tokens ni el procedimiento de ajuste (no disponible).

Este repositorio no entrena el modelo: exporta los grafos a ONNX y genera variantes cuantizadas. La precision fp16 emplea pesos y computo en float16; la fp8 usa pesos y activaciones FP8 E4M3 (W8A8) y esta pensada para CUDA y TensorRT. La model card indica que las variantes que perdian calidad fueron eliminadas y que los grafos float32 de referencia no se publican. No se documentan innovaciones de decodificacion especulativa ni atencion lineal.

## Capacidades

- Transcripcion de audio a texto (speech-to-text) en el dominio medico.
- Reconocimiento multilingue heredado de Whisper Large v3, aunque los idiomas efectivamente soportados no estan documentados.
- Procesamiento de audio de hasta 30 segundos por ventana, con segmentacion para audios mas largos.
- Ejecucion en multiples runtimes mediante ONNX Runtime: Python, C++, C#, transformers.js y WebGPU.
- Despliegue en GPU (CUDA, TensorRT, WebGPU) y en CPU segun la precision elegida.
- No se documenta soporte de tool calling, agentes, vision, audio generation ni modo de razonamiento extendido.

## Casos de uso

- Transcripcion de consultas medicas: el modelo convierte grabaciones de visitas en texto para historia clinica electronica, aprovechando el fine-tuning sobre vocabulario clinico del modelo base.
- Dictado radiologico y de informes: integracion en estaciones de trabajo mediante ONNX Runtime en C++ o C#, sin dependencia de PyTorch, con la precision fp16 para calidad maxima.
- Subtitulado y documentacion clinica en frances e ingles: las metricas publicadas (WER 5,77 % en fleurs-fr y 8,24 % en fleurs-en) respaldan su uso en estos idiomas.
- Despliegue en GPUs de consumo: la variante fp16 ocupa 5,4 GB de VRAM y corre a 12,8x tiempo real en una RTX 4070 Ti, lo que permite prototipos y estaciones locales.
- Servicios con memoria limitada: la variante fp8 reduce el peso a 2,6 GB y se orienta a CUDA y TensorRT, adecuada para contenedores con presupuesto de VRAM estricto.
- Aplicaciones web en el navegador: el grafo fp16 es compatible con WebGPU, lo que habilita transcripcion en cliente con transformers.js.
- Procesamiento por lotes de archivos de audio: al ser ONNX, se puede orquestar en pipelines de servidor con ONNX Runtime y paralelizar por segmentos de 30 segundos.

## Benchmarks y rendimiento

| Precision | Tamano | Calidad | Velocidad | VRAM |
|---|---|---|---|---|
| fp16 | 6.907 MB | WER 8,24 % (fleurs-en); WER 5,77 % (fleurs-fr); WER 9,45 % (long-fr) | 12,8x tiempo real | 5.391 MB |
| fp8 | 2.594 MB | Fidelidad a float32: 0,989 (coseno) | no disponible | no disponible |

Mediciones realizadas en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA. No se publican resultados de benchmarks comparativos con otros modelos ASR mas alla de las metricas WER indicadas.

## Requisitos de hardware

- VRAM para fp16: 5.391 MB medidos en RTX 4070 Ti; cabe en GPUs de consumo con 8 GB o mas (RTX 3060 Ti, 4060 Ti, 4070, 4080, 4090).
- VRAM para fp8: no medida; el peso del grafo es de 2.594 MB, por lo que se estima un consumo inferior al de fp16, pero no hay cifra oficial.
- GPU recomendadas: RTX 4070 Ti o superior para fp16; GPUs con soporte FP8 (Ada Lovelace, Hopper como H100, o TensorRT) para la variante fp8.
- Cabe en GPU de consumo: si, en fp16 desde 8 GB de VRAM; en fp8 en GPUs con soporte nativo de FP8.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), CUDA, TensorRT y WebGPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 12,8x tiempo real en fp16 sobre RTX 4070 Ti; sin datos para fp8, mxfp4 ni int16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad publicada | Licencia | Formato |
|---|---|---|---|---|---|
| Medical-Whisper-Large-v3-ONNX (este) | aprox. 1550 M (base) | 30 s de audio | WER 5,77 % fr / 8,24 % en (fp16) | apache-2.0 | ONNX |
| Na0s/Medical-Whisper-Large-v3 | aprox. 1550 M | 30 s de audio | no disponible en esta ficha | apache-2.0 | safetensors (modelo base) |
| Whisper Large v3 (OpenAI) | aprox. 1550 M | 30 s de audio | no disponible en esta ficha | MIT (original) | safetensors, ONNX en la comunidad |

La comparativa se limita al modelo base y al Whisper Large v3 original; no se dispone de datos de benchmarks de alternativas ASR especializadas en dominio medico en la informacion proporcionada.

## Limitaciones y advertencias

- Adopcion muy baja (11 descargas, 0 likes) y sin validacion independiente; tratar como modelo experimental.
- La model card no documenta el dataset de fine-tuning medico, los idiomas soportados ni los sesgos del modelo base.
- Riesgo de alucinacion inherente a los modelos Whisper, especialmente en audio con ruido o silencios largos; requiere validacion en entornos clinicos.
- Solo hay metricas de calidad publicadas para frances e ingles; el rendimiento en castellano no esta documentado.
- La ventana de audio es de 30 segundos por inferencia; audios mas largos requieren segmentacion externa.
- Las variantes fp8, mxfp4 e int16 carecen de metricas de velocidad y VRAM publicadas; su rendimiento real no esta verificado.
- La licencia apache-2.0 permite uso comercial, pero el cumplimiento regulatorio en ambito sanitario (proteccion de datos, marcado CE de dispositivos medicos) es responsabilidad del integrador.
- No se documentan garantias de precision clinica; no debe usarse como sustituto de transcripcion humana validada en diagnostico.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/Medical-Whisper-Large-v3-ONNX
- Modelo base: https://huggingface.co/Na0s/Medical-Whisper-Large-v3
