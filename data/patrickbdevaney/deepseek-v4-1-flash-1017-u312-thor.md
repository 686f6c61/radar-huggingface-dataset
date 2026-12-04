# patrickbdevaney/DeepSeek-V4.1-Flash-1017-U312-Thor

## Resumen

DeepSeek-V4.1-Flash-1017-U312-Thor es una compilación podada y cuantizada del modelo multimodal DeepSeek-V4.1-Flash-1017, publicada por el usuario patrickbdevaney. No se trata de un modelo entrenado desde cero, sino de una distribución optimizada para ejecutarse en una única unidad NVIDIA Jetson AGX Thor de 128 GB. El autor recorta los expertos enrutados de 384 a 312 por capa, mantiene 6 activos más uno compartido y cuantiza los pesos de los expertos a una media de 1,767 bits por peso.

La relevancia de esta ficha radica en que demuestra una técnica de despliegue de un modelo MoE de gran tamaño en hardware de borde (edge), algo poco habitual. El modelo conserva la torre de visión y las capas de decodificación especulativa DSpark/MTP del modelo base, y sirve la ruta densa mediante una superposición NVFP4. La licencia MIT heredada facilita su uso comercial, aunque las cifras de rendimiento publicadas son mediciones del propio autor sobre su hardware, no resultados de benchmarks estándar de la comunidad.

El modelo está pensado para inferencia local en Jetson Thor, con las tablas Engram leídas por token desde NVMe. Su evaluación se basa en métricas de fidelidad respecto al modelo sin podar (KL, acuerdo top-1) y en un conjunto de 21 suites de tareas, no en benchmarks convencionales como MMLU o HumanEval.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (hereda la del modelo base DeepSeek-V4.1-Flash-1017); expertos enrutados podados a 312 de 384 por capa, 6 activos mas 1 compartido |
| Parametros totales | no disponible (el repositorio indica 97.564.262.400 bytes, 90,9 GiB, solo para los slots de expertos conservados) |
| Parametros activos | no disponible (6 expertos enrutados activos de 312 conservados, mas 1 compartido) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos: IQ1_M (12.359 slots), MXFP4 (77), IQ2_XXS (27), IQ2_XS (13), Q3_K (4); media 1,767 bpw. Ruta densa: superposicion NVFP4 en variante GPTQ (recomendada) o RTN |
| Idiomas soportados | no disponible (la evaluacion menciona una mejora en el bucket multilingue, sin listar idiomas) |
| Licencia | MIT, heredada del modelo base |
| Formato de pesos | safetensors con disposicion `thor-v1` (`layer-NN.safetensors`, `mtp-0..2.safetensors`, `vision.safetensors`, `d2-tables.safetensors`, `overlay_nvfp4/` y `overlay_nvfp4_gptq/`) |

## Arquitectura y entrenamiento

El modelo es una versión cuantizada y podada del checkpoint `deepseek-ai/DeepSeek-V4.1-Flash-1017` (commit `1bae0e1088993b9b82de08f59de5be5a34e42170`). La poda afecta a los expertos enrutados: se conservan 312 de 384 por capa, con un conjunto de retención identificado por la huella `3c866f2d…` en `keepset.json`. Los 12.480 slots de expertos conservados se cuantizan de forma mixta (mayoritariamente IQ1_M, con algunos MXFP4 bit-exactos del origen, IQ2_XXS, IQ2_XS y Q3_K), lo que da una media de 1,767 bits por peso.

