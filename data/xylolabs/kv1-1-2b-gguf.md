# Xylolabs/KV1-1.2B-GGUF

## Resumen
KV1-1.2B-GGUF es la coleccion de cuantizaciones en formato GGUF, calibradas con imatrix, del modelo klein-ml/KV1-1.2B, publicado por Xylolabs (Xylolabs Inc.). El modelo base deriva a su vez de LiquidAI/LFM2.5-1.2B-Instruct y esta pensado para inferencia en llama.cpp y entornos compatibles con GGUF, con un peso completo de 1.170.340.608 parametros (aproximadamente 1,2B). La arquitectura es la familia LFM2 (tag `lfm2` en la model card), orientada a generacion de texto conversacional.

El interes practico del repositorio esta en su matriz de cuantizaciones: ofrece desde variantes extremas (IQ1_S de 0,304 GB con un KL medio de 2,8281) hasta cuantizaciones casi sin perdida (Q8_0 de 1,246 GB con KL medio 0,0008). Eso permite ejecutar el modelo en un rango amplio de hardware, desde dispositivos con muy poca memoria hasta GPU de 8 GB con contexto de 32K usando Q8_0. La calibracion con imatrix es la innovacion principal del paquete.

El repositorio acumula unas 15.028 descargas y 1 like, lo que indica un uso moderado centrado en despliegues locales con llama.cpp. La licencia es LFM 1.0 (marcada como `other`), heredada del modelo base. Los idiomas soportados no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | LFM2 (familia LFM2, derivation de LiquidAI/LFM2.5-1.2B-Instruct) |
| Parametros totales | 1.170.340.608 (aproximadamente 1,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso fija `-c 4096` y la seccion de hardware menciona 32K para Q8_0 |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, IQ3_XXS, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (calibradas con imatrix) |
| Idiomas soportados | no disponible |
| Licencia | LFM 1.0 (`license: other`, `license_name: lfm1.0`) |
| Formato de pesos | GGUF (libreria `gguf`, compatible con llama.cpp) |

## Arquitectura y entrenamiento
La model card identifica el modelo con el tag `lfm2` y como derivado de LiquidAI/LFM2.5-1.2B-Instruct a traves de klein-ml/KV1-1.2B. No se aportan detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre etapas de RLHF o DPO en la informacion disponible. Tampoco se especifica si el base emplea mecanismos como atencion lineal u otras innovaciones del checkpoint original.

El unico detalle tecnico propio de esta publicacion es el proceso de cuantizacion: las variantes GGUF estan calibradas con imatrix. Ademas, la model card advierte de una diferencia relevante frente al checkpoint original: el checkpoint de partida usa una cache KV personalizada de 2 bits, mientras que llama.cpp estandar ejecuta una cache KV FP16/Q8. Esto implica que la inferencia con este GGUF no reproduce exactamente el comportamiento numerico del modelo original en lo referido a la cache KV. Las metricas de fidelidad de la cuantizacion se calculan contra los pesos de referencia klein-ml/KV1-1.2B-GGUF en BF16, sobre WikiText-2 (80 chunks), chat (40 chunks) y texto held-out (40 chunks) a `-c 512`.

## Capacidades
- Generacion de texto en modo conversacional (el repo incluye el tag `conversational`).
- Inferencia local mediante llama.cpp con el binario `llama-cli`.
- Seleccion flexible de precision: desde cuantizaciones extremas de ~300 MB hasta Q8_0 casi sin perdida.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- No disponible: tool calling / function calling, capacidades de agente, razonamiento multi-paso, multilingue, vision, audio o modo thinking. La informacion proporcionada no las menciona.

## Casos de uso
- Ejecucion local en portatil o escritorio sin GPU discreta: usando IQ1_S o IQ2_M (0,304-0,434 GB) se puede cargar el modelo en CPU con llama.cpp y mantener generacion de texto conversacional basica.
- Despliegue en GPU consumer de 8 GB con contexto amplio: la model card indica que Q8_0 (1,246 GB) cabe en una GPU de 8 GB con contexto de 32K, lo que lo hace adecuado para chat local con ventanas largas y precision casi sin perdida.
- Prototipado rapido y pruebas de integracion: con Q4_K_M (0,731 GB, KL medio 0,0286) se obtiene un punto de partida equilibrado para probar prompts, plantillas de chat y comparativas de salida sin consumir demasiada memoria.
- Servicios de generacion de texto de baja latencia y bajo coste: al tratarse de un modelo de ~1,2B, se puede servir con llama.cpp en contenedores pequenos y escalar horizontalmente, aceptando la perdida de calidad inherente a cuantizaciones bajas.
- Investigacion de cuantizacion: el repositorio publica KL medio y top-1 por variante, por lo que sirve como banco de pruebas para evaluar el impacto de imatrix y de distintos niveles de bits en un modelo LFM2 pequeno.
- Demos y entornos de videojuegos o embebidos con presupuesto de memoria muy reducido: las variantes IQ1/IQ2 permiten incorporar un generador de texto de ~300-500 MB en entornos con limites estrictos de RAM.
- Evaluacion de agentes y flujos automatizados: el repo indica compatibilidad con endpoints; solo debe usarse si el flujo no requiere tool calling, ya que no hay evidencia en la documentacion proporcionada de que el modelo lo soporte.

## Benchmarks y rendimiento
La model card no publica benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). En su lugar incluye metricas de fidelidad de cuantizacion frente al BF16 GGUF de referencia (WikiText-2 80 chunks, chat 40 chunks, held-out 40 chunks, `-c 512`).

