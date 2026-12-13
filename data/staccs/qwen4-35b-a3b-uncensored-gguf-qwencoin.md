# staccs/Qwen4-35B-A3B-Uncensored-GGUF-Qwencoin

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF-Qwencoin es una cuantizacion GGUF publicada por el usuario staccs sobre el modelo Qwen/Qwen4-35B-A3B, en su variante "AtomicChat uncensored" (abliterada). El modelo base es un transformer de tipo mezcla de expertos (MoE) de la familia Qwen4, identificado en la model card como `Qwen4MoeForConditionalGeneration` con `model_type: qwen4_moe`, y esta etiquetado como `image-text-to-text`, lo que sugiere capacidades multimodales de entrada. El nombre comercial "35B-A3B" indica 35 mil millones de parametros totales con aproximadamente 3 mil millones activos por token, aunque el dato real de safetensors reportado en el repositorio es de 56.376.690.560 parametros totales.

El repositorio se presenta como un "open bake": el autor declara explicitamente que el circuito propietario que da nombre al proyecto (Qwencoin) no esta probado en los pesos de este commit, y retira afirmaciones previas de la model card anterior. La seccion "Gate" muestra que la mayoria de las comprobaciones estan en estado "pending" y una en estado "fail" (`forward-reads-circuit`). Esto es relevante: la ficha describe una cuantizacion funcional para inferencia con llama.cpp, pero no debe interpretarse como un modelo con capacidades criptograficas o de verificacion integradas.

El interes practico reside en disponer de una version abliterada (sin los rechazos habituales del modelo base) en ocho niveles de cuantizacion que van de 21,55 GiB a 55,87 GiB, permitiendo su despliegue desde GPUs de 24 GB hasta sistemas con 128 GB de memoria unificada como Strix Halo. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`Qwen4MoeForConditionalGeneration`, `model_type: qwen4_moe`) |
| Parametros totales | 56.376.690.560 (dato real de safetensors); el nombre indica 35B |
| Parametros activos | aproximadamente 3B segun el sufijo A3B del nombre (no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XXS, IQ2_XS, IQ3_S, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 315,2 GB); el modelo base se distribuye en safetensors |
| Pipeline | image-text-to-text |
| Modelo base | Qwen/Qwen4-35B-A3B (variante AtomicChat uncensored, abliterada) |
| Chat template | no disponible (la card indica "none upstream") |
| Runtime | llama.cpp >= b12971 (PR #33626, soporte nativo qwen4), builds HIP, Vulkan y Metal |

## Arquitectura y entrenamiento

El modelo base es un transformer con capas de mezcla de expertos: la model card menciona explicitamente un "Mixture-of-experts host" con router aprendido, y advierte que un router no puede alojar el circuito propietario, lo que confirma la presencia de enrutamiento por token. El pipeline `image-text-to-text` y la clase `Qwen4MoeForConditionalGeneration` apuntan a un modelo multimodal con torre de vision y generacion de texto. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La variante publicada por staccs aplica una abliteracion realizada por AtomicChat sobre el checkpoint de Qwen, es decir, una modificacion de direcciones de activacion para eliminar comportamientos de rechazo. Posteriormente se cuantiza a GGUF con tecnicas de imatrix (etiqueta `imatrix` en los tags). La model card indica que la construccion del circuito propietario no ha superado el control de calidad: no hay manifiesto `qwencoin-circuits.json`, el checkpoint preparado no tiene mapa de pesos y el estado de `forward-reads-circuit` es "fail". Por tanto, los pesos publicados deben tratarse como una cuantizacion abliterada del modelo base, sin las supuestas capas de circuito.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text).
- Razonamiento y respuesta a instrucciones, heredado del modelo base Qwen4.
- Generacion de codigo y matematicas, segun las capacidades del modelo base (no verificadas en la informacion disponible).
- Soporte de tool calling: la model card menciona un "native tool slot" de la familia, aunque indica que no se detecto plantilla de chat ni slot de herramientas upstream.
- Capacidades multilingues: no disponibles.
- Comportamiento abliterado: se espera menor tasa de rechazos ante peticiones que el modelo base rechazaria.
- No incluye, en este commit, las capacidades de circuito criptografico (sha256, QWork/1, Leanify/1) que el autor declara pendientes o fallidas.

## Casos de uso

