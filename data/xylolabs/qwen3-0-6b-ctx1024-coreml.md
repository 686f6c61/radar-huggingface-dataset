# Xylolabs/Qwen3-0.6B-ctx1024-CoreML

## Resumen

Qwen3-0.6B-ctx1024-CoreML es una conversión a formato Core ML del modelo Qwen3-0.6B de Qwen, optimizada para ejecutarse en el Apple Neural Engine (ANE) de los chips Apple silicon. La publica Xylolabs y empaqueta los pesos en 8 bits (946 MB) con una ventana de contexto conjunta de 1.024 tokens para prompt y respuesta. El objetivo es ofrecer inferencia local de un transformer de 0,6B parámetros directamente sobre hardware Apple, sin necesidad de GPU dedicada.

La relevancia de esta build reside en su orientación al despliegue en dispositivos: se integra mediante la herramienta xyloNPU (Rust + Python) y expone una API compatible con OpenAI. Según el autor, en un Mac mini con chip M4 la primera palabra llega en 46 ms con un prompt de 25 tokens y la generación alcanza 43 tokens/s. Existe una variante hermana con contexto de 2.048 tokens, más lenta pero con los mismos pesos y respuestas.

El modelo se distribuye bajo licencia Apache-2.0, igual que el modelo base, y está pensado para desarrolladores que quieran ejecutar generación de texto conversacional de forma local en macOS 15 o posterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3); empaquetado en Core ML para Apple Neural Engine |
| Parametros totales | 0,6B (modelo base Qwen3-0.6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens (prompt y respuesta combinados) |
| Tipos de cuantizacion | Pesos en 8 bits (946 MB) |
| Idiomas soportados | No disponible en la model card (el modelo base Qwen3 es multilingue) |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML (paquete .mlpackage); tamano del repo 0,9 GB |
| Libreria | coreml |
| Modelo base | Qwen/Qwen3-0.6B (relacion: quantized) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es una conversión cuantizada a 8 bits del transformer decoder-only Qwen3-0.6B, empaquetado como paquete Core ML compilado para el Apple Neural Engine. No se ha realizado entrenamiento adicional: la build conserva los pesos y las respuestas del modelo original, tal como afirma el autor. La cuantización a 8 bits reduce el peso a 946 MB y se midió su fidelidad frente al modelo original en FP32 mediante divergencia KL.

Los datos de entrenamiento del modelo base (número de tokens, composición del corpus, uso de RLHF/DPO) no están detallados en la información disponible de esta ficha; corresponden a la model card de Qwen/Qwen3-0.6B. La innovación destacable de esta build es la optimización para el ANE: el contexto reducido a 1.024 tokens acelera cada paso de decodificación porque el espacio reservado para tokens pasados se lee completo en cada iteración, incluida la parte vacía. El runtime xyloNPU omite el paso de razonamiento (thinking) del modelo y aplica decodificación greedy (siempre el token más probable).

## Capacidades

- Generación de texto conversacional en local sobre Apple silicon.
- Razonamiento de un solo turno o multi-turno dentro del límite de 1.024 tokens compartidos entre prompt y respuesta.
- Ejecución en el Apple Neural Engine sin GPU dedicada.
- Servidor compatible con la API de chat de OpenAI (`/v1`) mediante `xylo-npu serve`.
- Decodificación greedy determinista (sin muestreo configurable en el runtime descrito).
- Capacidades multilingües heredadas del modelo base Qwen3 (la model card no las detalla; se reportan métricas de fidelidad en Wikipedia en coreano).
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en esta build.

## Casos de uso

- Asistente conversacional local en macOS: el modelo puede atender preguntas cortas con una latencia de primera palabra de 46 ms en un M4, adecuado para interfaces de chat embebidas en apps de escritorio.
- Autocompletado y generación de texto en aplicaciones nativas: al ejecutarse sobre el ANE, libera la CPU y la GPU del sistema para otras tareas del usuario.
- Servidor de chat local compatible con OpenAI: `xylo-npu serve` expone `http://127.0.0.1:8000/v1`, lo que permite conectar clientes y frameworks existentes sin cambios de código.
- Prototipado de pipelines de IA en portátiles Apple: útil para desarrolladores que necesitan un endpoint de generación de texto sin depender de la nube ni de GPUs dedicadas.
- Clasificación y resumen de textos breves: con 1.024 tokens de contexto conjunto, encaja en tareas de resumen de párrafos, extracción de entidades o respuestas a preguntas sobre documentos cortos.
- Evaluación de cuantización en hardware Apple: la build incluye métricas de fidelidad (divergencia KL) frente al original en FP32, útil para investigar el impacto de la cuantización a 8 bits en el ANE.
- Despliegue en entornos con requisitos de privacidad: la inferencia es totalmente local, sin envío de datos a servicios externos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Primera palabra, prompt de 25 tokens (M4) | 46 ms |
| Primera palabra, prompt de 199 tokens (M4) | 142 ms |
| Velocidad de generación (M4) | 43 tokens/s |
| Divergencia KL vs. original FP32 (WikiText-2) | 0,0008 |
| Coincidencia de token más probable (WikiText-2) | 98,2 % |
| Divergencia KL vs. original FP32 (Wikipedia en coreano) | 0,0011 |
| Coincidencia de token más probable (Wikipedia en coreano) | 98,5 % |
| Contexto de la variante hermana Qwen3-0.6B-CoreML | 2.048 tokens (79 ms / 227 ms primera palabra, 29 tokens/s) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las métricas de fidelidad se midieron en el Neural Engine frente al modelo original en FP32.

## Requisitos de hardware

- Hardware: Apple silicon con macOS 15 o posterior (los datos de rendimiento son de un Mac mini con chip M4).
- Memoria: el paquete de pesos ocupa 946 MB (repo de 0,9 GB); la memoria total necesaria no está detallada.
- No requiere GPU dedicada: la ejecución se realiza en el Apple Neural Engine.
- Software: uv, Rust 1.100 o posterior y xyloNPU v0.3.0 o posterior.
- Despliegue: runtime xyloNPU (`xylo-npu fetch`, `xylo-npu run`, `xylo-npu serve`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: primera palabra de 46 ms (prompt de 25 tokens) y 142 ms (prompt de 199 tokens) en M4.
- Throughput: 43 tokens/s en M4.
- Arranque: la primera ejecución tarda aproximadamente un minuto porque macOS prepara el modelo para el Neural Engine; las siguientes tardan unos 2 segundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-0.6B-ctx1024-CoreML | 0,6B | 1.024 tokens | Apple Neural Engine | Apache-2.0 | Hugging Face (Core ML) |
| Qwen3-0.6B-CoreML (Xylolabs) | 0,6B | 2.048 tokens | Apple Neural Engine | Apache-2.0 | Hugging Face (Core ML) |
| Qwen/Qwen3-0.6B (original) | 0,6B | No detallado en esta ficha | GPU o CPU genérica | Apache-2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Contexto limitado a 1.024 tokens compartidos entre prompt y respuesta; las conversaciones o documentos largos no caben.
- El runtime xyloNPU omite el paso de razonamiento del modelo y usa decodificación greedy, lo que elimina el control sobre muestreo y temperatura.
- Dependencia de hardware y sistema: solo Apple silicon con macOS 15 o posterior; no es portable a Linux, Windows ni GPUs NVIDIA/AMD.
- Dependencia de tooling específico: requiere Rust 1.1xx y xyloNPU v0.3.0+; no hay soporte documentado en motores convencionales.
- Riesgo de alucinación heredado del modelo base de 0,6B parámetros; no se han publicado evaluaciones de seguridad o sesgos para esta build.
- Las métricas de fidelidad se limitan a WikiText-2 y Wikipedia en coreano; no cubren otros idiomas ni dominios.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar el archivo NOTICE del repositorio para condiciones adicionales.
- La model card no detalla los idiomas soportados ni las condiciones de entrenamiento del modelo base en esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-0.6B-ctx1024-CoreML
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Variante de 2.048 tokens: https://huggingface.co/Xylolabs/Qwen3-0.6B-CoreML
- Repositorio xyloNPU: https://github.com/XylolabsInc/xyloNPU
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks de la build: https://huggingface.co/Xylolabs/Qwen3-0.6B-ctx1024-CoreML/blob/main/BENCHMARKS.md
- Documentación de uv: https://docs.astral.sh/uv/
