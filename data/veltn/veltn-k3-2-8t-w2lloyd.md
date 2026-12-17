# Veltn/VELTN-K3-2.8T-W2Lloyd

## Resumen

VELTN-K3-2.8T-W2Lloyd es una version comprimida con cuantizacion mixta del modelo base moonshotai/Kimi-K3, publicada por el usuario Veltn. El modelo emplea un esquema de precision nativa denominado W2-Lloyd, generado con el motor VELTN-BioMind (variante VELTN-HyperDelta-w2_lloyd-v3), que combina proyecciones de atencion en W4 Hadamard-64 con tensores de expertos MoE en 2 bits mediante cuantizacion Gaussian Lloyd-Max. El repositorio ocupa 8,7 GB, frente a los 753,95 GB (702,17 GiB) del checkpoint original repartido en 102 archivos, lo que supone una reduccion de aproximadamente 86 veces en peso en disco.

El modelo esta pensado para inferencia de texto en un MoE de gran escala (la nomenclatura 2.8T sugiere 2,8 billones de parametros totales, aunque no se detalla el numero de parametros activos). Su relevancia actual radica en que demuestra una via de compresion agresiva de modelos frontera, pero con una advertencia critica: el runtime de alta velocidad, el modulo adaptativo de curacion LoRA y el enrutador multi-modelo del motor VELTN-BioMind no estan publicados todavia (Private Preview / Coming Soon).

La ficha se basa exclusivamente en la informacion disponible en la model card y los metadatos de Hugging Face; muchos detalles tecnicos del modelo base no se han publicado en este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (heredada de moonshotai/Kimi-K3); capas sensibles en FP16, atencion en W4 Hadamard-64, expertos MoE en 2 bits Gaussian Lloyd-Max |
| Parametros totales | 2,8T (segun nomenclatura; no confirmado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W2-Lloyd mixta: FP16 (embed, norm, lm_head, router, biases), W4 Hadamard-64 (FWHT-64 + 4 bits grupo 64), 2 bits Gaussian Lloyd-Max (FWHT-128 + centroides gaussianos optimos) |
| Idiomas soportados | no disponible |
| Licencia | MIT (con la indicacion de respetar la licencia del modelo base al redistribuir o desplegar) |
| Formato de pesos | safetensors (shards .npz, 8,7 GB en total) |

## Arquitectura y entrenamiento

El modelo es una compresion post-entrenamiento del checkpoint moonshotai/Kimi-K3, no un entrenamiento desde cero. La arquitectura subyacente es un transformer con mezcla de expertos (MoE), segun las etiquetas del repositorio. La compresion aplica un esquema de precision heterogenea: las capas consideradas sensibles (embeddings, normalizaciones, cabeza de salida lm_head, router y sesgos) se mantienen en FP16; las proyecciones de atencion se cuantizan a 4 bits tras una transformada rapida de Walsh-Hadamard de tamano 64 (FWHT-64) con agrupacion de 64; y los tensores de los expertos MoE se cuantizan a 2 bits mediante cuantizacion Gaussian Lloyd-Max, con FWHT-128 previa y centroides optimos para una distribucion gaussiana.

La herramienta de compresion es el motor VELTN-BioMind, variante VELTN-HyperDelta-w2_lloyd-v3. No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF o DPO en la informacion disponible; al tratarse de una cuantizacion del modelo base, esos datos corresponderian a Kimi-K3. Tampoco se detallan innovaciones como decodificacion especulativa o atencion lineal. El repositorio incluye un script de verificacion (veltn_unpack.py) para desempaquetar y comprobar shards.

## Capacidades

- Generacion de texto en el pipeline text-generation, heredada del modelo base Kimi-K3.
- Razonamiento, codigo y matematicas: no se documentan capacidades especificas en la model card; se asumen las del modelo base, no verificables con la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el campo de idiomas figura como no disponible).
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Requiere codigo personalizado (custom_code) y la libreria veltn para cargar los pesos.

## Casos de uso

- Investigacion en cuantizacion extrema de MoE: el modelo sirve como banco de pruebas para evaluar el impacto de 2 bits en expertos y 4 bits en atencion sobre la calidad de generacion, comparando contra el checkpoint FP16/FP8 de Kimi-K3.
- Despliegue en entornos con memoria limitada: con 8,7 GB de pesos, permite cargar un modelo de escala 2,8T en hardware donde el checkpoint original (753,95 GB) seria inviable, siempre que se disponga del runtime VELTN-BioMind.
- Validacion de esquemas Hadamard + Lloyd-Max: util para equipos que investigan transformadas FWHT y cuantizacion gaussiana como alternativa a GPTQ/AWQ en modelos MoE.
- Prototipado de pipelines de generacion de texto: el pipeline text-generation permite integrar el modelo en aplicaciones de prueba, con la cautela de que el runtime de alto rendimiento no esta publicado.
- Reproducibilidad de compresiones: el script veltn_unpack.py y los shards .npz facilitan auditar la precision por capa y verificar la integridad de la cuantizacion.
- Evaluacion de la curacion LoRA: cuando se publique el modulo adaptativo de curacion LoRA, el modelo podria emplearse para medir la recuperacion de calidad tras cuantizacion agresiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 8,7 GB en disco; la VRAM real dependera del runtime y de las capas FP16 (embed, norm, lm_head, router) que deben materializarse, dato no disponible.
- GPU recomendadas: no disponible; por el tamano del checkpoint, cabe en GPUs consumer con al menos 12-16 GB si el runtime lo permite, pero no se confirma.
- Cabe en consumer GPU: probablemente si (8,7 GB de pesos), aunque no verificado.
- Opciones de despliegue: libreria veltn (custom_code); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible; el runtime de alta velocidad no esta publicado (Private Preview / Coming Soon).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VELTN-K3-2.8T-W2Lloyd | 2,8T (nomenclatura) | no disponible | W2-Lloyd mixta (FP16/W4/2 bits) | MIT | Publicado, runtime privado |
| moonshotai/Kimi-K3 (base) | no disponible | no disponible | Original (753,95 GB) | no disponible | Publicado |
| Alternativas de cuantizacion MoE (GPTQ/AWQ) | no disponible | no disponible | 4-8 bits tipico | variable | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas; la unica referencia directa es el modelo base Kimi-K3, del que este repositorio es una version comprimida.

## Limitaciones y advertencias

- El runtime de alta velocidad, el modulo adaptativo de curacion LoRA y el enrutador multi-modelo del motor VELTN-BioMind no estan publicados (Private Preview / Coming Soon), por lo que el modelo no es directamente desplegable en produccion.
- La cuantizacion a 2 bits en expertos MoE y 4 bits en atencion puede degradar la calidad de forma significativa; no hay benchmarks que lo cuantifiquen.
- Licencia MIT en el repositorio, pero la model card indica respetar los terminos de la licencia del modelo base Kimi-K3 al redistribuir o desplegar; conviene verificar esa licencia antes de uso comercial.
- No se documentan idiomas soportados, sesgos conocidos ni riesgo de alucinacion.
- Requiere codigo personalizado (custom_code) y la libreria veltn, lo que limita la compatibilidad con ecosistemas estandar.
- El repositorio tiene 0 descargas y 1 like, lo que sugiere un uso muy limitado y poca validacion comunitaria.
- La fecha de creacion (2026-12-17) y la nomenclatura 2.8T no estan verificadas por fuentes independientes en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Veltn/VELTN-K3-2.8T-W2Lloyd
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3
