# SZLHOLDINGS/brain-navigator-r2

## Resumen

brain-navigator-r2 es un adaptador LoRA (formato PEFT) publicado por SZLHOLDINGS sobre el modelo base Qwen/Qwen3.5-0.8B, orientado a tareas de navegacion y recuperacion de informacion dentro de un agente gobernado ("governed-agent"). El modelo se entrenó con Unsloth y se distribuye como adaptador mas pesos completos fusionados en el repositorio (etiqueta "adapter+full"), con una licencia Apache 2.0.

Su proposito declarado es doble: por un lado, acertar la recuperacion de entradas nombradas en un corpus (retrieval hit) y, por otro, abstenerse de responder cuando la informacion solicitada no esta disponible (abstain). Es relevante porque ejemplifica una practica poco comun: la model card declara explicitamente un fallo en la puerta de evaluacion held-out (2 de 5, tasa de acierto 0,4) y marca los benchmarks estandar como no ejecutados, lo que permite evaluar el modelo con expectativas realistas.

El tamano del repositorio es de 6,1 GB, aunque el recuento de parametros aparece sin verificar y no debe inferirse de ese dato. El modelo tiene 255 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen/Qwen3.5-0.8B) con adaptador LoRA (PEFT) |
| Parametros totales | no disponible (recuento sin verificar; no inferir del tamano del repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA; el repositorio incluye "adapter+full") |

## Arquitectura y entrenamiento

brain-navigator-r2 no es un modelo entrenado desde cero, sino un adaptador LoRA ajustado sobre el checkpoint Qwen/Qwen3.5-0.8B. La libreria declarada es `peft`, y las etiquetas del repositorio indican que el ajuste se realizo con Unsloth. El repositorio contiene tanto el adaptador como pesos completos fusionados ("adapter+full"), lo que permite cargarlo de dos formas: como adaptador PEFT sobre el modelo base o como checkpoint independiente.

No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras. La model card menciona un origen en el repositorio `szl-holdings/szl-forge` con un commit fijado (PINNED_COMMIT) y un sistema de "evidence lattice" que documenta la presencia de licencia, base, entrenamiento y evaluacion, pero marca la firma como GAP, el held-out como FAIL y los benchmarks estandar como NOT_RUN.

## Capacidades

- Generacion de texto conversacional en el pipeline `text-generation`.
- Recuperacion de entradas nombradas (retrieval hit) dentro de un corpus, con una tasa de exito declarada de 5/5 en el conjunto de prueba del autor.
- Abstenerse de responder (abstain) cuando la informacion no esta en el contexto, con una tasa declarada de 6/6.
- Integracion en flujos de agente gobernado ("governed-agent"), segun las etiquetas del repositorio.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes multi-paso: no disponible (solo la etiqueta generica "governed-agent").
- Capacidades multilingues: no disponibles (el campo de idiomas no esta poblado).
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Navegacion de conocimiento interno con abtencion controlada: el modelo puede usarse como capa de decision en un pipeline RAG para determinar si la respuesta solicitada esta en el corpus recuperado o si conviene abstenerse. Su tasa declarada de abstain (6/6) lo hace adecuado para escenarios donde una respuesta incorrecta es mas costosa que un "no lo se".
- Enrutado de consultas en agentes gobernados: como adaptador pequeno sobre Qwen3.5-0.8B, puede desplegarse para clasificar o dirigir consultas hacia las herramientas o documentos correctos dentro de un agente con politicas de acceso.
- Verificacion de citas y trazabilidad: el modelo puede utilizarse para comprobar si una entrada nombrada existe en un indice antes de que un sistema de nivel superior la cite, reduciendo alucinaciones en respuestas documentales.
- Prototipado rapido en entornos con recursos limitados: al ser un adaptador LoRA sobre un modelo de 0,8B, puede cargarse en GPU de consumo para experimentar con politicas de abtencion antes de escalar a modelos mayores.
- Filtrado de consultas fuera de dominio: en un asistente de atencion al cliente, el modelo puede actuar como primera barrera para detectar preguntas que no cubre la base de conocimiento y derivarlas a un humano.
- Evaluacion comparativa de adaptadores: el repositorio, con su evidencia documentada (receipts, eval_report.json, merge_receipt.json), sirve como caso de estudio para equipos que quieran disenar sus propios protocolos de evaluacion con puertas held-out.

## Benchmarks y rendimiento