- Inferencia local en GPU de consumo: la cuantizacion IQ2_XXS ocupa 21,71 GiB totales y cabe en una GPU de 24 GB, lo que permite ejecutar un MoE de 56B parametros en hardware de gama alta para escritorio.
- Despliegue en estaciones con 36 GB de VRAM: IQ2_XS, IQ3_S e IQ4_XS caben en este rango, ofreciendo un equilibrio entre calidad y memoria para tareas de asistencia y generacion.
- Servidores con memoria unificada grande (128 GB, Strix Halo): todas las cuantizaciones, incluida Q8_0 con 56,03 GiB, caben y permiten servir el modelo con la maxima fidelidad de pesos disponible.
- Analisis de imagenes y documentos: gracias al pipeline image-text-to-text, puede usarse para describir capturas, extraer informacion de diagramas o responder preguntas sobre imagenes en aplicaciones de soporte.
- Generacion de codigo sin filtros: la variante abliterada resulta adecuada para entornos de investigacion que necesitan respuestas sin rechazos en tareas de seguridad ofensiva, analisis de vulnerabilidades o generacion de exploits controlada.
- Experimentacion con modelos MoE: util para investigadores que quieren medir el impacto de la cuantizacion (de IQ2_XXS a Q8_0) en la calidad de un MoE grande sin disponer de un cluster.
- Chat conversacional con contexto largo: adecuado para asistentes en local mediante llama.cpp, siempre que se valide la ventana de contexto real del modelo base (no disponible en esta ficha).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas equivalentes, ni comparaciones numericas con el modelo base o con otras cuantizaciones.

## Requisitos de hardware

- VRAM estimada por cuantizacion (pesos + overhead segun la tabla de la model card):
  - IQ2_XXS: 21,55 GiB de pesos, 21,71 GiB totales; cabe en 24 GB.
  - IQ2_XS: 22,57 GiB de pesos, 22,72 GiB totales; requiere 36 GB o mas.
  - IQ3_S: 28,95 GiB de pesos, 29,11 GiB totales; requiere 36 GB o mas.
  - IQ4_XS: 33,00 GiB de pesos, 33,15 GiB totales; requiere 36 GB o mas.
  - Q4_K_M: 35,93 GiB de pesos, 36,08 GiB totales; requiere 128 GB.
  - Q5_K_M: 40,65 GiB de pesos, 40,81 GiB totales; requiere 128 GB.
  - Q6_K: 50,42 GiB de pesos, 50,58 GiB totales; requiere 128 GB.
  - Q8_0: 55,87 GiB de pesos, 56,03 GiB totales; requiere 128 GB.
- GPU recomendadas: RTX 4090 o similar de 24 GB para IQ2_XXS; GPUs de 36 GB (A100 40 GB, RTX 6000 Ada) para IQ2_XS a IQ4_XS; sistemas con 128 GB de memoria unificada (Strix Halo) para Q4_K_M en adelante.
- Cabe en GPU de consumo: si, la cuantizacion IQ2_XXS en 24 GB; el resto exige mayor capacidad.
- Opciones de despliegue: llama.cpp (builds HIP, Vulkan y Metal) con version >= b12971 (PR #33626, soporte nativo qwen4). TensorFold para ROCm, MLX y MPS esta en PRs abiertas y el autor indica que aun no se ha generado ningun token desde esos loaders.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-GGUF-Qwencoin | 56,4B totales (MoE, ~3B activos) | no disponible | Apache 2.0 | GGUF en HF | Abliterado, 8 cuantizaciones, runtime llama.cpp |
| Qwen/Qwen4-35B-A3B (base) | 56,4B totales (MoE) | no disponible | Apache 2.0 (segun repo derivado) | safetensors en HF | Modelo original sin abliterar; referencia de calidad |
| Otras cuantizaciones GGUF del mismo base | 56,4B totales | no disponible | Apache 2.0 | GGUF en HF | Sin abliterar; comportamiento de rechazo estandar |

No se dispone de datos de benchmarks que permitan comparar rendimiento numerico entre estas opciones.

## Limitaciones y advertencias

- La model card reconoce que el circuito Qwencoin no esta probado en los pesos de este commit; no debe asumirse ninguna capacidad criptografica o de verificacion.
- El estado del control de calidad incluye un fallo explicito (`forward-reads-circuit`) y multiples comprobaciones pendientes; la construccion no ha sido validada.
- Al ser una variante abliterada, el modelo puede generar contenido que el modelo base rechazaria; requiere filtros y politicas de uso en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay evaluaciones publicadas que lo cuantifiquen.
- No se dispone de informacion sobre sesgos, idiomas soportados ni longitud de contexto; conviene validarlos antes de desplegar.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y la abliteracion pueden estar sujetos a terminos adicionales del autor original (no detallados en la informacion disponible).
- El soporte de TensorFold (ROCm, MLX, MPS) no esta operativo; solo llama.cpp esta confirmado.
- El repositorio ocupa 315,2 GB, lo que exige espacio de almacenamiento considerable para descargar todas las cuantizaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Qwen4-35B-A3B-Uncensored-GGUF-Qwencoin
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- PR de llama.cpp con soporte nativo qwen4: https://github.com/ggml-org/llama.cpp/pull/33626
- PRs de TensorFold: https://github.com/staccDOTsol/TensorFold/pull/4, https://github.com/staccDOTsol/TensorFold/pull/5, https://github.com/staccDOTsol/TensorFold/pull/6
