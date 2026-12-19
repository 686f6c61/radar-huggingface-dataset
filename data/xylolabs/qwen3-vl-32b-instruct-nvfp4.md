# Xylolabs/Qwen3-VL-32B-Instruct-NVFP4

## Resumen

Qwen3-VL-32B-Instruct-NVFP4 es una cuantizacion NVFP4 (W4A16, `compressed-tensors` `nvfp4-pack-quantized`) del modelo multimodal Qwen3-VL-32B-Instruct de Alibaba Qwen, publicada por Xylolabs. El checkpoint original es un modelo vision-language (pipeline `image-text-to-text`) de 32B parametros orientado a instrucciones, y esta version reduce el peso a 21,857 GB manteniendo el codificador visual, el proyector, los embeddings, las normas y el `lm_head` en BF16.

La cuantizacion afecta a las 448 proyecciones del decodificador de lenguaje, con grupo de cuantizacion de tamano 16. El objetivo es habilitar el despliegue de un VLM de 32B en GPUs con soporte NVFP4 (Blackwell, y H200 como referencia de medida) mediante vLLM y CUDA, reduciendo el coste de memoria frente a BF16 con una perdida de fidelidad medida de KL medio 0,011773 y un 96,02% de acuerdo top-1 respecto a la referencia BF16 en PyTorch.

Es relevante porque permite servir un modelo multimodal de 32B en un unico acelerador con requisitos de VRAM notablemente menores, manteniendo la licencia Apache 2.0 del modelo base. No obstante, el checkpoint esta restringido a ecosistemas con kernel NVFP4 (vLLM/CUDA), por lo que no es portable a llama.cpp, Ollama ni GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL (transformer multimodal vision-language; decodificador de lenguaje + codificador visual + proyector) |
| Parametros totales | 32B (modelo base Qwen/Qwen3-VL-32B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | NVFP4 W4A16 (`nvfp4-pack-quantized`, grupo de tamano 16); resto de tensores en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `compressed-tensors`) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-VL-32B-Instruct, un VLM de 32B parametros con decodificador de lenguaje transformer y un codificador visual con proyector, entrenado para tareas de instruccion multimodal (`image-text-to-text`). Esta ficha corresponde a una cuantizacion post-entrenamiento: no se ha realizado entrenamiento adicional, sino una conversion de pesos a NVFP4 con `compressed-tensors`.

La cuantizacion aplica NVFP4 (formato de 4 bits con escalas de bloque) a las 448 proyecciones del decodificador de lenguaje, con grupo de tamano 16, mientras que los 351 tensores del codificador visual y del proyector, los embeddings de tokens, las capas de normalizacion y el `lm_head` permanecen en BF16. El esquema es W4A16: pesos en 4 bits y activaciones en 16 bits. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO.

## Capacidades

- Generacion de texto e instrucciones conversacionales en formato multimodal (imagen + texto).
- Comprension de imagenes: el pipeline declarado es `image-text-to-text`, con codificador visual en BF16.
- Razonamiento y generacion de codigo y matematicas: capacidades heredadas del modelo base Qwen3-VL-32B-Instruct (no se detallan en la informacion disponible).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (el campo de idiomas no esta informado).
- Modo thinking: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede procesar capturas de pantalla, fotos de productos o documentos enviados por el usuario y responder en texto, gracias a su naturaleza image-text-to-text y a su tamano de 32B para mantener calidad conversacional.
- Extraccion de informacion de documentos e imagenes: digitalizacion de facturas, tickets o formularios donde el modelo recibe la imagen y devuelve campos estructurados, aprovechando el codificador visual en BF16 sin perdida por cuantizacion.
- Asistencia en codigo a partir de capturas o diagramas: interpretar errores en pantalla, diagramas de arquitectura o mockups y generar codigo o explicaciones, combinando vision y capacidad de generacion de codigo del modelo base.
- Analisis de imagenes tecnicas en produccion: inspeccion visual asistida (etiquetado, descripcion de defectos, lectura de paneles) desplegado con vLLM sobre GPUs con soporte NVFP4.
- Agente de navegacion o automatizacion de interfaz: interpretar capturas de UI y generar acciones o texto de respuesta en pipelines de automatizacion, siempre que se valide el soporte de tool calling del modelo base.
- Evaluacion comparativa de cuantizaciones: servir como checkpoint de referencia para medir el impacto de NVFP4 frente a BF16 en tareas reales de vision-lenguaje, usando las metricas KL y top-1 publicadas.
- Despliegue en un unico acelerador: servir un VLM de 32B en una sola GPU con 21,857 GB de pesos, reduciendo el numero de GPUs necesarias frente a BF16.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden a la fidelidad de la cuantizacion frente a la referencia BF16 en PyTorch, medida en NVIDIA H200:

