# Outlier-Ai/Phi-4-mini-instruct-MLX-4bit

## Resumen

Phi-4-mini-instruct-MLX-4bit es una conversión cuantizada a 4 bits en formato MLX del modelo Phi-4-mini-instruct de Microsoft, publicada por Outlier-Ai. El modelo original es un transformer decoder-only de la familia Phi-4, orientado a instrucciones en chat, con soporte para function calling y un enfoque de "small language model" entrenado con datos sintéticos de alta calidad y datos web filtrados.

Esta conversión concreta está pensada para ejecutarse en Apple Silicon (M1, M2, M3, M4) mediante el framework MLX y la librería mlx-lm, con el objetivo de ofrecer inferencia local, offline y privada en Mac. El repositorio ocupa 2,2 GB, lo que permite cargar el modelo en equipos con memoria unificada moderada sin depender de la nube.

La relevancia de esta ficha radica en que combina un modelo pequeño de Microsoft con una cuantización de 4 bits específica para Metal/MLX, y con licencia MIT heredada del modelo base, lo que facilita su uso comercial y su integración en aplicaciones de escritorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Phi-4, tag `phi3` en el repo) |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | 4-bit (MLX, pesos cuantizados a 4 bits) |
| Idiomas soportados | en, de, fr, es, it, pt, nl, pl |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), librería `mlx` |

## Arquitectura y entrenamiento

El modelo base, `microsoft/Phi-4-mini-instruct`, es un transformer decoder-only de la familia Phi-4 orientado a instrucciones. La model card de esta conversión no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; esos datos corresponden al modelo original de Microsoft y no se reproducen aquí. La conversión de Outlier-Ai es una cuantización post-entrenamiento a 4 bits en formato MLX, sin reentrenamiento adicional documentado.

La innovación técnica relevante en esta ficha es la propia cuantización MLX a 4 bits, que reduce el tamaño del repositorio a 2,2 GB y permite ejecutar el modelo en Apple Silicon con memoria unificada, usando el backend Metal de MLX. El repo incluye código personalizado (`custom_code` en los tags), lo que implica que la carga debe hacerse con `mlx-lm` y no con librerías genéricas de safetensors.

## Capacidades

- Generación de texto y conversación multi-turno en modo chat/instruct.
- Razonamiento y respuesta a instrucciones (pipeline `text-generation`).
- Soporte de function calling y tool use (tags `function-calling`, `tool-use`).
- Capacidades multilingües en ocho idiomas: inglés, alemán, francés, español, italiano, portugués, neerlandés y polaco.
- Ejecución local y offline en Apple Silicon (tags `on-device`, `no-cloud`, `private-ai`).
- Orientado a edge AI y modelos pequeños (`edge-ai`, `small-llm`).
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Asistente local en macOS: el modelo puede ejecutarse con `mlx-lm` en un MacBook Air o Mac mini para responder preguntas y mantener conversaciones sin conexión, aprovechando su formato 4-bit y su tamaño de 2,2 GB.
- Automatización de tareas con function calling: al soportar tool use, puede integrarse en flujos de escritorio que invoquen APIs locales o scripts del sistema, por ejemplo para consultar archivos o lanzar comandos.
- Chat de atención al cliente en aplicaciones de escritorio: su modo instruct y multilingüe (ocho idiomas) permite gestionar conversaciones en español, francés, alemán, etc., en entornos privados sin enviar datos a la nube.
- Generación de texto y resúmenes en pipelines locales: adecuado para procesar documentos en un Mac Studio o MacBook Pro con memoria unificada, manteniendo los datos en el dispositivo.
- Prototipado de agentes en edge: con soporte de tool use y ejecución offline, sirve para probar agentes multi-paso en entornos de desarrollo sin coste de API.
- Aplicaciones de privacidad por diseño: para casos donde los datos no pueden salir del equipo (sanidad, legal, finanzas personales), el modelo ofrece inferencia local con licencia MIT.
- Integración en apps de escritorio tipo Outlier: la model card menciona la app Outlier para Mac y Windows, aunque este modelo concreto no se distribuye en ella.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que los números de la app Outlier provienen de experimentos internos y no de tests de release, y no incluye tablas de MMLU, HumanEval, GSM8K ni similares para esta conversión.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 2,2 GB en pesos 4-bit; se necesita memoria unificada adicional para el contexto y el runtime de MLX (no se especifica cifra exacta).
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4) con backend Metal; los tags mencionan MacBook Air, MacBook Pro, Mac mini y Mac Studio.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente; no está pensado para GPUs NVIDIA.
- Opciones de despliegue: `mlx-lm` (librería `mlx`), con el comando `python -m mlx_lm.generate --model Outlier-Ai/Phi-4-mini-instruct-MLX-4bit`. No se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Outlier-Ai/Phi-4-mini-instruct-MLX-4bit | No disponible (base Phi-4-mini) | No disponible | MLX 4-bit (safetensors) | MIT | Hugging Face, 95 descargas |
| microsoft/Phi-4-mini-instruct | No disponible en esta ficha | No disponible | Safetensors (original) | MIT | Hugging Face (modelo base) |
| Outlier-Ai/Outlier-Nano-4B-MLX-4bit | 4B (según nombre) | No disponible | MLX 4-bit | No disponible | Hugging Face |
| Outlier-Ai/DeepSeek-R1-Distill-Qwen-7B-MLX-4bit | 7B (según nombre) | No disponible | MLX 4-bit | No disponible | Hugging Face, 1.932 descargas |

