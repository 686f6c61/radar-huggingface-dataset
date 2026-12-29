# Xylolabs/Speed-2-Decider-Pro-GGUF

## Resumen
Speed-2-Decider-Pro es un modelo de lenguaje ligero de tipo Mixture of Experts (MoE) entrenado desde cero para tomar decisiones tipadas: recibe un estado y un conjunto de opciones y selecciona la mas adecuada junto con probabilidades calibradas. Lo desarrolla sKT-Ai-Labs y la version analizada es una conversion a formato GGUF para llama.cpp publicada por Xylolabs, que inlcuye un conjunto de cuantizaciones desde IQ2_XXS hasta Q8_0, con pesos que van de 0,251 GB a 0,804 GB.

El modelo base Speed-2-Decider-Pro se convierte de forma sin perdidas desde la arquitectura original `Speed2CausalLM` a la clase estandar `MixtralForCausalLM`, con una correlacion de coeficientes de Pearson de 1,000000 y una divergencia KL de 1,91e-08 en FP32, lo que permite ejecutarlo en llama.cpp sin adaptaciones propietarias. Segun los metadatos del Hub, el modelo tiene 746.280.448 parametros totales y un tamano de repositorio de 5,6 GB para el conjunto completo de cuantizaciones.

Su relevancia actual radica en que ofrece un bloque de decision compacto y calibrado que cabe en GPUs de 8 GB incluso en cuantizacion Q8_0 con contexto de 2K, lo que lo hace apropiado para sistemas de enrutamiento, politicas de negocio y agentes que necesitan elegir entre alternativas concretas con baja latencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), convertible desde `Speed2CausalLM` a `MixtralForCausalLM` |
| Parametros totales | 746.280.448 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card cita 2K en el ejemplo de hardware para Q8_0) |
| Tipos de cuantizacion | IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, IQ3_XXS, IQ3_S, Q3_K_M, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); existen otras variantes del autor en MLX (8, 6, 4 y 3 bits) y NVFP4 |
| Tamano del repo | 5,6 GB |
| Libreria | llama.cpp |
| Pipeline | text-generation |

## Arquitectura y entrenamiento
Speed-2-Decider-Pro es un modelo MoE ligero orientado a decisiones tipadas: dada una instruccion, un estado y una lista de opciones con formato `clave: descripcion`, produce la opcion seleccionada y una distribucion de probabilidad calibrada sobre todas las alternativas. El modelo fue entrenado desde cero por sKT-Ai-Labs y su arquitectura nativa `Speed2CausalLM` se convirtio de forma lossless a `MixtralForCausalLM` (PCC de 1,000000 y KL de 1,91e-08 en FP32), lo que permite usar la clase Mixtral de llama.cpp sin modificar el grafo.

La ficha no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. Las cuantizaciones publicadas por Xylolabs usan imatrix, como indica la etiqueta correspondiente, y la model card reporta metricas por corpus de la divergencia KL media y la coincidencia top-1 frente al modelo original, ademas de una prueba de concordancia en 64 prompts de decision.

## Capacidades
- Decision tipada: selecciona una opcion entre un conjunto cerrado dado como `Options:` y devuelve la etiqueta elegida.
- Probabilidades calibradas: la model card incluye una funcion de utilidad para normalizar la probabilidad de todas las opciones candidatas, igual que en la evaluacion del benchmark.
- Generacion de texto conversacional en formato de turnos `### User:` y `### Assistant:`.
- Ejecucion en llama.cpp mediante GGUF, compatible con endpoints estandar.
- No se documentan capacidades de codigo, matematicas, vision, audio, tool calling ni agentes multi-paso en la informacion disponible.

## Casos de uso
- Enrutamiento de politicas de negocio: dado un estado (por ejemplo, una incidencia de facturacion) y un conjunto de acciones (`refund`, `escalate`, `ignore`), el modelo devuelve la accion y su probabilidad, util para sistemas de triaje.
- Validacion de decisiones en pipelines automatizados: integrar el modelo con una cuantizacion Q8_0 (0,804 GB) para ejecutar `llama-cli` o un endpoint llama.cpp embebido y obtener una respuesta de un solo token con temperatura 0 en cada caso de prueba.
- Agentes que necesitan un subcomponente de decision: las decisiones de bajo nivel (continuar, cancelar, confirmar) pueden delegarse al modelo mientras el agente principal gestiona el contexto largo.
- Clasificacion multiclase cerrada: la funcion `decide` calcula probabilidades normalizadas para cada opcion, lo que permite sustituir clasificadores tradicionales por un modelo generativo en tareas de etiquetado controlado.
- Control de calidad en produccion con recursos limitados: las cuantizaciones IQ2 a IQ3 (0,251-0,416 GB) se pueden desplegar en contenedores o dispositivos con poca VRAM para evaluar decisiones de forma aproximada.
- Sistemas de recomendacion de acciones: con un estado y opciones de recomendacion, el modelo sirve como filtro previo antes de invocar modelos generativos mayores.

