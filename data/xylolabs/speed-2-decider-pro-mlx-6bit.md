# Xylolabs/Speed-2-Decider-Pro-MLX-6bit

## Resumen

Speed-2-Decider-Pro-MLX-6bit es una cuantizacion en 6 bits (group_size=64) para Apple Silicon (framework MLX) del modelo Speed-2-Decider-Pro, desarrollado por sKT-Ai-Labs y empaquetado por Xylolabs. El modelo base es un Mixture-of-Experts (MoE) ligero entrenado desde cero para tomar decisiones tipadas: dado un estado y un conjunto de opciones, selecciona la mejor alternativa junto con probabilidades calibradas.

Esta build concreta se obtiene mapeando sin perdida el modelo `Speed2CausalLM` original a la arquitectura estandar `MixtralForCausalLM` (PCC = 1.000000), lo que permite ejecutarlo con `mlx_lm` en hardware Apple Silicon. Los embeddings ligados y la atencion se mantienen en 8 bits, mientras que los routers MoE permanecen en FP16.

Su relevancia radica en que ofrece un formato de decision estructurado (prompt con bloque `Options:` y salida con probabilidades normalizadas) en un paquete de apenas 0,7 GB de repo, apto para entornos con memoria limitada y para tareas de enrutamiento o clasificacion con incertidumbre cuantificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), mapeada a `MixtralForCausalLM` |
| Parametros totales | no disponible |
| Parametros activos | no disponible (es MoE, pero no se indica el numero de expertos activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6-bit (group_size=64); embeddings ligados y atencion en 8-bit; routers MoE en FP16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Speed-2 es un Mixture-of-Experts ligero entrenado desde cero especificamente para decisiones tipadas. La build MLX-6bit realiza un mapeo sin perdida desde la arquitectura propietaria `Speed2CausalLM` del modelo base hacia `MixtralForCausalLM` estandar, con una correlacion de Pearson de 1.000000, lo que garantiza equivalencia funcional con el original. La cuantizacion aplica 6 bits con group_size=64 a los pesos principales, mantiene embeddings ligados y atencion en 8 bits, y deja los routers MoE en FP16 para preservar la fidelidad del enrutamiento.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Tampoco se detallan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. La model card si documenta una metodologia de evaluacion de la cuantizacion basada en divergencia KL media, acuerdo top-1 y tasa de decision correcta sobre 64 prompts.

## Capacidades

- Generacion de texto orientada a decisiones tipadas: dado un estado y un bloque `Options:`, devuelve la opcion optima.
- Salida con probabilidades calibradas normalizadas sobre el conjunto de opciones (funcion `decide` documentada en la model card).
- Formato de prompt estructurado con secciones `### User:` y `### Assistant:`.
- Capacidad de seleccion entre multiples alternativas con ranking probabilistico.
- Ejecucion en Apple Silicon mediante MLX (`mlx_lm.generate`).
- No se documentan capacidades de codigo, matematicas, vision, audio, tool calling ni agentes multi-paso.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el mensaje del cliente como estado y un conjunto de equipos (`billing`, `shipping`, `technical`) como opciones, y devuelve la asignacion con probabilidades; es adecuado porque su entrenamiento esta orientado a decisiones tipadas y el tamano reducido permite baja latencia.
- Clasificacion con incertidumbre cuantificada: en pipelines donde no basta la etiqueta sino la confianza (por ejemplo, derivar a revision humana cuando la probabilidad maxima es baja), la funcion `decide` proporciona distribuciones normalizadas directamente utilizables como umbral.
- Decisiones booleanas automatizadas: preguntas del tipo "Should we refund?" con opciones `true`/`false` se resuelven con una sola generacion corta (max_new_tokens=12), encajando en flujos de aprobacion automatica.
- Filtrado o moderacion de contenido: dado un texto y un conjunto de categorias de riesgo, el modelo selecciona la mas probable y ofrece la probabilidad asociada para calibrar el umbral de bloqueo.
- Enrutamiento de herramientas en asistentes: si el sistema externo define las acciones disponibles como opciones, el modelo puede elegir cual ejecutar en funcion del estado de la conversacion, aunque no se documenta tool calling nativo.
- Despliegue en portatiles Apple Silicon: con 0,642 GB de pesos en 6 bits, cabe en Macs con memoria unificada modesta y permite inferencia local para tareas de decision sin depender de la nube.
- Seleccion de siguiente accion en agentes: el prompt de ejemplo "Decide the next action." sugiere uso como componente de planificacion de un solo paso dentro de un bucle de agente externo.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa entre las distintas builds de cuantizacion del mismo modelo (no hay benchmarks estandar como MMLU o HumanEval):

| Build | Pesos (GB) | KL media | Top-1 medio | Decision en 64 prompts |
|---|---:|---:|---:|---:|
| MLX-3bit | 0.416 | 0.047158 | 81.77% | 52/64 (81.2%) |
| MLX-4bit | 0.491 | 0.027540 | 86.58% | 57/64 (89.1%) |
| MLX-6bit | 0.642 | 0.017639 | 89.24% | 58/64 (90.6%) |
| MLX-8bit | 0.793 | 0.017214 | 89.43% | 58/64 (90.6%) |

La build de 6 bits iguala en tasa de decision a la de 8 bits (58/64) con un 19% menos de peso, y su KL media (0.017639) es solo ligeramente superior a la de 8 bits (0.017214).

## Requisitos de hardware

- VRAM/memoria: aproximadamente 0,642 GB de pesos en 6 bits; el consumo real incluye overhead de MLX y KV cache, no cuantificado en la informacion disponible.
- GPU recomendadas: Apple Silicon (M-series) con memoria unificada; es el entorno objetivo de MLX.
- Cabe en consumer GPU: si, en cualquier Mac con Apple Silicon; el repo completo ocupa 0,7 GB.
- Opciones de despliegue: `mlx_lm.generate` (documentado); existen builds alternativas en GGUF y NVFP4 para otros entornos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de modelos comparables de la misma categoria (MoE ligero para decisiones tipadas) en la informacion proporcionada. La unica comparativa disponible es interna, entre las builds de cuantizacion 3/4/6/8 bits del mismo modelo (ver seccion de benchmarks).

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Speed-2-Decider-Pro-MLX-6bit | no disponible | no disponible | Apache 2.0 | Hugging Face (MLX) |
| Speed-2-Decider-Pro-MLX-8bit | no disponible | no disponible | Apache 2.0 | Hugging Face (MLX) |
| Speed-2-Decider-Pro-GGUF | no disponible | no disponible | Apache 2.0 | Hugging Face (GGUF) |
| Speed-2-Decider-Pro-NVFP4 | no disponible | no disponible | Apache 2.0 | Hugging Face (NVFP4) |

## Limitaciones y advertencias

- El modelo esta entrenado para decisiones tipadas con un formato de prompt concreto (`### User:` / `Options:` / `### Assistant:`); usarlo como generador de texto libre probablemente degrade la calidad.
- No se documentan idiomas soportados; la model card y los ejemplos estan en ingles, por lo que el rendimiento en castellano es incierto.
- No hay informacion sobre sesgos, datos de entrenamiento ni riesgos de alucinacion especificos.
- Las probabilidades calibradas dependen de aplicar correctamente la funcion `decide` con log-softmax sobre los tokens de cada opcion; una implementacion distinta puede alterar la calibracion.
- La cuantizacion a 6 bits introduce una divergencia KL media de 0.017639 frente al modelo original; para tareas sensibles a la calibracion fina conviene evaluar la build de 8 bits.
- El recuento de parametros no esta verificado en la informacion disponible; no deben inferirse tamanos de pesos o VRAM a partir de el.
- Licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales del modelo base.
- El repo tiene 30 descargas y 0 likes; es una build reciente (creada en diciembre de 2026) con poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-MLX-6bit
- Modelo base: https://huggingface.co/sKT-Ai-Labs/Speed-2-Decider-Pro
- Build GGUF: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-GGUF
- Build NVFP4: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-NVFP4
- Build MLX-3bit: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-MLX-3bit
- Build MLX-4bit: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-MLX-4bit
- Build MLX-8bit: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-MLX-8bit
- Repositorio Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks: BENCHMARKS.md incluido en el repositorio del modelo
