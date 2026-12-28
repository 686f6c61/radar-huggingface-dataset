# paohenr1/qwen3-1.7b-sft

## Resumen

`paohenr1/qwen3-1.7b-sft` es un ajuste fino mediante supervisión (SFT) del modelo Qwen3-1.7B de Alibaba, publicado por el usuario paohenr1 en Hugging Face. El modelo conserva la arquitectura y los pesos de partida del Qwen3-1.7B (1.720.574.976 parámetros según los metadatos del Hub) y ha sido entrenado con la librería TRL sobre hardware `a100-large` de Hugging Face Jobs, dentro de lo que el autor etiqueta como `training-agents-course`.

Se trata de un modelo de generación de texto conversacional orientado a instrucciones, con formato de pesos safetensors compatible con `transformers` y con Text Generation Inference. Su relevancia es limitada: el repositorio tiene 7 descargas y 0 likes, la model card no documenta el conjunto de datos de entrenamiento ni hiperparámetros, y no se ha publicado la licencia ni la lista de idiomas soportados. Es, por tanto, un experimento de fine-tuning reproducible más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3-1.7B; detalles de capas y atención no disponibles en la información proporcionada) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es un modelo MoE según los metadatos) |
| Longitud de contexto | no disponible (no especificada en la model card del fine-tune) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no hay GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible (la model card incluye un campo `licence: license` sin contenido) |
| Formato de pesos | safetensors (tamaño del repo: 6,9 GB) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-1.7B`, un transformer decoder-only de 1.720.574.976 parámetros. El fine-tuning se realizó con SFT (supervised fine-tuning) usando TRL 1.20.0, Transformers 5.25.1, PyTorch 2.15.0, Datasets 5.2.0 y Tokenizers 0.23.3, ejecutado en Hugging Face Jobs sobre instancias `a100-large`. La model card no especifica el número de pasos, la tasa de aprendizaje, el número de épocas, la composición del dataset ni si se aplicaron técnicas adicionales como DPO o RLHF.

No se documenta ninguna innovación técnica propia del fine-tune: no hay información sobre decodificación especulativa, atención lineal, destilación ni cambios en la tokenización. El único dato diferencial respecto al modelo base es el procedimiento de ajuste supervisado con TRL y el contexto declarado de curso de agentes (`training-agents-course`), que sugiere datos orientados a conversación multi-turno y uso de herramientas, aunque no se aporta evidencia al respecto.

## Capacidades

- Generación de texto conversacional en formato de chat (la model card muestra un ejemplo con `pipeline("text-generation")` y mensajes con rol `user`).
- Ajuste supervisado orientado a seguir instrucciones, según la etiqueta `sft`.
- Etiquetas del repositorio que apuntan a uso con agentes y herramientas (`training-agents-course`), aunque no se documenta explícitamente soporte de tool calling ni function calling.
- Compatibilidad con Text Generation Inference y con endpoints compatibles (`text-generation-inference`, `endpoints_compatible`).
- Capacidades heredadas del modelo base Qwen3-1.7B (razonamiento, código, matemáticas, multilingüismo) no verificadas en esta ficha: la model card del fine-tune no las documenta ni incluye evaluaciones.
- Modo de razonamiento con etiquetas think: no confirmado en la información disponible para este fine-tune (sí es una característica conocida de la familia Qwen3, pero no se detalla aquí).
- Visión y audio: no disponibles.

## Casos de uso

- Prototipado de asistentes conversacionales: el modelo acepta mensajes con roles y puede integrarse en un pipeline de `transformers` para probar respuestas multi-turno en entornos de desarrollo, aprovechando su tamaño reducido (1,7B parámetros) para iterar rápido.
- Experimentación académica en fine-tuning: sirve como ejemplo reproducible de SFT con TRL y Hugging Face Jobs, útil para cursos y talleres sobre entrenamiento de agentes.
- Evaluación de técnicas de ajuste supervisado: al partir de un modelo base conocido (Qwen3-1.7B), permite comparar el efecto del SFT frente al modelo original en tareas de instrucción.
- Generación de texto en entornos con recursos limitados: con 1,7B parámetros, puede ejecutarse en GPUs de consumo para pruebas de generación de texto y resúmenes breves.
- Base para nuevos fine-tunes: el repositorio publica safetensors compatibles con `transformers`, por lo que puede usarse como punto de partida para ajustes posteriores con TRL.
- Integración en pipelines de TGI: al ser compatible con Text Generation Inference, puede desplegarse en un endpoint interno para pruebas de latencia y throughput antes de decidir si se adopta el modelo base oficial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,5-4 GB solo para pesos, más overhead de activaciones y KV cache (el tamaño del repo, 6,9 GB, incluye pesos y ficheros auxiliares).
- VRAM estimada en cuantización de 8 bits: alrededor de 2 GB de pesos; en 4 bits, alrededor de 1-1,5 GB (cuantizaciones no oficiales, no publicadas en el repo).
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y despliegue de alta concurrencia; RTX 4090, RTX 3090 o A10G para inferencia en producción moderada.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares con margen amplio; también en GPUs de 8 GB si se cuantiza.
- Opciones de despliegue: `transformers` (pipeline), Text Generation Inference (etiqueta `text-generation-inference`), y potencialmente llama.cpp/Ollama si se generan conversiones GGUF (no disponibles en el repo).
- Latencia y throughput estimados: no disponibles (no se han publicado mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| paohenr1/qwen3-1.7b-sft | 1.720.574.976 | no disponible | no disponible | Hugging Face, 7 descargas |
| Qwen/Qwen3-1.7B (modelo base) | 1.720.574.976 | no disponible en esta ficha | la del modelo base (no verificada aquí) | Hugging Face, modelo oficial |
| Otros fine-tunes SFT de Qwen3-1.7B | no disponible | no disponible | variable | Hugging Face, ecosistema comunitario |

El único comparable directo con datos verificables es el modelo base `Qwen/Qwen3-1.7B`, del que este repositorio es un fine-tune. No se dispone de información sobre benchmarks, contexto ni licencia del fine-tune que permita una comparación cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al heredar los pesos de Qwen3-1.7B, arrastra los sesgos del modelo base, no evaluados aquí.
- Riesgo de alucinación: no evaluado; el modelo no incluye métricas de fidelidad ni de tasas de error.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están especificados en la información disponible.
- Restricciones de licencia: la licencia no está declarada (el campo `licence: license` no contiene un identificador válido), por lo que no se puede confirmar el uso comercial. Debe consultarse con el autor antes de cualquier uso en producción.
- Caveat de producción: el repositorio tiene 7 descargas y 0 likes, sin documentación del dataset de entrenamiento ni de hiperparámetros; no se recomienda su uso en producción sin una evaluación propia.
- El origen del fine-tune es un curso (`training-agents-course`), lo que sugiere un contexto formativo y no un modelo validado para tareas críticas.
- No se publican cuantizaciones GGUF ni versiones optimizadas, lo que limita el despliegue en entornos sin GPUs.

## Enlaces

- Hugging Face: https://huggingface.co/paohenr1/qwen3-1.7b-sft
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio TRL: https://github.com/huggingface/trl
