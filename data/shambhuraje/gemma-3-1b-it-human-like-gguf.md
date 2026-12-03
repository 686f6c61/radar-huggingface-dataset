# shambhuraje/gemma-3-1b-it-human-like-GGUF

## Resumen

`shambhuraje/gemma-3-1b-it-human-like-GGUF` es un ajuste fino (fine-tune) del modelo `google/gemma-3-1b-it` de Google, publicado por el desarrollador Shambhuraje Jagadale. El objetivo del modelo es transformar el tono de respuesta del asistente base, sustituyendo el estilo formal y encorsetado tipico de los modelos alineados por un registro conversacional mas cercano, calido e informal, con uso frecuente de emojis. Se distribuye unicamente en formato GGUF cuantizado Q4_K_M, con un tamano de fichero de 806 MB.

El modelo parte de la arquitectura Gemma 3 de 1B parametros (999.885.952 parametros reales) y se ha entrenado mediante QLoRA en 4 bits con la libreria Unsloth sobre el dataset `HumanLLMs/Human-Like-DPO-Dataset`, usando solo la columna `chosen` (las respuestas etiquetadas como humanas) en un regimen de SFT, no de DPO. El entrenamiento se realizo en una GPU consumer de 4 GB de VRAM (RTX 2050 Mobile), lo que da una idea de la escala modesta del ajuste: 100 pasos, batch efectivo de 8 y contexto de 1.024 tokens.