## Benchmarks y rendimiento
La model card incluye metricas de fidelidad frente al modelo original para cada cuantizacion y una prueba de concordancia de 64 prompts de decision. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Cuantizacion | Pesos (GB) | KL media | Top-1 medio | Concordancia (64 prompts) |
|---|---:|---:|---:|---:|
| IQ2_XXS | 0,251 | 0,251306 | 58,00% | 46/64 (71,9%) |
| IQ2_XS | 0,270 | 0,230826 | 59,03% | 45/64 (70,3%) |
| IQ2_S | 0,289 | 0,221304 | 60,13% | 45/64 (70,3%) |
| IQ2_M | 0,307 | 0,132268 | 67,21% | 46/64 (71,9%) |
| Q2_K | 0,310 | 0,125229 | 67,99% | 52/64 (81,2%) |
| IQ3_XXS | 0,343 | 0,114105 | 69,52% | 50/64 (78,1%) |
| IQ3_S | 0,371 | 0,107446 | 70,55% | 53/64 (82,8%) |
| Q3_K_M | 0,416 | 0,058347 | 78,54% | 57/64 (89,1%) |
| IQ4_XS | 0,451 | 0,051667 | 79,57% | 57/64 (89,1%) |
| Q4_K_M | 0,527 | 0,022396 | 88,02% | 58/64 (90,6%) |
| Q5_K_M | 0,604 | 0,018663 | 89,23% | 60/64 (93,8%) |
| Q6_K | 0,658 | 0,018480 | 89,36% | 58/64 (90,6%) |
| Q8_0 | 0,804 | 0,017804 | 89,61% | 58/64 (90,6%) |

Las variantes por debajo de 4,5 bits por peso (marcadas con asterisco en la model card) estan pensadas para entornos con memoria limitada.

## Requisitos de hardware
- VRAM estimada para inferencia: desde aproximadamente 0,25 GB de pesos (IQ2_XXS) hasta 0,8 GB (Q8_0), mas el espacio para la cache KV y el contexto.
- Q8_0 cabe en una GPU de 8 GB con un contexto de 2K, segun indica la model card.
- No se especifican GPU concretas recomendadas (A100, H100, RTX 4090); el modelo es lo bastante pequeno para ejecutarse en GPU consumer de gama media y baja.
- Opciones de despliegue: llama.cpp (libreria principal, con `llama-cli` y soporte de endpoints), y cuantizaciones alternativas del autor en MLX (macOS, 8/6/4/3 bits) y NVFP4.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
No se han documentado en la informacion disponible modelos comparables de la misma categoria (decidores MoE ligeros). Como referencia de la familia Mixtral, el uso de `MixtralForCausalLM` permitiria ejecutar este modelo con las mismas herramientas que modelos Mixtral de mayor tamano, pero los datos de rendimiento de esos modelos no aparecen en la ficha.

| Aspecto | Speed-2-Decider-Pro (Q8_0) | Mixtral 8x7B (referencia de familia) |
|---|---|---|
| Parametros totales | 746.280.448 | ~46,7 mil millones |
| Longitud de contexto | no disponible | 32K |
| Licencia | Apache 2.0 | Apache 2.0 |
| Formato | GGUF (llama.cpp) | GGUF y safetensors |
| Enfoque | Decision tipada con probabilidades | Generacion general |
| VRAM | 0,8 GB a Q8_0 con 2K | no disponible |

## Limitaciones y advertencias
- El modelo esta disenado para seleccion entre opciones cerradas; fuera de ese formato su comportamiento no esta documentado.
- No hay datos publicados sobre sesgos del modelo ni sobre el idioma de entrenamiento, aunque la model card muestra prompts en ingles.
- El riesgo de alucinacion en la seleccion no se ha cuantificado; la metrica de concordancia en 64 prompts sugiere que incluso en Q8_0 existe una tasa de discrepancia de aproximadamente el 9,4%.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas, pero debe respetarse la atribucion a Jiyong Youn (hletrd) y Xylolabs Inc.
- Las cuantizaciones por debajo de 4,5 bits pierden precision de forma significativa (concordancia del 70,3% en IQ2_XS) y solo deben usarse en entornos con memoria muy limitada.
- El contexto maximo no esta documentado; el ejemplo de hardware menciona 2K, por lo que conviene validarlo antes de desplegar prompts largos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-GGUF
- Modelo base: https://huggingface.co/sKT-Ai-Labs/Speed-2-Decider-Pro
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/speed-2-decider-pro-gguf/
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-MLX-8bit
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-MLX-4bit
- Variante MLX 3-bit: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-MLX-3bit
- Variante NVFP4: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-NVFP4
