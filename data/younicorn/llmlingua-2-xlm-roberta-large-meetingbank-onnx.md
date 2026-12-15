# Younicorn/llmlingua-2-xlm-roberta-large-meetingbank-ONNX

## Resumen

`Younicorn/llmlingua-2-xlm-roberta-large-meetingbank-ONNX` es una exportación a formato ONNX del modelo `microsoft/llmlingua-2-xlm-roberta-large-meetingbank`, una herramienta de compresión de prompts basada en XLM-RoBERTa-large. Lo publica el usuario Younicorn y su función no es generar texto, sino reducir la longitud de prompts y contextos antes de enviarlos a un LLM, manteniendo la información esencial mediante clasificación token a token.

El repositorio agrupa varias precisiones en un único paquete (`fp16`, `fp8`, `int16`, `q8` y `yd-q4sf16`), con pesos externos en ficheros `*.onnx_data`, de modo que cualquier programa con ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlas directamente. El tamaño total del repositorio es de 3,9 GB, aunque cada precisión individual ocupa entre 351 MB y 1.332 MB.

Su relevancia actual radica en que permite desplegar compresión de contexto en entornos con recursos limitados (GPU consumer, CPU, WebGPU, WASM o NPU) sin depender de PyTorch, con métricas de fidelidad y velocidad medidas por el autor en una RTX 4070 Ti de 12 GB y un Intel i7-8700K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa-large (transformer encoder, base de LLMLingua-2) |
| Parametros totales | no disponible (el modelo base XLM-RoBERTa-large tiene ~560 M, dato no explicitado en la ficha) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (A16W8), q8 (int8 dinámico), yd-q4sf16 (Youni Dynamic, 4,5 bits de media) |
| Idiomas soportados | no disponible (el modelo base es multilingüe por ser XLM-RoBERTa) |
| Licencia | MIT |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base es `microsoft/llmlingua-2-xlm-roberta-large-meetingbank`, un encoder XLM-RoBERTa-large ajustado para la tarea de compresión de prompts de LLMLingua-2. En lugar de generar texto, el modelo clasifica cada token de entrada como conservado o descartado, permitiendo comprimir el prompt antes de pasarlo a un LLM. El sufijo `meetingbank` indica que el ajuste se realizó sobre el corpus MeetingBank.

Esta ficha concreta no aporta información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La innovación técnica de esta exportación es la disponibilidad de múltiples precisiones ONNX con métricas propias de fidelidad (similitud coseno frente al grafo float32) y rendimiento, medidas por el autor en ONNX Runtime 1.29 sobre una RTX 4070 Ti (12 GB) y un Intel i7-8700K.

## Capacidades

- Compresión de prompts y contextos largos mediante clasificación token a token (no es un modelo generativo).
- Ejecución en múltiples backends gracias al formato ONNX: Python, C++, C#, transformers.js, WebGPU, WASM y NPU.
- Precisión configurable según el hardware: `fp16` para GPU/CPU/WebGPU/WASM, `fp8` para TensorRT/CUDA, `int16` para NPU/CPU/WebNN/WASM, `q8` para CPU/WASM y `yd-q4sf16` para GPU/CPU/WASM.
- Calidad medida en compresión de prompts (squad-en, porcentaje conservado): 74,00 % en `fp16`, 74,50 % en `fp8`, 74,00 % en `int16`, 75,00 % en `q8` y 74,00 % en `yd-q4sf16`.
- Velocidad medida: 93,1 textos/s en GPU con `fp16`, 77,3 textos/s en GPU con `yd-q4sf16` y 3,2 textos/s en CPU con `q8`.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Compresión de contexto en pipelines RAG: antes de enviar los documentos recuperados a un LLM, se pasa el contexto por este modelo para eliminar tokens redundantes y reducir coste y latencia de la llamada al modelo generativo.
- Reducción de costes en APIs de LLM: al comprimir prompts largos en producción se disminuye el número de tokens facturados por petición, manteniendo la información relevante según la métrica de calidad del 74 % en squad-en.
- Despliegue en el navegador: la precisión `q8` o `fp16` con WebGPU/WASM permite comprimir prompts en el cliente sin enviar el contexto completo a un servidor, útil en aplicaciones web con requisitos de privacidad.
- Procesamiento de transcripciones de reuniones: el ajuste sobre MeetingBank lo hace adecuado para comprimir actas y transcripciones antes de resumirlas con un LLM.
- Integración en servicios C++ o C#: al ser ONNX con pesos externos, se puede cargar directamente en aplicaciones nativas sin dependencias de Python.
- Ejecución en dispositivos con NPU: la precisión `int16` (A16W8) está pensada para NPU, CPU, WebNN y WASM, lo que permite compresión en hardware de borde.
- Servicio de compresión en CPU de bajo coste: con `q8` el proceso consume 313 MB y ofrece 3,2 textos/s, suficiente para cargas moderadas sin GPU.

