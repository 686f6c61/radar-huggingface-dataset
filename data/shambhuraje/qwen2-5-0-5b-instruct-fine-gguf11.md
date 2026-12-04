# shambhuraje/qwen2.5-0.5b-instruct-fine-GGUF11

## Resumen

Este repositorio contiene un ajuste fino ligero del modelo Qwen2.5-0.5B-Instruct, desarrollado por el usuario shambhuraje. Se trata de un experimento de QLoRA de 4 bits sobre el conjunto de datos yahma/alpaca-cleaned, convertido posteriormente a formato GGUF con cuantización Q4_K_M para su uso con llama.cpp, Ollama y LM Studio. El entrenamiento consistió en apenas 50 pasos con un tamaño de lote efectivo de 8, lo que supone aproximadamente 400 ejemplos vistos, una fracción mínima del dataset completo.

El modelo base Qwen2.5-0.5B-Instruct es un transformer decoder-only de 494 millones de parámetros desarrollado por el equipo Qwen de Alibaba, orientado a instrucciones y con capacidades conversacionales. Este ajuste concreto no introduce cambios arquitectónicos: hereda la estructura del modelo original y solo modifica los pesos mediante LoRA de bajo rango fusionado posteriormente.

La relevancia de esta ficha es acotada: se trata de un artefacto experimental, no de un modelo de producción. Su interés principal radica en demostrar el flujo completo de ajuste fino con Unsloth en hardware de consumo (una RTX 2050 con 4 GiB de VRAM) y exportación a GGUF, más que en ofrecer mejoras sustanciales de calidad sobre el modelo base. El autor lo describe explícitamente como un experimento ligero, no como un modelo intensamente ajustado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 494.032.768 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base; 2.048 tokens en el ejemplo de uso del README; 512 tokens durante el entrenamiento |
| Tipos de cuantizacion | Q4_K_M (unica publicada en el repo) |
| Idiomas soportados | en, hi (segun la model card); el modelo base soporta mas idiomas |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |
| Tamano del repositorio | 0,4 GB |
| Tamano del archivo GGUF | 398 MB (Q4_K_M) |
| Metodo de ajuste | QLoRA 4-bit con Unsloth |
| Dataset de entrenamiento | yahma/alpaca-cleaned (train split) |
| Pasos de entrenamiento | 50 |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-0.5B-Instruct es un transformer decoder-only con atención de múltiples cabezas, normalización RMSNorm y activación SwiGLU, tal como corresponde a la familia Qwen2. El ajuste fino se realizó con QLoRA de 4 bits usando la librería Unsloth, con el modelo base cargado en cuantización bnb-4bit. Los adaptadores LoRA se fusionaron con los pesos base antes de la conversión a GGUF.

Los hiperparámetros documentados son: 50 pasos de entrenamiento, tamaño de lote 2 con acumulación de gradiente de 4 (lote efectivo 8), longitud de contexto de 512 tokens, tasa de aprendizaje 2e-4 y valores por defecto de Unsloth Studio. El entrenamiento se ejecutó en una NVIDIA GeForce RTX 2050 con 4 GiB de VRAM. No se menciona el rango de LoRA, el alpha ni los módulos objetivo. No hay evidencia de RLHF, DPO ni etapas de alineación adicionales más allá de las ya presentes en el modelo base. La conversión a GGUF se realizó con el formato Q4_K_M, que cuantiza la mayoría de pesos a 4 bits con algunos tensores críticos en 6 bits.

## Capacidades

- Generación de texto conversacional en inglés e hindi, con formato instrucción/respuesta al estilo Alpaca.
- Seguimiento de instrucciones simples de un solo turno.
- Conversación multi-turno mediante el formato de chat de Qwen2 (etiquetas especiales de rol).
- Capacidades heredadas del modelo base Qwen2.5-0.5B-Instruct, aunque potencialmente alteradas por el ajuste.
- No se documenta soporte de tool calling ni function calling en este ajuste concreto.
- No se documenta soporte de agentes ni razonamiento multi-paso; el modelo base es débil en esta área por su tamaño.
- No dispone de visión, audio ni modo de razonamiento extendido.
- Inferencia en CPU o GPU de 4 GB gracias al formato GGUF Q4_K_M.

## Casos de uso

