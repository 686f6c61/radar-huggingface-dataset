# Xylolabs/Speed-2-Decider-GGUF

## Resumen

Speed-2-Decider-GGUF es la version cuantizada en formato GGUF para llama.cpp del modelo Speed-2-Decider, desarrollado por Xylolabs sobre el modelo base sKT-Ai-Labs/Speed-2-Decider. Se trata de un modelo de lenguaje especializado en decisiones tipadas: dado un estado o contexto y un conjunto de opciones etiquetadas, el modelo selecciona la opcion optima y devuelve probabilidades calibradas sobre las alternativas.

El modelo emplea una arquitectura Mixture-of-Experts (MoE) de tipo Mixtral, con 746.280.448 parametros totales segun los metadatos del Hub, y se ha convertido sin perdidas desde la clase original Speed2CausalLM a MixtralForCausalLM (PCC = 1.000000 y KL = 1.25e-08 en FP32). Su relevancia actual radica en que ofrece un caso de uso muy acotado —la toma de decisiones binarias o multiopcion con salida probabilistica— en un paquete de menos de 1 GB, lo que permite desplegarlo en equipos con recursos muy limitados.

El repositorio incluye 14 archivos GGUF con cuantizaciones desde IQ2_XXS (0,251 GB) hasta Q8_0 (0,804 GB), con metricas de fidelidad frente al modelo original (KL medio, top-1 y acuerdo en un conjunto de 64 prompts de decision). La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) de tipo Mixtral (MixtralForCausalLM); originalmente Speed2CausalLM |
| Parametros totales | 746.280.448 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, IQ3_XXS, IQ3_S, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); existen tambien versiones MLX de 8, 6, 4 y 3 bits y NVFP4 |

## Arquitectura y entrenamiento

Speed-2 es un modelo Mixture-of-Experts (MoE) entrenado desde cero especificamente para decisiones tipadas. La arquitectura original se implementa en la clase Speed2CausalLM, que Xylolabs ha convertido de forma sin perdidas a la implementacion estandar MixtralForCausalLM, lo que permite ejecutarlo en llama.cpp sin modificar el runtime. La conversion se valido con una correlacion de Pearson de 1.000000 y una divergencia KL de 1.25e-08 en FP32.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion GGUF se ha generado con imatrix, segun las etiquetas del repositorio, lo que sugiere el uso de matrices de importancia para mejorar la fidelidad de los formatos de baja precision. El modelo base se publica bajo la misma licencia Apache 2.0.

## Capacidades

- Toma de decisiones tipadas: selecciona una opcion entre un conjunto de alternativas presentadas en un bloque `Options:` y devuelve la eleccion junto con probabilidades normalizadas sobre todas las opciones.
- Decisiones binarias: soporta opciones del tipo `true`/`false` con probablidades calibradas.
- Generacion de texto condicionada a un prompt estructurado con secciones `### User:` y `### Assistant:`.
- Salida determinista en modo greedy con `--temp 0` y `-n 1` para tareas de clasificacion booleana.
- Compatibilidad con llama.cpp y con el protocolo de endpoints del Hub (`endpoints_compatible`).
- Capacidad conversacional segun la etiqueta `conversational` del repositorio.
- No se documentan capacidades de tool calling, agentes multi-paso, vision, audio, modo thinking ni razonamiento extendido.

## Casos de uso

- Enrutamiento de decisiones de negocio: el modelo recibe un estado (por ejemplo, "cliente cobrado dos veces") y opciones binarias, y devuelve la decision con su probabilidad. Adecuado por su tamano inferior a 1 GB y su enfoque especifico en decisiones tipadas.
- Moderacion y politicas automaticas: clasificar contenido o solicitudes en categorias predefinidas presentando las categorias como opciones y usando las probabilidades calibradas para aplicar umbrales.
- Clasificacion de tickets de soporte: asignar categorias o prioridades a incidentes con una llamada barata por token y salida probabilistica auditable.
- Sistemas de recomendacion con guardarrailes: seleccionar entre acciones candidatas (aceptar, rechazar, escalar) con probabilidades que permiten automatizar solo los casos de alta confianza.
- Filtros en pipelines de datos: decidir si un registro debe pasar, descartarse o revisarse, integrado en un proceso de ingestion mediante llama.cpp.
- Prototipado en portatil o Raspberry Pi: al ocupar menos de 1 GB en cuantizacion Q4_K_M y poderse ejecutar con llama.cpp sin GPU dedicada, sirve para probar flujos de decision antes de escalar a un modelo mayor.
- Evaluacion de agentes: usar las probabilidades como señal de confianza para decidir si un paso intermedio de un agente requiere revision humana.

## Benchmarks y rendimiento

