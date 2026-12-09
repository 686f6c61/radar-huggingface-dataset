# raunak2007/nemotron3.5-lightning-spider-sql

## Resumen

nemotron3.5-lightning-spider-sql es un adaptador LoRA de aproximadamente 37 MB entrenado sobre el modelo base nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 (revision a9904d24bcc1d289a1950fa9d2b978c47cf903b9). Lo desarrolla el usuario raunak2007 en el contexto de la competicion White Circle Halo (pista ft-nemotron) y su proposito es especializar el modelo en text-to-SQL sobre SQLite: dada una base de datos descrita mediante sus sentencias CREATE TABLE y una pregunta en ingles, el adaptador genera una unica consulta SQL que la responde.

El modelo base es un transformer hibrido de NVIDIA con 30.000 millones de parametros totales y arquitectura MoE con mezcla de capas de atencion y capas Mamba (Nemotron-H). El adaptador congela los expertos enrutados, el experto compartido y el router, y solo entrena las proyecciones q/k/v/o de las 6 capas de atencion y las proyecciones de entrada y salida de las 23 capas Mamba. Se distribuye bajo la licencia OpenMDW 1.1 del modelo base.

Su relevancia es acotada pero concreta: demuestra que un ajuste fino de bajo rango sobre un MoE hibrido grande puede mejorar la precision de ejecucion en Spider dev de 67,41 a 72,82 puntos (media de tres semillas: 72,63; delta de +5,22), con un coste de entrenamiento de unos 3,5 minutos en un nodo de 8x H100. Es un adaptador de investigacion, no un modelo de produccion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer hibrido Nemotron-H (6 capas de atencion + 23 capas Mamba, MoE) |
| Parametros totales | 30B en el modelo base; adaptador LoRA de ~37 MB (r 32, alpha 64) |
| Parametros activos | 3B en el modelo base (A3B, MoE) |
| Longitud de contexto | 8.192 tokens en el entrenamiento (packed); el modelo base puede soportar mas, no disponible en la informacion |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el merge se hace en BF16) |
| Idiomas soportados | en (ingles) |
| Licencia | openmdw-1.1 (OpenMDW License 1.1, con avisos de NVIDIA) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere merge con el base para servir |

## Arquitectura y entrenamiento

El adaptador se aplica sobre NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16, un modelo hibrido que combina capas de atencion con capas Mamba y usa mezcla de expertos (30B totales, 3B activos). El LoRA (r 32, alpha 64) se inserta en las proyecciones q/k/v/o de las 6 capas de atencion y en las proyecciones de entrada y salida de las 23 capas Mamba; los expertos enrutados, el experto compartido y el router permanecen congelados. La perdida se calcula solo sobre la respuesta.

El entrenamiento fue SFT con Halo sobre 6.929 filas (Spider 1.0 train menos 71 near-duplicados de items de dev), 2 epocas empaquetadas a 8.192 tokens, learning rate 1e-4 con decaimiento coseno y paralelismo de expertos 8 en un unico nodo de 8x H100 (Modal), con unos 3,5 minutos de computo. La receta esta en ft/spider_sql/sft-nemotron3.5-lightning-spider-lora.yaml en la rama ft-nemotron de https://github.com/raunak2007/halo. El merge requiere los parches Nemotron-H de Halo (apply_nemotron_h_patches), porque PEFT estandar rechaza un adaptador sobre el out_proj de una capa Mamba.

## Capacidades

- Generacion de una unica consulta SQLite a partir de un esquema (CREATE TABLE) y una pregunta en ingles.
- Modo thinking desactivado: la respuesta es la consulta sola, tras unas etiquetas think vacias.
- Text-to-SQL sobre bases de datos SQLite pequenas y esquemas de Spider.
- Capacidades heredadas del base (generacion de texto, conversacion, tool calling) no evaluadas tras el ajuste.
- Multilingue: solo ingles en los datos de entrenamiento.
- No se documentan capacidades de vision, audio ni agentes multi-paso para este adaptador.

## Casos de uso