Su relevancia practica es limitada pero concreta: sirve como ejemplo reproducible de fine-tuning y exportacion a GGUF en hardware muy humilde, y como modelo de chat local para experimentos de asistente conversacional en espanol no soportado (solo ingles) y sin garantias de razonamiento. No es un modelo para tareas de precision, sino para probar estilos de conversacion en entornos con recursos minimos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3), ajustado con QLoRA |
| Parametros totales | 999.885.952 (~1B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens en entrenamiento; el modelo base Gemma 3 1B soporta contexto mayor, pero la card no especifica el maximo de inferencia |
| Tipos de cuantizacion | Q4_K_M (unico fichero publicado) |
| Idiomas soportados | Ingles (`en`); el modelo base Gemma 3 es multilingue, pero el fine-tune se ha realizado solo en ingles |
| Licencia | Gemma Terms of Use (`gemma`) |
| Formato de pesos | GGUF (`gemma-3-1b-it.Q4_K_M.gguf`, 806 MB) |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-3-1b-it`, un transformer decoder-only de la familia Gemma 3. El ajuste se realizo con QLoRA en 4 bits sobre la implementacion de Unsloth, con los siguientes hiperparametros declarados en la model card: 100 pasos de entrenamiento, batch size de 2 con 4 pasos de acumulacion (batch efectivo 8), contexto de 1.024 tokens y learning rate de 1e-4. El dataset utilizado es `HumanLLMs/Human-Like-DPO-Dataset`, empleando unicamente la columna `chosen` como objetivo de supervision; la columna `rejected` no se utilizo, por lo que se trata de SFT y no de DPO pese al nombre del dataset.

No se documenta el numero de tokens de entrenamiento, la composicion exacta del subconjunto usado ni si hubo etapas adicionales de alineamiento. La innovacion tecnica destacable no esta en el modelo en si, sino en el flujo de trabajo: fine-tuning y exportacion a GGUF completados en una GPU de 4 GB de VRAM, lo que lo convierte en una referencia util para quienes quieren replicar el proceso en hardware de gama baja.

## Capacidades

- Generacion de texto conversacional en ingles con un registro informal, calido y con uso de emojis.
- Estilo de respuesta orientado a charla casual y asistente tipo companero, no a tareas de precision.
- Compatible con `llama.cpp`, Ollama y LM Studio; la model card incluye ejemplos de invocacion con `llama-cli --jinja` y `llama-cpp-python`.
- Soporte de chat multi-turno mediante plantilla de chat (requiere `--jinja` en llama.cpp para aplicar la plantilla de Gemma 3).
- Capacidades heredadas del modelo base (matematicas, codigo, razonamiento) presentes de forma degradada; el autor advierte explicitamente que el fine-tune prima el estilo sobre el contenido.
- No se documenta soporte de tool calling, function calling, agentes, vision ni modo de razonamiento extendido en este fine-tune.
- Multilingue limitado: aunque Gemma 3 base soporta varios idiomas, el ajuste se ha hecho solo con datos en ingles.

## Casos de uso

- Asistente conversacional local en ingles: el modelo cabe en 806 MB y puede ejecutarse en CPU o en GPU de 4 GB, por lo que sirve para prototipos de chat en portatiles modestos sin conexion.
- Experimentacion educativa con fine-tuning: util como referencia reproducible de un pipeline QLoRA + Unsloth + exportacion GGUF en hardware consumer, documentado paso a paso en la model card.
- Chatbot de acompanamiento o entretenimiento: su tono calido y el uso de emojis encajan en aplicaciones de charla informal donde no se requiere exactitud factual.
- Pruebas de estilo y evaluacion de tono: sirve para comparar respuestas de un modelo alineado estandar frente a un registro mas humano en tareas de anotacion o investigacion de percepcion de naturalidad.
- Demo de inferencia local en Ollama o LM Studio: con un solo comando (`ollama run hf.co/...`) se puede desplegar un chat funcional para talleres o demostraciones.
- Base para nuevos ajustes de estilo: al ser un GGUF Q4_K_M pequeno, puede servir como punto de partida o referencia para comparar otros fine-tunes de tono sobre Gemma 3 1B.
- Integracion en aplicaciones de escritorio o moviles con llama-cpp-python: el tamano reducido permite embeberlo en clientes ligeros donde no cabe un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el modelo no ha sido evaluado en benchmarks y que el entrenamiento fue corto (100 pasos), por lo que no hay datos de MMLU, HumanEval, GSM8K ni metricas equivalentes.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB o menos con Q4_K_M (fichero de 806 MB mas overhead de contexto y KV cache).
- Cabe en GPU consumer de gama baja: el autor lo entreno en una RTX 2050 Mobile de 4 GB; para inferencia es suficiente con GPUs de 2-4 GB o incluso CPU.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; tambien funciona en CPU-only.
- Opciones de despliegue: llama.cpp (`llama-cli -hf ... --jinja`), Ollama (`ollama run hf.co/shambhuraje/gemma-3-1b-it-human-like-GGUF:Q4_K_M`), LM Studio y llama-cpp-python.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera baja latencia en hardware consumer, pero no hay cifras publicadas.
- Contexto de inferencia: la model card usa `n_ctx=2048` en el ejemplo de llama-cpp-python; el entrenamiento se hizo con 1.024 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `shambhuraje/gemma-3-1b-it-human-like-GGUF` | ~1B | 1.024 en entrenamiento | GGUF Q4_K_M | Gemma | Fine-tune de estilo sobre Gemma 3 1B; solo ingles; sin benchmarks |
| `google/gemma-3-1b-it` | ~1B | Contexto nativo de Gemma 3 (no detallado aqui) | safetensors, GGUF (comunidad) | Gemma | Modelo base oficial; tono formal; capacidades originales intactas |
| `unsloth/gemma-3-1b-it` | ~1B | Contexto nativo de Gemma 3 | safetensors, GGUF | Gemma | Version de referencia de Unsloth para fine-tuning; sin ajuste de estilo |
| `Qwen2.5-1.5B-Instruct` | 1,5B | 32.768 tokens | safetensors, GGUF | Apache 2.0 | Alternativa de tamano similar con contexto mucho mayor y licencia mas permisiva; no es un fine-tune de estilo |

La comparativa directa con otros fine-tunes de "human-like" sobre modelos de 1B no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de 1B parametros: puede equivocarse, repetirse o ser inconsistente; no es fiable para datos factuales.
- Estilo sobre sustancia: el ajuste prioriza el tono, y el autor advierte que matematicas, codigo y razonamiento pueden ser peores que en el modelo base.
- Uso intensivo de emojis: si se requiere texto plano, hay que anadir un system prompt que lo indique.
- Solo ingles: aunque el modelo base es multilingue, el fine-tune se ha entrenado unicamente con datos en ingles; el rendimiento en castellano no esta garantizado.
- Entrenamiento corto (100 pasos, contexto 1.024) y sin evaluacion en benchmarks; no hay evidencia cuantitativa de calidad.
- Riesgo de alucinacion elevado por el tamano y por el enfasis en estilo conversacional.
- Licencia Gemma Terms of Use: revisar las restricciones de uso comercial antes de desplegarlo en produccion.
- Un unico fichero GGUF Q4_K_M publicado; no hay variantes de mayor precision ni pesos safetensors del fine-tune en el repo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shambhuraje/gemma-3-1b-it-human-like-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/HumanLLMs/Human-Like-DPO-Dataset
- Organizacion del dataset: https://huggingface.co/HumanLLMs
- Unsloth (framework de entrenamiento): https://github.com/unslothai/unsloth
- llama.cpp (motor de inferencia): https://github.com/ggml-org/llama.cpp
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Perfil del autor (LinkedIn): https://www.linkedin.com/in/shambhuraje-jagadale-939410244
