# nnhkyzy/Gemma-2-9B-Magpie-SFT-Final-2678

## Resumen

Gemma-2-9B-Magpie-SFT-Final-2678 es una copia de los pesos finales de un ajuste supervisado (SFT) de parametros completos sobre Gemma 2 9B, publicado por el usuario nnhkyzy. El modelo parte del checkpoint intermedio `Gemma-2-9B-Magpie-SFT-Resume-2300-Full` y completa el entrenamiento desde el paso global 2300 hasta el 2678 (epoca 2,0 sobre 2), usando un recetario de datos Magpie y el framework ms-swift 4.6.1.

La relevancia de esta publicacion es de trazabilidad y reproducibilidad: se distribuyen cuatro shards en BF16 con safetensors, el indice de pesos, la configuracion del modelo y de generacion, el tokenizador rapido y un fichero `weights_sha256.json` con el hash y el tamano de cada fichero. No es un modelo nuevo de arquitectura, sino un punto de control final de un experimento de SFT orientado a instrucciones de dialogo.

El autor advierte explicitamente de que se trata unicamente de los pesos de SFT de instrucciones, que no es un modelo con GRPO de seguridad y que no se ha realizado una evaluacion independiente de capacidades o seguridad. El repositorio figura con 0 descargas y 0 likes en el momento de la consulta y no declara licencia en los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma2ForCausalLM (transformer decoder-only, familia Gemma 2) |
| Parametros totales | 9B (segun la denominacion del modelo base Gemma 2 9B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 8192 tokens en entrenamiento; la ventana nativa del modelo base no se detalla en la informacion disponible |
| Tipos de cuantizacion | no disponible (los pesos publicados estan en BF16; no se documentan variantes cuantizadas) |
| Idiomas soportados | multilingue (etiqueta `language: multilingual`, sin listado de idiomas) |
| Licencia | no disponible en el repositorio; el autor indica que siguen aplicando los terminos upstream de Gemma y los terminos de los datos Magpie/SFT |
| Formato de pesos | safetensors (4 shards en BF16), con `model.safetensors.index.json`, configuracion y tokenizador rapido |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del modelo base: `Gemma2ForCausalLM`, un transformer decoder-only de la familia Gemma 2. El ajuste se ha realizado con parametros completos (full-parameter SFT) en BF16 mediante ms-swift 4.6.1, reanudando el checkpoint verificado en el paso global 2300 del repositorio `nnhkyzy/Gemma-2-9B-Magpie-SFT-Resume-2300-Full` (commit `d8b6eda010030141f243526454ce7fb94515e40b`) y finalizando en el paso 2678 sobre 2678, en la epoca 2,0.

En la fase final se emplearon los kernels fusionados equivalentes matematicamente de Liger para cross-entropy lineal, RoPE, RMSNorm y GeGLU, con el objetivo de ajustar el entrenamiento en una GPU de 96 GiB. El recetario documentado incluye 2 epocas, longitud maxima de 8192, empaquetado binpack, batch global de 32, tasa de aprendizaje coseno, 100 pasos de warmup, semilla 42 y el optimizador PagedAdamW8bit. Los valores reportados al terminar son `train_loss` de 0,03711267, `eval_loss` de 0,41168201 y `eval_token_acc` de 0,86478231, con un pico observado de memoria de GPU asignada de 66,7037 GiB. No se detalla el numero total de tokens de entrenamiento ni la composicion exacta del dataset, ni consta el uso de RLHF o DPO en esta fase.

## Capacidades

- Generacion de texto conversacional y seguimiento de instrucciones, derivados de la fase de SFT con datos Magpie.
- Uso con la plantilla de chat oficial de Gemma a traves del tokenizador, segun indica el autor.
- Capacidad multilingue heredada del modelo base, aunque el repositorio no enumera los idiomas concretos ni sus niveles de rendimiento.
- Soporte de `text-generation-inference` y de endpoints compatibles (`endpoints_compatible` en las etiquetas del repositorio).
- Carga directa con `transformers` en BF16 y `device_map="auto"`.
- No se documentan capacidades de vision, audio, tool calling, function calling ni modo de razonamiento explicito; la informacion disponible no las respalda.

## Casos de uso

- Generacion de respuestas de chat de dominio general: el modelo puede servir como linea base de instrucciones en una API interna usando la plantilla de chat de Gemma y el endpoint de TGI, lo que permite sustituir un modelo base sin ajustar por uno afinado con un recetario conocido.
- Reproduccion de experimentos de SFT: al publicarse junto con el commit del checkpoint 2300, el recetario, la semilla y los hashes SHA-256, sirve para verificar que una re-ejecucion del ajuste produce los mismos pesos y perdidas.
- Evaluacion comparativa de recetas Magpie: sirve como punto final de referencia frente a otros checkpoints intermedios del mismo ajuste, y permite medir el efecto de las epocas 1 a 2 sobre tareas de instrucciones.
- Control de calidad de artefactos de entrenamiento en equipos de investigacion: el fichero `weights_sha256.json` y el indice de shards facilitan pipelines de verificacion de integridad antes de desplegar o archivar pesos.
- Prototipado de asistentes multilingues en entornos con GPU de centro de datos: con 9B parametros en BF16 se puede desplegar en una GPU de 80-96 GiB y medir latencia y calidad antes de decidir si se cuantiza.
- Generacion y filtrado de datos sinteticos: el modelo afinado con datos Magpie puede utilizarse para producir candidatos de instrucciones o respuestas en bucle cerrado, siempre que se aplique una revision manual o un modelo evaluador aparte por la ausencia de evaluacion independiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta metricas del propio entrenamiento:

| Metrica | Valor |
|---|---|
| Paso global final | 2678 / 2678 (epoca 2,0) |
| `train_loss` final | 0,03711267 |
| `eval_loss` final (validacion) | 0,41168201 |
| `eval_token_acc` final (validacion) | 0,86478231 |
| pico de memoria de GPU asignada | 66,7037 GiB |

El autor advierte de que no debe inferirse capacidad general a partir de la perdida de entrenamiento y que cualquier conclusion debe basarse en un protocolo de evaluacion congelado.

## Requisitos de hardware

- Inferencia en BF16: con 9B parametros, los pesos ocupan aproximadamente 18 GB, por lo que se recomienda una GPU con 24 GB o mas; en configuraciones de centro de datos encaja con holgura en A100 40/80 GB, H100 80 GB y GPUs de 96 GiB como la empleada en el entrenamiento.
- Consumo en consumer GPU: teoricamente el modelo base de 9B entra en una RTX 4090 de 24 GB en BF16 o FP16, aunque el repositorio no aporta mediciones de latencia ni de memoria de inferencia para esta copia concreta.
- Cuantizacion: no se distribuyen pesos GGUF, AWQ ni GPTQ, pero al ser una arquitectura Gemma 2 el modelo puede convertirse localmente con herramientas habituales; no hay datos medidos en la informacion disponible.
- Entrenamiento: la fase final requirio unos 66,7 GiB de memoria asignada, lo que exige GPUs de 80 GiB o superiores; una RTX 4090 no es suficiente para el ajuste completo en BF16 con longitud 8192.
- Despliegue: el repositorio declara compatibilidad con `transformers`, `text-generation-inference` y endpoints compatibles; no se mencionan vLLM, llama.cpp ni Ollama, aunque la familia Gemma 2 suele estar soportada en esos motores.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo de ajuste | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-2-9B-Magpie-SFT-Final-2678 | 9B (denso) | 8192 en entrenamiento | SFT de parametros completos con datos Magpie | no disponible en repositorio; aplican terminos de Gemma y de Magpie/SFT | Hugging Face, 0 descargas |
| Gemma-2-9B-Magpie-SFT-Resume-2300-Full | 9B (denso) | no disponible | Checkpoint intermedio en el paso 2300 | no disponible | Hugging Face, commit `d8b6eda010030141f243526454ce7fb94515e40b` |
| Gemma 2 9B (modelo base) | 9B (denso) | no disponible en la informacion proporcionada | Preentrenamiento | Terminos de uso de Gemma publicados por el desarrollador | Hugging Face |
| Otras variantes SFT de Gemma 2 9B | no disponible | no disponible | SFT | no disponible | no disponible |

La comparacion carece de datos de rendimiento: el repositorio no publica benchmarks propios ni frente al modelo base, por lo que no es posible afirmar superioridad o degradacion respecto a Gemma 2 9B en tareas concretas.

## Limitaciones y advertencias

- No es un modelo con RLHF o GRPO de seguridad: el autor indica explicitamente que contiene solo los pesos de SFT de instrucciones, por lo que pueden aparecer respuestas no alineadas con politicas de seguridad.
- Ausencia de evaluacion independiente: las unicas cifras disponibles son perdidas de entrenamiento y validacion; no hay evaluaciones de capacidades generales ni de seguridad.
- Riesgo de alucinacion: al ser un modelo de 9B afinado sin verificacion factual, puede generar contenido incorrecto o inventado, especialmente en dominios no cubiertos por los datos Magpie.
- Limitaciones de contexto: el entrenamiento se realizo con longitud maxima 8192 y binpack; no hay informacion sobre la ventana nativa efectiva del modelo base ni sobre su comportamiento mas alla de ese valor.
- Idiomas: la etiqueta es generica (`multilingual`) y no se detalla la cobertura real ni el rendimiento por idioma, de modo que la calidad en castellano no esta garantizada por datos publicados.
- Licencia: no declarada en el repositorio; los terminos upstream de Gemma y los de los datos Magpie/SFT siguen aplicando, lo que debe verificarse antes de cualquier uso comercial.
- Artefacto incompleto para reanudar entrenamiento: el archivo `optimizer.pt` se excluye deliberadamente y el checkpoint reanudable completo permanece en el servidor Pro 6000, por lo que no es posible continuar el ajuste solo con este repositorio.
- Metadatos de uso: el respositorio tiene 0 descargas y 0 likes, sin validacion comunitaria por terceros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nnhkyzy/Gemma-2-9B-Magpie-SFT-Final-2678
- Checkpoint previo (paso 2300): https://huggingface.co/nnhkyzy/Gemma-2-9B-Magpie-SFT-Resume-2300-Full
- Commit citado del checkpoint previo: d8b6eda010030141f243526454ce7fb94515e40b
- Paper, blog, demo o repositorio adicional: no disponible en la informacion proporcionada
