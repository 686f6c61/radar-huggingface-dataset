# Xylolabs/Speed-2-Decider-Pro-NVFP4

## Resumen

Speed-2-Decider-Pro-NVFP4 es una version cuantizada en NVFP4 del modelo Speed-2-Decider-Pro de sKT-Ai-Labs, publicada por Xylolabs. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) disenado especificamente para tomar decisiones tipadas: dado un estado y un conjunto de opciones etiquetadas, el modelo selecciona la opcion optima y devuelve probabilidades calibradas sobre todas las alternativas. El modelo base fue entrenado desde cero para esta tarea, no es un modelo de proposito general adaptado.

Esta variante NVFP4 emplea el formato de cuantizacion FP4 de ModelOpt con `group_size=16` y ha sido mapeada de la clase original `Speed2CausalLM` a la clase estandar `MixtralForCausalLM` de transformers con una perdida practicamente nula (PCC = 1.000000). Los embeddings atados, las proyecciones de atencion y los routers MoE permanecen sin cuantizar, lo que preserva la fidelidad de las decisiones. El repositorio ocupa 0.6 GB, lo que indica un modelo muy ligero, adecuado para despliegue en entornos con recursos limitados.

Su relevancia actual radica en que combina un modelo de decision especializado con una cuantizacion agresiva de 4 bits, manteniendo un 89.92% de top-1 medio y un 90.6% de acierto en decisiones de 64 prompts, lo que lo hace viable para clasificacion y enrutamiento de bajo coste en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), mapeada a MixtralForCausalLM |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A16 y W4A4), group_size=16; tambien disponibles GGUF, MLX 8/6/4/3-bit |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers), GGUF, MLX |

## Arquitectura y entrenamiento

El modelo base Speed-2-Decider-Pro es una arquitectura Mixture-of-Experts entrenada desde cero por sKT-Ai-Labs para decisiones tipadas. La variante NVFP4 conserva la estructura MoE original pero sustituye la clase `Speed2CausalLM` por `MixtralForCausalLM`, lo que permite usar el modelo con transformers y vLLM sin codigo personalizado. La cuantizacion NVFP4 se aplica a los pesos del modelo con `group_size=16`, dejando sin cuantizar los embeddings atados, las proyecciones de atencion y los routers MoE, que son las componentes mas sensibles para la precision de las decisiones.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card indica que el modelo fue entrenado desde cero para decisiones tipadas, pero no detalla el proceso de entrenamiento. La cuantizacion se realizo con ModelOpt y se verifico el mapeo sin perdida mediante una correlacion de Pearson de 1.000000.

## Capacidades

- Toma de decisiones tipadas: dado un estado y un conjunto de opciones con etiquetas, selecciona la opcion optima y devuelve probabilidades calibradas normalizadas sobre todas las alternativas.
- Clasificacion con probabilidades: permite obtener distribuciones de probabilidad sobre opciones candidatas, util para sistemas que necesitan umbrales de confianza.
- Razonamiento de un solo paso orientado a decision: el modelo esta disenado para elegir entre opciones discretas, no para generacion abierta de texto largo.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales: el modelo base soporta un modo de decision con probabilidades calibradas; la variante NVFP4 mantiene esta funcionalidad con W4A16 (89.92% top-1) o W4A4 (79.66% top-1).

## Casos de uso

