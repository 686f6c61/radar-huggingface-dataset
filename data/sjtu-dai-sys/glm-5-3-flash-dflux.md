# SJTU-DAI-Sys/GLM-5.3-Flash-DFlux

## Resumen

GLM-5.3-Flash-DFlux es un modelo borrador (draft model) para decodificacion especulativa, desarrollado por SJTU-DAI-Sys como complemento de `zai-org/GLM-5.3-Flash`. Su funcion no es generar texto de forma autonoma, sino proponer bloques de tokens candidatos que el modelo objetivo verifica en paralelo, acelerando asi la inferencia sin alterar la distribucion de salida gracias al muestreo por rechazo. El checkpoint se entrena con el framework LEGOSpec y emplea la arquitectura DFlux, disenada para equilibrar velocidad de borrador y tasa de aceptacion en cargas de proposito general.

Con 1.204.634.880 parametros (aproximadamente 1,2 mil millones) y un repositorio de 4,8 GB en formato safetensors, el modelo combina un backbone de 5 capas de atencion de ventana deslizante con convolucion local por bloque, un corrector residual (R-Corrector) que opera sobre los 16 candidatos mas probables y una supervision jerarquica que optimiza directamente la longitud de aceptacion por bloque. Es relevante ahora porque la decodificacion especulativa se ha convertido en una de las tecnicas estandar para reducir la latencia de modelos grandes en produccion, y DFlux reporta mejoras sustanciales de aceptacion frente a baselines MTP en benchmarks de codigo, matematicas y contexto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con backbone de 5 capas SWA (sliding-window attention) y convolucion local por bloque; R-Corrector residual sobre top-16 candidatos |
| Parametros totales | 1.204.634.880 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (evaluado con entradas de 32K-64K tokens en benchmarks de contexto largo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

DFlux es una arquitectura de borrador especulativo de proposito general que combina tres componentes. El primero es un backbone con 5 capas de atencion de ventana deslizante (SWA) equipadas con una convolucion agrupada local por bloque, que preserva las dependencias dentro de cada bloque de borrador mientras acota el crecimiento de la cache KV historica. El segundo es el R-Corrector, que calcula correcciones residuales paralelas predecesor-sucesor sobre los 16 candidatos mas probables y conserva los logits base de vocabulario completo, lo que garantiza la preservacion exacta de la distribucion del modelo objetivo bajo muestreo por rechazo. El tercero es una supervision jerarquica que entrena conjuntamente el backbone con KL directa para cobertura de candidatos y la salida final con perdida D-PAL para optimizar directamente la longitud de aceptacion a nivel de bloque.

El entrenamiento utilizo 1,45 millones de muestras: 900K de Open-PerfectBlend, 300K de Nemotron-Post-Training-Dataset-v2, 200K de WildChat, 150K de LLaVA-Instruct-150K (multimodal) y 20K de EST-VQA (multimodal). Los prompts se conservaron y las respuestas se regeneraron con `zai-org/GLM-5.3-Flash` a temperatura T = 1, con una mezcla de esfuerzo de razonamiento `high` y `xhigh`. Se entreno durante 6 epocas en 16 GPU NVIDIA H800 con tamano de lote global 128, usando Adam (lr = 6e-4) y Muon (lr = 0.01). La captura de estados ocultos del modelo objetivo se realiza tras la lectura mHC aprendida y la RMSNorm nativa, inmediatamente antes de la atencion.

## Capacidades

- Generacion de borradores especulativos de tokens para decodificacion acelerada del modelo objetivo `zai-org/GLM-5.3-Flash`.
- Preservacion exacta de la distribucion del modelo objetivo mediante muestreo por rechazo con logits de vocabulario completo.
- Cobertura de dominios de proposito general: conversacion (WildChat), instrucciones (Open-PerfectBlend), post-entrenamiento (Nemotron v2) y multimodalidad (LLaVA-Instruct-150K, EST-VQA).
- Soporte de razonamiento de alta exigencia, ya que las respuestas de entrenamiento se generaron con esfuerzo `high` y `xhigh`.
- Capacidad de operar con entradas de contexto largo (evaluado en rangos de 32K-64K tokens en LongBench-v2 y SWE-bench).
- No es un modelo autonomo: requiere el modelo objetivo para embeddings compartidos, cabeza de salida y verificacion.
- No dispone de tool calling, agentes ni capacidades multimodales de inferencia propias; su rol es puramente de aceleracion.

## Casos de uso

- Aceleracion de inferencia en produccion con GLM-5.3-Flash: el modelo genera bloques de hasta 8 tokens candidatos que el objetivo verifica en paralelo, reduciendo la latencia por token en despliegues con SGLang y LEGOSpec.
- Servicio de chat de alta concurrencia: al reducir el coste por token generado, permite atender mas peticiones simultaneas en el mismo hardware manteniendo la distribucion de salida del modelo objetivo.
- Generacion de codigo en pipelines de CI/CD: los benchmarks HumanEval, MBPP y LCB muestran longitudes de aceptacion de 5,55, 5,05 y 3,71 respectivamente, lo que se traduce en aceleraciones notables en tareas de autocompletado y generacion de parches.
- Razonamiento matematico de alto esfuerzo: con aceptacion media de 6,27 en GSM8K y 5,23 en MATH-500, es adecuado para cargas donde el modelo objetivo genera cadenas de razonamiento largas.
- Analisis de contexto largo: soporta entradas de 32K-64K tokens en tareas de LongBench-v2 (MD-QA, SD-QA, L-ICL), util para resumen de documentos extensos y recuperacion aumentada.
- Evaluacion de agentes sobre SWE-bench: con aceptacion media de 3,77 en SWE, acelera la generacion de parches en flujos de reparacion automatica de codigo.
- Investigacion en decodificacion especulativa: sirve como referencia reproducible para comparar arquitecturas de borrador (MTP frente a DFlux) bajo el mismo protocolo de evaluacion.

## Benchmarks y rendimiento

Longitud media de aceptacion (τ) a T = 1, con tamano de bloque 8, longitud maxima de generacion de 4096 tokens y muestreo por rechazo, promediada sobre 5 semillas aleatorias. Los benchmarks de contexto largo (MD-QA, SD-QA, L-ICL y SWE) usan entradas de 32K-64K tokens.

| Metodo | Alpaca | MT-Bench | GSM8K | MATH-500 | HumanEval | MBPP | LCB | MD-QA | SD-QA | L-ICL | SWE |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| MTP 314 | 2,60 | 2,57 | 3,41 | 3,09 | 3,33 | 3,13 | 2,64 | 2,70 | 2,47 | 2,75 | 2,89 |
| MTP 718 | 2,79 | 2,96 | 4,64 | 3,98 | 4,57 | 4,11 | 3,15 | 3,25 | 2,86 | 3,33 | 3,62 |
| DFlux (este modelo) | 3,20 | 3,30 | 6,27 | 5,23 | 5,55 | 5,05 | 3,71 | 3,30 | 3,03 | 3,47 | 3,77 |

DFlux supera a ambos baselines MTP en las once tareas evaluadas, con las mayores ventajas relativas en GSM8K (6,27 frente a 4,64 de MTP 718) y MATH-500 (5,23 frente a 3,98).

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 4,8 GB en el repositorio; en bfloat16 los 1,2 mil millones de parametros requieren aproximadamente 2,4 GB de pesos, mas la cache KV del backbone SWA y las estructuras del R-Corrector. La VRAM total depende en gran medida del modelo objetivo GLM-5.3-Flash, que debe residir en memoria simultaneamente.
- GPU recomendadas: el entrenamiento se realizo en 16 NVIDIA H800; para inferencia se recomienda H100, H800 o A100 para el modelo objetivo. El borrador por si solo cabe en GPU de consumo, pero el despliegue conjunto exige hardware de centro de datos.
- Cabe en GPU de consumo: el borrador aislado si (por debajo de 8 GB en bfloat16), pero el sistema completo con el objetivo no.
- Opciones de despliegue: SGLang mediante los scripts de servicio de LEGOSpec; la model card no documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma absoluta; la metrica reportada es la longitud media de aceptacion por bloque (hasta 6,27 en GSM8K), que se traduce directamente en reduccion del numero de pasos de verificacion del modelo objetivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Aceptacion media (GSM8K / HumanEval) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-Flash-DFlux | 1,20B | no disponible (evaluado a 32K-64K) | 6,27 / 5,55 | no disponible | Hugging Face |
| MTP 314 (baseline) | no disponible | no disponible | 3,41 / 3,33 | no disponible | referencia en la model card |
| MTP 718 (baseline) | no disponible | no disponible | 4,64 / 4,57 | no disponible | referencia en la model card |

Los baselines MTP son los unicos terminos de comparacion publicados junto al modelo. No se dispone de datos de otros borradores especulativos de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el modelo objetivo `zai-org/GLM-5.3-Flash` no puede generar texto util, ya que comparte embeddings y cabeza de salida y depende de la verificacion del objetivo.
- La licencia no esta disponible en la informacion proporcionada, por lo que no puede confirmarse el uso comercial sin consultar el repositorio del modelo base y del framework.
- Los idiomas soportados no estan documentados; el rendimiento multilingue fuera del ingles no puede garantizarse.
- No se han publicado datos de sesgos, tasas de alucinacion ni evaluaciones de seguridad.
- El rendimiento en contexto largo se ha medido hasta 32K-64K tokens; no hay datos sobre ventanas superiores.
- La aceleracion efectiva depende del modelo objetivo y del hardware: la longitud de aceptacion reportada se obtuvo con tamano de bloque 8 y muestreo por rechazo, y puede degradarse con otros hiperparametros de decodificacion.
- El ecosistema de despliegue documentado se limita a LEGOSpec y SGLang; no hay soporte oficial conocido para otras pilas de inferencia.
- El checkpoint se encuentra en un estado de adopcion muy temprano (132 descargas, 0 likes en el momento de la consulta), con lo que la validacion comunitaria es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SJTU-DAI-Sys/GLM-5.3-Flash-DFlux
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Repositorio LEGOSpec: https://github.com/SJTU-DAI-Sys/LEGOSpec
- Paper LEGOSpec: https://arxiv.org/abs/2611.33004
- Dataset Open-PerfectBlend: https://huggingface.co/datasets/mlabonne/open-perfectblend
- Dataset Nemotron-Post-Training-Dataset-v2: https://huggingface.co/datasets/nvidia/Nemotron-Post-Training-Dataset-v2
- Dataset WildChat: https://huggingface.co/datasets/allenai/WildChat
- Dataset LLaVA-Instruct-150K: https://huggingface.co/datasets/liuhaotian/LLaVA-Instruct-150K
- Dataset EST-VQA: https://github.com/xinke-wang/EST-VQA
