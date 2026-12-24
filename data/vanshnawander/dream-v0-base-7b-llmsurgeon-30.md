# vanshnawander/Dream-v0-Base-7B-LLMSurgeon-30

## Resumen

Dream-v0-Base-7B-LLMSurgeon-30 es un modelo derivado de Dream-org/Dream-v0-Base-7B, publicado por el usuario vanshnawander en el Hub de Hugging Face. Se trata de una variante podada estructuralmente de 7.615.616.512 parametros en la que se han eliminado, mediante la tecnica Structured LLM Surgeon (van der Ouderaa et al., ICLR 2024) con curvatura KFAC, un 30,00 % de los pesos de las capas lineales del decodificador. Las filas y columnas afectadas se han puesto a cero manteniendo la forma densa de las matrices.

El modelo base pertenece a la familia Dream de Dream-org, un modelo de lenguaje con difusion discreta enmascarada en lugar de generacion autorregresiva. La poda se adapta a este paradigma: la curvatura se calcula respecto al objetivo de difusion del propio modelo (ruido t ~ U(eps, 1) y entropia cruzada sobre tokens enmascarados ponderada por 1/t), no respecto a un objetivo autorregresivo clasico. La calibracion usa las mismas 128 ventanas de WikiText-2 de 2048 tokens (semilla 42) empleadas en las lineas base SparseGPT, SinkAware y SliceGPT.

Su relevancia es experimental: sirve como linea base reproducible para estudiar poda estructural en modelos de difusion con arquitectura similar a transformer. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, ocupa 15,2 GB y se publico el 24 de diciembre de 2026. No hay informacion disponible sobre licencia, idiomas soportados ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje de difusion discreta enmascarada (similar a transformer) con capas lineales del decodificador podadas; requiere `trust_remote_code=True` |
| Parametros totales | 7.615.616.512 (7,62 B) segun metadatos del Hub; forma densa conservada tras la poda |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors, guardados en BF16 (poda realizada en fp32); tamano del repo 15,2 GB |

## Arquitectura y entrenamiento

El modelo base Dream-v0-Base-7B de Dream-org es un modelo de difusion discreta basado en transformer que genera texto mediante denoising iterativo de tokens enmascarados, no mediante decodificacion autorregresiva. El resultado publicado aqui no es un modelo entrenado desde cero, sino un checkpoint del base model en el commit `6572adb5535263e4d1a337b56942ba48b6dee2a9` al que se ha aplicado poda estructural.

El procedimiento de poda sigue Structured LLM Surgeon: se calculan curvaturas de la aproximacion KFAC y se seleccionan filas y columnas de cada capa lineal del decodificador mediante un umbral global y un calendario lineal de 40 pasos que alcanza el 30 % de esos pesos (valor medido 0,3000). Las entradas seleccionadas se ponen a cero sin cambiar la forma densa, de modo que la arquitectura se mantiene y se puede cargar igual que el modelo base. A diferencia de una poda estandar sobre objetivos autorregresivos, aqui la curvatura se deriva del objetivo de difusion enmascarada: t muestreado uniformemente en (eps, 1) y entropia cruzada sobre tokens enmascarados dividida por t. La calibracion emplea 128 ventanas de 2048 tokens de WikiText-2 con semilla 42, identicas a las de las lineas base SparseGPT, SinkAware y SliceGPT. El autor indica que la recarga fue verificada; los ajustes concretos estan en `pruning_statistics.json`.

No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion de su dataset ni sobre fases de RLHF o DPO.

## Capacidades

- Generacion de texto mediante difusion discreta enmascarada (denoising iterativo), no autorregresiva.
- Razonamiento y generacion de codigo: no disponible, no se ha publicado evaluacion para esta variante podada.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el Hub no declara idiomas.
- Vision o audio: no disponible.
- Modo thinking o etiquetas think: no disponible.

## Casos de uso

