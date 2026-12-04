# Xylolabs/Qwen3-1.7B-MLX-4bit

## Resumen

Qwen3-1.7B-MLX-4bit es una cuantizacion en 4 bits del modelo Qwen3-1.7B de Alibaba Qwen, realizada por Xylolabs para su ejecucion en Apple Silicon mediante la libreria MLX. El modelo base es un transformer decoder-only denso de 1.720.574.976 parametros (aproximadamente 1,7 mil millones), orientado a generacion de texto y conversacion, con una ventana de contexto de 32K tokens segun los datos de hardware de la model card.

La relevancia de esta variante concreta reside en su estrategia de cuantizacion: no es una cuantizacion uniforme en 4 bits, sino una mezcla de precisiones (4, 6 y 8 bits) con calibracion basada en la matriz Hessiana (OBS), manteniendo normas, escalas y sesgos en BF16. El resultado es un artefacto de 0,99 GB que, segun el autor, conserva un 86,99 % de acuerdo top-1 con la referencia BF16 en WikiText-2, un compromiso razonable para desplegar el modelo en equipos de consumo con memoria unificada.

El repositorio tiene un uso muy limitado (15 descargas, 0 likes) y fue publicado el 3 de diciembre de 2026. Se distribuye bajo licencia Apache 2.0, heredada del modelo base, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen3) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32K tokens (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | MLX 4-bit mixta (4/6/8 bits, affine g=64, normas/escalas/sesgos en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen3-1.7B es un transformer decoder-only denso de la familia Qwen3. La model card de esta cuantizacion no aporta detalles sobre la composicion del dataset de entrenamiento, el numero de tokens ni las fases de alineacion (RLHF/DPO) del modelo original; esa informacion corresponderia a la model card de Qwen/Qwen3-1.7B, no incluida en la informacion proporcionada.

La innovacion tecnica de esta variante esta en el proceso de cuantizacion. Se aplica una cuantizacion afin de grupo con tamano de grupo 64, pero con precisiones mixtas: determinadas capas o tensores se mantienen en 6 u 8 bits mientras el resto baja a 4 bits, seleccionados mediante calibracion OBS (Optimal Brain Surgeon) basada en la matriz Hessiana. Las normas, escalas y sesgos se conservan en BF16 para preservar la estabilidad numerica. El autor reporta la divergencia KL media y el acuerdo top-1 frente a la referencia BF16 tanto en WikiText-2 como en prosa reservada, lo que permite evaluar la perdida de fidelidad de forma cuantitativa.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline declarado (text-generation, conversational).
- Razonamiento y generacion de codigo heredados del modelo base Qwen3-1.7B (no verificado en la informacion disponible para esta cuantizacion).
- Soporte de etiquetas think: la familia Qwen3 incorpora modo de razonamiento explicito; la model card de esta variante no lo detalla, por lo que debe confirmarse contra el modelo base.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Vision o audio: no soportado (modelo exclusivamente de texto).

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede ejecutarse en un MacBook Air o Mac mini con 16 GB de memoria unificada y gestionar conversaciones multi-turno con hasta 32K tokens de contexto, sin conexion a internet ni coste de API.
- Prototipado rapido de aplicaciones LLM en Apple Silicon: gracias a su tamano de 0,99 GB y a la integracion con `mlx_lm`, permite iterar sobre prompts y flujos conversacionales en un portatil antes de escalar a modelos mayores.
- Generacion de texto en herramientas de escritorio: integrable en aplicaciones macOS nativas mediante MLX para resumen, redaccion o reescritura de documentos, con latencia baja al residir el modelo en memoria unificada.
- Filtrado y clasificacion de texto en local: su ventana de 32K permite procesar documentos largos completos para tareas de extraccion o etiquetado sin enviar datos a terceros.
- Educacion y experimentacion: adecuado para cursos y talleres sobre cuantizacion, dado que el repositorio incluye metricas de divergencia KL y acuerdo top-1 que permiten estudiar el impacto de la cuantizacion mixta.
- Evaluacion comparativa de tecnicas de cuantizacion: el par 4-bit/8-bit publicado por el mismo autor facilita comparar fidelidad frente a tamano en un mismo modelo base.
- Procesamiento por lotes en Mac Studio: con 64 GB o mas de memoria unificada se pueden mantener varias instancias o procesos concurrentes del modelo para tareas de generacion masiva offline.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). Si publica metricas de fidelidad de cuantizacion frente a la referencia BF16:

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out |
|---|---:|---:|---:|---:|---:|
| MLX 8-bit (affine g=64, BF16) | 1,83 GB | 0,003355 | 97,28 % | 0,003280 | 97,24 % |
| MLX 4-bit OBS (mixta 4/6/8, g=64, BF16) | 0,99 GB | 0,089789 | 86,99 % | 0,085542 | 86,84 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el artefacto ocupa 0,99 GB en disco; en ejecucion, con contexto de 32K, la memoria necesaria es mayor por la cache KV, pero la model card confirma que cabe en equipos de 16 GB de memoria unificada.
- GPU recomendadas: exclusivamente Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra), ya que MLX solo funciona en chips de Apple. No es compatible con CUDA ni ROCm.
- Cabe en equipos de consumo: si, en cualquier Mac con 16 GB o mas de memoria unificada (MacBook Air, Mac mini, MacBook Pro, Mac Studio).
- Opciones de despliegue: `mlx_lm.generate` (CLI oficial), `mlx_lm` como libreria Python, `mlx-lm` server para API compatible con OpenAI, y herramientas de la comunidad basadas en MLX. No es compatible con vLLM, llama.cpp, Ollama ni TGI en su forma actual.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Tamano | Licencia | Plataforma |
|---|---|---:|---|---:|---|---|
| Xylolabs/Qwen3-1.7B-MLX-4bit | 1,72 B | 32K | 4-bit mixta OBS (MLX) | 0,99 GB | Apache 2.0 | Apple Silicon (MLX) |
| Xylolabs/Qwen3-1.7B-MLX-8bit | 1,72 B | 32K | 8-bit affine (MLX) | 1,83 GB | Apache 2.0 | Apple Silicon (MLX) |
| Qwen/Qwen3-1.7B (BF16) | 1,72 B | 32K (segun Qwen3) | BF16 | ~3,4 GB | Apache 2.0 | Multiplataforma |
| Qwen3-1.7B en GGUF (llama.cpp) | 1,72 B | 32K | 4-bit Q4_K_M | ~1,1 GB | Apache 2.0 | CPU/GPU multiplataforma |

