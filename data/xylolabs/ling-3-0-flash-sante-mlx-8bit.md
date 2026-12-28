# Xylolabs/Ling-3.0-flash-Sante-MLX-8bit

## Resumen

Ling-3.0-flash-Sante-MLX-8bit es una cuantizacion en 8 bits para MLX del modelo inclusionAI/Ling-3.0-flash-Sante, una variante especializada en ambito sanitario del Ling-3.0-flash desarrollada por Xylolabs a partir del checkpoint upstream de inclusionAI (MIT). El modelo original es un MoE hibrido de 124.000 millones de parametros totales con 5,1 mil millones activos por token, pensado para razonamiento medico, investigacion sanitaria, deep research y flujos asistidos por herramientas.

La cuantizacion de Xylolabs aplica 8 bits con `group_size=64` a los expertos enrutados de las capas 2 a 41, mantiene el tronco en BF16 con MLA absorbida (`embed_q`/`unembed_out`), conserva normas y routers en BF16/F32 y omite la capa MTP 42 (`num_nextn_predict_layers=0`). El resultado ocupa 135,58 GB (126,27 GiB) en safetensors, por lo que esta orientado a Mac con memoria unificada de 192 GB o superior.

Su relevancia radica en que permite ejecutar en hardware Apple Silicon un modelo sanitario de nivel frontera con ventana de 256K tokens y modo de razonamiento activado por defecto, con una perdida de fidelidad medida frente al BF16 upstream muy contenida (KL media de 0,0152). Existen variantes hermanas en 3, 4 y 6 bits, NVFP4 y GGUF para otros presupuestos de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion lineal y MoE disperso (bailing_hybrid: Kimi Delta Attention, gated MLA y capas MoE) |
| Parametros totales | 124.000 millones (modelo base upstream); el recuento del repo cuantizado no esta verificado |
| Parametros activos | 5.100 millones por token |
| Longitud de contexto | 256.000 tokens (entrenamiento extendido a 256K) |
| Tipos de cuantizacion | MLX 8 bits con `group_size=64` en expertos enrutados (capas 2-41); tronco en BF16; normas y routers en BF16/F32. Existen variantes MLX 3, 4 y 6 bits, NVFP4 y GGUF |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | MLX safetensors (repo de 135,6 GB; pesos de 135,58 GB) |

## Arquitectura y entrenamiento

El modelo base es un MoE hibrido denominado bailing_hybrid que combina Kimi Delta Attention (KDA, atencion lineal), gated MLA (multi-head latent attention con proyecciones absorbidas) y capas MoE dispersas. Activa 5,1B de 124B parametros por token, lo que reduce el coste de inferencia frente a un modelo denso equivalente. El contexto se extiende hasta 256K tokens, orientado a analisis de documentos largos, sintesis de evidencia y research multi-paso.

En la conversion a MLX 8 bits, Xylolabs cuantiza unicamente los expertos enrutados de las capas 2 a 41 con `group_size=64` y mantiene en BF16 el tronco (incluidas `embed_q` y `unembed_out` de la MLA absorbida), las normas y los routers. La capa de prediction multi-token (MTP, capa 42) se elimina configurando `num_nextn_predict_layers=0`. La fidelidad se midio en NVIDIA H200 contra el checkpoint BF16 upstream en WikiText-2, chat y texto reservado. No se dispone de detalles sobre el numero de tokens de entrenamiento, composicion del dataset ni si se empleo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento complejo en tareas sanitarias profesionales, conocimiento medico y seguridad clinica.
- Modo de razonamiento (etiquetas think) activado por defecto.
- Tool calling y function calling mediante frameworks de servicio compatibles.
- Deep research, sintesis de evidencia y analisis de documentos largos gracias a la ventana de 256K tokens.
- Flujos asistidos por herramientas, razonamiento multi-paso y colaboracion multi-agente.
- Conserva las capacidades generales del Ling-3.0-flash base, ademas de las sanitarias.
- Capacidades multilingues: no disponible en la informacion proporcionada (no hay lista de idiomas).
- Soporte de vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Revision de literatura medica: el modelo puede procesar articulos y guias clinicas extensas dentro de su ventana de 256K tokens para resumir evidencia y comparar hallazgos, tarea para la que el modelo fue entrenado de forma especifica.
- Investigacion clinica asistida con herramientas: integracion mediante tool calling en pipelines que consultan bases de datos, recuperadores o calculadoras, con razonamiento multi-paso para sintetizar resultados.
- Analisis de historiales y documentos largos: extraccion de informacion estructurada de informes extensos en local, sin envio de datos a terceros, sobre Mac Studio con memoria unificada.
- Generacion de borradores de resumen para profesionales: produccion de sintesis preliminares y respuestas a preguntas medicas que despues revisa un humano cualificado, manteniendo el modelo como apoyo y no como dispositivo medico.
- Despliegue privado en ambito sanitario: al ejecutarse en MLX sobre Apple Silicon con pesos bajo licencia MIT, permite entornos sin GPU dedicada y con control de los datos en local.
- Evaluacion y experimentacion con modelos cuantizados: comparacion de la fidelidad de distintas cuantizaciones (3, 4, 6, 8 bits, NVFP4, GGUF) usando las metricas KL y top-1 publicadas por Xylolabs.
- Investigacion multi-agente: uso como agente especializado en conocimiento sanitario dentro de un sistema coordinado con otros agentes, gracias a tool calling y modo think.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La unica evaluacion publicada corresponde a la fidelidad de la cuantizacion frente al BF16 upstream, medida en NVIDIA H200:

