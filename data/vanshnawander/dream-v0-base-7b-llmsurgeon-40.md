# vanshnawander/Dream-v0-Base-7B-LLMSurgeon-40

## Resumen

Dream-v0-Base-7B-LLMSurgeon-40 es una version podada del modelo de difusion enmascarada Dream-v0-Base-7B, publicada por el usuario vanshnawander en Hugging Face. El podado se ha realizado con Structured LLM Surgeon (van der Ouderaa et al., ICLR 2024) usando curvatura KFAC del propio objetivo de difusion enmascarada del modelo, con umbral global y un calendario lineal de 40 disparos hasta retirar el 40 % de los pesos de las capas lineales del decodificador (factor medido de 0,4000).

Tecnicamente, las filas y columnas de cada capa lineal del decodificador se zeran manteniendo la forma densa original, por lo que el modelo sigue teniendo 7.615.616.512 parametros en el Hub pero solo aproximadamente el 60 % de los pesos de esas capas son efectivamente activos. El podado se hizo en fp32 y se guardo en BF16, con una verificacion de recarga satisfactoria.

Su relevancia es metodologica: sirve como linea base reproducible de podado estructurado aplicado a modelos de lenguaje de difusion enmascarada, calibrado con las mismas 128 ventanas de 2048 tokens de WikiText-2 (semilla 42) que las lineas base SparseGPT, SinkAware y SliceGPT. Es un artefacto de investigacion, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion enmascarada (masked diffusion LM) con pesos podados de forma estructurada |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (no es MoE); aproximadamente el 60 % de los pesos de las capas lineales del decodificador tras retirar el 40 % |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos guardados en BF16; el podado se realizo en fp32) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (BF16); requiere `trust_remote_code=True` |

## Arquitectura y entrenamiento

El modelo base Dream-v0-Base-7B es un modelo de lenguaje de difusion enmascarada: en lugar de generar tokens de forma autorregresiva, predice tokens enmascarados mediante un objetivo de denoising con un nivel de ruido t muestreado uniformemente en (eps, 1) y una perdida de entropia cruzada sobre los tokens enmascarados normalizada por t.

Sobre ese modelo se aplico Structured LLM Surgeon, que estima la importancia de filas y columnas de cada capa lineal del decodificador mediante aproximaciones KFAC de la matriz Hessiana. La curvatura se calcula con el propio objetivo de difusion enmascarada del modelo. Con un umbral global y un calendario lineal de 40 pasos se retiran filas y columnas hasta alcanzar el 40 % de los pesos de esas capas, con una ratio medida de 0,4000. La calibracion utiliza las mismas 128 ventanas de 2048 tokens de WikiText-2 (semilla 42) empleadas por SparseGPT, SinkAware y SliceGPT, lo que facilita la comparacion entre metodos.

No se indica en la informacion disponible si hubo entrenamiento adicional tras el podado, ni datos sobre el dataset de preentrenamiento original del modelo base.

## Capacidades

- Generacion de texto mediante denoising iterativo de difusion enmascarada, no mediante decodificacion autorregresiva.
- Aplicable a tareas de modelado de lenguaje (por ejemplo, perplejidad en WikiText-2) y, en principio, a las tareas del modelo base, aunque no se documentan resultados tras el podado.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (idiomas no indicados).
- Capacidades especiales: no se documentan modos de pensamiento, vision ni audio. El unico rasgo diferencial es el propio proceso de podado estructurado con KFAC sobre el objetivo de difusion.

## Casos de uso

