# richmondsin/Qwen3.5-4B-RLVB-No-Belief-Line

## Resumen

Qwen3.5-4B-RLVB-No-Belief-Line es un ajuste fino del modelo base Qwen/Qwen3.5-4B, desarrollado por Richmond Sin Jing Xuan (usuario richmondsin) en el contexto del proyecto RLVB (Reinforcement Learning with Verifiable Beliefs). El modelo se ha obtenido fusionando un adaptador LoRA entrenado con GRPO (Group Relative Policy Optimization) sobre el modelo base, y forma parte del trabajo de investigacion publicado en arXiv:2611.32884, titulado "Lazy Agents Answer Against Their Own Beliefs: Reinforcement Learning with Verifiable Beliefs Teaches Them to Act on What They Believe".

El modelo resuelve un problema especifico en el ambito de los agentes basados en LLM: la tendencia de los agentes "perezosos" a responder en contra de sus propias creencias internas. La variante "No-Belief-Line" se entreno sin linea de creencia explicita (--no_belief_line 1) y sin recompensa de creencia, lo que la convierte en la configuracion de control o ablacion del estudio. El modelo es multimodal (image-text-to-text), con 4.659.865.088 parametros totales y un repositorio de 18,7 GB en formato safetensors.

Es relevante ahora porque forma parte de una linea de investigacion reciente sobre aprendizaje por refuerzo con recompensas verificables aplicado a agentes, y porque el modelo fusionado esta disponible directamente en transformers sin necesidad de cargar el adaptador por separado. La ficha se basa exclusivamente en la informacion publicada en Hugging Face y en la model card; no se dispone de datos de benchmarks ni de la mayoria de especificaciones tecnicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivada de Qwen3.5-4B; no se detalla la arquitectura interna en la informacion disponible |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bf16; no se listan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16); tamano del repo 18,7 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un modelo multimodal de tipo image-text-to-text. Sobre el se entreno un adaptador LoRA con rango r=16 y alpha=32, que posteriormente se fusiono en los pesos base. La regla de fusion aplicada a cada modulo LoRA es W <- W + (lora_alpha / r) * B @ A, es decir, con un factor de escala de 2,0, calculada en fp32 y almacenada en bf16. Se fusionaron 200 modulos; el resto de tensores son identicos byte a byte al modelo base (538 tensores verificados, con un total de 9.319.737.856 bytes, igual que el base). Los ficheros no de pesos (config, tokenizer, chat template, processor configs, generation config) son los del modelo base, sin cambios.

El entrenamiento utilizo GRPO (Group Relative Policy Optimization) en el marco RLVB, con la configuracion "no belief line" (--no_belief_line 1) y sin recompensa de creencia. Para Qwen3.5-4B se usaron los ajustes de fase 5 (phase_set 240, set_keep 160) y sin termino de longitud. El adaptador original tiene sha256 14406cb9f692a7471f90deefdc7428907262d1d24767c8c664d4d53e380f42ea. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO adicional. La fusion en bf16 implica que las salidas pueden diferir ligeramente respecto a base + adaptador en tiempo de ejecucion.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline conversational).
- Procesamiento de imagenes y texto conjuntamente (image-text-to-text), heredado del modelo base Qwen3.5-4B.
- Razonamiento orientado a agentes: el entrenamiento RLVB/GRPO busca que el agente actue conforme a sus creencias en lugar de responder de forma perezosa o contradictoria.
- Capacidad de actuar como agente en tareas con recompensas verificables (marco del paper).
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo "thinking" o etiquetas think: no confirmado en la informacion disponible.

## Casos de uso

- Investigacion en aprendizaje por refuerzo para agentes: el modelo sirve como configuracion de ablacion ("no belief line") para comparar con variantes que si incorporan linea de creencia y recompensa de creencia en el marco RLVB.
- Evaluacion de coherencia entre creencia y accion: util para estudiar si un agente responde conforme a lo que "cree" en tareas con recompensa verificable, comparando esta variante con las que si tienen linea de creencia.
- Reproduccion de experimentos del paper: al estar el adaptador fusionado y verificarse la integridad de los tensores, permite reproducir las condiciones del estudio sin gestionar el adaptador por separado.
- Prototipado de agentes multimodales: al heredar la capacidad image-text-to-text del base, puede usarse en tareas que combinan imagen y texto en entornos de investigacion.
- Generacion de conversaciones multi-turno en entornos controlados: el pipeline conversational permite integrarlo en demos de chat para estudios cualitativos.
- Base para nuevos ajustes finos: al ser un merge limpio sobre Qwen3.5-4B, puede servir como punto de partida para experimentos posteriores de RL o SFT.
- Analisis de diferencias base vs. ajustado: la verificacion byte a byte de los tensores no fusionados facilita aislar el efecto del entrenamiento LoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas comparativas; unicamente describe el proceso de entrenamiento y fusion y remite al paper arXiv:2611.32884, cuyos resultados no se detallan en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: con 4.659.865.088 parametros en bf16, los pesos ocupan aproximadamente 9,3 GB; se necesita VRAM adicional para el procesador de vision, el KV cache y activaciones. No se dispone de cifras oficiales de VRAM.
- GPU recomendadas: no especificadas en la informacion disponible. Por tamano, el modelo es apto para GPU con al menos 16-24 GB de VRAM en bf16, aunque no se confirma en la model card.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) en bf16, y en GPUs de 16 GB con cuantizacion, pero no hay datos oficiales que lo confirmen.
- Opciones de despliegue: transformers (libreria indicada); compatible con endpoints (tag endpoints_compatible). No se confirma soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-RLVB-No-Belief-Line | 4.659.865.088 | no disponible | no disponible | Hugging Face (65 descargas, 2 likes) | Merge LoRA con GRPO, sin linea de creencia |
| Qwen/Qwen3.5-4B (base) | no disponible en la informacion | no disponible | no disponible | Hugging Face | Modelo base multimodal image-text-to-text |
| Otras variantes RLVB del paper | no disponible | no disponible | no disponible | no disponible | Variantes con linea de creencia y recompensa de creencia, no detalladas |

No se dispone de informacion suficiente para comparar rendimiento, contexto o licencia con alternativas de la misma categoria. La comparativa se limita a la relacion con el modelo base y las variantes del mismo estudio.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; debe consultarse con el autor antes de usarlo en produccion.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingue.
- Longitud de contexto no disponible: no se puede planificar su uso en tareas de contexto largo sin verificacion previa.
- Es una variante de ablacion ("no belief line", sin recompensa de creencia): no representa la configuracion completa del metodo RLVB y su comportamiento puede diferir del de las variantes con linea de creencia.
- Fusion en bf16: las salidas pueden diferir ligeramente respecto a base + adaptador en tiempo de ejecucion.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como modelo generativo, es esperable, pero no hay datos.
- Sesgos conocidos: no documentados en la model card.
- Popularidad muy baja (65 descargas, 2 likes): poca validacion por parte de la comunidad.
- No se confirman capacidades de tool calling, modo thinking ni soporte de cuantizacion, lo que limita su uso en pipelines de produccion sin evaluacion previa.
- El modelo esta vinculado a un paper con DOI arXiv:2611.32884; los resultados y limitaciones detalladas deben consultarse en el propio paper.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/richmondsin/Qwen3.5-4B-RLVB-No-Belief-Line
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper: https://arxiv.org/abs/2611.32884
- Pagina del proyecto: https://declare-lab.github.io/RLVB/
