# Younicorn/pplx-decider-flash-v1.3-ONNX

## Resumen

`Younicorn/pplx-decider-flash-v1.3-ONNX` es un paquete de grafos ONNX cuantizados del modelo base `perplexity-ai/pplx-decider-flash-v1.3`, orientado a clasificacion de texto y a decision multimodal. Lo publica el usuario Younicorn (no el autor original del modelo) y su proposito es ofrecer una version ejecutable con ONNX Runtime en Python, C++, C#, transformers.js y otros entornos que consumen este formato, sin depender de frameworks de entrenamiento como PyTorch o JAX.

El repositorio agrupa tres precisiones en un mismo espacio (`fp16`, `q8f16` y `q4`), con pesos externos (`*.onnx_data`) junto a cada grafo. La precision mas ligera, `q4`, ocupa 2.620 MB y esta pensada para CPU, mientras que `fp16` (8.418 MB) y `q8f16` (5.071 MB) pueden ejecutarse tanto en GPU como en CPU. El pipeline declarado es `text-classification`, aunque las etiquetas del repo incluyen `multimodal` y `custom-code`, lo que indica soporte de grafos personalizados y entradas multimodales.

Es relevante ahora porque el modelo base es un "decider" (clasificador de decisiones) que se distribuye ya convertido a un formato portable y cuantizado, algo que reduce la friccion de despliegue en entornos de produccion con presupuestos de memoria restringidos. El tamano del repositorio es de 24,8 GB, coherente con almacenar varias precisiones y pesos externos. No hay informacion publica sobre el numero de parametros, la longitud de contexto ni los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiqueta `qwen3_5` en el repo, sin detalle de arquitectura) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `fp16` (float16 pesos y computo), `q8f16` (pesos 8-bit, computo float16), `q4` (pesos 4-bit, computo float32) |
| Idiomas soportados | No disponible (las evaluaciones cubren en, fr y de) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |
| Libreria | onnx (ONNX Runtime) |
| Pipeline | text-classification |
| Tamano del repo | 24,8 GB |
| Modelo base | perplexity-ai/pplx-decider-flash-v1.3 |
| Autor del paquete | Younicorn |
| Fecha de creacion | 2026-12-12 |
| Ultima actualizacion | 2026-12-31 |
| Descargas / likes | 101 / 1 |

## Arquitectura y entrenamiento

No hay informacion detallada sobre la arquitectura interna del modelo base `perplexity-ai/pplx-decider-flash-v1.3` en la documentacion disponible. El paquete ONNX incluye una etiqueta `qwen3_5`, lo que sugiere que el modelo base podria derivar de una familia Qwen 3.5, pero no se confirma en la model card ni se aportan datos de capas, atencion, dimensiones o ventana de contexto.

Sobre el proceso de entrenamiento no se publican datos: ni numero de tokens, ni composicion del dataset, ni si hubo RLHF o DPO. Lo unico verificable es el procedimiento de cuantizacion: los grafos `fp16`, `q8f16` y `q4` se derivan de un grafo `float32` de referencia que no se publica, y la fidelidad respecto a `float32` se mide con similitud coseno sobre entradas reales (1.000 para `fp16` y `q8f16`, 0.999 para `q4`). Las variantes que perdian calidad o no aportaban ganancia fueron eliminadas segun la model card.

## Capacidades

- Clasificacion de texto: el pipeline declarado es `text-classification`; la model card reporta evaluaciones sobre tareas de clasificacion (sentimiento en frances, prioridad y equipo de tickets en aleman e ingles, toxicidad en ingles y frances, y clasificacion zero-shot en frances).
- Decision sobre entrada multimodal: la etiqueta `multimodal` del repo indica soporte de entradas multimodales, aunque la model card no detalla el tipo ni el formato.
- Ejecucion en multiples lenguajes y entornos: los grafos se cargan directamente con ONNX Runtime desde Python, C++, C#, transformers.js y otros.
- Custom code: la etiqueta `custom-code` implica que algunos grafos pueden requerir codigo personalizado para su carga o inferencia.
- Varias precisiones en un mismo repo: permite seleccionar el equilibrio entre calidad, memoria y velocidad segun el entorno.
- No se documentan capacidades de generacion de texto, razonamiento multi-paso, tool calling, agentes ni thinking mode (no disponible).

## Casos de uso

- Clasificacion de tickets de soporte en produccion: el modelo puede predecir prioridad y equipo asignado a partir del texto del ticket, con evaluaciones publicadas en aleman e ingles; la precision `q4` reduce el consumo a menos de 3 GB, adecuado para CPU en contenedores sin GPU.
- Moderacion de contenido en tiempo real: la tarea de toxicidad reporta puntuaciones superiores al 96 % en ingles y frances con `q4`, y la precision `fp16` alcanza 98,33 % en ingles; puede integrarse en gateways de mensajes para filtrar entradas antes del procesamiento adicional.
- Analisis de sentimiento en pipelines multilingues: las evaluaciones de sentimiento en frances (79,00-79,67 %) sirven como base para enriquecer comentarios o resenas en un flujo de analitica de producto, con la ventaja de desplegarse como grafo ONNX sin dependencias de PyTorch.
- Clasificacion zero-shot de categorias no vistas: la tarea `zeroshot-fr` (81,00-84,00 %) permite etiquetar documentos en categorias definidas en tiempo de inferencia, util para triaje dinamico de correos o formularios.
- Despliegue en edge computing o entornos corporativos sin GPU: `q4` (2.620 MB, ~2.835 MB de memoria a carga ligera) cabe en equipos modestos y se ejecuta con ONNX Runtime en C++ o C#, lo que encaja en aplicaciones de escritorio, routers o dispositivos con CPU Intel.
- Inferencia de baja latencia en servidor con GPU: `fp16` alcanza 7,6 ejecuciones por segundo en una RTX 4070 Ti (medida de una ejecucion completa de todos los componentes sobre entradas grabadas), adecuada para servicios de clasificacion con requisitos de rendimiento moderados.
- Clasificacion de decisiones multimodales: si el modelo base confirma entradas multimodales en produccion, podria emplearse para enrutar datos que combinan texto y otras modalidades a un flujo especializado, aunque faltan detalles para cuantificar el rendimiento en esta modalidad.

