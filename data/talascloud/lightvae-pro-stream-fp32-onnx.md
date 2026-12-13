# TalasCloud/LightVAE-Pro-Stream-FP32-ONNX

## Resumen

LightVAE-Pro-Stream-FP32-ONNX es una exportación a formato ONNX del decodificador VAE causal LightVAE Pro, orientada a la decodificación de vídeo (frames Wan) sobre Windows y DirectML. El modelo base es lightx2v/LightVAE, y la exportación la publica TalasCloud como parte de su pipeline multimedia para koboldcpp. No se trata de un modelo generativo de lenguaje, sino de un componente de un pipeline de vídeo: un decodificador que convierte representaciones latentes en frames.

La particularidad de esta variante es su estructura en dos grafos ONNX (`start.onnx` y `step.onnx`) que comparten un único fichero de pesos externo (`weights.bin`). El grafo de arranque procesa el primer frame y el grafo de paso procesa los siguientes de forma causal, lo que permite decodificación en streaming sin recalcular el estado completo en cada frame. Los pesos se mantienen en FP32 sin cuantizar.

El objetivo declarado es ejecutar la decodificación en hardware modesto: una AMD Radeon RX 580 2048SP (Polaris, 8 GB) con un Intel Xeon E5-2696 v3 (Haswell, AVX2). El autor reporta una mejora de 33,04 s a 30,53 s en la decodificación de 17 frames Wan con salidas idénticas byte a byte. Es relevante para quienes despliegan pipelines de vídeo generativo en GPUs AMD antiguas sin soporte CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VAE causal para decodificacion de video (dos grafos ONNX: start y step) |
| Parametros totales | no disponible (pesos FP32 de 1.384.604.064 bytes, aproximadamente 346 M parametros equivalentes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa frames de forma causal en streaming) |
| Tipos de cuantizacion | FP32 unicamente (precision retenida, sin cuantizar) |
| Idiomas soportados | no disponible (modelo de vision/video, no linguistico) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (dos grafos) con fichero externo de pesos `weights.bin` |

## Arquitectura y entrenamiento

La arquitectura subyacente es un VAE causal (LightVAE Pro) diseñado para decodificar latentes de vídeo en frames, con procesamiento secuencial frame a frame. La exportación separa el cómputo en dos grafos: `start.onnx` (502.752 bytes) para el primer frame y `step.onnx` (518.044 bytes) para los frames sucesivos, compartiendo ambos el fichero `weights.bin` (1.384.604.064 bytes). Este esquema de dos grafos evita duplicar los pesos y habilita decodificación en streaming.

No se dispone de información sobre el entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) en la información proporcionada. La exportación conserva la precisión FP32 del checkpoint original (revisión `4925ea978147b9de492d7a5fd4f9c6d1854ca1cc` de lightx2v/LightVAE). La innovación técnica destacable es el soporte de DirectML en Windows, que permite ejecutar la inferencia en GPUs AMD Polaris mediante ONNX Runtime.

## Capacidades

- Decodificación de latentes de vídeo a frames (frames Wan) de forma causal y en streaming.
- Procesamiento secuencial con grafos separados de arranque y de paso, reutilizando un único fichero de pesos.
- Ejecución en Windows mediante DirectML (ONNX Runtime) sobre GPU AMD Radeon RX 580.
- Ejecución en CPU con instrucciones AVX2 (Haswell) como alternativa o complemento.
- Integración en pipelines multimedia (koboldcpp-media-pipeline).
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes, y no tiene capacidades multilingües.

## Casos de uso

- Decodificación de vídeo generativo en GPUs AMD antiguas: permite convertir latentes Wan en frames sobre una RX 580 (Polaris) usando DirectML, un escenario donde CUDA no está disponible y las alternativas suelen requerir GPUs más modernas.
- Pipeline de generación de vídeo en Windows: se integra en koboldcpp-media-pipeline como etapa de decodificación, manteniendo los tres ficheros juntos en el mismo directorio para que ONNX Runtime resuelva el fichero de pesos externo.
- Procesamiento en streaming de secuencias largas: el esquema start/step permite decodificar frame a frame sin recalcular el estado completo, adecuado para vídeos de duración media en hardware limitado.
- Despliegue en estaciones de trabajo con CPU Haswell y GPU Polaris: combina ejecución DirectML en GPU con soporte AVX2 en CPU, útil en equipos de gama media o reciclados.
- Validación reproducible de pipelines: las salidas idénticas byte a byte reportadas por el autor permiten usar el modelo como referencia para comparar optimizaciones de rendimiento sin alterar resultados.
- Prototipado de decodificadores VAE en ONNX: sirve como ejemplo de exportación de un VAE causal a dos grafos con pesos compartidos, reutilizable para otros componentes de un pipeline de vídeo.

