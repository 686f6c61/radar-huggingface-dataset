# strAlnn022/atmabot-gpt2-medium-NamaKEL

## Resumen

atmabot-gpt2-medium-NamaKEL es un ajuste fino (fine-tuning) de tipo instrucción del modelo GPT-2 medium de OpenAI, publicado por el usuario strAlnn022 en Hugging Face. Se trata de un proyecto académico desarrollado para la asignatura de Aprendizaje Profundo (Projek UAS Pembelajaran Mendalam) del grupo Bherloren_Group, de la carrera de Informática de la Universitas Atma Jaya Yogyakarta. El modelo parte de la arquitectura GPT-2 medium (355 millones de parámetros) y se ha entrenado sobre el conjunto de datos yahma/alpaca-cleaned, al que el grupo añadió 35 ejemplos propios, con el objetivo de dotar al modelo base de capacidades de seguimiento de instrucciones en inglés.

El modelo se distribuye en un formato poco habitual: un state_dict de PyTorch almacenado en un fichero HDF5 (MODEL_LLM_CHAT_Bherloren_Group.h5), pensado para ser consumido por una aplicación Streamlit del propio grupo. No se trata de un modelo de propósito general orientado a producción, sino de una demostración docente de ajuste fino supervisado. Su relevancia es limitada fuera del contexto académico, pero resulta ilustrativa como ejemplo de pipeline completo de fine-tuning sobre un modelo pequeño y de licencia abierta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2 medium) |
| Parametros totales | 355 millones (355M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (contexto nativo de GPT-2 medium) |
| Tipos de cuantizacion | No disponible (solo se distribuye state_dict en HDF5) |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-NC-4.0 (uso no comercial) |
| Formato de pesos | State_dict de PyTorch en HDF5 (MODEL_LLM_CHAT_Bherloren_Group.h5) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura GPT-2 medium: un transformer decoder-only con 24 capas, 16 cabezas de atención, dimensión de embedding de 1024 y 355 millones de parámetros, con un contexto máximo de 1024 tokens. El ajuste fino se realizó sobre el dataset yahma/alpaca-cleaned (instrucciones en inglés) complementado con 35 ejemplos adicionales creados por el grupo. No se especifica el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO; tampoco se documenta el esquema de hiperparámetros (learning rate, épocas, batch size).

Los únicos datos de entrenamiento reportados son las pérdidas: mejor pérdida de validación de 1,8896 y pérdida de test de 1,859. El autor indica además una puntuación media de 3,21 sobre 5 en una evaluación LLM-as-a-judge realizada sobre 200 preguntas de test. No se documenta ninguna innovación técnica destacable (sin decodificación especulativa, atención lineal ni mecanismos híbridos).

## Capacidades

- Generación de texto en inglés condicionada a instrucciones (instruction following básico).
- Respuestas a preguntas y completado de texto en formato instrucción.
- Capacidad limitada de razonamiento y matemáticas, propia de un modelo de 355M entrenado sobre un dataset pequeño.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües no disponibles: el modelo está entrenado únicamente en inglés.
- No se documentan capacidades especiales (modo thinking, visión, audio).

## Casos de uso

- Demostración académica de fine-tuning: el modelo sirve como ejemplo reproducible de ajuste fino supervisado sobre GPT-2 medium con el dataset Alpaca cleaned, útil en docencia universitaria para ilustrar el pipeline completo (preparación de datos, entrenamiento, evaluación con LLM-as-a-judge y despliegue en Streamlit).
- Prototipado rápido de chatbots de instrucciones en inglés: al estar ajustado para seguir instrucciones, puede emplearse en un entorno de laboratorio para generar respuestas conversacionales básicas con un coste computacional mínimo (355M parámetros).
- Evaluación de técnicas de prompting sobre modelos pequeños: permite estudiar cómo responde un modelo de 355M a distintas plantillas de instrucción y comparar su comportamiento frente a modelos base sin ajuste.
- Generación de texto de bajo coste en entornos sin GPU dedicada: al tratarse de un modelo de 355M, puede ejecutarse en CPU o en GPUs de gama de entrada, lo que lo hace adecuado para pruebas locales de generación de texto en inglés.
- Base para experimentos de investigación educativa: el modelo puede servir como punto de partida para estudiar el efecto de añadir ejemplos propios (los 35 ejemplos del grupo) al dataset Alpaca cleaned y medir el impacto en la pérdida de validación.
- Integración en una aplicación Streamlit de demostración: el formato HDF5 del state_dict está pensado para cargarse directamente en la app del grupo, por lo que puede reutilizarse como backend de una demo interactiva de chat en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos reportados por el autor son:

| Metrica | Valor |
|---|---|
| Mejor pérdida de validación | 1,8896 |
| Pérdida de test | 1,859 |
| LLM-as-a-judge (0–5, 200 preguntas) | 3,21 |

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 1,4 GB para los pesos (355M × 4 bytes), más overhead de activaciones y KV cache; en la práctica, alrededor de 2 GB.
- VRAM estimada en fp16: aproximadamente 0,7 GB para los pesos, más overhead; en torno a 1–1,5 GB en total.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo cabe holgadamente en una RTX 3060, RTX 4090, A100 o H100, aunque estas últimas están sobredimensionadas para este tamaño.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (GTX 1650 en adelante) e incluso en CPU.
- Opciones de despliegue: el formato HDF5 del state_dict requiere cargarlo con PyTorch y reconstruir el modelo GPT-2 medium; no se distribuyen pesos en GGUF ni safetensors, por lo que llama.cpp, Ollama o vLLM no son directamente aplicables sin una conversión previa. La aplicación de referencia es Streamlit.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| atmabot-gpt2-medium-NamaKEL | 355M | 1024 | CC-BY-NC-4.0 | Hugging Face (state_dict HDF5) |
| openai-community/gpt2-medium (base) | 355M | 1024 | MIT | Hugging Face (safetensors) |
| Modelos Alpaca fine-tuned sobre GPT-2 medium | 355M | 1024 | Variable (según autor) | Hugging Face |
| Modelos de instrucciones de 1–3B (p. ej. TinyLlama, Phi-2) | 1B–3B | 2048–4096 | Variable | Hugging Face |

El modelo se sitúa en la misma categoría que el GPT-2 medium original, del que hereda arquitectura y tamaño, pero con la diferencia de que ha sido ajustado para seguir instrucciones. Frente a modelos de instrucciones más modernos de 1–3B parámetros, presenta un contexto más corto (1024 tokens) y una capacidad de razonamiento claramente inferior, además de una licencia no comercial que restringe su uso.

## Limitaciones y advertencias

- Licencia CC-BY-NC-4.0: prohíbe el uso comercial del modelo; solo es apto para fines educativos, de investigación o personales no comerciales.
- Sesgos conocidos: al derivar de GPT-2 medium y entrenarse sobre Alpaca cleaned (en inglés), hereda los sesgos del modelo base y del dataset; no se documenta ningún análisis de sesgo.
- Riesgo de alucinación: alto, propio de un modelo de 355M con ajuste fino sobre un dataset pequeño; la puntuación media de 3,21 sobre 5 en LLM-as-a-judge indica una calidad moderada.
- Limitaciones de contexto: ventana máxima de 1024 tokens, insuficiente para tareas que requieran contexto largo.
- Limitaciones de idioma: entrenado únicamente en inglés; no se garantiza un rendimiento aceptable en castellano ni en otros idiomas.
- Formato de pesos no estándar: el state_dict en HDF5 no es directamente compatible con las herramientas habituales de despliegue (vLLM, llama.cpp, Ollama, TGI); requiere conversión manual.
- Caveat para producción: se trata de un proyecto académico sin documentación de hiperparámetros, sin evaluación en benchmarks estándar y con muy pocas descargas y likes; no se recomienda su uso en entornos productivos.
- No se documenta el proceso de entrenamiento (épocas, learning rate, hardware), lo que dificulta la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/strAlnn022/atmabot-gpt2-medium-NamaKEL
- Modelo base: https://huggingface.co/openai-community/gpt2-medium
- Dataset: https://huggingface.co/datasets/yahma/alpaca-cleaned