La ruta densa se sirve desde una superposición NVFP4, disponible en dos variantes: una redondeada con GPTQ (recomendada por el autor) y otra con redondeo RTN. Las capas de decodificación especulativa DSpark/MTP (tres archivos `mtp-0..2.safetensors`) y la torre de visión más el alineador (`vision.safetensors`, BF16) se mantienen sin cambios respecto al modelo base. El autor indica que la compilación está "sin curar" (unhealed, sin ganancia plegada) y que las tablas Engram se leen por token desde NVMe. No se detallan en la información disponible los datos de entrenamiento originales, el número de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento multimodal: el pipeline es `image-text-to-text`, por lo que admite entradas de imagen y texto.
- Decodificación especulativa mediante las capas DSpark/MTP heredadas del modelo base.
- Uso de herramientas (tool calling): la evaluación L1b mide específicamente los tokens de decisión de llamadas a herramientas (nombre, clave de argumento, valor y fin de llamada).
- Razonamiento multi-paso y de dominio: las suites evaluadas incluyen CTIBench (RCM y VSP), MedCalc, MedXpertQA y Qiskit HumanEval.
- Capacidades multilingües: la comparación L1 reporta una mejora notable en el bucket multilingüe (KL 0,437 frente a 1,658 del build A192), aunque no se listan idiomas concretos.
- Generación de código: incluida en la evaluación (Qiskit HumanEval, KernelBench L1), con una regresión medida en generación de código larga (véase Limitaciones).

## Casos de uso

- Inferencia local en Jetson AGX Thor: el modelo está empaquetado en la disposición `thor-v1` para una única unidad de 128 GB, con lo que se puede desplegar en un dispositivo de borde sin clúster de GPU.
- Asistentes multimodales en el borde: al conservar la torre de visión y el alineador, puede procesar imágenes y texto en escenarios con conectividad limitada o requisitos de privacidad.
- Automatización con tool calling: los buenos resultados en tokens de decisión de llamadas (KL 0,0649 y acuerdo top-1 0,9447 en todos los tokens de decisión) lo hacen adecuado para agentes que invocan APIs o funciones.
- Razonamiento de dominio médico y de ciberseguridad: las suites CTIBench y MedCalc/MedXpertQA muestran mejoras significativas frente al build A192, útil para prototipos de apoyo a la decisión en esos dominios.
- Generación de código cuántico: la suite Qiskit HumanEval mejora de 0,138 a 0,355 frente a A192, lo que lo hace útil para asistencia en programación de circuitos cuánticos.
- Evaluación de fidelidad de modelos podados: el repositorio incluye el conjunto de datos de puntuaciones y los informes S10, útil para investigadores que estudien técnicas de poda de expertos y cuantización extrema.

## Benchmarks y rendimiento

Las cifras siguientes son mediciones del autor sobre Jetson AGX Thor, no benchmarks estándar de la comunidad. A192 es el build REAP192-Thor y FA206 un build alternativo de 206 expertos no publicado.

Fidelidad respecto al modelo sin podar (L1, 69 filas de texto, 521.895 tokens; kl32 menor es mejor):

| Metrica | U312 | A192 | FA206 |
|---|---|---|---|
| kl32 | 0,490 | 0,764 | 0,648 |
| Acuerdo top-1 | 0,793 | 0,743 | 0,755 |

Tokens de decisión de tool calling (L1b, 130 filas, 2.122 llamadas):

| Tokens | U312 kl32 / top-1 | A192 kl32 / top-1 |
|---|---|---|
| Todos los tokens de decisión (38.561) | 0,0649 / 0,9447 | 0,1469 / 0,9198 |
| Nombre de herramienta | 0,0012 / 0,9989 | 0,0033 / 0,9983 |
| Clave de argumento | 0,0117 / 0,9925 | 0,0185 / 0,9923 |
| Valor de argumento | 0,1022 / 0,9122 | 0,2328 / 0,8721 |
| Fin de llamada | 0,0065 / 0,9979 | 0,0139 / 0,9959 |

Respuestas libres (L2, 21 suites, 2.472 ítems por build, modo chat, greedy, max_tokens 4.096):

| Pool | U312 | A192 | FA206 |
|---|---|---|---|
| Dominio (1.922 ítems binarios) | 0,460 | 0,407 | 0,411 |
| Guard (250 ítems: IFEval, MMLU-Pro, formato tool-call) | 0,816 | 0,744 | 0,780 |
| Truncados en max_tokens (2.464 ítems) | 0,163 | 0,116 | 0,155 |

