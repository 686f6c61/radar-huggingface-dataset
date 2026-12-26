# Xylolabs/Qwen3-1.7B-ctx1024-CoreML

## Resumen

Qwen3-1.7B-ctx1024-CoreML es una conversión a Core ML del modelo Qwen3-1.7B de Alibaba, publicada por Xylolabs y optimizada para ejecutarse en el Neural Engine de los chips Apple Silicon. El paquete emplea pesos de 8 bits (2,1 GB) y una ventana de contexto de 1.024 tokens compartida entre prompt y respuesta, con el objetivo de ofrecer inferencia local rápida en Mac.

Su relevancia radica en que permite ejecutar un modelo conversacional de 1.700 millones de parámetros sobre hardware de consumo Apple sin GPU dedicada, con latencias de 68 ms hasta el primer token (con un prompt de 25 tokens) y una velocidad de generación de 24 tokens por segundo en un Mac mini con M4. Es la variante de contexto corto de una familia de dos paquetes; la versión de 2.048 tokens ofrece más ventana a cambio de mayor latencia.

El modelo está pensado para desarrolladores que necesitan integrar generación de texto local en aplicaciones macOS mediante la herramienta xyloNPU, que expone además un servidor compatible con la API de chat de OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3), convertida a Core ML para Neural Engine |
| Parametros totales | 1.700 millones (1,7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens (prompt y respuesta combinados) |
| Tipos de cuantizacion | pesos de 8 bits |
| Idiomas soportados | no disponible en la ficha; la evaluacion incluye WikiText-2 en ingles y Wikipedia en coreano |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML (paquete .mlpackage); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es el transformer Qwen3-1.7B de Alibaba, del que este repositorio es una conversión cuantizada (relación `base_model_relation: quantized`). Xylolabs no ha reentrenado el modelo: ha transformado los pesos originales a Core ML con cuantización de 8 bits y los ha compilado para su ejecución en el Neural Engine de Apple Silicon a través de su stack xyloNPU. La model card no detalla el proceso de cuantización (no se especifica GPTQ, AWQ ni otra técnica concreta), ni datos de entrenamiento del modelo base como número de tokens o composición del dataset.

La innovación principal del paquete no está en el entrenamiento sino en la optimización de inferencia: la reducción del contexto a 1.024 tokens acelera cada paso de decodificación porque el motor lee todo el espacio reservado para tokens pasados, incluida la parte vacía. Según el autor, los pesos y las respuestas son idénticos a los de la variante de 2.048 tokens. La compilación para el Neural Engine requiere aproximadamente un minuto y medio la primera vez (macOS prepara el modelo) y unos 3 segundos en arranques posteriores.

## Capacidades

- Generación de texto conversacional y respuesta a preguntas en formato chat.
- Capacidad de razonamiento y código heredada del modelo base Qwen3-1.7B (no verificada específicamente en esta conversión).
- Multilingüismo: la evaluación de accuracy incluye inglés y coreano, lo que sugiere soporte de al menos esos idiomas, aunque la ficha no lista idiomas oficialmente.
- Servidor local compatible con la API de chat de OpenAI (`xylo-npu serve` en `http://127.0.0.1:8000/v1`).
- Ejecución local en el Neural Engine de Apple Silicon, sin GPU dedicada.
- No incluye modo de razonamiento paso a paso: según el autor, xyloNPU responde sin el paso de thinking del modelo y siempre selecciona el token más probable (decodificación greedy).
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en esta ficha.

## Casos de uso

- Asistentes conversacionales locales en macOS: el modelo puede gestionar diálogos de una o dos preguntas breves con hasta 1.024 tokens de contexto combinado, ofreciendo respuestas en unos pocos cientos de milisegundos gracias a la baja latencia del Neural Engine.
- Autocompletado y generación de texto en aplicaciones de escritorio: la latencia de 68 ms hasta el primer token permite integrar sugerencias en interfaces de usuario con la API de chat de OpenAI expuesta por `xylo-npu serve`.
- Resumen de notas e-mails breves: con un máximo de 1.024 tokens (aproximadamente 700-800 palabras en inglés), es adecuado para resumir documentos cortos sin salir del Mac.
- Pruebas y prototipado de aplicaciones de IA en local: desarrolladores que quieran validar prompts y flujos conversacionales en un Mac antes de desplegar en infraestructura mayor.
- Trabajo sin conexión con datos sensibles: al ejecutarse íntegramente en el dispositivo, es útil para aplicaciones que no pueden enviar texto a servicios en la nube.
- Clasificación y etiquetado simple de texto corto: preguntas de opción múltiple o categorización de mensajes cortos mediante prompts de chat.
- Pipelines de CI en macOS: ejecución determinista (selección greedy del token más probable) para pruebas de regresión de prompts con resultados reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (no hay valores de MMLU, HumanEval, GSM8K ni similares). La model card sí publica métricas de fidelidad respecto al modelo original Qwen3-1.7B en FP32, medidas en el Neural Engine:

| Texto | Divergencia KL respecto al original | Mismo token más probable |
|---|---:|---:|
| WikiText-2 | 0,0010 | 98,6% |
| Wikipedia en coreano | 0,0009 | 98,2% |

Métricas de latencia y throughput publicadas para un Mac mini con M4:

| Paquete | Contexto | Primer token (prompt de 25 tokens) | Primer token (prompt de 199 tokens) | Velocidad de respuesta |
|---|---:|---:|---:|---:|
| Qwen3-1.7B-CoreML | 2.048 tokens | 90 ms | 315 ms | 19 tokens/s |
| Qwen3-1.7B-ctx1024-CoreML | 1.024 tokens | 68 ms | 225 ms | 24 tokens/s |

## Requisitos de hardware

- Apple silicon con macOS 15 o posterior; el modelo está compilado para el Neural Engine, no para GPU NVIDIA ni CPU x86.
- Espacio en disco: unos 9,5 GB libres, la mayor parte para las copias que macOS compila a partir del paquete de 2,1 GB.
- El paquete de pesos ocupa 2,1 GB en formato Core ML de 8 bits.
- Latencia y throughput medidos en un Mac mini con M4: 68 ms hasta el primer token con un prompt de 25 tokens, 225 ms con uno de 199 tokens, y 24 tokens/s de generación.
- Primera carga: aproximadamente 1 minuto y 30 segundos (compilación para Neural Engine); arranques posteriores: unos 3 segundos.
- Despliegue: exclusivamente mediante la herramienta xyloNPU v0.3.0 o posterior (`xylo-npu fetch`, `xylo-npu run`, `xylo-npu serve`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Requisitos del entorno: Python 3.14 con uv y Rust 1.100 o posterior para compilar xyloNPU con la feature `ane`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---:|---|---|
| Xylolabs/Qwen3-1.7B-ctx1024-CoreML | 1,7B | 1.024 | Core ML (8 bits) | Apache-2.0 | 68 ms de latencia al primer token, 24 tokens/s (M4) |
| Xylolabs/Qwen3-1.7B-CoreML | 1,7B | 2.048 | Core ML (8 bits) | Apache-2.0 | Mismos pesos; 90 ms al primer token, 19 tokens/s (M4) |
| Qwen/Qwen3-1.7B | 1,7B | no especificado en la ficha | safetensors (FP) | Apache-2.0 | Modelo original; requiere runtime estándar, no ejecuta en Neural Engine |

## Limitaciones y advertencias

- Ventana de contexto muy corta: 1.024 tokens para prompt y respuesta juntos; los documentos largos o conversaciones de más de unos pocos turnos no caben.
- Sin modo de razonamiento: xyloNPU desactiva el paso de thinking del modelo base y usa decodificación greedy (siempre el token más probable), lo que reduce la calidad en tareas de razonamiento complejo.
- Plataforma restringida: solo funciona en Apple silicon con macOS 15 o posterior y requiere compilar xyloNPU desde el repositorio con Rust y Python 3.14.
- Sin verificación de benchmarks estándar (MMLU, HumanEval, GSM8K); solo se informa la divergencia KL frente al modelo original.
- Riesgo de alucinación inherente a un modelo de 1,7B sin mecanismos adicionales de verificación.
- Idiomas no declarados oficialmente en la ficha; el multilingüismo está respaldado solo por evaluaciones en inglés y coreano.
- Licencia Apache-2.0: permite uso comercial, con obligaciones de atribución y conservación del aviso de licencia (ver NOTICE en el repositorio).
- Dependencia de la herramienta xyloNPU, de un autor con 0 descargas y 0 likes en el modelo en el momento de la ficha; madurez del ecosistema no acreditada.
- La cuantización a 8 bits introduce un pequeño desvío respecto al modelo FP32 (divergencia KL de 0,0010 en WikiText-2), por lo que aproximadamente 1 de cada 100 tokens predichos difiere del modelo original.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-1.7B-ctx1024-CoreML
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Variante de contexto largo: https://huggingface.co/Xylolabs/Qwen3-1.7B-CoreML
- Repositorio de xyloNPU: https://github.com/XylolabsInc/xyloNPU
- Repositorio tensix-bfp-gptq (assets y documentación del autor): https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de uv: https://docs.astral.sh/uv/