## Benchmarks y rendimiento

El autor publica métricas propias de fidelidad y velocidad por precisión, no benchmarks estándar de LLM (MMLU, HumanEval, GSM8K, etc.):

| Precision | Tamano | Ejecuta en | Calidad (squad-en, conservado %) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 1.119 MB | GPU, CPU, WebGPU, WASM | 74,00 | 93,1 textos/s (GPU) | 1.275 MB |
| fp8 | 561 MB | TensorRT, CUDA | 74,50 | no medido | no medido |
| int16 | 1.332 MB | NPU, CPU, WebNN, WASM | 74,00 | no medido | no medido |
| q8 | 561 MB | CPU, WASM | 75,00 | 3,2 textos/s | 313 MB |
| yd-q4sf16 | 351 MB | GPU, CPU, WASM | 74,00 | 77,3 textos/s (GPU) | 555 MB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 313 MB (`q8` en CPU) y 1.275 MB (`fp16` en GPU) según la precisión y el backend; el tamaño de los pesos va de 351 MB (`yd-q4sf16`) a 1.332 MB (`int16`).
- GPU recomendadas: el autor midió con una NVIDIA RTX 4070 Ti (12 GB); `fp16` y `yd-q4sf16` están indicadas para GPU con CUDA, y `fp8` para TensorRT/CUDA.
- Cabe en GPU consumer: sí, con holgura en cualquier GPU con al menos ~2 GB de VRAM en las precisiones medidas.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), WebGPU, WASM, WebNN y NPU; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 93,1 textos/s en GPU con `fp16`, 77,3 textos/s en GPU con `yd-q4sf16` y 3,2 textos/s en CPU con `q8`, medidos en una RTX 4070 Ti y un Intel i7-8700K con ONNX Runtime 1.29.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/llmlingua-2-xlm-roberta-large-meetingbank-ONNX | no disponible (base XLM-RoBERTa-large) | no disponible | 74,00–75,00 % (squad-en, conservado) | MIT | ONNX, 5 precisiones |
| microsoft/llmlingua-2-xlm-roberta-large-meetingbank | no disponible | no disponible | no disponible en esta ficha | MIT | PyTorch (modelo base) |
| Otros modelos de compresión de prompts | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa documentada es con el modelo base de Microsoft, del que esta ficha es una exportación ONNX cuantizada en varias precisiones.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto ni responde preguntas, solo clasifica tokens para comprimir prompts.
- La calidad se ha medido únicamente en compresión de prompts sobre squad-en (74–75 % de tokens conservados); no hay datos de otros dominios ni idiomas.
- Los grafos float32 de referencia no se publican, por lo que no se puede reproducir la fidelidad frente a ellos sin el modelo base.
- Las métricas de velocidad y memoria corresponden a una configuración concreta (RTX 4070 Ti, i7-8700K, ONNX Runtime 1.29) y a una carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen más.
- Algunas precisiones (`fp8`, `int16`) no tienen velocidad ni memoria medidas.
- La longitud de contexto y los idiomas soportados no están documentados en esta ficha.
- El repositorio ocupa 3,9 GB en total por incluir todas las precisiones; conviene descargar solo la precisión necesaria.
- Licencia MIT, sin restricciones conocidas para uso comercial, pero conviene verificar las condiciones del modelo base de Microsoft.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/llmlingua-2-xlm-roberta-large-meetingbank-ONNX
- Modelo base: https://huggingface.co/microsoft/llmlingua-2-xlm-roberta-large-meetingbank