- Generacion de consultas analiticas en herramientas internas: dado el esquema de una base SQLite de negocio y una pregunta en lenguaje natural, el adaptador produce la consulta lista para ejecutar, con una precision de ejecucion de 72,82 en Spider dev.
- Prototipado de interfaces de consulta para periodistas de datos o analistas no tecnicos: el modelo traduce preguntas a SQL sobre esquemas pequenos, lo que reduce la barrera de entrada a SQLite.
- Evaluacion de pipelines text-to-SQL: sirve como baseline ajustado para comparar frente al modelo base (67,41) y medir el efecto de un LoRA de bajo rango sobre un MoE hibrido.
- Ensenanza y demostraciones: un adaptador de 37 MB que se puede mergear sin GPU (unos 128 GB de RAM de host) y servir con vLLM, util para talleres sobre ajuste fino eficiente.
- Generacion de consultas en entornos de solo lectura: el adaptador esta entrenado para emitir una consulta unica, lo que encaja en flujos donde la ejecucion se valida contra la base con permisos restringidos.
- Investigacion sobre adaptadores en arquitecturas hibridas: caso practico de como aplicar LoRA a capas Mamba y de atencion simultaneamente, con receta reproducible en Halo.

## Benchmarks y rendimiento

| Eval set | Preguntas | Base | Semilla 0 (este adaptador) | Media de 3 semillas | Delta (media) |
|---|---|---|---|---|---|
| Spider dev (20 bases no usadas en entrenamiento), thinking off | 1.034 | 67,41 | 72,82 | 72,63 | +5,22 |

Metrica: precision de ejecucion (la consulta generada se ejecuta en modo solo lectura y es correcta si sus filas coinciden con las de la consulta gold, como multiconjunto o en orden si hay ORDER BY). Decodificacion greedy, maximo 512 tokens nuevos, vLLM 0.32.0. Comparacion pareada semilla 0 frente al base: +5,42 puntos, IC bootstrap del 95% [+2,90, +7,93]; 121 preguntas corregidas y 65 empeoradas. Aproximadamente la mitad de la mejora es de formato: el base no genero consulta para 41 preguntas y la semilla 0 acierta 28 de esas 41 (2,71 puntos). En las 993 preguntas donde el base si escribio SQL (70,19% correctas), la semilla 0 alcanza 73,01%, +2,82 puntos con IC del 95% [+0,40, +5,34].

## Requisitos de hardware

- El adaptador solo pesa unos 37 MB, pero requiere el modelo base de 30B en BF16 para el merge y la inferencia.
- Merge sin GPU: unos 128 GB de RAM de host segun la model card.
- Inferencia del modelo mergeado: vLLM con --max-model-len 8192 y --mamba-ssm-cache-dtype float32; se recomienda hardware de clase datacenter (A100, H100) por el tamano del base.
- No cabe en GPUs de consumo convencionales en BF16; se requeriria cuantizacion, no documentada en la informacion disponible.
- Opciones de despliegue documentadas: vLLM (usado para las mediciones) y merge via Halo; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento Spider dev | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nemotron3.5-lightning-spider-sql (este) | 30B (3B activos) + LoRA | 8.192 en entrenamiento | 72,82 (precision de ejecucion) | OpenMDW 1.1 | Hugging Face |
| NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 (base) | 30B (3B activos) | no disponible | 67,41 | OpenMDW 1.1 | Hugging Face |
| Otros adaptadores text-to-SQL sobre Spider | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de comparaciones con otros adaptadores o modelos text-to-SQL en la informacion proporcionada.

## Limitaciones y advertencias

- Solo probado en Spider dev: preguntas en ingles, bases SQLite pequenas y una unica consulta por pregunta.
- Spider dev es publico desde 2018; el modelo base podria haberlo visto durante su preentrenamiento, lo que puede inflar los resultados.
- Aproximadamente la mitad de la mejora se debe a que el modelo ahora responde en SQL en lugar de no responder; la mejora de calidad SQL por semilla esta justo por encima de cero (+2,82 con IC [+0,40, +5,34]).
- Medido solo con thinking desactivado; no se evaluaron thinking activado, chat general, seguimiento de instrucciones ni uso de herramientas tras el ajuste.
- Las puntuaciones se midieron sobre el adaptador mergeado en el base, no con el adaptador en vivo; hay que replicar el merge para reproducirlas.
- La carga con PEFT directo solo funciona dentro de Halo, tras aplicar los parches Nemotron-H; PEFT estandar rechaza el adaptador sobre out_proj de capas Mamba.
- Licencia OpenMDW 1.1 con avisos de NVIDIA: revisar las condiciones antes de uso comercial; los datos de entrenamiento (Spider 1.0) son CC BY-SA 4.0.
- Riesgo de alucinacion en esquemas no vistos y sesgos del modelo base no evaluados para esta tarea.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/raunak2007/nemotron3.5-lightning-spider-sql
- Dataset de entrenamiento: https://huggingface.co/datasets/raunak2007/nemotron3.5-lightning-spider-sql-data
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Repositorio Halo (rama ft-nemotron): https://github.com/raunak2007/halo
- Repositorio Halo original: https://github.com/whitecircle/halo
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
