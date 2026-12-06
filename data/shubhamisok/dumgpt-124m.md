# shubhamisok/DumGPT-124M

## Resumen

DumGPT-124M es un modelo de lenguaje de tipo GPT-2 entrenado desde cero por el desarrollador independiente shubhamisok. Se trata de una reproduccion a pequena escala de la arquitectura GPT-2, con 124 millones de parametros, 12 capas, 12 cabezas de atencion y una dimension de embedding de 768, pensada como ejercicio de preentrenamiento sobre el dataset HuggingFaceFW/fineweb-edu.

El modelo se distribuye como un `state_dict` de PyTorch (`.pth`) y no como pesos safetensors ni GGUF, lo que implica que requiere la implementacion original de la arquitectura DumGPT para cargarse. No incluye pipeline declarado en Hugging Face ni tokenizer propio publicado en la informacion disponible, por lo que su uso directo en produccion exige trabajo adicional de integracion.

Su relevancia es principalmente educativa o de investigacion: sirve como referencia de un entrenamiento GPT-2 minimalista sobre datos de calidad filtrada (fineweb-edu) y como base para experimentos de preentrenamiento a pequena escala. No esta pensado para competicion con modelos actuales de gran tamano, sino como modelo base (base, sin ajuste por instrucciones) para tareas de continuacion de texto en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT-2 |
| Parametros totales | 124M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (solo pesos PyTorch float) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch state_dict (.pth), no safetensors ni GGUF |
| Capas | 12 |
| Cabezas de atencion | 12 |
| Dimension de embedding | 768 |
| Tamano de vocabulario | 50304 |
| Dataset de entrenamiento | HuggingFaceFW/fineweb-edu |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only clasico de estilo GPT-2, con 12 capas, 12 cabezas de atencion, dimension de embedding de 768 y una ventana de contexto de 1024 tokens. El vocabulario de 50304 entradas coincide con el tamano tipico del tokenizer GPT-2 (50257 mas tokens adicionales de padding), aunque la model card no publica el tokenizer utilizado, lo que constituye una dependencia critica para reproducir el modelo.

El preentrenamiento se realizo sobre HuggingFaceFW/fineweb-edu, un corpus web filtrado por calidad educativa. La model card no especifica el numero de tokens vistos, la composicion exacta del dataset, la mezcla de datos, ni si hubo fases de RLHF, DPO o ajuste por instrucciones. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa, atencion lineal o variantes de atencion eficiente: se trata de una implementacion directa de GPT-2 sin modificaciones declaradas. El resultado es un modelo base, no afinado para seguir instrucciones.

## Capacidades

- Generacion de texto por continuacion (completado de prompts) en ingles.
- Modelado de lenguaje autoregresivo con contexto de hasta 1024 tokens.
- Capacidad limitada de razonamiento y conocimiento factual, acorde a sus 124M de parametros y a un corpus web filtrado.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Multilingue: no; solo ingles segun la model card.
- No dispone de modo thinking, vision ni audio.
- No es un modelo instruct; no sigue instrucciones de forma fiable sin ajuste adicional.

## Casos de uso

- Experimentacion academica con preentrenamiento: sirve como punto de partida reproducible para estudiar el efecto del corpus fineweb-edu en un GPT-2 de 124M, comparando con el GPT-2 original de OpenAI.
- Generacion de texto de relleno o prototipos: util para probar pipelines de inferencia y tokenizacion antes de escalar a modelos mayores, gracias a su bajo coste computacional.
- Fine-tuning supervisado para tareas concretas: al ser un modelo base pequeno, se puede ajustar en una sola GPU consumer para clasificacion de texto, analisis de sentimiento o extraccion de entidades en ingles.
- Educacion y docencia: permite explicar el funcionamiento interno de un transformer decoder-only con pesos reales y un tamano manejable (4 GB de repo).
- Investigacion sobre calidad de datos: al entrenarse sobre fineweb-edu, sirve para estudiar como el filtrado por calidad afecta a las capacidades de un modelo pequeno.
- Base para ablaciones de arquitectura: su implementacion sencilla facilita modificar capas, cabezas o contexto y medir el impacto en perplejidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 0,5 GB de pesos (124M parametros x 4 bytes), mas activaciones y cache KV para contexto de 1024.
- VRAM estimada en float16/bfloat16: alrededor de 0,25 GB de pesos; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM (GTX 1650, RTX 3060, RTX 4090); tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente todas las GPU dedicadas modernas e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: al distribuirse como `.pth`, requiere cargar el `state_dict` en la implementacion original de DumGPT; no hay conversion oficial a GGUF, por lo que llama.cpp u Ollama no lo soportan de forma nativa sin conversion previa. vLLM y TGI tampoco lo soportan sin adaptar la arquitectura.
- Latencia y throughput: no disponibles; al ser un modelo de 124M, se espera un throughput alto en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| DumGPT-124M | 124M | 1024 | MIT | .pth (state_dict) | Hugging Face |
| GPT-2 (OpenAI) | 124M | 1024 | MIT | safetensors, .bin | Hugging Face, muy extendido |
| GPT-2 medium | 355M | 1024 | MIT | safetensors, .bin | Hugging Face |
| SmolLM-135M | 135M | 2048 | Apache 2.0 | safetensors, GGUF | Hugging Face, con tokenizer y tooling |

Frente a GPT-2 original, DumGPT-124M comparte arquitectura y tamano, pero se entrena sobre fineweb-edu en lugar de WebText y se distribuye en un formato menos estandar. Frente a SmolLM-135M, DumGPT carece de tokenizer publicado, de soporte GGUF y de contexto ampliado, lo que limita su uso practico. No hay datos de benchmarks que permitan comparar rendimiento real.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no sigue instrucciones de forma fiable y puede generar texto incoherente o repetitivo.
- Riesgo alto de alucinacion y de afirmaciones factuales incorrectas, especialmente por su tamano reducido y su corpus web.
- Solo soporta ingles; no se documenta capacidad multilingue.
- Contexto limitado a 1024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Formato de pesos no estandar (.pth state_dict): requiere la implementacion original de DumGPT y no es compatible directamente con vLLM, llama.cpp, Ollama o TGI sin conversion.
- No se publica tokenizer en la informacion disponible, lo que dificulta la reproducibilidad.
- Licencia MIT permite uso comercial, pero sin garantias; el autor no ofrece soporte ni mantenimiento declarado.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas.
- Repositorio de 4 GB para un modelo de 124M sugiere pesos en float32 y posiblemente artefactos adicionales; conviene revisar el contenido antes de descargar.

## Enlaces

- Hugging Face: https://huggingface.co/shubhamisok/DumGPT-124M
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Paper de referencia de GPT-2: https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf
- Repositorio oficial de GPT-2 (OpenAI): https://github.com/openai/gpt-2