- Asistente local de bajo consumo: desplegado con Ollama o llama.cpp en un portátil sin GPU dedicada, el modelo ocupa 398 MB y puede responder a consultas simples con latencia baja, adecuado para prototipos y demos offline.
- Experimentación educativa con QLoRA: sirve como ejemplo reproducible de un pipeline completo de ajuste fino (Unsloth, fusión de adaptadores, conversión a GGUF) para quienes aprenden a personalizar modelos pequeños.
- Generación de texto corto en aplicaciones embebidas: por su tamaño reducido, puede integrarse en dispositivos con recursos limitados para tareas de completado de texto o respuestas breves.
- Pruebas de formato de chat: útil para validar plantillas de conversación y pipelines de inferencia antes de migrar a modelos mayores de la misma familia.
- Base para nuevos ajustes: al estar en formato GGUF y derivar del modelo base público, puede servir como punto de partida para experimentos adicionales de fine-tuning.
- Chatbot de demostración en inglés o hindi: para escenarios de prueba donde la calidad no es crítica y se prioriza el coste cero de infraestructura.
- Evaluación comparativa de cuantizaciones: permite medir el impacto de Q4_K_M frente al modelo base en tareas de instrucción simple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que el modelo no fue evaluado en benchmarks formales.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB con cuantización Q4_K_M (archivo de 398 MB más overhead de contexto).
- Cabe en cualquier GPU de consumo, incluidas GTX 1050, RTX 2050, RTX 3050 y superiores; también funciona en CPU.
- GPU recomendadas: no requiere GPU dedicada; una RTX 2050 de 4 GiB fue suficiente para el entrenamiento, y la inferencia es aún más ligera.
- Opciones de despliegue: llama.cpp (llama-cli con `--jinja`), Ollama (`ollama run hf.co/shambhuraje/qwen2.5-0.5b-instruct-fine-GGUF11:Q4_K_M`), LM Studio, Jan y llama-cpp-python.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera un throughput alto en CPU moderna, pero no hay cifras publicadas.
- Contexto de inferencia: el ejemplo del README usa `n_ctx=2048`, aunque el modelo base admite hasta 32.768 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este ajuste (qwen2.5-0.5b-instruct-fine-GGUF11) | 494 M | 32.768 (base) | GGUF Q4_K_M | Apache-2.0 | Ajuste ligero de 50 pasos sobre Alpaca-cleaned |
| Qwen/Qwen2.5-0.5B-Instruct | 494 M | 32.768 | safetensors, GGUF | Apache-2.0 | Modelo base oficial, sin ajuste adicional |
| Qwen/Qwen2.5-1.5B-Instruct | 1.540 M | 32.768 | safetensors, GGUF | Apache-2.0 | Mayor capacidad, requiere más recursos |
| TinyLlama-1.1B-Chat | 1.100 M | 2.048 | safetensors, GGUF | Apache-2.0 | Alternativa pequeña orientada a chat |

No se dispone de datos de benchmarks comparativos para este ajuste concreto. La comparación se limita a parámetros, contexto, formato y licencia.

## Limitaciones y advertencias

- Con 0,5B parámetros, el modelo es débil en razonamiento multi-paso, matemáticas y recuperación de hechos; el autor lo advierte explícitamente.
- Riesgo elevado de alucinación; no apto para consejo médico, legal o financiero.
- Entrenamiento muy corto (50 pasos, ~400 ejemplos) y contexto de entrenamiento de solo 512 tokens, lo que limita la generalización del ajuste.
- La cuantización Q4_K_M introduce pérdida de calidad adicional respecto a los pesos originales.
- El ajuste puede degradar capacidades del modelo base (por ejemplo, coherencia en contextos largos o multilingüismo más allá de inglés e hindi).
- La model card declara solo en e hi, aunque el modelo base soporta más idiomas; el ajuste puede haber reducido el rendimiento en otros.
- Licencia Apache-2.0 permite uso comercial, pero el modelo no está validado para producción.
- No hay evaluación formal de sesgos ni de seguridad.
- El autor lo describe como experimento ligero, no como modelo intensamente ajustado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shambhuraje/qwen2.5-0.5b-instruct-fine-GGUF11
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Unsloth: https://github.com/unslothai/unsloth
- Demo (referenciada pero no confirmada en el README): https://huggingface.co/spaces/shambhuraje/qwen2.5-0.5b-demo
