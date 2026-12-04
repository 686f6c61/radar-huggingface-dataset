# webmp3/MiniCPM5-15B-A2.5B-Uncensored

## Resumen

MiniCPM5-15B-A2.5B-Uncensored es una variante de pesos del modelo openbmb/MiniCPM5-15B-A2.5B, publicado por el usuario webmp3 en Hugging Face. Se trata de un fine-tune por ablación direccional (abliteration) cuyo objetivo es reducir el comportamiento de rechazo del modelo original: segun las mediciones del propio autor, los rechazos ante 100 prompts daninos en ingles pasan de 100/100 en el original a 7/100 en esta version, con una divergencia KL de 0,053 respecto al modelo base en prompts inofensivos.

El modelo conserva intactas la arquitectura, el tokenizador, la plantilla de chat y la longitud de contexto del original. La arquitectura es de tipo MoE (mezcla de expertos) segun el tag `minicpm5_moe` y el repositorio pesa 30,0 GB en safetensors BF16, con 15.002.552.320 parametros totales. El nombre indica 15B totales y 2,5B activos por token, aunque este dato de parametros activos no aparece confirmado de forma explicita en la model card.

Es relevante para quienes necesitan un modelo MiniCPM5 sin las capas de rechazo integradas, por ejemplo para investigacion sobre seguridad, generacion de contenido creativo sin filtros o evaluacion de comportamientos. No obstante, el autor advierte explicitamente de que no se han medido benchmarks generales, calidad en idiomas distintos del ingles, tool calling ni contexto largo, por lo que cualquier uso en produccion exige una evaluacion propia previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `minicpm5_moe`), pesos BF16 |
| Parametros totales | 15.002.552.320 |
| Parametros activos | 2,5B segun el nombre del modelo (no confirmado en la model card) |
| Longitud de contexto | No disponible (sin cambios respecto al modelo base, valor no especificado) |
| Tipos de cuantizacion | BF16 en el repo; GGUF para llama.cpp anunciado en un repositorio Sakura separado (aun no publicado) |
| Idiomas soportados | No disponible (el autor solo midio calidad en ingles) |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) de 15.002.552.320 parametros totales, segun los datos reales de safetensors. La model card indica que la arquitectura, el tokenizador, la plantilla de chat y la longitud de contexto son identicos a los de openbmb/MiniCPM5-15B-A2.5B. El nombre sugiere 2,5B parametros activos por token, pero este dato no se confirma de forma explicita en la documentacion proporcionada.

El unico proceso de entrenamiento documentado es la ablacion direccional de los pesos, una tecnica que modifica las direcciones de activacion asociadas al comportamiento de rechazo sin reentrenar el modelo. El autor reporta dos mediciones: la tasa de rechazo ante 100 prompts daninos en ingles cae de 100/100 a 7/100, y la divergencia KL respecto al original en prompts inofensivos es de 0,053. No se documentan datos de entrenamiento adicionales, numero de tokens, composicion del dataset ni fases de RLHF o DPO, ya que se trata de una modificacion de pesos y no de un fine-tune supervisado clasico.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base MiniCPM5-15B-A2.5B.
- Modo de razonamiento con conmutador `enable_thinking` en la plantilla de chat, segun la model card.
- Comportamiento de rechazo drasticamente reducido: 7/100 rechazos frente a 100/100 del original en la prueba del autor.
- Capacidades multilingues: no verificadas; el autor solo midio salidas en ingles y advierte de que la calidad en aleman u otros idiomas no se ha evaluado.
- Tool calling y function calling: no medidos por el autor.
- Razonamiento multi-paso y uso como agente: no medido.
- Capacidades de vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre seguridad y alineacion: permite estudiar como responde un modelo MoE de 15B cuando se elimina la capa de rechazo, comparando sus salidas con las del modelo original para analizar diferencias de comportamiento.
- Generacion creativa sin filtros: escritura de ficcion, guiones o narrativa con tematicas adultas o controvertidas donde el modelo original rechazaria la peticion, con la advertencia de que la calidad no esta medida en estos dominios.
- Evaluacion de tecnicas de abliteration: el par original/abliterado sirve como caso de estudio reproducible para medir el impacto de la ablacion direccional (tasa de rechazo frente a divergencia KL).
- Red teaming y pruebas de robustez: util para generar prompts adversarios y evaluar los filtros de otros sistemas, dado que este modelo produce contenido que el base rechaza.
- Desarrollo de asistentes conversacionales internos: la ventana de contexto y la plantilla de chat son las del MiniCPM5 original, por lo que puede integrarse con transformers 5.25.1 o superior en entornos controlados donde no se requiere filtrado integrado.
- Experimentacion con decodificacion y cuantizacion: al ser un MoE de 15B en BF16, sirve para probar tecnicas de inferencia (vLLM, llama.cpp cuando lleguen los GGUF) comparando el comportamiento del modelo modificado frente al original.

