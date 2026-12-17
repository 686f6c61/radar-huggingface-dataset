# Xylolabs/KV1-1.2B-Tenstorrent-Tensix

## Resumen

KV1-1.2B-Tenstorrent-Tensix es una publicacion de pesos cuantizados del modelo klein-ml/KV1-1.2B (a su vez derivado de LiquidAI/LFM2.5-1.2B-Instruct) preparados por Xylolabs para ejecutarse en aceleradores Tenstorrent Tensix mediante la pila tt-metal/ttnn. El modelo base pertenece a la familia LFM2, una arquitectura hibrida orientada a eficiencia en inferencia con 1.200 millones de parametros, y aqui se distribuye en dos variantes de punto flotante por bloques: BFP4 (matrices MLP en `bfloat4_b`, atencion y convolucion en `bfloat8_b`) y BFP8 (capas lineales del decoder en `bfloat8_b`).

El objetivo no es mejorar la calidad del modelo original, sino ofrecer pesos que caen de forma bit-exacta sobre la rejilla numerica nativa de los tensores `ttnn.bfloat4_b` y `ttnn.bfloat8_b`, de modo que el hardware Tensix pueda ejecutar la inferencia sin conversiones adicionales. La cuantizacion se realizo con tecnicas OBS/GPTQ y se reportan metricas de fidelidad frente a la referencia BF16 (divergencia KL y acuerdo top-1 sobre WikiText-2).