La ventaja de esta variante frente a un GGUF 4-bit equivalente es su integracion nativa con MLX y la calibracion OBS, que el autor reporta con un acuerdo top-1 del 86,99 %; la desventaja es que queda restringida al ecosistema Apple.

## Limitaciones y advertencias

- Perdida de fidelidad por cuantizacion: el acuerdo top-1 del 86,99 % frente a BF16 implica que aproximadamente 13 de cada 100 tokens predichos difieren del modelo de referencia, lo que puede degradar tareas sensibles a la precision (codigo, matematicas).
- Sesgos: no documentados en la model card; hereda los sesgos del modelo base Qwen3-1.7B, no evaluados en esta informacion.
- Riesgo de alucinacion: presente como en cualquier LLM de este tamano; la cuantizacion puede incrementarlo ligeramente.
- Limitacion de plataforma: solo funciona en Apple Silicon mediante MLX; no es portable a CUDA, ROCm ni CPU generica.
- Idiomas: no se especifican los idiomas soportados en esta cuantizacion; debe consultarse la model card del modelo base.
- Contexto: los 32K tokens indicados en la tabla de hardware deben validarse con el modelo base, ya que la model card no detalla la configuracion de RoPE ni el metodo de extension de contexto.
- Madurez: repositorio con 15 descargas y 0 likes, publicado recientemente; no hay evidencia de uso en produccion ni validacion independiente de las metricas reportadas.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar los terminos del modelo base Qwen3-1.7B, que pueden incluir condiciones adicionales de atribucion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-1.7B-MLX-4bit
- Variante 8-bit del mismo autor: https://huggingface.co/Xylolabs/Qwen3-1.7B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio de la herramienta de cuantizacion del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Libreria MLX: https://github.com/ml-explore/mlx
- Libreria MLX-LM: https://github.com/ml-explore/mlx-examples/tree/main/llms