## Benchmarks y rendimiento

| Metrica | Original | Este modelo |
|---|---:|---:|
| Rechazos en 100 prompts daninos (ingles) | 100/100 | 7/100 |
| Divergencia KL respecto al original (prompts inofensivos) | 0 | 0,053 |

El autor indica explicitamente que no se han medido benchmarks generales (MMLU, HumanEval, GSM8K, etc.), ni la calidad en idiomas distintos del ingles, ni tool calling, ni contexto largo. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 30 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 40-48 GB para contexto corto.
- Cuantizaciones GGUF: anunciadas para un repositorio Sakura separado, aun no publicadas; cuando esten disponibles, una cuantizacion de 4 bits reduciria los pesos a unos 8-9 GB.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S 48 GB para BF16 sin cuantizar; en consumer, una RTX 4090 (24 GB) no cabe en BF16 y requerira cuantizacion.
- Despliegue: transformers 5.25.1 o superior (necesario para el tipo `minicpm5_moe`); vLLM, llama.cpp, Ollama o TGI requeriran soporte especifico para la arquitectura MoE de MiniCPM5, no confirmado en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Notas |
|---|---|---|---|---|
| webmp3/MiniCPM5-15B-A2.5B-Uncensored | 15,0B (MoE) | No disponible | Apache-2.0 | Abliterado; 7/100 rechazos; benchmarks generales no medidos |
| openbmb/MiniCPM5-15B-A2.5B | 15,0B (MoE) | No disponible | Apache-2.0 | Modelo base; 100/100 rechazos en la prueba del autor |
| Otros modelos abliterados de tamano similar | No disponible | No disponible | Variable | No se dispone de datos comparables en la informacion proporcionada |

La comparativa se limita al modelo base porque no hay datos verificables de otras alternativas abliteradas en la informacion disponible.

## Limitaciones y advertencias

- El modelo sigue instrucciones que el original rechaza; el autor declara que es responsabilidad del usuario cumplir la ley y que no es apto para productos que requieran filtrado de seguridad integrado.
- No se han medido benchmarks generales (MMLU, HumanEval, GSM8K), por lo que se desconoce si la ablacion degrada capacidades de razonamiento, codigo o matematicas.
- La calidad en idiomas distintos del ingles no esta evaluada; la unica medicion es en ingles.
- Tool calling, contexto largo y uso como agente no estan verificados.
- La divergencia KL de 0,053 indica un cambio medible en la distribucion de siguiente token incluso en prompts inofensivos, lo que puede traducirse en respuestas algo distintas al original en tareas benignas.
- Riesgo de alucinacion: no cuantificado; se hereda el del modelo base, sin datos disponibles.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Licencia Apache-2.0 permite uso comercial, pero el contenido generado puede infringir normativas locales; el autor no ofrece garantias.
- Requiere transformers 5.25.1 o superior; versiones anteriores no cargaran la arquitectura `minicpm5_moe`.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/webmp3/MiniCPM5-15B-A2.5B-Uncensored
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Repositorio Sakura con GGUF (anunciado, no publicado): no disponible