Su relevancia es acotada pero concreta: es una de las pocas publicaciones que empaquetan un modelo LFM2 pequeno en formatos BFP nativos de Tenstorrent, lo que permite desplegar generacion de texto en Wormhole o Blackhole con un consumo de memoria reducido (0,967 GB empaquetados en BFP4 y 1,369 GB en BFP8).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2 (transformer hibrido con capas de atencion y convolucion), segun los tags de la model card |
| Parametros totales | 1,2 mil millones (1.2B, segun el nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (`bfloat4_b` en MLP, `bfloat8_b` en atencion/convolucion) y BFP8 (`bfloat8_b` en lineales del decoder); normas, embeddings y conv1d en BF16 |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (`lfm1.0`), permisos comerciales solo con ingresos anuales inferiores a 10 millones de USD |
| Formato de pesos | safetensors con matrices cuantizadas en rejilla BFP nativa de TT-NN; carpetas `bfp4/` y `bfp8/` |

## Arquitectura y entrenamiento

El modelo base es klein-ml/KV1-1.2B, derivado de LiquidAI/LFM2.5-1.2B-Instruct. LFM2 es una familia de transformers hibridos que combina bloques de atencion con capas convolucionales (conv1d), disenada para reducir coste de inferencia en dispositivos. La model card no detalla el numero de capas, dimensiones ocultas ni el corpus de entrenamiento del modelo original; tampoco indica si hubo RLHF, DPO o una fase de instruction tuning especifica mas alla de la herencia de LFM2.5-1.2B-Instruct.

La innovacion tecnica de esta publicacion es la cuantizacion bit-exacta a los formatos de bloque de Tenstorrent. Xylolabs aplica OBS/GPTQ para ajustar los pesos lineales de modo que, tras el redondeo, coincidan exactamente con valores representables en `ttnn.bfloat4_b` o `ttnn.bfloat8_b`. La carpeta BFP4 cuantiza las matrices MLP a 4 bits por bloque y mantiene atencion y convolucion en 8 bits; la carpeta BFP8 mantiene todas las lineales del decoder en 8 bits. Normas, embeddings y conv1d permanecen en BF16. La verificacion se hizo midiendo divergencia KL media y acuerdo top-1 frente a la referencia BF16 en fragmentos de 512 tokens de WikiText-2 con cache KV en BF16.

## Capacidades

- Generacion de texto autoregresiva en el idioma o idiomas cubiertos por el modelo base (no especificados en la model card).
- Razonamiento y generacion de codigo y matematicas: capacidades heredadas de LFM2.5-1.2B-Instruct, no documentadas de forma explicita en esta publicacion.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo de razonamiento (etiquetas think): no disponible.
- Vision o audio: no disponible; el pipeline declarado es unicamente `text-generation`.
- Ejecucion nativa en hardware Tenstorrent Tensix mediante TT-NN (`ttnn.bfloat4_b` / `ttnn.bfloat8_b`) y carga alternativa con `transformers` usando `trust_remote_code=True`.

## Casos de uso

- Inferencia en aceleradores Tenstorrent: el caso principal. Cargar la carpeta `bfp4/` o `bfp8/` en Wormhole o Blackhole con tensix-bfp-gptq y tensix-runner permite ejecutar generacion de texto sin reconvertir pesos, aprovechando la rejilla BFP nativa del hardware.
- Despliegue en entornos con memoria limitada: la variante BFP4 ocupa 0,967 GB empaquetados, lo que facilita alojar el modelo en tarjetas o modulos con poca memoria dedicada, a cambio de un acuerdo top-1 del 89,74 % frente a BF16.
- Aplicaciones que exigen alta fidelidad al modelo original: la variante BFP8 (1,369 GB, KL media 0,000833, acuerdo top-1 del 98,18 %) es adecuada cuando la degradacion de calidad debe ser minima, por ejemplo en tareas de resumen o generacion asistida donde pequenos cambios de distribucion afectan al resultado.
- Prototipado de pipelines de generacion de texto en `transformers`: ambas carpetas se pueden cargar con `trust_remote_code=True` en GPU o CPU convencionales para validar prompts y comportamiento antes de portar la inferencia a Tenstorrent.
- Evaluacion comparativa de cuantizacion: el par BFP4/BFP8 con metricas KL y top-1 publicadas sirve como referencia para estudiar el impacto de la cuantizacion por bloques en modelos de 1,2B.
- Chat y asistencia conversacional ligera: al heredar de un modelo instruct (LFM2.5-1.2B-Instruct), puede emplearse en asistentes de bajo coste en hardware Tenstorrent, siempre que el caso de uso tolere la perdida de fidelidad de la variante elegida.
- Investigacion en formatos BFP: util como banco de pruebas para desarrollar o validar kernels TT-NN que operen con `bfloat4_b` y `bfloat8_b`.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de la cuantizacion frente a la referencia BF16 (no benchmarks de tareas como MMLU o HumanEval).

| Variante | Formatos | Tamano empaquetado (GB) | KL media a BF16 | Acuerdo top-1 |
|---|---|---:|---:|---:|
| Xylolabs BFP4 (`bfp4/`) | MLP `bfloat4_b`, atencion/conv lineal `bfloat8_b`, normas/embeddings/conv1d `bf16` | 0,967 | 0,030509 | 89,74 % |
| Xylolabs BFP8 (`bfp8/`) | Lineales del decoder `bfloat8_b`, normas/embeddings/conv1d `bf16` | 1,369 | 0,000833 | 98,18 % |

Medicion realizada sobre fragmentos de 512 tokens de WikiText-2 con cache KV en BF16. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 1 GB para la variante BFP4 y 1,4 GB para BFP8 en pesos empaquetados, mas la cache KV y overhead de runtime (no cuantificados en la model card).
- GPU recomendadas: no aplica como objetivo principal; el modelo esta pensado para aceleradores Tenstorrent Tensix (Wormhole, Blackhole). Para carga con `transformers` en GPU convencional, cualquier GPU con al menos 4-6 GB de VRAM deberia ser suficiente, aunque no se publican requisitos oficiales.
- Compatibilidad con GPU de consumo: si, en principio cabe en GPUs de consumo actuales (RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090) al cargarse con `transformers`, siempre que el runtime soporte los formatos BFP o los desempaquete; no confirmado en la documentacion.
- Opciones de despliegue: TT-NN con tensix-bfp-gptq y tensix-runner (ruta nativa Tenstorrent); `transformers` con `trust_remote_code=True`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/KV1-1.2B-Tenstorrent-Tensix (este) | 1,2B | no disponible | BFP4 / BFP8 nativos TT-NN | LFM Open License v1.0 | Hugging Face, 0 descargas |
| klein-ml/KV1-1.2B | 1,2B | no disponible | BF16 (modelo base) | LFM Open License v1.0 (heredada) | Hugging Face |
| LiquidAI/LFM2.5-1.2B-Instruct | ~1,2B | no disponible | BF16 y cuantizaciones estandar | LFM Open License v1.0 | Hugging Face |

Los tres comparten linaje y licencia; la diferencia de esta publicacion es el empaquetado para Tenstorrent. No se dispone de datos de rendimiento en tareas para comparar calidad entre ellos.

## Limitaciones y advertencias

- La variante BFP4 pierde aproximadamente un 10 % de acuerdo top-1 frente a BF16 (89,74 %), lo que puede degradar tareas sensibles a la precision; BFP8 es la opcion conservadora (98,18 %).
- La licencia LFM Open License v1.0 restringe el uso comercial a empresas con ingresos anuales inferiores a 10 millones de USD; por encima se requiere licencia aparte de Liquid AI.
- El modelo base es de 1,2B parametros: su capacidad de razonamiento, codigo y conocimiento factual es limitada en comparacion con modelos de mayor tamano, y el riesgo de alucinacion es inherente a esa escala.
- No se documentan idiomas soportados, longitud de contexto ni capacidades de tool calling o agentes; no deben asumirse.
- La publicacion no esta afiliada ni respaldada por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- El modelo tiene 0 descargas y 0 likes en Hugging Face, lo que indica ausencia de validacion comunitaria.
- El soporte de los formatos BFP fuera de la pila TT-NN depende de que `transformers` y el codigo remoto los interpreten correctamente; no hay garantia documentada de compatibilidad con otros runtimes.
- No se han publicado benchmarks de tareas; cualquier estimacion de calidad en produccion debe validarse con evaluaciones propias.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/KV1-1.2B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/klein-ml/KV1-1.2B
- Modelo original: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runner de inferencia: https://github.com/XylolabsInc/tensix-runner
