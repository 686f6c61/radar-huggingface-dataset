# Xylolabs/Qwen3-0.6B-ctx1024-CoreML

## Resumen

Qwen3-0.6B-ctx1024-CoreML es una conversion a formato Core ML del modelo Qwen3-0.6B de Alibaba, publicada por Xylolabs para ejecutarse en el Apple Neural Engine (ANE) de chips Apple Silicon mediante su runtime xyloNPU. Mantiene la arquitectura y los pesos del modelo original, cuantizados a 8 bits, y limita la ventana de contexto a 1.024 tokens (prompt y respuesta combinados) para encajar en la memoria del ANE.

El paquete pesa 946 MB y esta pensado para inferencia local en macOS 15 o superior: en un Mac mini con M4 reporta 46 ms hasta el primer token y 43 tokens por segundo, con un consumo aproximado de 0,12 J por token. Su relevancia radica en ofrecer un LLM conversacional pequeno ejecutable en hardware de consumo Apple sin GPU dedicada, con una perdida de fidelidad medida frente al original en FP32 de KL 0,0008 en WikiText-2 y 0,0011 en Wikipedia en coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), convertido a Core ML para Apple Neural Engine |
| Parametros totales | 0,6B (modelo base Qwen/Qwen3-0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens (prompt + respuesta) |
| Tipos de cuantizacion | Pesos de 8 bits (formato Core ML; esquema exacto no disponible) |
| Idiomas soportados | no disponible en la model card; se evalua en ingles y coreano |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML (.mlpackage / .mlmodelc compilado por macOS) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion a 8 bits del Qwen3-0.6B original, un transformer decoder-only de 0,6 mil millones de parametros. Xylolabs no entrena el modelo: parte de los pesos publicados por Qwen y los convierte a Core ML para aprovechar el Apple Neural Engine a traves de su runtime xyloNPU (v0.4.0 o superior). No se especifica en la informacion disponible el esquema de cuantizacion (por ejemplo, GPTQ o similar), aunque el repositorio referenciado del autor se denomina `tensix-bfp-gptq`.

La model card indica que el runtime xyloNPU responde sin el paso de razonamiento del modelo (etiquetas think desactivadas) y con decodificacion greedy (siempre el token mas probable). La fidelidad frente al modelo original en FP32 se mide con divergencia KL: 0,0008 en WikiText-2 (98,2% de coincidencia en el token mas probable) y 0,0011 en Wikipedia en coreano (98,5%).

## Capacidades

- Generacion de texto conversacional en ingles y otros idiomas del modelo base (la lista oficial de idiomas no se detalla en la card).
- Razonamiento y respuesta a preguntas generales; el modo de razonamiento extendido (etiquetas think) no se usa en el runtime xyloNPU.
- Generacion de codigo basica, limitada por el tamano de 0,6B y la ventana de 1.024 tokens.
- Servidor compatible con la API de chat de OpenAI (`xylo-npu serve`, endpoint `/v1` en `http://127.0.0.1:8000/v1`).
- Ejecucion local en Apple Silicon (macOS 15+) en el Neural Engine, sin GPU dedicada.
- Decodificacion greedy determinista en el runtime incluido.

## Casos de uso

- Asistentes conversacionales locales en macOS: el modelo responde en el ANE con 46 ms hasta el primer token y 43 tokens/s en un M4, adecuado para chatbots de escritorio con baja latencia y sin conexion.
- Clasificacion y etiquetado de texto en el dispositivo: con contexto de 1.024 tokens puede procesar resenas, tickets o correos cortos en local, evitando enviar datos a la nube.
- Autocompletado y resumen de textos breves en aplicaciones nativas: integrado via API OpenAI-compatible, sirve para resumir parrafos o generar respuestas sugeridas en apps de notas o correo.
- Prototipado rapido de pipelines de IA en portatiles Apple: permite validar prompts y flujos de generacion sin depender de CUDA ni de servicios externos.
- Extraccion de informacion estructurada en documentos cortos: formularios, fichas o mensajes con menos de 1.024 tokens pueden convertirse a JSON mediante prompts.
- Generacion de codigo asistida en entornos ligeros: snippets, funciones pequenas o explicaciones de errores, siempre que la entrada y la salida quepan en el limite de contexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos de rendimiento publicados son de fidelidad y eficiencia en Apple Neural Engine:

| Metrica | Valor |
|---|---|
| Divergencia KL en WikiText-2 (vs. FP32) | 0,0008 |
| Coincidencia del token mas probable en WikiText-2 | 98,2% |
| Divergencia KL en Wikipedia en coreano (vs. FP32) | 0,0011 |
| Coincidencia del token mas probable en coreano | 98,5% |
| Tiempo hasta el primer token (Mac mini M4) | 46 ms |
| Throughput (Mac mini M4) | 43 tokens/s |
| Energia por token | ~0,12 J |
| Tiempo de primera carga (compilacion ANE) | ~25 s (arranques posteriores ~1 s) |

## Requisitos de hardware

- Hardware: Apple Silicon con macOS 15 o superior; el modelo se ejecuta en el Apple Neural Engine, no requiere GPU dedicada.
- VRAM/memoria: el paquete pesa 946 MB; la model card recomienda unos 4 GB de disco libre, principalmente para las copias que compila macOS.
- GPU recomendadas: no aplica; el modelo esta disenado para el ANE de chips Apple (M1 en adelante; las cifras publicadas son de un Mac mini con M4).
- Cabe en hardware de consumo: si, en cualquier Mac con Apple Silicon y macOS 15+.
- Despliegue: runtime xyloNPU v0.4.0+ (CLI `xylo-npu run` y servidor `xylo-npu serve` con API compatible con OpenAI), instalado con uv y Rust 1.100+; no se mencionan soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 46 ms al primer token y 43 tokens/s en Mac mini con M4; ~0,12 J por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-0.6B-ctx1024-CoreML | 0,6B (8 bits) | 1.024 tokens | Core ML / xyloNPU | Apache-2.0 | Optimizado para ANE; greedy sin modo thinking |
| Xylolabs/Qwen3-0.6B-CoreML | 0,6B (8 bits) | 2.048 tokens | Core ML / xyloNPU | Apache-2.0 | Mismos pesos, mas rapido y mayor contexto segun la card |
| Qwen/Qwen3-0.6B (original) | 0,6B | no disponible en esta ficha | Safetensors / transformers | Apache-2.0 | Referencia en FP32 para las metricas de fidelidad |

## Limitaciones y advertencias

- Ventana de contexto limitada a 1.024 tokens en total (prompt y respuesta), insuficiente para documentos largos o conversaciones extensas.
- Solo compatible con Apple Silicon y macOS 15+ mediante xyloNPU; no es portable a Linux, Windows ni GPU NVIDIA.
- El runtime xyloNPU desactiva el paso de razonamiento (etiquetas think) y usa decodificacion greedy, lo que reduce la calidad en tareas que se benefician de muestreo o razonamiento extendido.
- Al ser un modelo de 0,6B cuantizado a 8 bits, existe riesgo de alucinacion y de errores en matematicas y codigo complejo; la divergencia KL frente al original es baja, pero el modelo base ya es pequeno.
- La lista de idiomas soportados no se detalla en la model card; solo hay evaluacion en ingles y coreano.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar el archivo NOTICE del repositorio.
- La primera ejecucion requiere compilar el modelo para el ANE (~25 s) y consume espacio adicional en disco (~4 GB recomendados).

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-0.6B-ctx1024-CoreML
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Variante de mayor contexto: https://huggingface.co/Xylolabs/Qwen3-0.6B-CoreML
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-0.6b-ctx1024-coreml/
- Repositorio xyloNPU: https://github.com/XylolabsInc/xyloNPU
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
