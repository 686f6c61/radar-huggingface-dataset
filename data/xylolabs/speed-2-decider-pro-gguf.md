# Xylolabs/Speed-2-Decider-Pro-GGUF

## Resumen
Speed-2-Decider-Pro-GGUF es la version cuantizada en formato GGUF para llama.cpp del modelo base sKT-Ai-Labs/Speed-2-Decider-Pro, publicada por Xylolabs. El modelo original es un Mixture-of-Experts (MoE) entrenado desde cero para tomar decisiones tipadas: dado un estado y un conjunto de opciones etiquetadas, selecciona la opcion optima junto con probabilidades calibradas. Esta variante GGUF permite ejecutar la inferencia en entornos con memoria limitada mediante llama.cpp y es compatible con endpoints.

La publicacion destaca por su conversion sin perdida de la implementacion Speed2CausalLM a MixtralForCausalLM estandar (PCC = 1.000000, KL = 1.91e-08 en FP32), lo que permite usar el modelo con el runtime estandar de llama.cpp. El repositorio ofrece trece cuantizaciones desde IQ2_XXS (0.251 GB) hasta Q8_0 (0.804 GB), con metricas de fidelidad por archivo (KL medio, top-1 y acuerdo en 64 prompts de decision). Con 7237 descargas acumuladas y licencia Apache 2.0, es una opcion practica para sistemas de decision automatizada en produccion con restricciones de hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Mixtral (MoE); implementacion original Speed2CausalLM convertida a MixtralForCausalLM |
| Parametros totales | 746.280.448 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, IQ3_XXS, IQ3_S, Q3_K_M, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); existen tambien MLX 3/4/6/8-bit y NVFP4 |

## Arquitectura y entrenamiento
El modelo base Speed 2 es un Mixture-of-Experts ligero entrenado desde cero especificamente para decisiones tipadas con probabilidades calibradas. La familia de pesos es Mixtral para efectos de compatibilidad en llama.cpp, tras una conversion sin perdida verificada con PCC = 1.000000 y KL = 1.91e-08 en FP32 sobre la implementacion original Speed2CausalLM. El modelo esta disenado para recibir una instruccion, un estado y una lista de opciones etiquetadas, y devolver una seleccion; la evaluacion de fidelidad de las cuantizaciones se realizo con metricas de KL medio, top-1 y acuerdo en 64 prompts de decision.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO en la informacion proporcionada. Las cuantizaciones se han generado con imatrix (segun los tags del repositorio) y las variantes por debajo de 4.5 bpw estan etiquetadas como destinadas a entornos con limitaciones de memoria.

## Capacidades
- Generacion de texto para tareas de decision tipada: dado un estado y opciones, selecciona una opcion con salida controlada (por ejemplo, `true`/`false`).
- Calculo de probabilidades calibradas sobre las opciones candidatas mediante normalizacion sobre los logits de los tokens iniciales de cada opcion.
- Modo conversacional basico, con plantilla de prompt tipo `### User:` / `### Assistant:`.
- Compatibilidad con llama.cpp y endpoints compatibles (tag `endpoints_compatible`).
- Soporte de decodificacion determinista con `--temp 0` y generacion de un unico token (`-n 1`) para decisiones booleans o etiquetas.
- No se documentan capacidades de tool calling, agentes, vision, audio, razonamiento multi-paso ni multilingues en la informacion disponible.

## Casos de uso
- Enrutamiento de decisiones binarias en backend: el modelo puede responder preguntas como "Should we refund a customer charged twice?" con opciones `true`/`false`, integrándose en servicios de negocio como paso previo a acciones automaticas.
- Clasificacion de tickets o solicitudes con etiquetas cerradas: dado un estado textual y un conjunto de opciones (`refund`, `escalate`, `reject`), el modelo selecciona la accion y expone probabilidades para aplicar umbrales de confianza.
- Moderation y filtros de cumplimiento: el formato de opciones tipadas permite evaluar politicas discretas (aprobar/rechazar, permitir/bloquear) con un coste computacional minimo gracias a las cuantizaciones de 0.25-0.8 GB.
- Agentes de juego o simulaciones con decisiones discretas: el bajo peso permite ejecutar el modelo junto a otros componentes en una misma GPU consumer, actuando como "decider" en bucles de simulacion.
- Pipelines de CI/CD con verificacion de politicas: el modelo puede evaluar cambios o configuraciones contra un estado y opciones predefinidas, con ejecucion determinista (`--temp 0`, `-n 1`) y bajo coste en llama.cpp.
- Despliegue en dispositivos con memoria limitada: las variantes IQ2/IQ3 permiten ejecutar el modelo en equipos sin GPU dedicada o con VRAM reducida, manteniendo fidelidades de decision reportadas entre el 70% y el 83% segun el archivo.
- Evaluacion de riesgo con probabilidades calibradas: el helper `decide` del autor normaliza los logits de los tokens iniciales de cada opcion, permitiendo usar la salida como probabilidad calibrada en sistemas de scoring o triaje.

## Benchmarks y rendimiento
Las metricas publicadas en la model card corresponden a fidelidad de la cuantizacion frente al modelo base (KL medio, top-1 y acuerdo en 64 prompts de decision), no a benchmarks generales como MMLU, HumanEval o GSM8K, que no estan disponibles.

