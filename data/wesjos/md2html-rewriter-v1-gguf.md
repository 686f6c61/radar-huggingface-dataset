# wesjos/MD2HTML-rewriter-v1-GGUF

## Resumen

MD2HTML-rewriter-v1-GGUF es la version cuantizada en formato GGUF de wesjos/MD2HTML-rewriter-v1, un ajuste fino de Qwen3.5-4B desarrollado por el usuario wesjos. Su tarea es muy concreta: recibe como entrada una pregunta del usuario junto con la respuesta en texto plano de un asistente y devuelve un unico fragmento HTML semantico (`<div class="ai-view">…</div>`) que re-renderiza esa respuesta como una tarjeta visual, preservando hechos, numeros, formulas, tablas, listas y codigo sin anadir ni eliminar informacion.

El modelo tiene 4.205.751.296 parametros (etiqueta 4.2B), arquitectura Qwen3.5 con 32 bloques y dimension oculta de 2560, y un contexto nativo de 262.144 tokens. El repo ofrece dos cuantizaciones: Q4_K_M (2,55 GiB) y Q8_0 (4,17 GiB), ambas generadas con Unsloth y compatibles con llama.cpp mediante la arquitectura `qwen35`.

Es relevante porque aborda un problema practico de producto: convertir respuestas de LLM en interfaces HTML estructuradas sin un pipeline de renderizado aparte. Se distribuye bajo licencia Apache 2.0, con soporte de ingles y chino, y el chat template de Qwen3.5 va embebido en los ficheros GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer denso, `general.architecture = qwen35`), 32 bloques, hidden 2560 |
| Parametros totales | 4.205.751.296 (4.2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (nativo, `qwen35.context_length`) |
| Tipos de cuantizacion | Q4_K_M (2,55 GiB), Q8_0 (4,17 GiB) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors bf16 (3 shards, 8,46 GiB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y se entrena en dos fases. La primera es un SFT de ajuste completo sobre 2.464 filas con tope de secuencia de 8192, batch global 32, learning rate 1e-5 con decaimiento coseno hasta 1e-6, weight decay 0.1 y optimizador Adafactor; se selecciona el checkpoint del paso 60 (epoca 0,78), con perdida de validacion de 0,0368 y de entrenamiento aproximada de 0,021. La segunda fase es GRPO con LoRA r16, alpha 32 y base cuantizada a 4 bits, group size 4, batch 4, learning rate 1e-5 coseno, beta 0.04, temperatura 1.0, top_p 0.95 y maximo de 3072 tokens de completion; se detiene en el paso 390 de 500 y los pesos se fusionan desde el checkpoint 350.

Las recompensas del GRPO las proporciona StartLux-Decision-v1.1-9B con puntuacion sobre 4 y peso igual para dos senales: `reward_info`, que mide la retencion de informacion comparando la respuesta original con el texto plano de la tarjeta renderizada, y `reward_visual`, que evalua la estetica de una captura de pagina completa de 940 px de la tarjeta. Un formato invalido anula ambas recompensas. La media de recompensa en la ventana de entrenamiento pasa de 1,467 (pasos 1-50) a un pico de 1,569 (251-300) y baja a 1,499 (351-390), con KL estable en 0,003-0,004.

El dataset consta de unas 2.610 tuplas `(user_prompt, assistant_answer, html)`, con 2.481 de entrenamiento y 129 de validacion estratificadas por subconjunto (gsm8k, code, lima, zh). La entrada no es una pregunta suelta: el chat template embebido admite dos formas, el par plegado (mensajes de usuario y asistente colapsados en etiquetas `user_prompt` y `assistant_answer`) o la forma larga con ambas etiquetas en un unico mensaje de usuario, insertando el system prompt de entrenamiento y con `enable_thinking` a False por defecto.

## Capacidades

- Re-renderizado de texto a HTML semantico: genera un unico fragmento `<div class="ai-view">…</div>` a partir de una pregunta y una respuesta en texto plano.
- Preservacion de contenido: mantiene hechos, numeros, formulas, tablas, listas y bloques de codigo sin anadir ni eliminar elementos.
- Soporte bilingue: ingles y chino, con ejemplos en la model card para ambos idiomas.
- Generacion directa de HTML sin modo de razonamiento (thinking desactivado por defecto).
- Compatible con la API conversacional de llama.cpp y con endpoints compatibles con OpenAI (`/v1/chat/completions`).
- No incluye vision: el GGUF es solo texto y no se distribuye proyector `mmproj`.
- No se documenta soporte de tool calling ni de agentes multi-paso.

## Casos de uso

- Renderizado de respuestas en interfaces de chat: el modelo recibe la respuesta en texto plano de un LLM y devuelve una tarjeta HTML lista para insertar en el frontend, con estilos propios del cliente (`.ai-view`, `.card`, `.callout`, `.summary`).
- Generacion de documentacion tecnica: convierte explicaciones con tablas, listas y formulas en fragmentos HTML estructurados para wikis o portales internos.
- Respuestas matematicas y cientificas: preserva formulas y pasos intermedios en tarjetas legibles, util en asistentes educativos en ingles y chino.
- Presentacion de codigo en portales de desarrolladores: mantiene bloques de codigo y listas de parametros en HTML semantico sin post-procesado adicional.
- Integracion en pipelines de llama.cpp: se sirve con `llama-server --jinja` y se consume desde clientes compatibles con OpenAI, con decodificacion greedy (`temperature: 0`) para resultados deterministas.
- Prototipado de asistentes bilingues en/zh: el soporte nativo de ambos idiomas cubre casos de atencion en chino e ingles con el mismo modelo.
- Evaluacion de calidad de renderizado: el modelo puede usarse como base para medir retencion de informacion entre respuesta original y tarjeta generada en experimentos internos.

## Benchmarks y rendimiento

Los datos publicados corresponden al modelo padre y se evaluan sobre una validacion reservada de 16 prompts estratificados (gsm8k 4, code 4, lima 4, zh 4), con el checkpoint SFT-60 como linea base.

| Protocolo | SFT-60 base | MD2HTML-rewriter-v1 | Delta |
|---|---|---|---|
| Greedy (T=0), score /8 | 6,267 (gate 15/16) | 6,249 (gate 16/16) | -0,018 (no significativo) |
| Muestreo T=1.0, G=4 (64 muestras), normalizado 0-2 | 1,400 | 1,440 | +0,040, t pareado 0,70, IC 95% [-0,083; +0,163] (no significativo) |

El autor indica que la etapa de RL produjo mejoras pequenas y no estadisticamente significativas en esta validacion reducida; la unica mejora clara es la correccion de una tarjeta con `<div>` desbalanceado (gate de formato de 15/16 a 16/16). No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,6-3 GiB para Q4_K_M y 4,2-4,5 GiB para Q8_0, mas la memoria de la cache KV segun la longitud de contexto utilizada.
- GPU recomendadas: cualquier GPU consumer con 6-8 GB de VRAM es suficiente para Q4_K_M; Q8_0 requiere 6 GB o mas. Para contextos largos cercanos a 262.144 tokens se necesita una GPU con mucha mas memoria (A100, H100 o configuraciones multi-GPU).
- Cabe en GPU consumer: si, en tarjetas como RTX 3060 12 GB, RTX 4070, RTX 4090 o equivalentes.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), con soporte de arquitectura `LLM_ARCH_QWEN35` en master; tambien es posible usar el modelo base en safetensors con transformers. No se documenta compatibilidad con vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Requisito de cliente: `--jinja` para activar el chat template embebido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MD2HTML-rewriter-v1-GGUF | 4,2B | 262.144 | Texto a HTML semantico | apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4,2B | 262.144 | Generacion de texto general, vision | no disponible en la informacion | safetensors en Hugging Face |
| wesjos/MD2HTML-rewriter-v1 (padre) | 4,2B | 262.144 | Texto a HTML semantico | apache-2.0 | safetensors bf16 (3 shards, 8,46 GiB) |

No se dispone de datos de benchmarks comparativos frente a otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al derivar de Qwen3.5-4B hereda los sesgos del modelo base.
- Riesgo de alucinacion: el entrenamiento penaliza la adicion de informacion (`reward_info`), pero no hay garantia formal de fidelidad; conviene validar el HTML generado en produccion.
- Idiomas: solo ingles y chino; no se documenta soporte para castellano ni otros idiomas.
- Formato de salida: el modelo emite solo marcado HTML; el CSS de las clases `.ai-view`, `.card`, `.callout` y `.summary` debe aportarlo el cliente.
- Contexto: aunque el contexto nativo es de 262.144 tokens, el entrenamiento uso un tope de secuencia de 8192, por lo que el comportamiento en entradas muy largas no esta validado.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B puede tener condiciones adicionales que deben revisarse en su repositorio.
- Calidad: el autor describe el modelo como una linea base v1, con mejoras de RL no significativas estadisticamente; no debe presentarse como una mejora sustancial sobre el checkpoint SFT.
- Vision: el GGUF no incluye proyector multimodal; el modelo solo procesa texto.
- Encaje en llama.cpp: requiere una version que conozca la arquitectura `qwen35` (master actual la soporta); versiones antiguas no cargaran los ficheros.

## Enlaces

- Repositorio GGUF: https://huggingface.co/wesjos/MD2HTML-rewriter-v1-GGUF
- Modelo base en safetensors: https://huggingface.co/wesjos/MD2HTML-rewriter-v1
- Fichero Q4_K_M: https://huggingface.co/wesjos/MD2HTML-rewriter-v1-GGUF/resolve/main/MD2HTML-rewriter-v1.Q4_K_M.gguf
- Fichero Q8_0: https://huggingface.co/wesjos/MD2HTML-rewriter-v1-GGUF/resolve/main/MD2HTML-rewriter-v1.Q8_0.gguf
- Demo en ingles (GNU): https://huggingface.co/wesjos/MD2HTML-rewriter-v1-GGUF/resolve/main/demo/en_gnu.png
- Demo en chino (Minecraft): https://huggingface.co/wesjos/MD2HTML-rewriter-v1-GGUF/resolve/main/demo/zh_minecraft.png
