# Younicorn/llmlingua-2-xlm-roberta-large-meetingbank-ONNX

## Resumen

Este repositorio contiene graficos ONNX del modelo `microsoft/llmlingua-2-xlm-roberta-large-meetingbank`, una herramienta de compresion de prompts basada en XLM-RoBERTa-large. No es un modelo generativo: es un componente especializado que selecciona los tokens mas informativos de un prompt para reducir su longitud antes de enviarlo a un LLM, manteniendo la calidad de la respuesta. El autor del repositorio es Younicorn, que publica el modelo base de Microsoft en formato ONNX con multiples precisiones.

La relevancia practica esta en el despliegue: al convertir los pesos a ONNX, el modelo puede ejecutarse en cualquier runtime compatible (Python, C++, C#, transformers.js) y en hardware muy diverso, desde CPU hasta WebGPU o NPU. El repositorio incluye cinco precisiones distintas (fp16, fp8, int16, q8 y yd-q4sf16) con tamanos que van de 351 MB a 1.332 MB, lo que permite elegir el equilibrio entre velocidad, memoria y fidelidad al grafo float32 de referencia.

La tarea concreta que resuelve es la compresion de prompts: segun las metricas aportadas en la model card, en el dataset squad-en conserva entre el 74 % y el 75 % del contenido relevante segun la precision. El repositorio ocupa 3,9 GB e incluye los pesos externos (`*.onnx_data`) junto a cada grafico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa-large (encoder transformer) convertido a ONNX |
| Parametros totales | no disponible (modelo base: XLM-RoBERTa-large) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (A16W8), q8 (int8 dinamico), yd-q4sf16 (4,5 bits medios) |
| Idiomas soportados | no disponible (el modelo base XLM-RoBERTa es multilingue, pero la model card no lo detalla) |
| Licencia | MIT |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo subyacente es `microsoft/llmlingua-2-xlm-roberta-large-meetingbank`, un encoder XLM-RoBERTa-large afinado para la tarea de compresion de prompts. LLMLingua-2 reformula la compresion como una clasificacion token a token: el encoder decide que tokens conservar y cuales descartar, en lugar de generar una version resumida del texto. El sufijo `meetingbank` indica el conjunto de datos de ajuste empleado. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La aportacion de este repositorio es puramente de despliegue: los graficos ONNX se generan a partir de un grafo float32 de referencia (no publicado) y se ofrecen en cinco precisiones. La variante `yd-q4sf16` (Youni Dynamic) usa 4,5 bits de media con computo en float16; `fp8` emplea FP8 E4M3 con pesos y activaciones a 8 bits (W8A8); `int16` usa activaciones int16 con pesos int8 (A16W8); `q8` es cuantizacion int8 dinamica para CPU. Las variantes que perdian calidad fueron descartadas segun la model card.

## Capacidades

- Compresion de prompts: selecciona los tokens mas informativos de un texto de entrada para reducir su longitud antes de enviarlo a un LLM.
- Clasificacion token a token: salida por token que indica conservar o descartar.
- Ejecucion multiplataforma via ONNX Runtime: Python, C++, C#, transformers.js.
- Aceleracion por hardware segun precision: GPU y WebGPU (fp16), CUDA y TensorRT (fp8), NPU (int16), CPU (q8), GPU/CPU/wasm (yd-q4sf16).
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-step: es un componente auxiliar, no un LLM.
- Capacidades multilingues: no confirmadas en la informacion disponible, aunque el modelo base XLM-RoBERTa es multilingue.

## Casos de uso

- Reduccion de costes de inferencia en produccion: insertar el modelo como paso previo al LLM para recortar el prompt y disminuir tokens de entrada facturados, manteniendo el 74-75 % del contenido relevante en squad-en.
- Ampliacion efectiva del contexto: comprimir documentos largos antes de pasarlos a un LLM con ventana limitada, de modo que quepa mas informacion util en el mismo numero de tokens.
- Despliegue en el navegador: usar la variante `yd-q4sf16` (351 MB) con WebGPU o wasm para comprimir prompts en cliente sin enviar el texto completo al servidor.
- Procesamiento en CPU sin GPU: la variante `q8` (561 MB) permite ejecutar la compresion en servidores sin acelerador, util en pipelines por lotes.
- Aceleracion en NPU: la variante `int16` esta pensada para hardware con NPU, adecuada en dispositivos de borde o portatiles con acelerador neuronal.
- Integracion en pipelines RAG: comprimir los fragmentos recuperados antes de la generacion para reducir el coste por consulta manteniendo la senal relevante.
- Servicio de compresion como microservicio: exponer el grafo ONNX detras de una API para que varios sistemas compartan el mismo componente de compresion.

## Benchmarks y rendimiento

Metricas aportadas en la model card (calidad medida como porcentaje de contenido conservado en la tarea de compresion de prompts sobre squad-en; velocidad y VRAM medidas en una NVIDIA RTX 4070 Ti de 12 GB con ONNX Runtime 1.29 y CUDA, salvo las precisiones solo CPU):

| Precision | Tamano | Ejecuta en | Calidad (squad-en) | Velocidad | VRAM |
|---|---|---|---|---|---|
| fp16 | 1.119 MB | GPU, WebGPU | conservado 74,00 % | 76,1 items/s | 1.393 MB |
| fp8 | 561 MB | CUDA, TensorRT | conservado 74,50 % | no disponible | no disponible |
| int16 | 1.332 MB | NPU | conservado 74,00 % | no disponible | no disponible |
| q8 | 561 MB | CPU | conservado 75,00 % | no disponible | no disponible |
| yd-q4sf16 | 351 MB | GPU, CPU, wasm | conservado 74,00 % | 75,4 items/s | 599 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada: 1.393 MB en fp16 y 599 MB en yd-q4sf16 (medidos en RTX 4070 Ti).
- GPU recomendadas: cualquier GPU con soporte CUDA para fp16 y fp8; TensorRT para fp8. La RTX 4070 Ti es la referencia medida.
- Cabe en GPU de consumo: si, todas las variantes caben en GPUs consumer con 4 GB o mas de VRAM; yd-q4sf16 ocupa menos de 600 MB.
- CPU: la variante q8 esta disenada para CPU y la yd-q4sf16 tambien puede ejecutarse en CPU y wasm.
- NPU: la variante int16 esta pensada para aceleradores neuronales.
- Opciones de despliegue: cualquier programa con ONNX Runtime (Python, C++, C#, transformers.js); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 76,1 items/s en fp16 y 75,4 items/s en yd-q4sf16 sobre RTX 4070 Ti; sin datos para el resto de precisiones.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Younicorn/llmlingua-2-xlm-roberta-large-meetingbank-ONNX | Compresor de prompts | no disponible | no disponible | MIT | ONNX (5 precisiones) | Multiples precisiones y pesos externos |
| microsoft/llmlingua-2-xlm-roberta-large-meetingbank | Compresor de prompts | no disponible | no disponible | MIT | safetensors (modelo base) | Referencia original, sin conversion ONNX |
| LLMLingua (version anterior) | Compresor de prompts | no disponible | no disponible | MIT | no disponible | Metodo previo basado en perplejidad; no comparable directamente en precisiones ONNX |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, codigo ni respuestas; solo clasifica tokens para compresion.
- La calidad se ha medido unicamente en squad-en (74-75 % de contenido conservado); el comportamiento en otros dominios o idiomas no esta documentado.
- Los graficos float32 de referencia no se publican, por lo que la fidelidad exacta de cada precision solo puede comprobarse con las metricas aportadas.
- Velocidad y VRAM solo se han medido para fp16 y yd-q4sf16; fp8 e int16 requieren hardware especifico (FP8, NPU) no medido.
- Riesgo de perdida de informacion: al conservar en torno al 74 % del contenido, parte del prompt se descarta; en tareas sensibles a detalles puede degradar la respuesta del LLM.
- Idiomas soportados no confirmados en la model card; el modelo base es multilingue pero no hay evaluacion por idioma.
- Licencia MIT: permite uso comercial, pero conviene verificar la licencia del modelo base de Microsoft por si hubiera condiciones adicionales.
- Repositorio con 0 descargas y 0 likes: sin validacion de la comunidad; conviene probar los grafos antes de usarlos en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/llmlingua-2-xlm-roberta-large-meetingbank-ONNX
- Modelo base: https://huggingface.co/microsoft/llmlingua-2-xlm-roberta-large-meetingbank
- Repositorio LLMLingua (Microsoft): no disponible en la informacion proporcionada
- Paper de LLMLingua-2: no disponible en la informacion proporcionada
- Documentacion de ONNX Runtime: no disponible en la informacion proporcionada