- Enrutamiento de tickets de atencion al cliente: el modelo recibe el mensaje del cliente y un conjunto de equipos o categorias como opciones, y devuelve la opcion mas probable con su distribucion de probabilidad. Es adecuado porque su tarea nativa es exactamente esta y el modelo es lo bastante ligero para ejecutarse en CPU o GPU de gama baja.
- Clasificacion de intenciones en chatbots: dado un texto de usuario y una lista de intenciones etiquetadas, el modelo selecciona la intencion y devuelve probabilidades, lo que permite activar flujos de conversacion o escalar a un humano cuando la confianza es baja.
- Toma de decisiones en pipelines de automatizacion: en un flujo con multiples ramas (por ejemplo, aprobar, rechazar o revisar manualmente), el modelo puede elegir la rama optima a partir del estado actual del proceso.
- Filtrado y moderacion de contenido: con opciones como "permitir", "revisar" o "bloquear", el modelo clasifica el contenido y devuelve probabilidades que permiten aplicar umbrales configurables.
- Seleccion de herramientas en sistemas de agentes: aunque no hay soporte nativo de tool calling, el modelo puede usarse para elegir entre un conjunto finito de herramientas o acciones descritas como opciones, con probabilidades que ayudan a decidir si se requiere confirmacion.
- Decisiones de negocio con reglas tipadas: por ejemplo, decidir si se concede un reembolso, si se aprueba un credito o si se escala un caso, presentando las opciones como etiquetas y usando las probabilidades para auditar la decision.
- Despliegue en entornos con recursos limitados: al ocupar 0.6 GB en NVFP4, el modelo puede ejecutarse en GPUs consumer o incluso en CPU, lo que lo hace adecuado para inferencia en el borde o en contenedores pequenos.

## Benchmarks y rendimiento

La model card proporciona datos de rendimiento de la cuantizacion NVFP4 comparando dos modos de ejecucion:

| Modo | Pesos (GB) | Mean KL | Mean top-1 | Decision 64 prompts |
|---|---:|---:|---:|---:|
| NVFP4 (W4A16) | 0.625 | 0.020345 | 89.92% | 58/64 (90.6%) |
| NVFP4 (W4A4) | 0.625 | 0.053109 | 79.66% | 54/64 (84.4%) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los datos anteriores corresponden a la evaluacion de la cuantizacion frente al modelo base en la tarea de decision.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0.625 GB de pesos en NVFP4, mas el overhead de activaciones y KV cache (no disponible el detalle exacto).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo es lo bastante pequeno para GPUs consumer como RTX 3060, RTX 4060 o superiores.
- Cabe en consumer GPU: si, en practicamente cualquier GPU consumer moderna.
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4`, transformers con `trust_remote_code=True`, y formatos alternativos GGUF (llama.cpp/Ollama) y MLX (Apple Silicon) en los repositorios enlazados.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en decision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Speed-2-Decider-Pro-NVFP4 | no disponible (repo 0.6 GB) | no disponible | 89.92% top-1 (W4A16) | apache-2.0 | Hugging Face |
| Speed-2-Decider-Pro (base) | no disponible | no disponible | no disponible | apache-2.0 | Hugging Face |
| Speed-2-Decider-Pro-GGUF | no disponible | no disponible | no disponible | apache-2.0 | Hugging Face |
| Speed-2-Decider-Pro-MLX-8bit | no disponible | no disponible | no disponible | apache-2.0 | Hugging Face |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada. Las alternativas listadas son variantes del mismo modelo en otros formatos de cuantizacion.

## Limitaciones y advertencias

- El modelo esta especializado en decisiones tipadas; no es un modelo de generacion abierta y su uso fuera de esa tarea puede dar resultados pobres.
- No se dispone de informacion sobre sesgos conocidos ni sobre la composicion del dataset de entrenamiento.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al tratarse de un modelo de clasificacion, el riesgo se manifiesta como decisiones incorrectas con probabilidades mal calibradas.
- Limitaciones de contexto o idioma: no disponible; no se especifica la longitud de contexto ni los idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base sKT-Ai-Labs/Speed-2-Decider-Pro.
- La cuantizacion W4A4 reduce el rendimiento (79.66% top-1 frente a 89.92% en W4A16); para aplicaciones sensibles se recomienda W4A16.
- El modelo requiere `trust_remote_code=True` en transformers para cargar el modelo base; la variante NVFP4 usa la clase estandar MixtralForCausalLM, pero conviene verificar la compatibilidad con la version de transformers.
- Los recuentos de parametros no estan verificados y no deben usarse para inferir tamano de pesos o VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-NVFP4
- Modelo base: https://huggingface.co/sKT-Ai-Labs/Speed-2-Decider-Pro
- GGUF: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-GGUF
- MLX 8-bit: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-MLX-8bit
- MLX 6-bit: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-MLX-6bit
- MLX 4-bit: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-MLX-4bit
- MLX 3-bit: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-MLX-3bit
- Repositorio Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-NVFP4/blob/main/BENCHMARKS.md