| Cuantizacion | Tamano | KL medio | Wiki top-1 | Nota |
|---|---:|---:|---:|---|
| IQ1_S | 0,304 GB | 2,8281 | 29,98% | extrema |
| IQ1_M | 0,327 GB | 2,0532 | 39,26% | extrema |
| IQ2_XXS | 0,365 GB | 1,1817 | 51,64% | extrema |
| IQ2_XS | 0,396 GB | 0,7908 | 59,44% | extrema |
| IQ2_S | 0,404 GB | 0,6458 | 63,12% | extrema |
| IQ2_M | 0,434 GB | 0,4748 | 67,25% | diminuta |
| Q2_K | 0,483 GB | 0,4761 | 65,57% | diminuta |
| IQ3_XXS | 0,491 GB | 0,2392 | 74,92% | diminuta |
| IQ3_S | 0,558 GB | 0,1476 | 78,83% | pequena |
| IQ3_M | 0,567 GB | 0,1257 | 80,16% | pequena |
| Q3_K_M | 0,600 GB | 0,1100 | 81,50% | pequena |
| IQ4_XS | 0,663 GB | 0,0437 | 88,18% | 4 bits compacta |
| IQ4_NL | 0,696 GB | 0,0432 | 87,95% | 4 bits compacta |
| Q4_K_S | 0,700 GB | 0,0319 | 89,81% | 4 bits compacta |
| Q4_K_M | 0,731 GB | 0,0286 | 90,11% | por defecto |
| Q5_K_M | 0,843 GB | 0,0085 | 94,75% | equilibrada |
| Q6_K | 0,963 GB | 0,0034 | 96,47% | alta precision |
| Q8_0 | 1,246 GB | 0,0008 | 98,35% | casi sin perdida |

No se han publicado resultados de benchmarks en la informacion disponible para tareas de razonamiento, codigo o matematicas.

## Requisitos de hardware
- VRAM estimada: entre ~0,3 GB (IQ1_S) y ~1,25 GB (Q8_0) solo de pesos; hay que sumar la cache KV segun contexto y precision (FP16 o Q8 en llama.cpp).
- GPU recomendadas: para Q8_0 con contexto de 32K la model card indica que cabe en una GPU de 8 GB. Cualquier GPU con 8 GB o mas (RTX 3060/4060/4060 Ti, RTX 4070, RTX 4090, A10, L4, A100, H100) es sobrada; tambien funciona en CPU en modo solo-CPU.
- Cabe en consumer GPU: si, ampliamente; incluso integradas con 8 GB de memoria compartida si se usan cuantizaciones Q4_K_M o inferiores.
- Opciones de despliegue: llama.cpp (la model card documenta `llama-cli -hf Xylolabs/KV1-1.2B-GGUF:Q4_K_M -ngl 99 -c 4096`), backends compatibles con GGUF (Ollama, llama-server, etc., no verificados de forma explicita en la informacion proporcionada), y despliegue en endpoints del Hub (`endpoints_compatible`). vLLM y TGI no se mencionan para este formato.
- Latencia y throughput: no disponible. No se han publicado cifras de tokens por segundo en la model card.

## Comparativa con modelos similares
No se dispone de comparativas de rendimiento publicadas para este modelo. Como alternativas de la misma categoria (modelos pequenos de ~1-1,5B para ejecucion local en llama.cpp) pueden considerarse las siguientes, aunque los datos no estan presentes en la informacion proporcionada y se listan solo como referencia de categoria:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| KV1-1.2B-GGUF (Xylolabs) | ~1,17B | no disponible (ejemplos con 4K; mencion a 32K en 8 GB) | LFM 1.0 | GGUF en Hugging Face, ~15k descargas |
| klein-ml/KV1-1.2B (base sin cuantizar) | ~1,17B | no disponible | LFM 1.0 | Hugging Face |
| LiquidAI/LFM2.5-1.2B-Instruct (modelo original) | ~1,2B | no disponible | LFM 1.0 | Hugging Face |
| Otras opciones ~1B en GGUF | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- La model card no documenta sesgos conocidos; como cualquier modelo de ~1,2B cuantizado, puede mostrar alucinaciones y perdida de coherencia en contextos largos o tareas complejas.
- Las cuantizaciones extremas (IQ1_S a IQ2_S) degradan gravemente la distribucion de salida: KL medio entre 0,65 y 2,83 y top-1 por debajo del 64%. No son adecuadas para uso en produccion.
- Diferencia frente al checkpoint original: llama.cpp estandar usa cache KV FP16/Q8 en lugar de la cache KV personalizada de 2 bits del checkpoint, por lo que el comportamiento numerico no es identico al del modelo de referencia.
- Licencia LFM 1.0: se debe revisar `LICENSE` y `NOTICE` antes de uso comercial, ya que puede incluir condiciones adicionales respecto a una licencia Apache o MIT.
- Idiomas soportados no disponibles: la calidad en espanol o en idiomas distintos del ingles no esta verificada en la informacion proporcionada.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso; no debe asumirse su disponibilidad.
- El contexto maximo no esta especificado en la model card; el ejemplo de uso emplea 4096 y el aviso de hardware menciona 32K solo para Q8_0.
- Las metricas de fidelidad se han calculado frente a un GGUF BF16 concreto del modelo base (klein-ml/KV1-1.2B-GGUF), no frente al modelo original en PyTorch.
- Uso en produccion: la baja popularidad del repo (1 like) reduce la probabilidad de que haya recibido validacion comunitaria extensa.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/KV1-1.2B-GGUF
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/kv1-1.2b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Modelo base: https://huggingface.co/klein-ml/KV1-1.2B
- Modelo original: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Repositorio del autor (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card, no enlazado de forma explicita; se encuentra dentro del repositorio): no disponible
- accuracy-by-size.csv (referenciado en la model card, dentro del repositorio): no disponible
