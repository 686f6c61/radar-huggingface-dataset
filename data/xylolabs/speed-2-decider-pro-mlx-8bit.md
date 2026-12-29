# Xylolabs/Speed-2-Decider-Pro-MLX-8bit

## Resumen
Speed-2-Decider-Pro-MLX-8bit es una cuantizacion en 8 bits (group_size=64) para Apple Silicon MLX del modelo Speed-2-Decider-Pro de sKT-Ai-Labs, publicada por Xylolabs. El modelo base es un Mixture-of-Experts ligero entrenado desde cero para "decisiones tipadas": dado un estado y un conjunto de opciones, selecciona la mejor alternativa junto con probabilidades calibradas. Esta variante cuantizada mapea de forma sin perdidas `Speed2CausalLM` a `MixtralForCausalLM` estandar (PCC = 1.000000), lo que permite ejecutarlo con `mlx-lm` en hardware Apple Silicon.

El lanzamiento es relevante ahora porque permite desplegar un modelo de decision en Mac sin GPU dedicada: el repo pesa 0.8 GB y los pesos cuantizados ocupen aproximadamente 0.793 GB. Las opciones de cuantizacion publicadas (3, 4, 6 y 8 bits) permiten ajustar el equilibrio entre huella de memoria y fidelidad de decisiones, con una tasa de acierto en el conjunto de 64 prompts del 90.6 % en 8 bits, practicamente identica a la de 6 bits (90.6 %) y superior a la de 4 bits (89.1 %) y 3 bits (81.2 %).

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (mapeado a `MixtralForCausalLM`; modelo base `Speed2CausalLM`) |
| Parametros totales | no disponible (el recuento del repo no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (group_size=64) en esta variante; el autor publica tambien 3, 4 y 6 bits en MLX, GGUF y NVFP4 |
| Idiomas soportados | no disponible (la model card no declara idiomas; los ejemplos de prompt estan en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantizacion MLX) |

## Arquitectura y entrenamiento
El modelo base emplea una arquitectura de mezcla de expertos (MoE) y esta disenado especificamente para tareas de decision tipada: recibe una instruccion, un estado y una lista de opciones etiquetadas y produce una eleccion junto con probabilidades normalizadas entre las opciones. Esta build de Xylolabs convierte los pesos al esquema de `MixtralForCausalLM` para compatibilidad con `mlx-lm`, manteniendo embeddings atados y atencion en 8 bits, mientras que los routers MoE permanecen en FP16 para preservar la seleccion de expertos.

No se han publicado en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO sobre el modelo base. La transformacion a MLX 8 bits reporta una correlacion de Pearson de 1.000000 frente al modelo original, lo que indica que la cuantizacion no altera de forma medible la distribucion de salida en los puntos evaluados.

## Capacidades
- Generacion de texto con foco en decisiones tipadas: selecciona entre opciones etiquetadas y devuelve una distribucion de probabilidad calibrada entre ellas.
- Razonamiento estructurado sobre estado mas opciones (por ejemplo, clasificacion de solicitudes, asignacion de tareas o enrutado).
- Salidas con probabilidades normalizadas mediante `softmax` sobre log-probabilidades, util cuando se requiere umbral o analisis de confianza.
- Compatibilidad con el ecosistema `mlx-lm` y, a traves del modelo base, con `transformers` usando `trust_remote_code`.
- No se documentan capacidades de vision, audio, tool calling, agentes multi-paso ni modo thinking en la informacion disponible.

## Casos de uso
- Enrutado de tickets de soporte: el modelo evalua una descripcion del cliente y elige entre equipos ("billing", "shipping", "technical") con probabilidades calibradas, como muestra el ejemplo de la model card.
- Decidir acciones de negocio: aprobar o rechazar reembolsos, cancelaciones o excepciones con salida booleana tipada (`true`/`false`) y nivel de confianza para escalado manual.
- Clasificacion multi-etiqueta controlada: dado un estado y un catalogo corto de opciones, produce ranking probabilizado que puede integrarse en un pipeline de enrutado o moderacion.
- Aplicaciones en Apple Silicon: despliegue local en Mac (M1/M2/M3/M4) mediante `mlx-lm generate` sin GPU dedicada, usando los pesos de 0.793 GB.
- Evaluacion comparativa de decision: la variante de 8 bits sirve como referencia de fidelidad frente a 3, 4 y 6 bits en entornos con restricciones de memoria.
- Prototipado de politicas de decision (A/B, umbrales de confianza) usando las probabilidades normalizadas entre opciones para calibrar umbrales antes de pasar a produccion.

## Benchmarks y rendimiento
Datos publicados por el autor en la model card (cuantizaciones MLX):

| Cuantizacion | Pesos (GB) | Mean KL | Mean top-1 | Decision (64 prompts) |
|---|---:|---:|---:|---:|
| MLX 3-bit | 0.416 | 0.047158 | 81.77 % | 52/64 (81.2 %) |
| MLX 4-bit | 0.491 | 0.027540 | 86.58 % | 57/64 (89.1 %) |
| MLX 6-bit | 0.642 | 0.017639 | 89.24 % | 58/64 (90.6 %) |
| MLX 8-bit | 0.793 | 0.017214 | 89.43 % | 58/64 (90.6 %) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM (o memoria unificada) para inferencia: aproximadamente 0.8 GB de pesos en 8 bits mas overhead de KV cache y runtime; la model card no detalla el consumo adicional.
- Hardware objetivo: Apple Silicon con MLX (M1, M2, M3, M4 y variantes Pro/Max/Ultra); no esta orientado a GPU NVIDIA/AMD con esta build (para ellas el autor ofrece GGUF y NVFP4).
- Cabe en cualquier Mac con Apple Silicon; el repo de 0.8 GB es manejable incluso en equipos con 8 GB de memoria unificada junto a otras cargas.
- Despliegue: `mlx-lm` (`mlx_lm.generate`), y a traves del modelo base tambien `transformers` con `trust_remote_code` en bfloat16 sobre CUDA.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento decision (64 prompts) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Speed-2-Decider-Pro MLX 8-bit (este) | no disponible | no disponible | 58/64 (90.6 %), Mean top-1 89.43 % | Apache 2.0 | Hugging Face, MLX |
| Speed-2-Decider-Pro MLX 6-bit | no disponible | no disponible | 58/64 (90.6 %), Mean top-1 89.24 % | Apache 2.0 | Hugging Face, MLX |
| Speed-2-Decider-Pro MLX 4-bit | no disponible | no disponible | 57/64 (89.1 %), Mean top-1 86.58 % | Apache 2.0 | Hugging Face, MLX |
| Speed-2-Decider-Pro MLX 3-bit | no disponible | no disponible | 52/64 (81.2 %), Mean top-1 81.77 % | Apache 2.0 | Hugging Face, MLX |

No se dispone en la informacion proporcionada de comparativas frente a otros modelos de decision de la misma categoria.

## Limitaciones y advertencias
- El modelo esta entrenado para decisiones tipadas con opciones explicitas; usarlo para generacion abierta fuera de ese formato puede producir resultados poco fiables.
- No se declaran sesgos ni evaluaciones de sesgo; los datos de entrenamiento y su composicion no estan documentados.
- Riesgo de alucinacion no evaluado en la informacion disponible; las probabilidades calibradas ayudan a mitigar decisiones de alta incertidumbre, pero requieren umbral de confianza en produccion.
- No se especifica la longitud de contexto ni los idiomas soportados; los ejemplos estan en ingles y el comportamiento en castellano no esta validado.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia y condiciones del modelo base `sKT-Ai-Labs/Speed-2-Decider-Pro` antes de desplegar.
- El recuento de parametros del repo no esta verificado; el tamano de pesos (0.793 GB en 8 bits) no debe usarse para inferir el tamano total del modelo.
- Dependencia de MLX limita el despliegue a Apple Silicon; para otros entornos hay que usar otras builds (GGUF, NVFP4) o el modelo base.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-MLX-8bit
- Modelo base: https://huggingface.co/sKT-Ai-Labs/Speed-2-Decider-Pro
- Variante 3-bit: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-MLX-3bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-MLX-6bit
- Formato GGUF: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-GGUF
- Formato NVFP4: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-NVFP4
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/speed-2-decider-pro-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantizacion Xylolabs: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
