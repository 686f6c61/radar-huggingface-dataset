# Younicorn/llmlingua-2-xlm-roberta-large-meetingbank-ONNX

## Resumen

`Younicorn/llmlingua-2-xlm-roberta-large-meetingbank-ONNX` es una exportación a formato ONNX del modelo `microsoft/llmlingua-2-xlm-roberta-large-meetingbank`, un modelo de clasificación de tokens basado en XLM-RoBERTa-large que implementa LLMLingua-2, una técnica de compresión de prompts orientada a reducir la longitud de las entradas enviadas a modelos de lenguaje sin degradar significativamente la calidad de la respuesta. El modelo original lo desarrolla Microsoft Research y este repositorio lo empaqueta en múltiples precisiones ONNX para su despliegue en Python, C++, C#, navegador (WebGPU/WASM) y aceleradores como TensorRT o NPU.

El modelo resuelve el problema del coste computacional y económico de procesar contextos largos: clasifica cada token de un prompt como conservable o descartable, permitiendo eliminar entre un 25 % y un 50 % del texto de entrada antes de pasarlo al LLM. La relevancia de esta versión ONNX radica en que ofrece cinco precisiones (fp16, fp8, int16, q8 y yd-q4sf16) en un único repositorio, con pesos externos y métricas medidas de velocidad y memoria, lo que facilita el despliegue en entornos con recursos limitados, incluidos navegadores.

El repositorio ocupa 4,5 GB e incluye grafos ONNX separados por componente y precisión, con ficheros de pesos externos `.onnx_data`. La licencia es MIT, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa-large) para token-classification |
| Parametros totales | no disponible (modelo base XLM-RoBERTa-large, ~560 M; no confirmado en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3 W8A8), int16 (A16W8), q8 (int8 dinamico), yd-q4sf16 (4,5 bits de media con computo fp16) |
| Idiomas soportados | no disponible (el modelo base XLM-RoBERTa es multilingue, pero la model card no lo detalla) |
| Licencia | MIT |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo es un clasificador de tokens basado en el encoder XLM-RoBERTa-large de Microsoft, adaptado mediante la técnica LLMLingua-2 para la compresión de prompts. A diferencia de los enfoques de compresión basados en perplejidad de un LLM (como LLMLingua original), LLMLingua-2 formula la compresión como una tarea de clasificación de tokens: cada token recibe una etiqueta que indica si debe conservarse o eliminarse, y el modelo se entrena con datos destilados de un LLM mayor para predecir esas decisiones de forma supervisada.

La variante `meetingbank` indica que el modelo se ajustó sobre el conjunto de datos MeetingBank, orientado a compresión de transcripciones y contenido de reuniones. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. La innovación principal es la propia formulación de LLMLingua-2 como token classification, que permite comprimir prompts de forma más rápida y con menor coste que los métodos iterativos basados en LLM, y que en esta versión ONNX se materializa en grafos optimizados para múltiples precisiones.

## Capacidades

- Clasificación de tokens para compresión de prompts: identifica qué tokens de una entrada pueden eliminarse conservando la información semántica relevante.
- Compresión de contexto largo: reduce la longitud de prompts antes de enviarlos a un LLM, con una tasa de retención medida del 74-75 % en el benchmark de compresión squad-en.
- Ejecución multiplataforma mediante ONNX Runtime: Python, C++, C#, transformers.js, navegador con WebGPU o WASM.
- Soporte de múltiples precisiones en un mismo repositorio: fp16, fp8, int16, q8 y yd-q4sf16, con distintos compromisos de calidad, velocidad y memoria.
- Ejecución en GPU (CUDA, TensorRT), CPU, NPU, WebNN y WebGPU/WASM.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes; el modelo es exclusivamente un clasificador de tokens.

## Casos de uso

- Compresión de prompts en producción: antes de enviar un contexto largo a un LLM, se pasa por este modelo para eliminar tokens redundantes, reduciendo el número de tokens facturados y la latencia de inferencia. Es adecuado porque la clasificación de tokens es rápida (hasta 116,7 textos/s en fp8 sobre RTX 4070 Ti) y se integra como paso previo al LLM.
- Reducción de costes en APIs de LLM: en pipelines que envían documentos extensos (informes, transcripciones, artículos), el modelo recorta el texto manteniendo la información clave, lo que disminuye el consumo de tokens de entrada.
- Procesamiento de transcripciones de reuniones: la variante `meetingbank` está ajustada para este dominio, por lo que es adecuada para comprimir actas y transcripciones antes de resumirlas o analizarlas con un LLM.
- Despliegue en navegador: con ONNX Runtime Web y WebGPU (versión 1.30 o superior), el modelo puede ejecutarse en el cliente para comprimir texto localmente antes de enviarlo a un servicio, reduciendo la exposición de datos y el ancho de banda.
- Aplicaciones en dispositivos con recursos limitados: las precisiones q8 (313 MB de memoria, 561 MB de tamaño) y yd-q4sf16 (555 MB de memoria, 351 MB de tamaño) permiten ejecutar la compresión en CPU o dispositivos embebidos sin GPU.
- Integración en pipelines de CI/CD o servicios backend en C++/C#: los grafos ONNX se cargan directamente con ONNX Runtime, lo que facilita incrustar la compresión en servicios nativos sin dependencias de Python.
- Preprocesado en sistemas RAG: antes de construir el prompt final con documentos recuperados, el modelo puede comprimir cada fragmento para ajustarse a la ventana de contexto del LLM generador.