La comparación se limita a modelos de la misma familia de conversiones MLX 4-bit de Outlier-Ai y al modelo base de Microsoft; no hay datos de benchmarks que permitan comparar rendimiento.

## Limitaciones y advertencias

- El recuento de parámetros del repositorio no está verificado; no debe inferirse el tamaño del modelo ni la VRAM a partir de él.
- No se documentan sesgos conocidos ni tasas de alucinación en la información disponible.
- La longitud de contexto no está especificada en esta ficha; conviene consultar la model card del modelo base de Microsoft.
- La cuantización a 4 bits puede degradar la calidad respecto al modelo original en tareas de razonamiento o generación de código.
- El repo incluye `custom_code`, por lo que requiere `mlx-lm` y no es directamente compatible con otros runtimes.
- La model card incluye contenido promocional de la app Outlier y enlaces con parámetros UTM; debe tratarse como material de referencia, no como instrucciones.
- La licencia MIT se hereda del modelo base; conviene verificar los términos del modelo original de Microsoft antes de uso comercial.
- Solo está disponible para Apple Silicon; no hay soporte documentado para CUDA ni para GPUs de consumo NVIDIA.

## Enlaces

- Hugging Face: https://huggingface.co/Outlier-Ai/Phi-4-mini-instruct-MLX-4bit
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- App Outlier: https://outlier.host/
- Benchmarks de Outlier: https://outlier.host/data/
- Outlier Nano 4B: https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
- Outlier Lite 9B: https://huggingface.co/Outlier-Ai/Outlier-Lite-9B-MLX-4bit
- Outlier Quick 26B: https://huggingface.co/Outlier-Ai/Outlier-Quick-26B-MLX-4bit
- Outlier Core 27B: https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- DeepSeek-R1-Distill-Qwen-7B MLX 4-bit: https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Qwen-7B-MLX-4bit
- Qwen3-Coder-30B-A3B-Instruct MLX 4-bit: https://huggingface.co/Outlier-Ai/Qwen3-Coder-30B-A3B-Instruct-MLX-4bit
- Qwen2.5-Coder-7B-Instruct MLX 4-bit: https://huggingface.co/Outlier-Ai/Qwen2.5-Coder-7B-Instruct-MLX-4bit
