# prabanta-dev/Ternary-Bonsai-2-27B-JNS

## Resumen

Ternary-Bonsai-2-27B-JNS es una conversión al formato JNS del modelo Ternary-Bonsai-2-27B de PrismML, un transformer de 27.000 millones de parámetros con pesos ternarios (PTQ1_0) derivado de Qwen3.8-27B. La conversión la mantiene el desarrollador prabanta-dev y está pensada exclusivamente para Janas-LLM, un motor de inferencia escrito en C que funciona en CPU, GPU (Vulkan) e NPU de Intel, orientado a equipos de consumo sin aceleradores dedicados.

El interés del artefacto no reside en el modelo en sí, sino en el formato y el motor: los pesos ternarios comprimen el modelo hasta unos 5,95 GB, lo que permite ejecutarlo en un portátil con 8 GB de memoria. El autor reporta 10,11 tokens/s en la CPU de un Core Ultra 9 185H (12,07 con predicción multi-token) frente a 5,23 y 8,02 de openset-llm en las mismas condiciones, y una coincidencia del token más probable con llama.cpp en 64 de 64 posiciones sobre el fichero Q2_0 de PrismML.

Se trata de un repositorio de conversión, no de un modelo nuevo: no aporta entrenamiento propio ni ajuste fino, y su relevancia es práctica para quien quiera ejecutar un modelo de 27B en hardware modesto con un motor alternativo a llama.cpp. La licencia Apache 2.0 se hereda de PrismML y de Qwen (Alibaba Cloud).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.8-27B) con pesos ternarios PTQ1_0 y bloque de predicción multi-token |
| Parametros totales | 27.000 millones (aproximado, según denominación del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternaria PTQ1_0 (trits y escalas); bloque MTP en Q4_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | JNS (dos ficheros: `bonsai-2-27b-ptq1_p.jns` de 5,95 GB y `bonsai-2-27b-mtp-qwen3.8.jns` de 0,28 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de Qwen3.8-27B (Alibaba Cloud) cuantizado a pesos ternarios por PrismML mediante su herramienta Bonsai. La conversión a JNS reorganiza los trits y escalas en paneles de ocho filas (formato PTQ1_P de Janas) para todas las matrices excepto el embedding de tokens; el motor calcula las mismas sumas que con el layout original de PrismML. El resto de tensores del GGUF se reubican en las regiones propias de JNS.

El bloque de predicción multi-token (MTP) procede de Qwen3.8-27B, en la cuantización Q4_0 publicada por unsloth, sin rotar, y se combina con el embedding y la cabeza de salida del propio modelo en la base rotada de Bonsai, que el motor revierte. No hay entrenamiento adicional ni ajuste fino: es una conversión de formato con verificación de equivalencia numérica (diferencia media de 0,016 en logits frente a llama.cpp y coincidencia del token más probable en 64 de 64 posiciones).

## Capacidades

- Generación de texto y razonamiento, heredados del modelo base Qwen3.8-27B.
- Modo de razonamiento activable o desactivable (etiquetas think) según el formato de chat del modelo.
- Soporte de herramientas (tool calling) en el chat de Janas-LLM.
- Predicción multi-token para acelerar la decodificación.
- Capacidades de visión del modelo base no soportadas por Janas-LLM en esta versión.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia local en portátiles sin GPU: el modelo cabe en 8 GB de memoria y rinde entre 7,29 y 10,11 tokens/s en CPU, lo que permite asistentes de texto offline en equipos de consumo.
- Despliegue en CPU con predicción multi-token: activar el bloque MTP eleva el rendimiento a 9,45-12,07 tokens/s, útil para generación interactiva en entornos sin acelerador.
- Ejecución en NPU de Intel: Janas-LLM soporta la NPU además de CPU y Vulkan, lo que permite aprovechar hardware integrado en portátiles modernos.
- Sustitución de llama.cpp en flujos existentes: la equivalencia de logits verificada facilita migrar prompts y configuraciones sin cambiar el comportamiento del modelo.
- Prototipado de agentes con tool calling en local: el soporte de herramientas del chat de Janas permite construir flujos multi-paso sin depender de la nube.
- Evaluación comparativa de motores de inferencia: los datos de throughput publicados sirven para comparar Janas-LLM con openset-llm y llama.cpp en el mismo hardware.

## Benchmarks y rendimiento

| Métrica (Core Ultra 9 185H, DDR5-5600, codicioso, 128 tokens) | Janas-LLM | openset-llm |
|---|---:|---:|
| Respuesta, tokens/s | 10,11 | 5,23 |
| Respuesta con predicción multi-token, tokens/s | 12,07 | 8,02 |
| Prompt, tokens/s | 25,1-25,6 | 21,4 |
| 8 GB de memoria, 8 hilos: respuesta | 7,29 | 5,26 |
| 8 GB de memoria, 8 hilos: respuesta con MTP | 9,45 | 7,94 |
| 8 GB de memoria, 8 hilos: prompt | 18,2-18,7 | 14,6 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: unos 6,2 GB para los dos ficheros JNS; el autor reporta funcionamiento con 8 GB de memoria.
- CPU: Intel Core Ultra 9 185H como referencia medida; se recomienda DDR5-5600 y 8 hilos para los valores publicados.
- GPU: soporte Vulkan en Janas-LLM; no se especifican modelos concretos de GPU.
- NPU: soporte de NPU de Intel en Janas-LLM.
- Cabe en hardware de consumo: sí, en portátiles con 8 GB de memoria; no requiere GPU dedicada.
- Despliegue: exclusivamente Janas-LLM (Linux, Windows, macOS) mediante `janas-get` y `janas-chat`; no es compatible con llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput: 10,11 tokens/s de respuesta y 25,1-25,6 tokens/s de prompt en el hardware de referencia; 7,29 y 18,2-18,7 respectivamente con 8 GB y 8 hilos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Motor |
|---|---|---|---|---|---|
| Ternary-Bonsai-2-27B-JNS | 27B (ternario) | no disponible | JNS | Apache 2.0 | Janas-LLM |
| Ternary-Bonsai-2-27B-gguf (PrismML) | 27B (ternario) | no disponible | GGUF | Apache 2.0 | llama.cpp y compatibles |
| Qwen3.8-27B (base) | 27B | no disponible | safetensors/GGUF | Apache 2.0 | múltiples |

La comparación de rendimiento disponible se limita a los datos del autor frente a openset-llm en el mismo hardware; no hay datos de calidad comparada con los modelos alternativos.

## Limitaciones y advertencias

- Solo es legible por Janas-LLM; no funciona con llama.cpp, vLLM, Ollama ni otras herramientas habituales.
- Es una conversión de formato, no un modelo entrenado: hereda todos los sesgos y limitaciones de Qwen3.8-27B.
- Riesgo de alucinación propio de un modelo de 27B cuantizado de forma agresiva a pesos ternarios; no se han publicado evaluaciones de calidad.
- Las capacidades de visión del modelo base no están soportadas por el motor.
- Longitud de contexto e idiomas soportados no documentados en la información disponible.
- Los pesos son de PrismML y Alibaba Cloud; el repositorio no está afiliado ni respaldado por ellos. La licencia Apache 2.0 permite uso comercial, pero conviene conservar `LICENSE` y `NOTICE.txt`.
- Janas-LLM está bajo GPL-3.0-or-later, lo que puede afectar a la distribución conjunta del motor con productos propietarios.
- Los datos de rendimiento provienen de una única ejecución por prompt y no de una batería estadística.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/prabanta-dev/Ternary-Bonsai-2-27B-JNS
- Modelo base en GGUF: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Repositorio de Janas: https://github.com/prabanta-dev/janas
- Releases de Janas-LLM: https://github.com/prabanta-dev/janas/releases/latest
- README de Janas: https://github.com/prabanta-dev/janas#readme
- Bloque MTP de Qwen3.8-27B (unsloth): https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