## Benchmarks y rendimiento

La model card proporciona métricas de calidad (tasa de retención en compresión de prompts squad-en), velocidad y memoria medidas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La fidelidad se mide como similitud coseno frente al grafo float32 de referencia.

| Precision | Tamano | Ejecucion | Calidad (retencion squad-en, %) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 1.119 MB | GPU, CPU, WebGPU, WASM | 74,00 | 93,1 textos/s (GPU) | 1.275 MB |
| fp8 | 561 MB | TensorRT, CUDA | 74,50 | 116,7 textos/s | 993 MB |
| int16 | 1.332 MB | NPU, CPU, WebNN, WASM | 74,00 | no disponible | no disponible |
| q8 | 561 MB | CPU, WASM | 75,00 | 3,2 textos/s | 313 MB |
| yd-q4sf16 | 351 MB | GPU, CPU, WebGPU, WASM | 74,00 | 77,3 textos/s (GPU) | 555 MB |

Notas de la model card: la velocidad y memoria de fp8 son su ganancia sobre fp16 en TensorRT aplicada a la fila de fp16; los grafos float32 son la referencia y no se publican; las variantes que perdían calidad o no aportaban ganancia fueron eliminadas. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 313 MB (q8 en CPU) y 1.275 MB (fp16 en GPU) según la precisión y el modo de ejecución medidos en la model card.
- GPU recomendadas: NVIDIA RTX 4070 Ti (12 GB) fue la GPU de referencia para las mediciones; cualquier GPU con soporte CUDA puede ejecutar fp16, fp8 (TensorRT/CUDA) y yd-q4sf16.
- Cabe en GPU de consumo: sí, todas las precisiones caben holgadamente en GPUs de consumo con 4 GB o más de VRAM; fp16 requiere aproximadamente 1,3 GB de memoria de proceso.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), TensorRT (para fp8), onnxruntime-web con WebGPU o WASM (versión 1.30 o superior para WebGPU), WebNN y NPU para int16.
- Latencia y throughput estimados: 93,1 textos/s en fp16 GPU, 116,7 textos/s en fp8, 77,3 textos/s en yd-q4sf16 GPU y 3,2 textos/s en q8 CPU, medidos con ONNX Runtime 1.29.
- Requisito de navegador: para WebGPU debe importarse `onnxruntime-web/webgpu` (1.30 o superior); la importación `onnxruntime-web` estándar usa un proveedor WebGPU antiguo donde las capas de 8 bits (yd-q4sf16) no cargan y algunos grafos fp16 dan salidas incorrectas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/llmlingua-2-xlm-roberta-large-meetingbank-ONNX | no disponible (~560 M, base XLM-RoBERTa-large) | no disponible | Compresion de prompts (token classification) | MIT | Hugging Face, formato ONNX multi-precision |
| microsoft/llmlingua-2-xlm-roberta-large-meetingbank | no disponible (~560 M) | no disponible | Compresion de prompts (token classification) | MIT | Hugging Face, pesos PyTorch |
| microsoft/llmlingua-2-bert-base-multilingual-cased-meetingbank | no disponible | no disponible | Compresion de prompts (token classification) | MIT | Hugging Face, pesos PyTorch |
| microsoft/llmlingua-2-xlm-roberta-large-meetingbank (variantes ONNX de terceros) | no disponible | no disponible | Compresion de prompts | MIT | Hugging Face, formato ONNX |

La ventaja diferencial de esta versión frente al modelo base de Microsoft es la disponibilidad de grafos ONNX en cinco precisiones con métricas de rendimiento publicadas, lo que elimina el paso de exportación y facilita el despliegue en entornos sin PyTorch. Frente a variantes más pequeñas basadas en BERT-base, este modelo usa XLM-RoBERTa-large, con mayor capacidad pero también mayor tamaño (351 MB a 1.332 MB según precisión). No se dispone de datos comparativos de benchmarks de calidad entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- El modelo es un clasificador de tokens, no un generador: no produce texto ni responde preguntas por sí mismo; su única función es decidir qué tokens conservar.
- La calidad de compresión se ha medido en el benchmark squad-en con una retención del 74-75 %; el comportamiento en otros dominios o idiomas no está documentado en la información disponible.
- No se especifican los idiomas soportados en la model card, aunque el modelo base XLM-RoBERTa es multilingüe; conviene validar el rendimiento en el idioma de destino antes de usarlo en producción.
- El ajuste sobre MeetingBank puede introducir sesgo hacia el dominio de reuniones y transcripciones; en otros tipos de texto la tasa de retención óptima podría diferir.
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir la comparación de fidelidad coseno desde este repositorio.
- En navegador, el uso de la importación `onnxruntime-web` estándar en lugar de `onnxruntime-web/webgpu` (1.30+) provoca fallos de carga en yd-q4sf16 y salidas incorrectas en algunos grafos fp16.
- Las métricas de velocidad y memoria se midieron en un hardware concreto (RTX 4070 Ti, i7-8700K) y con una carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- La licencia MIT permite uso comercial, pero se recomienda revisar las condiciones del modelo base de Microsoft por si existieran términos adicionales no reflejados en la model card.
- No hay información sobre sesgos, riesgo de alucinación (no aplica directamente al ser clasificador) ni restricciones específicas de contexto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/llmlingua-2-xlm-roberta-large-meetingbank-ONNX
- Modelo base: https://huggingface.co/microsoft/llmlingua-2-xlm-roberta-large-meetingbank
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios o demos.
