# Xylolabs/Qwen3-1.7B-CoreML

## Resumen

Xylolabs/Qwen3-1.7B-CoreML es una conversión a formato Core ML del modelo Qwen/Qwen3-1.7B, empaquetado específicamente para ejecutarse en el Apple Neural Engine (ANE) de los chips Apple Silicon. Lo publica Xylolabs, un proyecto centrado en acelerar la inferencia de modelos open source en NPUs de dispositivos Apple mediante su runtime xyloNPU. El modelo resuelve un problema concreto: permitir inferencia local de un LLM de 1.700 millones de parámetros en ordenadores Mac sin GPU dedicada, aprovechando el Neural Engine con pesos cuantizados a 8 bits.

La relevancia actual radica en la combinación de tamaño compacto (repo de 2,1 GB), ventana de contexto limitada a 2.048 tokens en total (prompt más respuesta) y un rendimiento medido de 29 tokens por segundo en un Mac mini con M4, con una latencia de primer token de 48 ms. El modelo mantiene una divergencia KL muy baja respecto al original en FP32 (0,0010 en WikiText-2), lo que indica una cuantización cuidadosa.

Al estar basado en Qwen3-1.7B, hereda la arquitectura transformer densa del modelo original y su licencia Apache-2.0, pero con las restricciones propias de la conversión a Core ML: requiere macOS 15 o posterior, Apple Silicon, y el runtime xyloNPU v0.4.0 o superior para ejecutarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base: Qwen/Qwen3-1.7B) convertido a Core ML para Apple Neural Engine |
| Parametros totales | 1,7 mil millones (1.7B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 2.048 tokens en total (prompt + respuesta), divididos en 4 bloques de 512 |
| Tipos de cuantizacion | Pesos en 8 bits (Core ML) |
| Idiomas soportados | No disponibles en la ficha; el modelo base Qwen3 soporta multilingue, con pruebas del autor en ingles y coreano |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML (model.mlmodel particionado en part-00 a part-03 y ane.json) |

## Arquitectura y entrenamiento

El modelo es una conversión a Core ML de Qwen/Qwen3-1.7B, un transformer denso de 1.700 millones de parámetros desarrollado por el equipo Qwen (Alibaba). No se han publicado detalles específicos del entrenamiento de Qwen3-1.7B en la información disponible de esta ficha, por lo que se remite a la model card del modelo original. La conversión de Xylolabs no reentrena el modelo: cuantiza los pesos a 8 bits y los empaqueta para el Apple Neural Engine mediante su pipeline basado en tensix-bfp-gptq.

La innovación técnica destacable de esta conversión es la gestión de la caché KV dividida en cuatro bloques de 512 tokens, donde cada paso de decodificación lee únicamente los bloques en uso, lo que mejora el rendimiento en contextos largos (de 29 tokens/s en el primer bloque a 25 tokens/s en el último). El runtime xyloNPU ejecuta la inferencia sin el paso de razonamiento del modelo original (thinking mode desactivado) y con decodificación greedy (selección del token más probable). La precisión medida frente al original en FP32 es muy alta: divergencia KL de 0,0010 en WikiText-2 con un 98,6% de coincidencia en el token más probable, y 0,0009 en Wikipedia en coreano con un 98,2% de coincidencia.

## Capacidades

- Generación de texto y conversación multi-turno en el formato OpenAI chat completions (vía `xylo-npu serve`).
- Razonamiento y respuesta a preguntas generales, heredadas de Qwen3-1.7B.
- Capacidades multilingües del modelo base; el autor valida precisión en inglés y coreano.
- Decodificación greedy (sin muestreo ni thinking mode en la inferencia con xyloNPU).
- Servidor HTTP compatible con la API de OpenAI en `http://127.0.0.1:8000/v1`.
- Ejecución en local sin conexión, aprovechando el Neural Engine del chip Apple.
- Limitación importante: ventana de 2.048 tokens compartida entre prompt y respuesta, insuficiente para tareas que requieran contextos extensos.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar conversaciones breves de hasta 2.048 tokens totales a 29 tokens/s en un Mac mini M4, con latencia de primer token de 48 ms, adecuado para preguntas puntuales sin depender de la nube.
- Autocompletado y generación de texto en aplicaciones de escritorio nativas de macOS: al integrarse como Core ML, se puede empaquetar dentro de una app sin framework Python y ejecutarse íntegramente en el Neural Engine.
- Prototipado de chatbots en Apple Silicon sin GPU: útil para desarrolladores que quieren evaluar el comportamiento de un LLM de 1.7B en local antes de pasar a soluciones escalables con vLLM o llama.cpp.
- Tareas de clasificación y respuesta corta enriqueciendo pipelines existentes: la API compatible con OpenAI permite sustituir llamadas a endpoints remotos por un servicio local en `127.0.0.1:8000`.
- Desarrollo de agentes y automatizaciones en entornos con privacidad estricta: al ejecutarse en el dispositivo no se envía información a servicios externos, útil para resúmenes de documentos personales de hasta ~1.700 tokens de contenido.
- Educación y demos técnicas sobre inferencia en NPUs: el runtime xyloNPU permite mostrar cómo se compila y ejecuta un transformer en el Neural Engine de Apple, con métricas de KL y tokens/s controladas.
- Aplicaciones de traducción e interacción en inglés/coreano: la validación del autor en Wikipedia en coreano (KL 0,0009) sugiere buen comportamiento en tareas multilingües acotadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la información disponible. El autor proporciona métricas propias de velocidad y fidelidad a la cuantización:

| Metrica | Valor |
|---|---|
| Tokens/s (0-512 tokens de contexto) | 29 tokens/s |
| Tokens/s (513-1.024 tokens) | 27 tokens/s |
| Tokens/s (1.025-1.536 tokens) | 26 tokens/s |
| Tokens/s (1.537-2.048 tokens) | 25 tokens/s |
| Velocidad de lectura del prompt (hasta 512 tokens) | 1.488 tokens/s |
| Velocidad de lectura del prompt (1.537-2.048 tokens) | 1.020 tokens/s |
| Latencia del primer token (Mac mini M4, pregunta corta) | 48 ms |
| Divergencia KL vs. FP32 (WikiText-2) | 0,0010 |
| Coincidencia token más probable (WikiText-2) | 98,6% |
| Divergencia KL vs. FP32 (Wikipedia coreano) | 0,0009 |
| Coincidencia token más probable (Wikipedia coreano) | 98,2% |

Los datos de velocidad fueron medidos en un Mac mini con chip M4. No se especifica el chip exacto del Mac mini ni la RAM instalada.

## Requisitos de hardware

- Diseñado exclusivamente para Apple Silicon (Neural Engine); no se puede ejecutar en GPUs NVIDIA ni AMD con este empaquetado.
- Requiere macOS 15 o posterior.
- Repo de 2,1 GB en disco; el autor recomienda unos 19 GB libres adicionales para las copias que macOS compila para el Neural Engine.
- Rendimiento de referencia: Mac mini M4 con 29 tokens/s y latencia de primer token de 48 ms.
- No cabe en GPUs de consumo estándar (RTX 4090, etc.) con este formato; para esas plataformas habría que usar el Qwen3-1.7B original en GGUF/safetensors con llama.cpp, Ollama o vLLM.
- Opciones de despliegue: runtime propio xyloNPU (v0.4.0 o superior) con comandos `xylo-npu fetch`, `xylo-npu run` y `xylo-npu serve`. No es compatible con vLLM, llama.cpp, Ollama ni TGI en el formato Core ML.
- Requisitos adicionales del runtime: Python 3.14, `uv` y Rust 1.100 o superior.
- El primer arranque tarda cerca de un minuto mientras macOS prepara el modelo para el Neural Engine; los arranques posteriores tardan unos 2 segundos.
- Durante los primeros ~3 minutos tras el primer arranque, las respuestas que superen 512 tokens pueden pausarse hasta 20 segundos mientras el runtime prepara el resto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-1.7B-CoreML | 1,7B | 2.048 tokens (prompt + respuesta) | Core ML, Apple Neural Engine | Apache-2.0 | Decodificación greedy, sin thinking; 29 tokens/s en M4 |
| Qwen/Qwen3-1.7B (original) | 1,7B | Superior al límite de esta conversión (consultar model card original) | Safetensors / PyTorch | Apache-2.0 | Modelo base; soporta thinking mode y muestreo |
| Qwen3-4B-CoreML u otras conversiones Core ML | 4B | No disponible | Core ML | Apache-2.0 | Mayor capacidad pero requisitos de memoria y latencia superiores |
| Llama-3.2-1B-Instruct | 1,24B | Mayor (según model card) | Safetensors / GGUF | Llama 3.2 Community License | Alternativa de tamaño similar, no optimizada para ANE |

No se dispone de más comparativas publicadas en la información disponible.

## Limitaciones y advertencias

- Solo funciona en Apple Silicon con macOS 15 o posterior; no es portable a Linux, Windows ni GPUs convencionales.
- La ventana de contexto está limitada a 2.048 tokens compartidos entre prompt y respuesta, lo que restringe seriamente tareas de contexto largo.
- El runtime xyloNPU ejecuta sin thinking mode y siempre de forma greedy, por lo que no se reproduce la calidad máxima del Qwen3-1.7B original (no hay muestreo ni razonamiento explícito).
- Requiere la versión v0.4.0 o superior de xyloNPU; builds anteriores de los archivos son incompatibles (changelog del 2026-12-27).
- El primer arranque es lento (~1 minuto) y las respuestas largas pueden pausarse hasta 20 segundos durante los primeros minutos.
- Consumo de disco elevado: 2,1 GB del repo más hasta ~19 GB de copias compiladas por macOS; si falta espacio, macOS las elimina y el siguiente arranque vuelve a ser lento.
- Riesgo de alucinación propio de un LLM de 1,7B; la cuantización a 8 bits introduce desviaciones mínimas (KL 0,0010) pero medibles.
- Licencia Apache-2.0 permite uso comercial, pero el autor incluye un archivo NOTICE que conviene revisar.
- La ficha del modelo no declara oficialmente la lista de idiomas soportados; aunque el modelo base es multilingüe, el autor solo valida calidad en inglés y coreano.
- No hay benchmarks estandarizados publicados (MMLU, HumanEval, GSM8K) para esta conversión, por lo que la evaluación de calidad debe basarse en las métricas de fidelidad respecto al FP32.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-1.7B-CoreML
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/qwen3-1.7b-coreml/
- Repositorio xyloNPU: https://github.com/XylolabsInc/xyloNPU
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmark detallado (BENCHMARKS.md): https://huggingface.co/Xylolabs/Qwen3-1.7B-CoreML/blob/main/BENCHMARKS.md
- Aviso de licencia (NOTICE): https://huggingface.co/Xylolabs/Qwen3-1.7B-CoreML/blob/main/NOTICE