| Build | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Mean KL |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX-8bit | 135,58 GB | 0,0040 | 98,63% | 0,0387 | 96,74% | 0,0028 | 98,21% | 0,0152 |

Estos datos miden degradacion por cuantizacion, no calidad absoluta del modelo. El autor indica que la model card upstream incluye evaluacion en tareas sanitarias profesionales, conocimiento medico y seguridad, pero los valores concretos no aparecen en la informacion proporcionada.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: 135,58 GB (126,27 GiB) de pesos en 8 bits; el autor indica que cabe en un Mac Studio de 192 GB, y recomienda 256 GB o mas para contextos largos.
- Variantes hermanas: MLX 3 bits cabe en 96 GB, MLX 4 bits en 128 GB, MLX 6 bits en 128-192 GB.
- Hardware recomendado: Apple Silicon con memoria unificada (Mac Studio 192 GB o superior). El repo es formato MLX, orientado a chips Apple; no se indican GPU NVIDIA probadas para esta cuantizacion (la fidelidad del 8 bits se midio en NVIDIA H200, pero esa es la evaluacion de calidad, no un soporte de despliegue MLX).
- GPU consumer: no cabe en GPU consumer de 24 GB (RTX 4090) ni en tarjetas de 80 GB; el formato MLX esta pensado para Apple Silicon.
- Opciones de despliegue: `mlx-lm` (libreria indicada en el repo) con `mlx_lm.generate` o servidores compatibles con MLX. Para otras plataformas existen los formatos NVFP4 y GGUF del mismo autor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/Ling-3.0-flash-Sante-MLX-8bit | 124B (base) | 5,1B | 256K | MLX 8 bits (g=64) | MIT | Hugging Face |
| Xylolabs/Ling-3.0-flash-Sante-MLX-4bit | 124B (base) | 5,1B | 256K | MLX 4 bits | MIT | HF, 128 GB |
| Xylolabs/Ling-3.0-flash-Sante-MLX-3bit | 124B (base) | 5,1B | 256K | MLX 3 bits | MIT | HF, 96 GB |
| Xylolabs/Ling-3.0-flash-Sante-GGUF | 124B (base) | 5,1B | 256K | GGUF | MIT | HF |
| inclusionAI/Ling-3.0-flash-Sante (BF16) | 124B | 5,1B | 256K | BF16 | MIT | HF, ModelScope, Vercel AI Gateway |

No se dispone de datos de modelos equivalentes de terceros en la informacion proporcionada; la comparativa se limita a las variantes del mismo linaje.

## Limitaciones y advertencias

- Uso sanitario: el propio autor advierte que es un modelo de investigacion, no un dispositivo medico; sus salidas pueden ser incompletas o incorrectas y no sustituyen el consejo, diagnostico o tratamiento profesional. El uso de alto riesgo exige revision humana cualificada, verificacion independiente y cumplimiento normativo (privacidad, seguridad y regulacion sanitaria).
- Riesgo de alucinacion en dominio clinico y general; sin datos publicados de tasas en la informacion disponible.
- Idiomas soportados no disponibles: no se puede garantizar calidad multilingue.
- Licencia MIT, permisiva para uso comercial y modificacion, heredada del modelo upstream; respetar las atribuciones de NOTICE y LICENSE.
- El coste de memoria (135,6 GB) impide despliegues en GPU consumer; la cuantizacion de 8 bits implica una perdida no nula (KL chat 0,0387).
- La capa MTP 42 se ha omitido, por lo que no se dispone de decodificacion especulativa multi-token nativa en este repo.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso en produccion.
- La cuantizacion solo afecta a los expertos (capas 2-41); el tronco en BF16 sigue dominando parte del uso de memoria.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/Xylolabs/Ling-3.0-flash-Sante-MLX-8bit
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-flash-Sante
- Checkpoint upstream concreto: https://huggingface.co/inclusionAI/Ling-3.0-flash-Sante/tree/f74bd27bd26ffc71a50dd847805f8f7666ff0b43
- Ling-3.0-flash (base general): https://huggingface.co/inclusionAI/Ling-3.0-flash
- Variantes hermanas: https://huggingface.co/Xylolabs/Ling-3.0-flash-Sante-NVFP4, https://huggingface.co/Xylolabs/Ling-3.0-flash-Sante-GGUF, https://huggingface.co/Xylolabs/Ling-3.0-flash-Sante-MLX-3bit, https://huggingface.co/Xylolabs/Ling-3.0-flash-Sante-MLX-4bit, https://huggingface.co/Xylolabs/Ling-3.0-flash-Sante-MLX-6bit
- ModelScope: https://www.modelscope.cn/models/inclusionAI/Ling-3.0-flash-Sante
- Vercel AI Gateway: https://vercel.com/ai-gateway/models/ling-3.0-flash-sante
- Repo de herramienta del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Ficheros de benchmarks del repo: BENCHMARKS.md, accuracy-by-size.csv y MANIFEST en la raiz del repo en Hugging Face.
