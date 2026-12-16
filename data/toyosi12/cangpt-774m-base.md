# toyosi12/cangpt-774M-base

## Resumen

cangpt-774M-base (también referido como cangpt_anisole en la model card) es un modelo de lenguaje de tipo GPT-2 con 776.290.560 parámetros, publicado por el usuario toyosi12 en Hugging Face. Se trata de una conversión de un checkpoint GPT personalizado del proyecto del autor a la clase estándar `GPT2LMHeadModel` de la librería transformers, junto con su tokenizador. El modelo se entrenó sobre el dataset `anisoleai/fineweb-tokenized`.

Es relevante como ejemplo de modelo base de escala media (774M) para experimentación en generación de texto y como punto de partida para ajuste fino, pero conviene señalar que no ha recibido SFT ni instruction tuning: solo continúa texto y no sigue instrucciones ni responde preguntas. El repositorio ocupa 3,1 GB y los pesos están en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer decoder-only causal) |
| Parametros totales | 776.290.560 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GPT-2 estándar de tipo transformer decoder-only con atención causal, empaquetada como `GPT2LMHeadModel` de transformers. El checkpoint original procede de un proyecto GPT propio del autor y se convirtió a la clase estándar junto con el tokenizador, lo que facilita su carga con `AutoModelForCausalLM` y `AutoTokenizer`.

El entrenamiento se realizó sobre el dataset `anisoleai/fineweb-tokenized`, una versión tokenizada de FineWeb. La model card indica explícitamente que no se aplicó SFT ni instruction tuning, por lo que el modelo es únicamente de continuación de texto (completion-only). No se dispone de información sobre el número de tokens de entrenamiento, la composición detallada del dataset, ni sobre el uso de RLHF o DPO.

## Capacidades

- Generación de texto por continuación de prompt (completion-only).
- No sigue instrucciones ni responde preguntas de forma directa, al no haber recibido instruction tuning.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documentan capacidades especiales (modo thinking, visión, audio, etc.).

## Casos de uso

- Experimentación con modelos base de escala 774M: útil para estudiar el comportamiento de un GPT-2 de tamaño medio entrenado sobre FineWeb tokenizado, comparando perplejidad y calidad de continuación frente a GPT-2 774M original.
- Punto de partida para ajuste fino supervisado (SFT): al estar en formato estándar de transformers, se puede aplicar SFT o LoRA para convertirlo en un modelo instructivo adaptado a un dominio concreto.
- Generación de texto libre y completado de documentos: adecuado para tareas de continuación de párrafos o plantillas donde no se requiere seguimiento de instrucciones.
- Investigación sobre tokenización y datasets: el uso de `fineweb-tokenized` permite reproducir y analizar el efecto de la tokenización previa en el entrenamiento.
- Evaluación de pipelines de inferencia: sirve como modelo de pruebas para validar despliegues con text-generation-inference o endpoints compatibles, dado que el repositorio incluye el tag `text-generation-inference` y `endpoints_compatible`.
- Base para estudios de escalado y ablaciones: con 776M parámetros ofrece un punto intermedio entre GPT-2 small (124M) y large (774M) para comparaciones controladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 1,6 GB solo para los pesos (776M parámetros × 2 bytes), más overhead de activaciones y caché KV; en la práctica, entre 2 y 4 GB según longitud de secuencia y batch.
- VRAM estimada en cuantización de 8 bits: alrededor de 0,8 GB de pesos; en 4 bits, alrededor de 0,4 GB (las cuantizaciones no están documentadas por el autor, pero son aplicables con herramientas estándar).
- GPU recomendadas: cualquier GPU consumer moderna con 4 GB o más de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente; para producción a mayor escala, A100 o H100 no son necesarias pero permiten mayor throughput.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU con 4 GB o más.
- Opciones de despliegue: transformers (carga directa con `AutoModelForCausalLM`), text-generation-inference (el repo incluye tags compatibles), llama.cpp/Ollama si se convierte a GGUF, y vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| cangpt-774M-base | 776.290.560 | no disponible | no disponible | Hugging Face (toyosi12) |
| GPT-2 774M (OpenAI) | 774M | 1024 tokens | MIT | Hugging Face (openai-community/gpt2-large) |
| GPT-2 124M (OpenAI) | 124M | 1024 tokens | MIT | Hugging Face (openai-community/gpt2) |
| Pythia 1B | 1.000M | 2048 tokens | Apache 2.0 | Hugging Face (EleutherAI) |

La comparación con GPT-2 774M es la más directa por tamaño y arquitectura; sin embargo, no hay datos de benchmarks publicados para cangpt-774M-base que permitan establecer una comparación de rendimiento. La licencia del modelo no está disponible, lo que impide confirmar si es apto para uso comercial.

## Limitaciones y advertencias

- Modelo completion-only: no sigue instrucciones ni responde preguntas; usarlo en un chat o como asistente producirá resultados inadecuados.
- Riesgo de alucinación: al ser un modelo base sin alineación, puede generar texto plausible pero incorrecto sin señal de advertencia.
- Sesgos conocidos: no disponibles en la información proporcionada; al entrenarse sobre FineWeb, es esperable que herede sesgos del corpus web, aunque no está documentado.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están documentados.
- Restricciones de licencia: la licencia no está disponible, por lo que no se puede confirmar el uso comercial; conviene contactar con el autor antes de usarlo en producción.
- Caveat para producción: el modelo tiene 0 descargas y 0 likes en el momento de la ficha, sin benchmarks ni documentación de entrenamiento detallada; su madurez y fiabilidad no están validadas por la comunidad.
- No se documenta el proceso de entrenamiento (tokens, hiperparámetros, hardware), lo que dificulta la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/toyosi12/cangpt-774M-base
- Dataset de entrenamiento: https://huggingface.co/datasets/anisoleai/fineweb-tokenized