Los siguientes resultados son los declarados por el autor en el model-index de la model card; no estan verificados de forma independiente y los conjuntos de evaluacion son propios del autor (prefijo "SZL").

| Tarea | Conjunto | Metrica | Valor | Verificado |
|---|---|---|---|---|
| retrieval hit (named-N) | SZL retrieval hit (named-N) (n=5) | pass_rate | 1,0 (5/5) | No |
| abstain (named-N) | SZL abstain (named-N) (n=6) | pass_rate | 1,0 (6/6) | No |
| canonical held-out gate | SZL canonical held-out gate (n=5) | pass_rate | 0,4 (2/5) | No |

La model card marca explicitamente los benchmarks estandar (MMLU, HumanEval, GSM8K y similares) como NOT_RUN. No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable. El recuento de parametros no esta verificado y la propia ficha advierte de no inferir el tamano de los pesos ni la VRAM a partir de ese dato. El tamano del repositorio (6,1 GB) incluye adaptador y pesos completos fusionados, por lo que no equivale a la huella de inferencia.
- GPU recomendadas: no disponibles. Al tratarse de un adaptador sobre un modelo de 0,8B, es razonable esperar que quepa en GPU de consumo (por ejemplo, RTX 3060, RTX 4070 o RTX 4090), pero esta afirmacion no esta respaldada por datos publicados en la informacion disponible.
- Opciones de despliegue: la libreria declarada es `peft`, por lo que la carga natural es mediante la libreria `transformers` con PEFT. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento comparables (mismos benchmarks, mismo protocolo) para establecer una comparativa cuantitativa con alternativas. La tabla siguiente recoge solo los datos disponibles del modelo frente a su base.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Benchmarks estandar |
|---|---|---|---|---|---|
| brain-navigator-r2 (adaptador sobre Qwen3.5-0.8B) | no disponible (sin verificar) | no disponible | apache-2.0 | Hugging Face (SZLHOLDINGS) | NOT_RUN |
| Qwen/Qwen3.5-0.8B (modelo base) | no disponible en la informacion proporcionada | no disponible | apache-2.0 | Hugging Face | no disponible en la informacion proporcionada |
| Otras alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La puerta de evaluacion held-out del autor falla con una tasa de 0,4 (2 de 5). La propia model card lo declara como FAIL, por lo que el modelo no debe darse por validado en generalizacion fuera del conjunto de entrenamiento.
- Los benchmarks estandar no se han ejecutado (NOT_RUN). No hay evidencia publicada de rendimiento en tareas generales como razonamiento, codigo o matematicas.
- Los resultados declarados (5/5 en retrieval hit, 6/6 en abstain) provienen de conjuntos propios del autor con muestras muy pequenas (n=5 y n=6) y no estan verificados de forma independiente.
- La evidencia de firma criptografica aparece como GAP: los receipts del repositorio no estan firmados.
- El recuento de parametros no esta verificado; no debe usarse el tamano del repositorio (6,1 GB) para estimar requisitos de memoria.
- No hay informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion especifico del adaptador. Al heredar el modelo base Qwen3.5-0.8B, los sesgos y limitaciones de ese modelo aplican, pero no se detallan en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse el cumplimiento de las obligaciones de atribucion y NOTICE tanto del adaptador como del modelo base. La model card indica "NOTICE / license duty: none found".
- El estado de la model card es HUB_PR_UNMERGED y la visibilidad del repositorio aparece como privada en la lectura en vivo, lo que puede afectar a la disponibilidad y estabilidad del artefacto.
- No se dispone de informacion sobre el contexto maximo, lo que impide garantizar su comportamiento en conversaciones largas o documentos extensos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/brain-navigator-r2
- Revision fijada (receipts y evaluacion): https://huggingface.co/SZLHOLDINGS/brain-navigator-r2/tree/e92af1cdf7c9faf7f375dccf68e366a2da906e8b
- eval_report.json: https://huggingface.co/SZLHOLDINGS/brain-navigator-r2/blob/e92af1cdf7c9faf7f375dccf68e366a2da906e8b/eval_report.json
- merge_receipt.json: https://huggingface.co/SZLHOLDINGS/brain-navigator-r2/blob/e92af1cdf7c9faf7f375dccf68e366a2da906e8b/merge_receipt.json
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio de codigo fuente citado: szl-holdings/szl-forge (commit fijado a6b58f623185)
