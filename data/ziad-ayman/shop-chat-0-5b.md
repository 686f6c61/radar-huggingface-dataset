# ziad-ayman/shop-chat-0.5b

## Resumen

shop-chat-0.5b es un ajuste fino mediante LoRA de Qwen/Qwen2.5-0.5B-Instruct realizado por el usuario ziad-ayman sobre un conjunto de datos de juguete de identidad (persona): un asistente de tienda online que responde en arabe egipcio con frases cortas. El modelo se entrenó en una Colab T4 gratuita en una segunda ronda con 112 pares de conversación, 10 épocas y 280 pasos de entrenamiento. No es un modelo base nuevo ni un lanzamiento de laboratorio, sino una prueba de concepto de personalización de un transformer pequeño para un dominio y un registro lingüísticos muy concretos.

Su relevancia es fundamentalmente práctica para desarrolladores interesados en el flujo de trabajo completo de personalización: ajuste con LoRA, fusión de pesos, exportación a ONNX en float16 y despliegue en navegador. El repositorio incluye además el dataset de entrenamiento en formato JSONL y el prompt de sistema con el que se entrenaron los pares, lo que lo convierte en una plantilla reproducible para sustituir los pares por datos propios y reentrenar.

Con 0,5 mil millones de parámetros, el modelo está pensado para una única tarea conversacional con restricciones estrictas de formato e idioma, no como un asistente generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (modelo base Qwen/Qwen2.5-0.5B-Instruct) con ajuste LoRA fusionado |
| Parametros totales | ~0.5 mil millones (heredados del base Qwen2.5-0.5B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no especificada en la model card) |
| Tipos de cuantizacion | float16 (ONNX) e int8 (ONNX, compilacion antigua como respaldo CPU) |
| Idiomas soportados | Arabe egipcio (objetivo del ajuste); no se declaran otros idiomas |
| Licencia | No disponible |
| Formato de pesos | ONNX (`onnx/model_fp16.onnx`, `onnx/model_quantized.onnx`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct, un transformer denso con decodificacion autorregresiva, y aplica sobre él un ajuste LoRA para especializarlo en el rol de asistente de tienda online con respuestas breves en arabe egipcio. Tras el ajuste, los pesos LoRA se fusionaron con los del modelo base y se exportó el resultado a ONNX en precisión float16, orientado a inferencia en navegador mediante runtimes como Transformers.js u ONNX Runtime Web. Se conserva además una build int8 anterior como alternativa para CPU.

Los datos de entrenamiento son un conjunto de identidad muy pequeño: 112 pares `user`/`assistant` (archivo `data/persona_pairs.jsonl`) entrenados 10 épocas, 280 pasos en total, en una GPU T4 gratuita de Google Colab. El repo incluye el system prompt exacto (`data/system_prompt.txt`) con el que se entrenaron los pares. No se documentan tokens totales, composición del dataset, técnicas de RLHF/DPO ni innovaciones arquitectónicas adicionales. El modelo está pensado para ser reentrenado sustituyendo los pares por otros propios.

## Capacidades

- Generacion de texto conversacional en arabe egipcio con respuestas cortas.
- Diferenciacion de rol: responde como asistente de una tienda online siguiendo el system prompt de entrenamiento.
- Soporte multilingue: no declarado; el objetivo del ajuste es el arabe egipcio.
- Tool calling / function calling: no disponible (no se ha entrenado ni documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales: inferencia en navegador via ONNX (float16) y alternativa en CPU (int8).
- No se declara soporte de vision, audio ni modo "thinking".

## Casos de uso

- Chat de soporte en arabe egipcio para una tienda online: el modelo responde en frases cortas con el tono y registro entrenados, adecuado para prototipos de asistente de escaparate o SAC de bajo tráfico.
- Widget de chat embebido en navegador sin backend: gracias a `onnx/model_fp16.onnx` se puede ejecutar en cliente con ONNX Runtime Web y evitar el coste de servidor para prototipos.
- Base plantilla para personalizacion: el repo incluye `data/persona_pairs.jsonl` y `data/system_prompt.txt`; sustituyendo los pares por un dominio propio (por ejemplo, reservas, FAQ interna) se reentrena el asistente con el mismo pipeline.
- Demo de evaluacion de LoRA en T4 gratis: con 112 pares y 280 pasos, el modelo sirve para reproducir el flujo completo de ajuste, fusion y exportación a ONNX en hardware convencional.
- Fallback en CPU para entornos aislados: la build int8 permite correr el asistente en servidores sin GPU con latencia aceptable para fracciones de segundo.
- Estudio de comportamiento dialectal: útil como caso de referencia para comparar la calidad de respuestas en arabe egipcio de un 0,5B ajustado frente a modelos base mas grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~1 GB en float16 (0,5B parámetros), ~0,5 GB en int8. El repo ocupa 1,5 GB porque incluye los dos formatos.
- GPU recomendadas: cualquier GPU con >=2 GB de VRAM, incluidas T4, RTX 3050 o superiores. Cabe holgadamente en GPU consumer (RTX 3060, 4090, Apple Silicon).
- Cabe en CPU: sí, especialmente con la build int8.
- Despliegue: ONNX Runtime Web (navegador, float16), ONNX Runtime (servidor, CPU/GPU), y transformadores compatibles con el base Qwen2.5-0.5B. vLLM, llama.cpp y Ollama no aplican de forma directa al no distribuirse en GGUF.
- Latencia y throughput: no disponibles. Para un 0,5B en GPU consumer se esperan decenas de tokens/segundo, pero el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|
| shop-chat-0.5b | ~0,5B | no disponible | no disponible | ONNX | Asistente tienda en arabe egipcio (LoRA de Qwen2.5) |
| Qwen/Qwen2.5-0.5B-Instruct | ~0,5B | 32 768 (segun ficha publica de Qwen) | Apache 2.0 en el base | safetensors, GGUF, ONNX | Asistente generalista multilingue |
| Qwen2.5-1.5B-Instruct | ~1,5B | 32 768 | Apache 2.0 | safetensors, GGUF | Generalista, mas capacidad de razonamiento |

Nota: el modelo base Qwen2.5-0.5B-Instruct proporciona la misma arquitectura, mayor contexto demostrado y licencia Apache 2.0; shop-chat-0.5b solo aporta el ajuste de personalidad e idioma, con la licencia de esta variante sin declarar. Para la tarea concreta de chatbot de tienda en arabe egipcio no se dispone de benchmarks comparativos publicados.

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir uso comercial libre; hay que comprobar la del modelo base Qwen2.5-0.5B-Instruct y la del autor del ajuste antes de produccion.
- Dataset de juguete (112 pares): cobertura limitada de intenciones, alta probabilidad de respuestas genéricas o repetitivas fuera del dominio entrenado.
- Riesgo de alucinacion y de salirse del rol: un 0,5B sin RLHF explícito documentado puede inventar precios, productos o inventario si no se restringe con el system prompt.
- Idioma: entrenado solo en arabe egipcio; no se garantiza soporte de arabe fosha ni castellano ingle.
- Contexto: no se documenta longitud de ventana; conviene limitar los turnos en produccion por precaucion.
- Sin soporte de tool calling ni agentes, no apto para integraciones con APIs reales sin orquestador externo.
- Es una prueba de concepto, no un modelo de produccion: sin benchmarks ni evaluacion publicada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ziad-ayman/shop-chat-0.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Archivo de pares de entrenamiento: https://huggingface.co/ziad-ayman/shop-chat-0.5b/blob/main/data/persona_pairs.jsonl
- System prompt de entrenamiento: https://huggingface.co/ziad-ayman/shop-chat-0.5b/blob/main/data/system_prompt.txt
- Pesos ONNX float16: https://huggingface.co/ziad-ayman/shop-chat-0.5b/blob/main/onnx/model_fp16.onnx
- Pesos ONNX int8: https://huggingface.co/ziad-ayman/shop-chat-0.5b/blob/main/onnx/model_quantized.onnx