- Linea base de investigacion en poda estructural: sirve para comparar la poda LLM Surgeon frente a SparseGPT, SinkAware y SliceGPT en modelos de difusion, usando la misma calibracion de WikiText-2 declarada por el autor.
- Estudio de degradacion bajo sparsity del 30 %: permite medir la caida de calidad en tareas concretas al eliminar selectivamente filas y columnas de las capas lineales del decodificador.
- Comparativa de paradigmas de poda: al derivar la curvatura del objetivo de difusion enmascarada en lugar del autorregresivo, es util para aislar el efecto del paradigma en la eficacia de KFAC.
- Reproducibility de experimentos academicos: el commit base, la semilla 42 y el archivo `pruning_statistics.json` permiten replicar el flujo de calibracion en otros entornos.
- Prototipos de generacion no autorregresiva: permite probar pipelines de denoising iterativo en aplicaciones donde la generacion en paralelo por pasos sea deseable frente a la decodificacion secuencial.
- Evaluacion de la tolerancia a poda en modelos base de 7 B: punto de partida para fines de investigacion sobre compresion de checkpoints grandes sin cambiar la forma densa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo reportado en la model card es la fraccion podada medida (0,3000, es decir, 30 % de los pesos de las capas lineales del decodificador).

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en BF16 suman aproximadamente 15,2 GB (7,62 B parametros x 2 bytes), por lo que se necesita una GPU con al menos 16 GB de VRAM para cargar el modelo completo, mas memoria para el contexto y las activaciones.
- GPU recomendadas: A100 (40 o 80 GB), H100 (80 GB) o RTX 4090 (24 GB) permiten cargar el modelo en BF16 con margen razonable para el contexto.
- Cabe en GPU de consumo: en RTX 4090 (24 GB) si, en BF16 con margen; en GPUs de 16 GB el margen es muy ajustado. No hay datos publicados de cuantizacion para esta variante, por lo que no se puede confirmar una carga en 12 GB u 8 GB.
- Opciones de despliegue: el autor indica cargar con `transformers.AutoModel.from_pretrained(repo_id, trust_remote_code=True)`. No se informa de soporte en vLLM, llama.cpp, Ollama o TGI; al tratarse de un modelo de difusion con codigo personalizado y forma densa conservada, la compatibilidad con motores de inferencia optimizados para modelos autorregresivos no esta verificada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dream-v0-Base-7B-LLMSurgeon-30 | 7,62 B (30 % de capas lineales podadas) | no disponible | no disponible (sin benchmarks publicados) | no disponible | Hub de Hugging Face, 0 descargas, 0 likes |
| Dream-org/Dream-v0-Base-7B | no disponible en la informacion | no disponible | no disponible | no disponible | Modelo base referenciado en la tarjeta |
| Lineas base SparseGPT, SinkAware y SliceGPT sobre Dream | no disponible | no disponible | no disponible | no disponible | Mencionadas como comparacion metodologica en la model card |

Las alternativas mencionadas provienen solo de los datos disponibles; no se dispone de cifras de parametros, contexto ni rendimiento de esas lineas base para realizar una comparacion numerica.

## Limitaciones y advertencias

- La poda elimina un 30 % de los pesos de las capas lineales del decodificador; la degradacion de calidad no esta cuantificada en la informacion disponible, por lo que el modelo puede ser insuficiente para tareas de produccion.
- Las filas y columnas podadas se mantienen con valor cero y forma densa: no se obtiene ahorro de memoria ni de computo directo salvo que se recompilen kernels que aprovechen la sparsity, algo no documentado aqui.
- Licencia no disponible: no se puede confirmar si permite uso comercial ni las condiciones de redistribucion.
- Idiomas no disponibles: no hay declaracion de cobertura linguistica.
- Requiere `trust_remote_code=True` para cargar el modelo, lo que implica ejecutar codigo del repositorio; conviene revisar la implementacion antes de usarlo en entornos de produccion.
- El modelo base es de difusion discreta; los ecosistemas de inferencia y las expectativas de rendimiento de modelos autorregresivos pueden no aplicar.
- Riesgo de alucinacion y sesgos: sin evaluacion publicada para esta variante; no se puede caracterizar.
- Es un modelo base, no afinado para instrucciones, y no se declara soporte de tool calling ni de agentes.
- Publicado el 24 de diciembre de 2026 con 0 descargas y 0 likes: no hay evidencia externa de uso ni validacion por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vanshnawander/Dream-v0-Base-7B-LLMSurgeon-30
- Modelo base: https://huggingface.co/Dream-org/Dream-v0-Base-7B
- Commit base referenciado: 6572adb5535263e4d1a337b56942ba48b6dee2a9 (en Dream-org/Dream-v0-Base-7B)
- Paper citado en la tarjeta: Structured LLM Surgeon (van der Ouderaa et al., ICLR 2024); no se proporciona URL en la informacion disponible.