| Archivo | Pesos (GB) | KL medio | Top-1 medio | Acuerdo en 64 prompts |
|---|---:|---:|---:|---:|
| IQ2_XXS | 0.251 | 0.251306 | 58.00% | 46/64 (71.9%) |
| IQ2_XS | 0.270 | 0.230826 | 59.03% | 45/64 (70.3%) |
| IQ2_S | 0.289 | 0.221304 | 60.13% | 45/64 (70.3%) |
| IQ2_M | 0.307 | 0.132268 | 67.21% | 46/64 (71.9%) |
| Q2_K | 0.310 | 0.125229 | 67.99% | 52/64 (81.2%) |
| IQ3_XXS | 0.343 | 0.114105 | 69.52% | 50/64 (78.1%) |
| IQ3_S | 0.371 | 0.107446 | 70.55% | 53/64 (82.8%) |
| Q3_K_M | 0.416 | 0.058347 | 78.54% | 57/64 (89.1%) |
| IQ4_XS | 0.451 | 0.051667 | 79.57% | 57/64 (89.1%) |
| Q4_K_M | 0.527 | 0.022396 | 88.02% | 58/64 (90.6%) |
| Q5_K_M | 0.604 | 0.018663 | 89.23% | 60/64 (93.8%) |
| Q6_K | 0.658 | 0.018480 | 89.36% | 58/64 (90.6%) |
| Q8_0 | 0.804 | 0.017804 | 89.61% | 58/64 (90.6%) |

Las variantes por debajo de 4.5 bpw (IQ2_XXS a IQ4_XS y Q3_K_M) estan marcadas por el autor como destinadas a entornos con memoria limitada. El repositorio tambien incluye graficas de KL medio y acuerdo top-1 frente al tamano del archivo.

## Requisitos de hardware
- VRAM estimada: entre 0.25 GB y 0.8 GB para los pesos segun la cuantizacion, mas el overhead de llama.cpp y el contexto; el modelo completo cabe en cualquier GPU consumer actual (RTX 3060 6 GB o superior) e incluso en CPU.
- GPU recomendadas: no son necesarias GPU de datacenter; una RTX 4090, RTX 3090 o cualquier GPU de 4-8 GB es suficiente. Para despliegues en servidor, una A100 o H100 no aporta ventaja practica dado el tamano del modelo.
- Despliegue: llama.cpp (`llama-cli -hf Xylolabs/Speed-2-Decider-Pro-GGUF:Q4_K_M`), endpoints compatibles y el Model Zoo de Xylolabs. Existen variantes MLX 3/4/6/8-bit para Apple Silicon y una variante NVFP4 para GPU compatibles con FP4.
- Latencia y throughput: no se documentan valores medidos; con 0.5-0.8 GB de pesos y generacion de un solo token (`-n 1`) en el flujo de decision recomendado, la latencia esperada es muy baja en GPU consumer.
- La ejecucion recomendada para decisiones usa `-st -n 1 --temp 0`, lo que reduce el coste a una pasada de prefijo y un token generado.

## Comparativa con modelos similares
No se dispone de modelos directamente comparables (otras variantes cuantizadas de mixtral o deciders con MoE ligero) en la informacion proporcionada. El propio repositorio enlaza variantes del mismo modelo en otros formatos (MLX 8-bit, MLX 6-bit, MLX 4-bit, MLX 3-bit y NVFP4), pero no benchmarks frente a terceros.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Speed-2-Decider-Pro-GGUF | 746.280.448 | no disponible | Apache 2.0 | GGUF |
| Speed-2-Decider-Pro-MLX-8bit/6bit/4bit/3bit | mismo base | no disponible | Apache 2.0 | MLX |
| Speed-2-Decider-Pro-NVFP4 | mismo base | no disponible | Apache 2.0 | NVFP4 |

## Limitaciones y advertencias
- El modelo esta disenado como decider con opciones cerradas; no debe esperarse generacion de texto abierta de calidad ni capacidades conversacionales generales.
- Riesgo de alucinacion: al ser un modelo especializado en seleccion de opciones, fuera de ese formato puede producir salidas poco fiables; se recomienda restringir la generacion a etiquetas/opciones explicitas.
- Idiomas: no se dispone de informacion sobre que idiomas estan soportados; el prompt de ejemplo esta en ingles.
- Contexto: la longitud de contexto no esta documentada en la informacion disponible.
- Cuantizaciones por debajo de 4.5 bpw: el autor las marca como para entornos con memoria limitada, con caidas notables de fidelidad (KL medio de 0.11-0.25 y acuerdos del 70-83%).
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero conviene revisar atribuciones del modelo base y del autor.
- Para produccion: usar Q4_K_M o superior si la fidelidad de decision es critica (KL medio de 0.022396 y 90.6% de acuerdo), y Q5_K_M si se busca el minimo KL de las variantes por debajo de 1 GB.
- Las metricas de fidelidad se han calculado sobre 64 prompts de decision; la generalizacion a otros dominios no esta validada en la informacion disponible.

## Enlaces
- [Hugging Face: Xylolabs/Speed-2-Decider-Pro-GGUF](https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-GGUF)
- [Modelo base: sKT-Ai-Labs/Speed-2-Decider-Pro](https://huggingface.co/sKT-Ai-Labs/Speed-2-Decider-Pro)
- [Guia del Model Zoo de Xylolabs](https://modelzoo.xylolabs.com/m/speed-2-decider-pro-gguf/)
- [Repositorio ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp)
- [Release llama.cpp b13072 (Linux x86-64)](https://github.com/ggml-org/llama.cpp/releases/download/b13072/llama-b13072-bin-ubuntu-x64.tar.gz)
- [Variante MLX 8-bit](https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-MLX-8bit)
- [Variante MLX 6-bit](https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-MLX-6bit)
- [Variante MLX 4-bit](https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-MLX-4bit)
- [Variante MLX 3-bit](https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-MLX-3bit)
- [Variante NVFP4](https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-NVFP4)
- BENCHMARKS.md (incluido en el repositorio GGUF; no se proporciona URL directa en la informacion disponible)
- Repositorio XylolabsInc/tensix-bfp-gptq (referenciado en los assets del README; no se proporciona URL directa en la informacion disponible)
