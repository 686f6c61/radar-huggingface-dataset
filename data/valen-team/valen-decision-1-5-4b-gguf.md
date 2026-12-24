# Valen-Team/Valen-Decision-1.5-4B-GGUF

## Resumen

Valen-Decision-1.5-4B-GGUF es la distribucion en formato GGUF del modelo Valen-Decision-1.5-4B, desarrollado por Valen-Team. Se trata de un modelo multimodal de tipo image-text-to-text especializado en tareas de decision y clasificacion estructurada: en lugar de generar texto libre, devuelve probabilidades sobre preguntas de tipo `choice`, `score`, `noul` y `bbox` en una sola pasada de inferencia. Deriva del modelo base Qwen/Qwen3.5-4B y cuenta con 4.213.777.709 parametros.

El modelo resuelve un problema concreto: clasificar mensajes de cliente, comprobar si imagenes cumplen requisitos y detectar acciones en videos, devolviendo salidas tipadas y estructuradas en lugar de texto generativo. Su relevancia actual radica en que ofrece un pipeline de decision determinista y de una sola pasada, con soporte de grounding por bounding box, y se distribuye con un runtime propio de llama.cpp (version 0.2.0) que sirve peticiones de texto e imagen mediante los endpoints `/v1/systemone` y `/v1/decisions`.

La ficha se centra en la variante GGUF, que incluye ficheros de texto en F32 y Q8_0 y un fichero de vision independiente. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con block-bidirectional attention y cabeza de grounding bbox; base Qwen/Qwen3.5-4B |
| Parametros totales | 4.213.777.709 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de servido usa `-c 4096`) |
| Tipos de cuantizacion | F32 y Q8_0 (ficheros GGUF); fichero de vision en F32 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (texto: F32 15,71 GiB y Q8_0 4,20 GiB; vision: 1,24 GiB) |

## Arquitectura y entrenamiento

Valen-Decision-1.5-4B se construye sobre Qwen/Qwen3.5-4B y anade dos elementos tecnicos destacables: atencion bidireccional por bloques (block-bidirectional attention) y una cabeza de grounding bbox. Una unica pasada forward devuelve probabilidades para preguntas de predicado, eleccion (`choice`) y puntuacion (`score`), ademas de una caja delimitadora para cada pregunta `bbox`. El modelo no es de tipo MoE segun la informacion disponible.

Los datos de entrenamiento de Valen-Decision-1.5 no son publicos, segun indica la model card. Se ofrece el codigo de entrenamiento en el repositorio GitHub de Valen-Team para ajustar el modelo con datos propios. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La distribucion GGUF se convierte para el runtime custom de llama.cpp de Valen, version 0.2.0, que sirve peticiones de texto e imagen con preguntas `choice`, `score`, `noul` y `bbox`. La comparativa publicada frente al modelo nativo en FP32 (medida como diferencia absoluta maxima) reporta, para el fichero Q8_0, 0,01868 en probabilidad, 0,0296 en caja y 0,0254 en confianza de bbox; para F32, 0,00068, 0,0303 y 0,0261 respectivamente. El umbral de aceptacion de la release es una diferencia de probabilidad de como maximo 0,08.

## Capacidades

- Clasificacion estructurada de texto mediante preguntas de tipo `choice` (candidatos con probabilidades) y `score`.
- Evaluacion de imagenes y grounding con cajas delimitadoras (`bbox`) mediante el fichero de vision.
- Identificacion de acciones en videos (segun la descripcion del modelo y las guias de video tagging).
- Salida tipada y estructurada (image-text-to-typed-output) en lugar de texto generativo libre.
- Evaluacion de la peticion completa en una sola pasada de inferencia.
- Soporte de estado compartido (`shared-state`) y peticiones conversacionales con mensajes multi-turno.
- Compatibilidad con endpoints (`endpoints_compatible`) y con la libreria `transformers`.
- Soporte de cuantizacion Q8_0 y F32 en GGUF.
- No se documenta soporte explicito de tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Clasificacion de sentimiento y mensajes de cliente: el modelo devuelve probabilidades sobre categorias definidas por el usuario (por ejemplo, positivo/negativo) en una sola pasada, lo que permite enrutar tickets de soporte sin generar texto libre.
- Enrutamiento de tickets: la guia oficial de ticket routing muestra como asignar mensajes entrantes a colas o equipos mediante preguntas `choice`, aprovechando la salida estructurada para automatizar la triage.
- Cribado de imagenes de producto: con el fichero de vision, el modelo comprueba si una imagen cumple requisitos (presencia de producto, encuadre, calidad) y devuelve probabilidades por criterio; la guia de product-image screening documenta el flujo completo.
- Etiquetado de acciones en video: la guia de video tagging describe el uso del modelo para identificar acciones en videos y devolver etiquetas con su confianza.
- Grounding visual con bounding boxes: para cada pregunta `bbox`, el modelo devuelve una caja delimitadora con su confianza, util en localizacion de objetos o regiones de interes en imagenes.
- Moderacion y verificacion de contenido: clasificar texto e imagen contra criterios definidos (por ejemplo, cumplimiento de politicas) mediante preguntas `choice` y `score`, con umbrales de incertidumbre configurables.
- Integracion en pipelines de CI/CD o backends de decision: el runtime expone `/v1/systemone` y `/v1/decisions` con JSON de entrada y probabilidades de salida, lo que facilita su incorporacion como servicio de clasificacion dentro de un sistema mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La unica comparativa publicada es la fidelidad de la conversion GGUF frente al modelo nativo en FP32, con diferencias absolutas maximas de 0,01868 en probabilidad para Q8_0 y 0,00068 para F32, sobre seis peticiones (texto, imagen y cuatro bbox) con conteos de tokens identicos.