## Benchmarks y rendimiento

| Medicion | Hardware | Resultado |
|---|---|---|
| Decodificacion de 17 frames Wan (referencia) | RX 580 2048SP / Xeon E5-2696 v3 | 33,04 s |
| Decodificacion de 17 frames Wan (LightVAE Pro Stream) | RX 580 2048SP / Xeon E5-2696 v3 | 30,53 s |
| Igualdad de salidas | RX 580 2048SP / Xeon E5-2696 v3 | identicas byte a byte |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; no aplican a un decodificador de video.

## Requisitos de hardware

- VRAM estimada: los pesos FP32 ocupan aproximadamente 1,38 GB; con overhead de ONNX Runtime y buffers de activación, se estima un uso de VRAM en el rango de 2 a 4 GB, aunque no se ha publicado una cifra oficial.
- GPU objetivo declarada: AMD Radeon RX 580 2048SP (Polaris, 8 GB) mediante DirectML.
- CPU objetivo declarada: Intel Xeon E5-2696 v3 (Haswell, AVX2).
- Cabe en GPUs de consumo con al menos 4 GB de VRAM; el autor valida específicamente la RX 580 de 8 GB.
- Opciones de despliegue: ONNX Runtime con proveedor DirectML en Windows; también es posible ejecución en CPU con ONNX Runtime (AVX2). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este componente.
- Latencia y throughput: 17 frames en 30,53 s en el hardware de referencia, aproximadamente 1,8 s por frame; no se han publicado cifras para otro hardware.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TalasCloud/LightVAE-Pro-Stream-FP32-ONNX | VAE causal de video, exportacion ONNX | no disponible (pesos FP32 de 1,38 GB) | ONNX + pesos externos | apache-2.0 | Hugging Face |
| lightx2v/LightVAE (modelo base) | VAE causal de video | no disponible | checkpoint original | no disponible en la informacion | Hugging Face |
| Otros VAE de video (p. ej. los incluidos en pipelines de difusion de video) | VAE de video | no disponible | safetensors / PyTorch | variable | no disponible |

No se dispone de datos de rendimiento comparativos con otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni un modelo generativo de propósito general: solo decodifica latentes de vídeo a frames.
- Requiere mantener los tres ficheros (`start.onnx`, `step.onnx`, `weights.bin`) en el mismo directorio; si se separan, ONNX Runtime no podrá resolver el fichero de pesos externo.
- Solo se distribuye en FP32; no hay variantes cuantizadas, lo que limita su uso en GPUs con poca VRAM.
- El soporte DirectML está validado únicamente en Windows con una RX 580; el comportamiento en otras GPUs AMD, en Linux o en GPUs NVIDIA/Intel no está documentado.
- El rendimiento reportado (30,53 s frente a 33,04 s) procede de una única medición del autor en un hardware concreto; no hay datos de latencia en otros entornos.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas porque el modelo no procesa texto.
- La licencia apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base lightx2v/LightVAE, no indicada en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TalasCloud/LightVAE-Pro-Stream-FP32-ONNX
- Modelo base: https://huggingface.co/lightx2v/LightVAE
- Revisión del checkpoint original: https://huggingface.co/lightx2v/LightVAE/tree/4925ea978147b9de492d7a5fd4f9c6d1854ca1cc
- Evidencia de mediciones del worker: https://github.com/aktalascloud/koboldcpp-media-pipeline/blob/24a912c4c35ee6ad38deea62a46a58730fa3ee84/docs/evidence/lowlevel-media-20261118.json
- Runtime multimedia (release): https://github.com/aktalascloud/koboldcpp-media-pipeline/releases/tag/v2026.11.17-r5