Suites con mejora significativa (q < 0,05): CTIBench RCM 0,64 frente a 0,40; CTIBench VSP 0,32 frente a 0,15; MedCalc 0,393 frente a 0,247; MedXpertQA 0,313 frente a 0,127; Qiskit HumanEval 0,355 frente a 0,138. Suite con empeoramiento significativo: KernelBench L1, 0,18 frente a 0,32 (q = 0,017). En la comparación A/B de la superposición GPTQ frente a RTN (69 filas retenidas), kl32 0,4730 frente a 0,4901 (d −0,0172, IC 95% [−0,0244, −0,0103]) a la misma velocidad (25,08 frente a 25,16 tok/s en decodificación a 8K).

## Requisitos de hardware

- VRAM/dispositivo objetivo: una única NVIDIA Jetson AGX Thor de 128 GB. El build ocupa 116.322.645.220 bytes (108,3 GiB) en disco, más 3,42 GiB por superposición (solo se carga una).
- GPU recomendadas: Jetson AGX Thor; no se documentan otros destinos.
- GPU de consumo: no cabe en GPU de consumo convencionales por el tamaño del build; el autor no reporta despliegue en RTX 4090 ni similares.
- Almacenamiento: las tablas Engram se leen por token desde NVMe, por lo que se requiere almacenamiento NVMe con latencia adecuada.
- Opciones de despliegue: servidor propio del autor (`v41_server`) con el script de arranque que espera `reap_keepset.json`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decodificación a 8K de 25,08 tok/s con la superposición GPTQ y 25,16 tok/s con RTN (medido por el autor).

## Comparativa con modelos similares

| Modelo | Expertos enrutados | Cuantizacion | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-U312-Thor | 312 de 384 por capa (6 activos + 1 compartido) | Mixta IQ1_M/IQ2/Q3_K, 1,767 bpw; densa NVFP4 | no disponible | MIT | Publicado (0 descargas) |
| DeepSeek-V4.1-Flash-1017-REAP192-Thor | 192 de 384 por capa | no disponible en la informacion | no disponible | MIT (heredada) | Publicado |
| FA206 (build de 206 expertos) | 206 de 384 por capa | no disponible en la informacion | no disponible | no disponible | No publicado |
| DeepSeek-V4.1-Flash-1017 (base) | 384 de 384 por capa | FP8/BF16 | no disponible | MIT | Publicado |

## Limitaciones y advertencias

- Regresión medida: el propio autor reporta bucles (looping) en generación de código larga, y la suite KernelBench L1 empeora de forma significativa (0,18 frente a 0,32 de A192).
- Mayor tasa de truncamiento en max_tokens que A192 (0,163 frente a 0,116), lo que puede indicar respuestas más largas o menos concisas.
- Cuantización extrema (1,767 bpw de media) con pérdida de fidelidad respecto al modelo sin podar: kl32 de 0,490 y acuerdo top-1 de 0,793, lejos de la paridad.
- Podado de expertos: se eliminan 72 de 384 expertos por capa, lo que puede degradar capacidades no cubiertas por las 21 suites evaluadas.
- Las cifras de rendimiento son mediciones del autor en un único dispositivo y con protocolos pre-registrados propios; no hay validación independiente.
- Idiomas soportados no documentados; la evaluación multilingüe no detalla qué lenguas cubre.
- Contexto máximo no documentado en la información disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin señales de adopción comunitaria.
- Licencia MIT heredada, lo que en principio permite uso comercial, pero conviene verificar las condiciones del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1017-U312-Thor
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Build anterior REAP192-Thor: https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1017-REAP192-Thor
- Conjunto de datos de puntuaciones de evaluación: https://huggingface.co/datasets/patrickbdevaney/DeepSeek-V4.1-Flash-1017-U312-eval-scores
- Informe S10: https://github.com/patrickbdevaney/deepseek-v4.1-flash-reap-thor/blob/main/docs/S10_WRITEUP.md
- Repositorio del proyecto: https://github.com/patrickbdevaney/deepseek-v4.1-flash-reap-thor