## Requisitos de hardware

- VRAM estimada: el fichero de texto Q8_0 ocupa 4,20 GiB y el fichero de vision F32 1,24 GiB; el fichero de texto F32 ocupa 15,71 GiB. El servido solo de texto requiere unicamente el fichero de texto.
- GPU recomendadas: no disponible; el runtime documentado es de CPU Linux x86-64 (Ubuntu 22.04+, glibc 2.35+, AVX2/FMA/F16C/BMI2) y el ejemplo de servido usa `-ngl 0` (sin offload a GPU).
- Cabe en GPU de consumo: no disponible; la informacion proporcionada no documenta despliegue en GPU de consumo.
- Opciones de despliegue: runtime custom de Valen sobre llama.cpp (version 0.2.0, binario `serve` con endpoints `/v1/systemone` y `/v1/decisions`), ademas de la libreria `transformers` para el modelo nativo. No se documenta soporte de vLLM, Ollama ni TGI.
- Latencia y throughput: no disponible; la comparativa publicada se realizo en CPU Linux x86-64, pero no se reportan tiempos.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables de la misma categoria (modelos de decision estructurada con grounding bbox) en la informacion proporcionada. Como referencia de familia, Valen-Decision-1.5 se publica en cinco tamanos (0.8B, 2B, 4B, 9B y un quinto no detallado en la informacion disponible), todos bajo la misma licencia Apache 2.0 y con el mismo runtime GGUF.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Valen-Decision-1.5-4B-GGUF | 4.213.777.709 | no disponible | apache-2.0 | GGUF (F32, Q8_0) + vision F32 |
| Valen-Decision-1.5-0.8B | no disponible | no disponible | apache-2.0 | Hugging Face |
| Valen-Decision-1.5-2B | no disponible | no disponible | apache-2.0 | Hugging Face |
| Valen-Decision-1.5-9B | no disponible | no disponible | apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Los datos de entrenamiento no son publicos, lo que dificulta evaluar sesgos y cobertura de dominios.
- No se documentan sesgos conocidos ni evaluaciones de robustez en la informacion disponible.
- El modelo devuelve probabilidades, no texto; su uso en produccion exige definir umbrales de incertidumbre y politicas de rechazo para evitar decisiones erroneas.
- No se especifican los idiomas soportados; la model card y los ejemplos estan en ingles, por lo que el rendimiento en castellano no esta verificado.
- La longitud de contexto no esta documentada; el ejemplo de servido usa 4096 tokens, y las peticiones mayores requieren aumentar `-c`, `-b` y `-ub` conjuntamente.
- El runtime GGUF es especifico de Valen (version 0.2.0) y de CPU Linux x86-64; no se documenta compatibilidad con otros servidores GGUF como llama.cpp estandar, vLLM u Ollama.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-4B y el runtime tienen sus propias condiciones que conviene revisar.
- La conversion Q8_0 introduce diferencias de hasta 0,01868 en probabilidad y 0,0296 en cajas frente al modelo nativo; para aplicaciones sensibles a la precision puede ser preferible el fichero F32.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Valen-Team/Valen-Decision-1.5-4B-GGUF
- Modelo nativo: https://huggingface.co/Valen-Team/Valen-Decision-1.5-4B
- Paper: https://arxiv.org/abs/2612.19976
- HF Daily Paper: https://huggingface.co/papers/2612.19976
- API y demo web: https://valen-team.github.io/
- Playground Space: https://huggingface.co/spaces/Valen-Team/Valen-API
- Codigo de entrenamiento: https://github.com/Valen-Team/Valen
- Runtime GGUF 0.2.0: https://github.com/Valen-Team/Valen/releases/tag/gguf-runtime-v0.2.0
- Guia GGUF: https://valen-team.github.io/docs/valen/gguf/
- Cookbook: https://valen-team.github.io/cookbook/
- API basics: https://valen-team.github.io/cookbook/api-quickstart/
- Inferencia local: https://valen-team.github.io/cookbook/local-inference/
- Ticket routing: https://valen-team.github.io/cookbook/ticket-routing/
- Product-image screening: https://valen-team.github.io/cookbook/product-screening/
- Video tagging: https://valen-team.github.io/cookbook/video-tagging/
- Variante 0.8B: https://huggingface.co/Valen-Team/Valen-Decision-1.5-0.8B
- Variante 2B: https://huggingface.co/Valen-Team/Valen-Decision-1.5-2B
- Variante 9B: https://huggingface.co/Valen-Team/Valen-Decision-1.5-9B
