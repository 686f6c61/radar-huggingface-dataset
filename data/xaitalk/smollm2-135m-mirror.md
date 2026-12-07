# xaitalk/smollm2-135m-mirror

## Resumen

xaitalk/smollm2-135m-mirror es un espejo (mirror) byte a byte del modelo SmolLM2-135M publicado por Hugging Face TB (HuggingFaceTB). No se trata de un modelo nuevo ni de un fine-tuning: el autor del repositorio, xaitalk, copia los ficheros del repositorio oficial en la revisión `93efa2f097d58c2a74874c7e644dbc9b0cee75a2` y verifica su integridad mediante SHA-256. La model card indica que la fuente autoritativa es el repositorio del publicador y que este espejo solo debe usarse como respaldo cuando el original no esté accesible.

El modelo subyacente es SmolLM2-135M, un transformer decoder-only de tipo Llama con 134.515.008 parámetros, entrenado por Hugging Face TB con un enfoque centrado en datos (data-centric) descrito en el paper arXiv:2502.02737. Está pensado para generación de texto en entornos con recursos muy limitados: cabe en CPU, en GPUs de gama baja y en dispositivos móviles, y sirve como base para experimentación, fine-tuning y despliegues de baja latencia.

La relevancia de este repositorio concreto es limitada: al ser una copia sin modificaciones, sus capacidades y limitaciones son exactamente las de SmolLM2-135M. Su interés práctico reside en la verificación criptográfica de los ficheros y en la disponibilidad de una réplica con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (estilo Llama) |
| Parametros totales | 134.515.008 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo original SmolLM2 soporta hasta 8192 tokens, segun la documentacion del publicador, no verificable en esta ficha) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (los pesos se distribuyen en safetensors; admite cuantizacion posterior a GGUF/INT8/INT4 mediante herramientas externas) |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas; el modelo original esta entrenado mayoritariamente en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fichero unico `model.safetensors`, repo de 0.3 GB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only con atención causal, en la línea de la familia Llama (el tag del repositorio es `llama`). El repositorio espejo no aporta detalles adicionales de entrenamiento: toda la información procede del paper citado, *SmolLM2: When Smol Goes Big — Data-Centric Training of a Small Language Model* (arXiv:2502.02737), que describe el entrenamiento del modelo original con un énfasis explícito en la curación y composición del dataset más que en el aumento de parámetros.

No se dispone en la información proporcionada de datos concretos sobre número de tokens de entrenamiento, composición del dataset, ni sobre si se aplicaron fases de RLHF o DPO. Cualquier cifra al respecto debe consultarse en el paper original y en la model card del repositorio `HuggingFaceTB/SmolLM2-135M`, que este espejo incluye íntegra como `README-upstream.md`. La innovación técnica destacable del repositorio es la verificación por SHA-256 de cada fichero frente a la revisión del publicador, lo que garantiza que los bytes son idénticos.

## Capacidades

- Generación de texto autoregresiva en inglés principalmente, con capacidad multilingüe limitada y no documentada en esta ficha.
- Razonamiento básico y respuesta a preguntas simples, acorde a un modelo de 135M de parámetros.
- Generación de código muy limitada; no es un modelo adecuado para tareas de programación complejas.
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No dispone de visión, audio ni modo de razonamiento extendido (thinking mode).
- Adecuado como modelo base para fine-tuning y para tareas de completado de texto de baja complejidad.

## Casos de uso

- Completado de texto en local: el modelo cabe en menos de 1 GB en FP32 y en torno a 300 MB en cuantización de 8 bits, por lo que puede ejecutarse en CPU para autocompletado en editores o formularios sin conexión.
- Clasificación y etiquetado de texto ligero: con fine-tuning sobre un dataset pequeño, sirve para tareas de análisis de sentimiento o categorización donde el coste por inferencia debe ser mínimo.
- Filtrado y moderación previa: al ser extremadamente rápido, puede actuar como primera capa de un pipeline que descarte contenido trivial antes de pasarlo a un modelo mayor.
- Prototipado de pipelines de NLP: permite validar infraestructura (tokenización, serving, evaluación) antes de escalar a modelos de mayor tamaño, con un coste de hardware despreciable.
- Despliegue en dispositivos de borde: su tamaño permite integrarlo en aplicaciones móviles o embebidas para generación de texto muy acotada, siempre que la calidad exigida sea baja.
- Espejo de respaldo en producción: el repositorio está pensado para servir los mismos bytes que el original cuando este no esté disponible, lo que lo hace útil en pipelines que necesitan una fuente redundante verificada por SHA-256.
- Educación e investigación: como modelo pequeño y con licencia Apache 2.0, es adecuado para estudiar el comportamiento de transformers a pequeña escala y para experimentos de interpretabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del espejo no incluye métricas y remite al repositorio del publicador y al paper arXiv:2502.02737 para cualquier dato de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,54 GB en FP32 (134,5M parámetros × 4 bytes), unos 0,27 GB en FP16/BF16 y en torno a 0,14 GB en cuantización de 4 bits.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; funciona sin problema en GTX 1650, RTX 3060, RTX 4090, A100 y H100. No requiere GPU de datacenter.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer e incluso en iGPU y CPU.
- Opciones de despliegue: transformers, llama.cpp, Ollama, vLLM y TGI son compatibles con el formato safetensors o con conversiones a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera throughput de miles de tokens por segundo en GPU moderna y decenas de tokens por segundo en CPU, pero estas cifras no están verificadas en la fuente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| xaitalk/smollm2-135m-mirror | 134,5M | no disponible | Apache 2.0 | espejo en HF |
| HuggingFaceTB/SmolLM2-135M | 134,5M | no disponible | Apache 2.0 | repositorio oficial en HF |
| Qwen2.5-0.5B | 0,5B | no disponible en esta ficha | Apache 2.0 | HF |
| TinyLlama-1.1B | 1,1B | no disponible en esta ficha | Apache 2.0 | HF |

La comparación relevante es con el repositorio oficial de SmolLM2-135M: son idénticos byte a byte, por lo que el rendimiento es el mismo. Frente a Qwen2.5-0.5B o TinyLlama-1.1B, el modelo de 135M es entre 4 y 8 veces más pequeño, lo que reduce requisitos de hardware a costa de menor calidad en tareas complejas. No se dispone de datos de benchmarks para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- El repositorio es un espejo sin modificaciones: no aporta mejoras, correcciones ni fine-tuning respecto al original.
- Alucinación: como todo modelo de 135M, tiende a generar contenido plausible pero incorrecto, especialmente en tareas de razonamiento o conocimiento factual.
- Sesgos: no documentados en la información disponible; el modelo original se entrena mayoritariamente con datos en inglés, lo que puede introducir sesgos culturales y lingüísticos.
- Limitaciones de idioma: la lista de idiomas no está declarada; el rendimiento en castellano no está garantizado y probablemente sea inferior al inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se identifican restricciones adicionales en la información disponible.
- Caveat para producción: al ser un espejo con 0 descargas y 0 likes, su mantenimiento no está garantizado; para producción conviene apuntar al repositorio oficial y usar este solo como respaldo verificado.
- La fecha de creación del repositorio (2026-12-07) y la revisión del publicador citada deben comprobarse antes de confiar en la integridad de la copia.

## Enlaces

- Repositorio espejo: https://huggingface.co/xaitalk/smollm2-135m-mirror
- Repositorio oficial del publicador: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- Paper citado: https://arxiv.org/abs/2502.02737
- Model card del publicador incluida en el espejo: `README-upstream.md` dentro del repositorio
