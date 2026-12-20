# Xylolabs/LemonDecider-4B-preview-MLX-6bit

## Resumen

LemonDecider-4B-preview-MLX-6bit es una cuantizacion en 6 bits (formato MLX, `group_size=64`, cuantizacion afín) del modelo `inclusionAI/LemonDecider-4B-preview`, publicada por Xylolabs. No es un modelo generativo de texto al uso: es un clasificador de decisiones que, dado un estado textual o JSON, devuelve probabilidades calibradas sobre opciones, una probabilidad afirmativa/negativa (`noul`) o una puntuacion ordinal, todo en un unico forward pass y sin generar texto.

El modelo base parte de un backbone Qwen3.5-4B hibrido (atencion lineal combinada con atencion completa periodica) al que se anade una cabeza de lectura lineal sobre el estado oculto final, con capacidad para hasta 255 opciones por pregunta y hasta 256 preguntas por peticion. La ventana de contexto declarada es de 262.144 tokens por pregunta, incluyendo la plantilla, y el modelo no trunca entradas: si se supera el limite, lanza un error.

La relevancia de esta ficha concreta es que ofrece una version ejecutable en Apple Silicon con un runtime MLX autonomo (`lemondecider_mlx.py`, sin PyTorch) que ocupa 3,42 GB en disco y mantiene un 100% de acuerdo top-1 frente al modelo original en BF16 sobre el conjunto de evaluacion publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone Qwen3.5-4B hibrido (atencion lineal + atencion completa periodica) con cabeza de decision lineal sobre el estado oculto final |
| Parametros totales | 4B (segun el nombre del modelo base; el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens por pregunta (plantilla incluida) |
| Tipos de cuantizacion | MLX 6-bit, `group_size=64`, cuantizacion afín (6,51 bpw efectivos) |
| Idiomas soportados | no disponible en la model card; la evaluacion cubre EN, ZH y KO |
| Licencia | Apache 2.0 (pesos del backbone); protocolo de decision MIT |
| Formato de pesos | safetensors (MLX), 3,42 GB |

## Arquitectura y entrenamiento

El modelo es un clasificador de decisiones construido sobre un backbone Qwen3.5-4B hibrido que alterna capas de atencion lineal con capas de atencion completa periodica. Sobre el estado oculto del ultimo token no relleno se aplica una cabeza de lectura lineal que produce distribuciones sobre hasta 255 opciones nombradas. La atencion en las capas de atencion completa es no causal (full attention con SDPA), lo que permite que cada pregunta vea el estado completo de la peticion.

Cada pregunta se renderiza con el protocolo incluido y se responde de forma independiente. El modelo soporta tres tipos de pregunta: `choice` (probabilidades por opcion, con `choice` seleccionado y `confidence` en [0, 1]), `noul` (probabilidad de respuesta afirmativa) y `score` (nivel esperado ordinal y su distribucion, no necesariamente entero). La precision original es BF16 con post-procesado de probabilidades en FP32; esta version concreta aplica cuantizacion MLX de 6 bits. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se uso RLHF o DPO.

## Capacidades

- Clasificacion de decisiones sobre texto o estado JSON estructurado, en un unico forward pass.
- Preguntas de tipo `choice` con hasta 255 opciones nombradas y probabilidades calibradas.
- Preguntas de tipo `noul` (si/no) con probabilidad afirmativa.
- Preguntas de tipo `score` con criterios ordinales de 2 a 255 niveles y nivel esperado.
- Hasta 256 preguntas nombradas por peticion, cada una con visibilidad del estado completo.
- Contexto de hasta 262.144 tokens por pregunta, sin truncado silencioso.
- Entrada multimodal limitada a texto y JSON estructurado; no soporta imagenes ni video.
- No es un modelo conversacional: no genera texto de respuesta ni mantiene bucles de chat.
- No se documenta soporte de tool calling, agentes ni modo thinking.

## Casos de uso

- Clasificacion de intenciones en atencion al cliente: con el estado de la conversacion como `state` y una pregunta `choice` con las intenciones posibles, el modelo devuelve la intencion mas probable con su confianza, sin necesidad de generar texto.
- Enrutamiento de tickets: preguntas `choice` sobre categoria y `score` sobre urgencia permiten asignar cada ticket a un equipo y prioridad en una sola pasada.
- Moderacion de contenido: pregunta `noul` sobre si el texto infringe una politica, con probabilidad calibrada para fijar umbrales de revision humana.
- Extraccion de senales en pipelines de datos: preguntas `noul` y `score` sobre documentos JSON para poblar campos derivados (por ejemplo, si un contrato contiene clausula de penalizacion o su nivel de riesgo).
- Evaluacion de calidad de respuestas: preguntas `score` ordinales sobre criterios como relevancia o toxicidad, aprovechando la distribucion completa del nivel esperado.
- Analisis de estados largos: con 262.144 tokens de contexto por pregunta, el modelo puede clasificar documentos extensos (informes, expedientes, hilos largos) sin trocear el contenido.
- Clasificacion multilingue: la evaluacion publicada cubre EN, ZH y KO, lo que lo hace adecuado para pipelines con contenido en esos idiomas.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de la cuantizacion frente al modelo original en BF16, sobre 75 peticiones de decision reservadas en EN/ZH/KO mas `example.json`:

| Cuantizacion | Tamano | Decision KL | Acuerdo top-1 | PCC de logits validos | Ejemplo |
|---|---:|---:|---:|---:|---:|
| MLX 8-bit | 4,47 GB | 0,000076 | 100,00% (75/75) | 0,999978 | 3/3 |
| MLX 6-bit | 3,42 GB | 0,000278 | 100,00% (75/75) | 0,999905 | 3/3 |
| MLX 4-bit | 2,53 GB | 0,005883 | 100,00% (75/75) | 0,997696 | 3/3 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las metricas anteriores miden la degradacion por cuantizacion, no la calidad absoluta del modelo.

## Requisitos de hardware

- VRAM/disco para inferencia: 3,42 GB de pesos en MLX 6-bit; el runtime recomienda Apple Silicon con 16 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (M-series) con al menos 16 GB de memoria unificada; el modelo base original admite `--device cuda:0` en PyTorch, pero esta build MLX esta pensada para Apple Silicon.
- Cabe en GPU de consumo: si, en equipos Apple Silicon de 16 GB o mas.
- Opciones de despliegue: runtime MLX autonomo incluido (`lemondecider_mlx.py`, requiere `mlx>=0.24`, `numpy`, `tokenizers`, `jinja2`); para el modelo base, `modeling_lemondecider.LemonDeciderForDecisionClassification` con `trust_remote_code=True`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| LemonDecider-4B-preview-MLX-6bit | 4B | 262.144 tokens | MLX safetensors (6-bit) | Apache 2.0 + MIT | Clasificador de decisiones, runtime MLX sin PyTorch |
| LemonDecider-4B-preview (base) | 4B | 262.144 tokens | safetensors BF16 | Apache 2.0 + MIT | Version original en PyTorch, `trust_remote_code` |
| LemonDecider-4B-preview-MLX-8bit | 4B | 262.144 tokens | MLX safetensors (8-bit) | Apache 2.0 + MIT | 4,47 GB, menor divergencia KL (0,000076) |
| LemonDecider-4B-preview-MLX-4bit | 4B | 262.144 tokens | MLX safetensors (4-bit) | Apache 2.0 + MIT | 2,53 GB, mayor divergencia KL (0,005883) |

No se dispone de comparativas con clasificadores de decision de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre, no mantiene conversaciones y no debe usarse como chatbot.
- Solo admite texto y JSON estructurado; no procesa imagenes ni video.
- Si una peticion supera el limite de contexto, el modelo lanza un error en lugar de truncar, lo que exige gestionar el particionado en el pipeline.
- La evaluacion publicada se limita a 75 peticiones en EN/ZH/KO; no hay datos de rendimiento en otros idiomas ni de sesgos conocidos.
- No se documenta el proceso de entrenamiento (datos, RLHF/DPO), por lo que no se puede evaluar el origen de posibles sesgos.
- La licencia Apache 2.0 permite uso comercial de los pesos del backbone, pero el protocolo de decision tiene licencia MIT independiente; conviene revisar `NOTICE` del modelo base.
- El recuento de parametros del repo no esta verificado y no debe inferirse el tamano de los pesos a partir de el.
- Esta build esta orientada a Apple Silicon con MLX; su uso en CUDA requiere volver al modelo base en PyTorch.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/LemonDecider-4B-preview-MLX-6bit
- Modelo base: https://huggingface.co/inclusionAI/LemonDecider-4B-preview
- Build 8-bit: https://huggingface.co/Xylolabs/LemonDecider-4B-preview-MLX-8bit
- Build 4-bit: https://huggingface.co/Xylolabs/LemonDecider-4B-preview-MLX-4bit
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/lemondecider-4b-preview-mlx-6bit/
- ml-explore/mlx: https://github.com/ml-explore/mlx