## Benchmarks y rendimiento

La model card no incluye benchmarks estandar (MMLU, HumanEval, GSM8K, etc.), pero si resultados de tareas de clasificacion y metricas de despliegue:

| Tarea | fp16 | q8f16 | q4 |
|---|---|---|---|
| classification sentiment-fr | 79,33 % | 79,67 % | 79,00 % |
| classification tickets-priority-de | 41,67 % | 42,00 % | 45,67 % |
| classification tickets-priority-en | 45,33 % | 45,33 % | 48,00 % |
| classification tickets-team-de | 26,00 % | 27,00 % | 25,00 % |
| classification tickets-team-en | 28,67 % | 29,00 % | 28,00 % |
| classification toxicity-en | 98,33 % | 98,33 % | 97,00 % |
| classification toxicity-fr | 97,00 % | 97,33 % | 96,00 % |
| classification zeroshot-fr | 84,00 % | 84,00 % | 81,00 % |
| Fidelidad vs float32 (coseno) | 1,000 | 1,000 | 0,999 |
| Velocidad (runs/s) | 7,6 (GPU) | 6,5 (GPU) | 0,072 (CPU) |
| Memoria (MB) | 9.829 | 6.459 | 2.835 |

Las mediciones se realizaron en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. Una "run" se define como una llamada de todos los componentes sobre entradas grabadas.

## Requisitos de hardware

- VRAM para inferencia según precision:
  - `fp16`: 8.418 MB de pesos, 9.829 MB de memoria del proceso a carga ligera.
  - `q8f16`: 5.071 MB de pesos, 6.459 MB de memoria del proceso a carga ligera.
  - `q4`: 2.620 MB de pesos, 2.835 MB de memoria del proceso a carga ligera (medido en CPU).
- GPU recomendadas: la model card valida con una NVIDIA RTX 4070 Ti (12 GB) para `fp16` y `q8f16`. No se publican recomendaciones para A100, H100 u otras GPU.
- GPU de consumo: `fp16` y `q8f16` caben en GPUs de 12 GB o mas como la RTX 4070 Ti; `q4` esta disenada para CPU, no se ha medido en GPU en la informacion disponible.
- Opciones de despliegue: ONNX Runtime en Python, C++, C# y transformers.js; cualquier runtime compatible con ONNX puede cargar los grafos.
- Latencia y throughput: 7,6 runs/s para `fp16` en GPU, 6,5 runs/s para `q8f16` en GPU y 0,072 runs/s para `q4` en CPU (i7-8700K), segun la definicion de "run" de la model card.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. El unico punto de referencia directo es el modelo base `perplexity-ai/pplx-decider-flash-v1.3` en su version float32 original, cuyos pesos no se publican en este repositorio:

| Modelo | Formato | Precisiones publicadas | Licencia | Disponibilidad |
|---|---|---|---|---|
| Younicorn/pplx-decider-flash-v1.3-ONNX | ONNX | fp16, q8f16, q4 | Apache-2.0 | Hugging Face (101 descargas) |
| perplexity-ai/pplx-decider-flash-v1.3 (base) | No disponible | No disponible | Apache-2.0 | Hugging Face |

No hay datos para comparar con otros clasificadores de la misma categoria en parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Los resultados de clasificacion en tickets (prioridad y equipo) son bajos: 26-48 % segun tarea e idioma, lo que sugiere que el modelo no esta optimizado para estas tareas concretas; no extrapolar a otras tareas sin evaluacion previa.
- La model card no documenta sesgos conocidos, datos de entrenamiento ni composicion del dataset, por lo que no es posible auditar sesgos sistematicos.
- El grafo `float32` de referencia no se publica, de modo que la fidelidad reportada (coseno 0,999 para `q4`) no es verificable de forma independiente por terceros.
- El paquete ha sido publicado por un tercero (Younicorn) y no por el autor original del modelo; conviene verificar la integridad de los pesos antes de usarlos en produccion.
- La etiqueta `custom-code` implica que algunos grafos requieren codigo personalizado para cargarse; revisar que ese codigo se ejecute en un entorno confiable.
- La licencia Apache-2.0 permite uso comercial con atribucion y sin garantias; no se han documentado restricciones adicionales, pero el modelo base no incluye informacion sobre sesgos ni limitaciones de idioma.
- No hay datos sobre la longitud de contexto, los idiomas oficialmente soportados ni el comportamiento ante entradas fuera de dominio; las evaluaciones solo cubren en, fr y de.
- La medicion de velocidad corresponde a una "run" que ejecuta todos los componentes sobre entradas grabadas; no refleja necesariamente la latencia por peticion en produccion.
- El tamano del repo (24,8 GB) implica descargar varias precisiones aunque solo se utilice una; considerar descargar solo los archivos necesarios.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Younicorn/pplx-decider-flash-v1.3-ONNX
- Modelo base: https://huggingface.co/perplexity-ai/pplx-decider-flash-v1.3
- No se han encontrado otros enlaces (papers, blogs, demos o repositorios) en la informacion disponible.