El repositorio publica metricas de fidelidad de cada cuantizacion frente al modelo original: divergencia KL media, acuerdo top-1 y acuerdo en un conjunto de 64 prompts de decision. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Archivo | Pesos (GB) | KL medio | Top-1 medio | Decision (64 prompts) |
|---|---:|---:|---:|---:|
| IQ2_XXS | 0,251 | 0,250226 | 57,89% | 46/64 (71,9%) |
| IQ2_XS | 0,270 | 0,227064 | 59,39% | 45/64 (70,3%) |
| IQ2_S | 0,289 | 0,217285 | 60,16% | 47/64 (73,4%) |
| IQ2_M | 0,307 | 0,130067 | 67,63% | 45/64 (70,3%) |
| Q2_K | 0,310 | 0,124556 | 68,53% | 47/64 (73,4%) |
| IQ3_XXS | 0,343 | 0,110560 | 69,74% | 49/64 (76,6%) |
| IQ3_S | 0,371 | 0,103751 | 70,68% | 54/64 (84,4%) |
| Q3_K_M | 0,416 | 0,056122 | 78,60% | 59/64 (92,2%) |
| IQ4_XS | 0,451 | 0,051668 | 79,74% | 58/64 (90,6%) |
| Q4_K_S | 0,470 | 0,050604 | 79,70% | 56/64 (87,5%) |
| Q4_K_M | 0,527 | 0,021890 | 88,32% | 56/64 (87,5%) |
| Q5_K_M | 0,604 | 0,018250 | 89,52% | 61/64 (95,3%) |
| Q6_K | 0,658 | 0,017269 | 89,61% | 62/64 (96,9%) |
| Q8_0 | 0,804 | 0,016495 | 89,65% | 61/64 (95,3%) |

Los formatos por debajo de 4,5 bits por peso (marcados con asterisco en la model card) estan pensados para entornos con memoria limitada: en Q2_K el acuerdo de decision cae al 73,4% y en IQ2_XS al 70,3%, frente al 96,9% de Q6_K.

## Requisitos de hardware

- VRAM estimada: entre 0,25 GB (IQ2_XXS) y 0,80 GB (Q8_0) solo para pesos; con la sobrecarga de contexto y runtime, cabe holgadamente en cualquier GPU con 2 GB o mas.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. En GPU, cualquier tarjeta consumer reciente (GTX 1660, RTX 3060, RTX 4090, etc.) es mas que suficiente. GPU de datacenter como A100 o H100 no son necesarias.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer y tambien en CPU y dispositivos tipo Raspberry Pi.
- Opciones de despliegue: llama.cpp (recomendado y principal, con binarios oficiales b13072 o superiores), ademas de la compatibilidad con el endpoint del Hub; el modelo base original se ejecuta con Transformers (`trust_remote_code=True`). Existen variantes MLX 8/6/4/3-bit y NVFP4 para otros ecosistemas.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento en benchmarks estandar que permitan comparar Speed-2-Decider con modelos de la misma categoria. A modo de referencia estructural:

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Speed-2-Decider (este) | 746 M | no disponible | Apache 2.0 | GGUF, MLX, NVFP4 |
| Modelos decodificadores de ~1B (p. ej. familia Llama/Qwen 1B) | ~1B | no disponible | variable | safetensors, GGUF |
| Clasificadores/encoders pequenos (p. ej. DeBERTa, MiniLM) | 100-500 M | 512 | variable | safetensors |

La comparativa cuantitativa con alternativas no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta disenado para decisiones tipadas con un formato de prompt concreto (`### User:`, `Options:`, `### Assistant:`); usarlo como generador de texto general puede producir resultados pobres.
- En cuantizaciones por debajo de 4,5 bits el acuerdo de decision baja hasta el 70,3%, por lo que no se recomiendan para aplicaciones en produccion sin revision humana.
- No se dispone de informacion sobre sesgos, idiomas soportados ni composicion del dataset de entrenamiento; esto impide evaluar su comportamiento fuera del dominio previsto.
- Existe riesgo de alucinacion en la eleccion de opciones si el prompt no sigue el formato esperado o si las opciones no son mutuamente excluyentes.
- La longitud de contexto no esta documentada; no se recomienda usar prompts largos sin verificar el limite en la configuracion del modelo original.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el archivo NOTICE del repositorio.
- El modelo base original requiere `trust_remote_code=True`, lo que implica ejecutar codigo remoto al cargarlo con Transformers; la version GGUF evita esa necesidad al usar llama.cpp.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Speed-2-Decider-GGUF
- Modelo base: https://huggingface.co/sKT-Ai-Labs/Speed-2-Decider
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/speed-2-decider-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Binarios llama.cpp b13072: https://github.com/ggml-org/llama.cpp/releases/download/b13072/llama-b13072-bin-ubuntu-x64.tar.gz
- Repositorio de cuantizacion BFP-GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/Speed-2-Decider-MLX-8bit
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/Speed-2-Decider-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Speed-2-Decider-MLX-4bit
- Variante MLX 3-bit: https://huggingface.co/Xylolabs/Speed-2-Decider-MLX-3bit
- Variante NVFP4: https://huggingface.co/Xylolabs/Speed-2-Decider-NVFP4