- Investigacion sobre podado estructurado: permite reproducir y comparar la linea base de LLM Surgeon frente a SparseGPT, SinkAware y SliceGPT sobre el mismo modelo (Dream-v0-Base-7B) y el mismo conjunto de calibracion (128 ventanas de 2048 tokens de WikiText-2, semilla 42).
- Evaluacion de la degradacion por podado en modelos de difusion: util para medir como afecta la retirada del 40 % de los pesos lineales del decodificador a la perplejidad y a la calidad de generacion, dado el punto de comparacion limpio que ofrece el modelo base sin podar.
- Estudio de la interaccion entre podado y objetivo de entrenamiento: la curvatura KFAC se calcula sobre la perdida de difusion enmascarada, por lo que el artefacto sirve para analizar si ese criterio de importancia es adecuado en este tipo de modelos.
- Base para tecnicas de recuperacion: al mantener la forma densa con pesos zerados, resulta facil rellenar de nuevo las filas y columnas eliminadas (por ejemplo, con pesos del modelo original) para comparar estrategias de recuperacion o pruning-aware fine-tuning.
- Referencia en pipelines de compresion de modelos: puede integrarse en scripts de evaluacion de compresion para cuantificar el factor de podado obtenido (0,4000 medido) y verificar que la recarga en BF16 es consistente.
- Analisis de coste computacional de difusion LMs: al mantener la arquitectura intacta, sirve para estudiar el efecto del zerado estructural sobre el coste de inferencia cuando no se aprovecha directamente el ahorro de parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 15,2 GB de pesos (coincide con el tamano del repositorio, 15,2 GB), mas memoria para activaciones y cache, por lo que se necesita al menos una GPU de 24 GB.
- En fp32 el modelo completo ocupa aproximadamente 30,5 GB (tamano derivado de 7.615.616.512 parametros), aunque la distribucion publicada esta en BF16.
- GPU recomendadas: A100 (40/80 GB) o H100 para uso comodo y precision completa; RTX 4090 (24 GB) es el minimo practico en BF16 para el modelo completo.
- Cabe en GPU de consumo de 24 GB (RTX 3090, RTX 4090), no en GPU de 16 GB ni en consumer de gama media en BF16 sin cuantizacion adicional.
- Opciones de despliegue: carga mediante `transformers` con `AutoModel.from_pretrained(repo_id, trust_remote_code=True)`. Al tratarse de un modelo de difusion enmascarada con codigo personalizado, no se documenta soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Dream-v0-Base-7B-LLMSurgeon-40 | 7,6 B (40 % de las capas lineales del decodificador zerado) | No disponible | No disponible | Hugging Face, 0 descargas, 0 likes | Version podada con LLM Surgeon |
| Dream-v0-Base-7B (modelo base) | aproximadamente 7,6 B | No disponible | No disponible | Hugging Face (Dream-org) | Sin podar, sin datos de benchmark en esta ficha |
| Baselines SparseGPT, SinkAware, SliceGPT sobre Dream-v0-Base-7B | aproximadamente 7,6 B | No disponible | No disponibles | No disponibles | Mencionados como comparadores en la model card, sin metricas publicadas aqui |

## Limitaciones y advertencias

- El modelo ha perdido el 40 % de los pesos de sus capas lineales del decodificador; es esperable una degradacion en perplejidad y calidad de generacion, pero no se proporcionan metricas para cuantificarla.
- Los pesos podados se zeran manteniendo la forma densa, por lo que el ahorro de memoria y de computo en inferencia es limitado salvo que se aplique un formato disperso.
- No se especifica licencia en la informacion disponible; no debe usarse en produccion ni con fines comerciales sin verificar la licencia del modelo base Dream-org/Dream-v0-Base-7B.
- Requiere `trust_remote_code=True`, con el riesgo asociado de ejecutar codigo personalizado del repositorio.
- No hay informacion sobre sesgos, alucinacion, idiomas soportados, longitud de contexto ni calidad tras el podado.
- Es un artefacto de investigacion con 0 descargas y 0 likes, sin validacion de la comunidad.
- La ficha no documenta si el podado se aplico solo a capas lineales del decodificador o tambien a otras partes; la model card indica que solo afecta a las capas lineales del decodificador.

## Enlaces

- Hugging Face: https://huggingface.co/vanshnawander/Dream-v0-Base-7B-LLMSurgeon-40
- Modelo base: https://huggingface.co/Dream-org/Dream-v0-Base-7B
- Paper de LLM Surgeon: van der Ouderaa et al., ICLR 2024 (referenciado en la model card; no se proporciona URL)
- Repositorio con `pruning_statistics.json`: dentro del repositorio de Hugging Face del modelo
- No se proporcionan otros enlaces (paper, blog, demo) en la informacion disponible.
