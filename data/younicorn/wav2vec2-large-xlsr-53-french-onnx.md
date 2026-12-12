# Younicorn/wav2vec2-large-xlsr-53-french-ONNX

## Resumen

`Younicorn/wav2vec2-large-xlsr-53-french-ONNX` es una distribucion en formato ONNX del modelo de reconocimiento automatico del habla (ASR) `jonatasgrosman/wav2vec2-large-xlsr-53-french`, especializado en transcripcion de audio en frances. El autor del repositorio, Younicorn, no entrena un modelo nuevo: exporta los grafos del modelo base a ONNX Runtime e incluye varias precisiones numericas (fp16, int16 y q8f16) en un unico repositorio, con pesos externalizados en ficheros `*.onnx_data`.

La relevancia practica esta en la portabilidad: los grafos ONNX se cargan directamente desde Python, C++, C#, WebGPU, WebAssembly o transformers.js sin depender de PyTorch, lo que facilita el despliegue en entornos de produccion con requisitos heterogeneos de hardware (GPU, NPU, CPU). El modelo base es un wav2vec2-large de XLSR-53, es decir, un transformer convolucional preentrenado sobre audio multilingue y ajustado posteriormente para frances.

El repositorio ocupa 1,3 GB e incluye solo las precisiones que conservaron calidad respecto al grafo float32 de referencia; segun la model card, las variantes que perdian calidad se eliminaron en lugar de publicarse. El modelo base completo es un wav2vec2-large de aproximadamente 317 millones de parametros, aunque el repositorio no declara el recuento exacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (transformer convolucional para audio), exportado a ONNX |
| Parametros totales | no disponible (modelo base wav2vec2-large, ~317 M segun arquitectura estandar) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada; ventana tipica de wav2vec2 de ~30 s) |
| Tipos de cuantizacion | fp16, int16 (A16W8), q8f16 (8-bit weights, float16 compute) |
| Idiomas soportados | frances (modelo base ajustado para frances) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externalizados (`*.onnx_data`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es wav2vec2, un modelo de reconocimiento del habla que combina un extractor de caracteristicas convolucional con un transformer que procesa las representaciones latentes del audio. El modelo base `jonatasgrosman/wav2vec2-large-xlsr-53-french` parte de XLSR-53 (preentrenamiento multilingue sobre 53 idiomas) y se ajusta posteriormente para transcripcion en frances. El repositorio de Younicorn no entrena ni modifica los pesos: solo exporta los grafos a ONNX y aplica cuantizacion en varias precisiones.

La innovacion tecnica del repositorio es la ingenieria de despliegue: un unico repositorio con todas las precisiones utiles (`onnx/{component}_{precision}.onnx`), pesos externalizados junto a cada grafo y compatibilidad con cualquier runtime ONNX. La model card indica que las variantes que perdian calidad frente al float32 se descartaron, y que los grafos float32 de referencia no se publican. No se detallan datos de entrenamiento, numero de tokens de audio ni procesos de RLHF/DPO, ya que el autor no entrena el modelo.

## Capacidades

- Reconocimiento automatico del habla (ASR) en frances: transcripcion de audio a texto.
- Alineacion forzada (`alignment`) sobre el dataset fleurs-fr_fr, segun las metricas de la model card.
- Inferencia en GPU, WebGPU, WebAssembly, NPU y CPU segun la precision elegida.
- Carga directa desde multiples lenguajes y runtimes (Python, C++, C#, transformers.js).
- No soporta tool calling, agentes, vision ni audio generativo: es un modelo ASR puro.
- Capacidad multilingue limitada al frances del ajuste fino, aunque el preentrenamiento XLSR-53 es multilingue.

## Casos de uso

- Transcripcion de reuniones y llamadas en frances: el modelo convierte audio a texto con una ventana de ~30 s por segmento, adecuado para pipelines de actas automaticas.
- Subtitulado automatico de video: se puede integrar en un pipeline que segmenta el audio y ejecuta el grafo ONNX en GPU o WebGPU para generar subtitulos en frances.
- Atencion al cliente con voz: transcripcion de llamadas entrantes en frances para alimentar un sistema de analitica o un bot de soporte.
- Despliegue en el navegador: la precision q8f16 funciona en wasm/WebGPU, lo que permite transcripcion local sin enviar audio a un servidor.
- Investigacion en ASR: base para experimentos de alineacion forzada y evaluacion de WER sobre fleurs-fr_fr.
- Despliegue en edge/NPU: la precision int16 esta pensada para NPU, util en dispositivos con aceleradores de baja potencia.
- Archivado y busqueda de audio: transcripcion masiva de grabaciones en frances para indexacion y busqueda por texto.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad y velocidad medidas en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29:

| Precision | Tamano | Calidad (fidelidad a float32 / alineacion fleurs-fr_fr) | Velocidad | VRAM |
|---|---|---|---|---|
| fp16 | 632 MB | dentro del 99,69 % | 7,0 items/s | 1.146 MB |
| int16 | 356 MB | dentro del 98,97 % | no disponible | no disponible |
| q8f16 | 348 MB | dentro del 99,74 % | 6,8 items/s | 615 MB |

No se publican resultados de WER, MMLU, HumanEval ni GSM8K en la informacion disponible; las metricas son de fidelidad respecto al grafo float32 y de alineacion, no de calidad absoluta de transcripcion.

## Requisitos de hardware

- VRAM estimada: 1.146 MB para fp16, 615 MB para q8f16 en una RTX 4070 Ti; int16 sin medicion publicada (pensado para NPU).
- GPU recomendadas: cualquier GPU con soporte CUDA u ONNX Runtime; medida en RTX 4070 Ti (12 GB), por lo que cabe holgadamente en GPUs consumer de 8 GB o mas.
- Cabe en GPU consumer: si, con fp16 y q8f16 en tarjetas de 8 GB o superiores.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), WebGPU, WebAssembly, transformers.js; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a ASR).
- Latencia y throughput: 7,0 items/s en fp16 y 6,8 items/s en q8f16 sobre RTX 4070 Ti; sin datos para int16 ni CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Younicorn/wav2vec2-large-xlsr-53-french-ONNX | ~317 M (base) | no disponible | apache-2.0 | ONNX, varias precisiones |
| jonatasgrosman/wav2vec2-large-xlsr-53-french | ~317 M | no disponible | apache-2.0 | PyTorch (modelo base) |
| whisper-large-v3 (ASR multilingue) | ~1.550 M | 30 s de audio | MIT | PyTorch, ONNX, CTranslate2 |

No se dispone de datos de rendimiento comparativo (WER) en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo ASR puro: no genera texto libre, no razona ni soporta tool calling; no debe usarse como LLM.
- Solo frances: el ajuste fino del modelo base esta orientado a frances; el rendimiento en otros idiomas no esta garantizado.
- Riesgo de errores de transcripcion (WER) en audio con ruido, acentos marcados o vocabulario tecnico; no se publican cifras de WER en la informacion disponible.
- Sesgos: al ser un ajuste sobre XLSR-53, puede heredar sesgos de los datos de preentrenamiento y del corpus frances de ajuste.
- Licencia apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datos de entrenamiento originales.
- Los grafos float32 de referencia no se publican; solo estan disponibles las precisiones listadas.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validacion comunitaria del funcionamiento en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/wav2vec2-large-xlsr-53-french-ONNX
- Modelo base: https://huggingface.co/jonatasgrosman/wav2vec2-large-xlsr-53-french
- No se han encontrado papers, blogs, repos ni demos adicionales en la informacion proporcionada.