| Modo | Tamano | Wiki KL | Chat KL | Held KL | Mean KL | Top-1 | Ans33 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 21,857 GB | 0,013255 | 0,010141 | 0,011924 | 0,011773 | 96,02% | 32/33 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, MMMU, etc.) para este checkpoint. La model card menciona un archivo BENCHMARKS.md con metodologia completa, ablacion W4A4 y comparativas, pero su contenido no esta incluido en la informacion proporcionada.

## Requisitos de hardware

- VRAM para inferencia: los pesos ocupan 21,857 GB en disco; en inferencia hay que anadir la cache KV y las activaciones en BF16, por lo que se recomienda al menos 24-32 GB de VRAM libre segun longitud de contexto y batch.
- GPU recomendadas: NVIDIA H200 (usada como referencia de medida) y GPUs con soporte de kernels NVFP4 (familia Blackwell). El autor indica que el checkpoint esta pensado para vLLM y CUDA.
- GPU de consumo: no se garantiza compatibilidad con RTX 4090 u otras GPUs sin soporte NVFP4; el formato `nvfp4-pack-quantized` requiere kernels especificos.
- Opciones de despliegue: vLLM con `vllm serve Xylolabs/Qwen3-VL-32B-Instruct-NVFP4 --dtype bfloat16`. No es compatible con llama.cpp, Ollama ni GGUF, al no publicarse pesos en esos formatos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-32B-Instruct-NVFP4 | 32B | no disponible | NVFP4 W4A16 (21,857 GB) | Apache 2.0 | Hugging Face, vLLM/CUDA |
| Qwen/Qwen3-VL-32B-Instruct (base) | 32B | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3-VL-30B-A3B-Instruct-NVFP4 | 30B (MoE, A3B) | no disponible | NVFP4 | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3-VL-8B-Instruct-NVFP4 | 8B | no disponible | NVFP4 | Apache 2.0 | Hugging Face |

La comparativa directa con modelos de otros fabricantes (por ejemplo, VLMs de 32B de otros laboratorios) no esta disponible en la informacion proporcionada. Frente al modelo base BF16, la version NVFP4 reduce el peso a 21,857 GB con un 96,02% de acuerdo top-1 y KL medio de 0,011773.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion medible: KL medio de 0,011773 y un 3,98% de desacuerdo top-1 frente a la referencia BF16; en tareas sensibles a precision conviene validar con datos propios.
- Restriccion de hardware: requiere kernels NVFP4 (vLLM/CUDA); no es desplegable en llama.cpp, Ollama ni GPUs sin soporte del formato.
- El codificador visual, el proyector, los embeddings, las normas y el `lm_head` permanecen en BF16, por lo que el ahorro de memoria es menor que en una cuantizacion completa y la VRAM total supera los 21,857 GB de pesos.
- Sesgos conocidos: no disponibles en la informacion proporcionada; se heredan los del modelo base Qwen3-VL-32B-Instruct.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; aplican las advertencias habituales de modelos generativos multimodales.
- Idiomas soportados: no informados; no se puede garantizar cobertura multilingue sin consultar la model card del modelo base.
- Longitud de contexto: no informada en esta ficha; debe consultarse la documentacion de Qwen3-VL-32B-Instruct.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse los archivos LICENSE y NOTICE del repositorio.
- El recuento de parametros no esta verificado por la plataforma y no debe usarse para inferir tamano de pesos o VRAM.
- El checkpoint tiene muy baja adopcion (83 descargas, 0 likes) y fue creado en diciembre de 2026; conviene validar su reproducibilidad antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-32B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Benchmarks del autor: https://huggingface.co/Xylolabs/Qwen3-VL-32B-Instruct-NVFP4/blob/main/BENCHMARKS.md
- Checkpoint relacionado (30B-A3B): https://huggingface.co/Xylolabs/Qwen3-VL-30B-A3B-Instruct-NVFP4
- Checkpoint relacionado (8B): https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-NVFP4
- Checkpoint relacionado (4B): https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-NVFP4
- Checkpoint relacionado (2B): https://huggingface.co/Xylolabs/Qwen3-VL-2B-Instruct-NVFP4
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
