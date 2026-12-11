# Xylolabs/gemma-4-12B-it-MLX-3bit

## Resumen

Gemma 4 12B it MLX 3bit es una cuantizacion de 3 bits del modelo google/gemma-4-12B-it, realizada por Xylolabs mediante una tecnica propia de cuantizacion denominada Full-Hessian Block-OBS combinada con GPTQ intra-bloque. El modelo base es un transformer denso multimodal de Google DeepMind, con 11.907.350.320 parametros (aproximadamente 12B), que forma parte de la familia Gemma 4 y procesa entradas de texto, imagen, video y audio sin encoders separados, generando salida de texto.

La relevancia de esta version concreta radica en el ahorro de memoria: el repositorio ocupa 5,1 GB frente a los 12,652 GB de la variante de 8 bits del mismo autor, lo que permite ejecutar un modelo de 12B en equipos con memoria unificada limitada, tipicamente Macs con Apple Silicon, ya que la libreria es MLX. El modelo base mantiene una ventana de contexto de hasta 256K tokens y soporte de mas de 140 idiomas, ademas de modos de razonamiento configurables.

La contrapartida es una perdida de fidelidad notable frente al modelo de referencia en BF16: la divergencia KL en WikiText-2 sube a 2,345752 y la coincidencia top-1 baja al 46,72%, muy lejos del 84,32% de la version de 8 bits. Por tanto, esta cuantizacion esta pensada para escenarios con restricciones severas de memoria y no como sustituto general del modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (Gemma 4), encoder-free para audio, imagen y video |
| Parametros totales | 11.907.350.320 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | hasta 256K tokens (modelo base) |
| Tipos de cuantizacion | 3 bits afines con group_size variable; embeddings y lm_head atados en 4 bits (group_size=64); proyecciones de atencion en 3 bits (group_size=64); proyecciones MLP en 3 bits (group_size=128); RMSNorm y layer_scalar en BF16 |
| Idiomas soportados | mas de 140 idiomas (modelo base); no se detalla lista concreta |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Gemma 4, disenado con multimodalidad nativa sin encoders externos: procesa texto, imagen con soporte de relacion de aspecto y resolucion variables, video y audio, y genera texto. Incluye modos de razonamiento configurables (thinking modes) y esta optimizado para ejecucion local en dispositivos de consumo. La familia Gemma 4 combina variantes densas y MoE en cinco tamanos (E2B, E4B, 12B, 26B A4B y 31B); esta ficha corresponde a la variante densa de 12B en su version instruction-tuned.

Sobre el entrenamiento del modelo base no se proporcionan en la informacion disponible detalles sobre numero de tokens, composicion del dataset ni si se aplicaron RLHF o DPO. La innovacion tecnica de esta version concreta es el proceso de cuantizacion de Xylolabs: una reconstruccion en dos pasadas con Full-Hessian y OBS por bloques, combinada con GPTQ intra-bloque, que asigna precision diferenciada por grupo de capas (4 bits en embeddings, 3 bits en atencion y MLP) y mantiene las normalizaciones en BF16. Las metricas de fidelidad se midieron nativamente en mlx-lm contra la referencia exacta en BF16, con un control de auto-KL de 0,000000 y bos=2.

## Capacidades

- Generacion de texto conversacional y de proposito general, con modos de razonamiento configurables (thinking modes) heredados del modelo base.
- Comprension de imagen con soporte de relacion de aspecto y resolucion variables.
- Comprension de audio nativa, sin encoder separado, en la variante 12B del modelo base.
- Comprension de video, segun las capacidades multimodales declaradas para la familia Gemma 4.
- Razonamiento y resolucion de problemas, con el modelo base disenado explicitamente como razonador.
- Generacion de codigo, segun la orientacion de la familia Gemma 4 a tareas de codigo y razonamiento.
- Soporte multilingue de mas de 140 idiomas en el modelo base.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en Mac con Apple Silicon: la cuantizacion de 3 bits reduce el peso a 5,1 GB, lo que permite mantener el modelo en memoria unificada de 16 GB junto con el contexto y ejecutarlo con mlx_lm para conversaciones multi-turno sin conexion.
- Prototipado rapido de aplicaciones multimodales en portatil: al heredar la entrada de imagen y audio del modelo base, sirve para validar flujos de descripcion de imagenes o transcripcion razonada en un equipo de desarrollo antes de migrar a la version de 8 bits o al modelo completo.
- Procesamiento de documentos largos con contexto extendido: la ventana de hasta 256K tokens del modelo base permite resumir o extraer informacion de documentos extensos, aunque con la fidelidad reducida propia de los 3 bits.
- Generacion de texto en entornos con memoria muy limitada: escenarios de demo, notebooks o dispositivos con poca VRAM donde un modelo de 12B en BF16 no cabria, aceptando la perdida de calidad medida en los benchmarks del autor.
- Filtrado y clasificacion de contenido multilingue: el soporte de mas de 140 idiomas del modelo base lo hace util para tareas de etiquetado o moderacion en varios idiomas, con la advertencia de que la cuantizacion agresiva puede degradar idiomas de bajos recursos.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio publica metricas KL y top-1 junto con las variantes de 4, 6 y 8 bits del mismo autor, lo que lo convierte en un caso de estudio para medir el impacto de la cuantizacion en mlx-lm.

## Benchmarks y rendimiento

Metricas de fidelidad publicadas por el autor, medidas en mlx-lm contra la referencia BF16 sobre WikiText-2 sin plantilla (80x512), chat en texto plano (38x512) y prosa reservada (40x512):

| Cuantizacion | Tamano (GB) | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 5,071 | 2,345752 | 46,72% | 1,708824 | 60,41% | 2,014449 | 53,67% | 7/7 |
| Xylolabs MLX 4-bit | 6,896 | 1,145092 | 62,83% | 0,688582 | 76,06% | 0,724360 | 72,08% | 6/7 |
| Xylolabs MLX 6-bit | 9,676 | 0,389066 | 81,03% | 0,194013 | 89,11% | 0,302420 | 85,05% | no disponible |
| Xylolabs MLX 8-bit | 12,652 | 0,291552 | 84,32% | 0,179488 | 89,66% | 0,186692 | 88,50% | no disponible |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: unos 5,1 GB solo para los pesos; con contexto y estados intermedios conviene reservar 7-9 GB en funcion de la longitud de contexto.
- GPU recomendadas: el formato MLX esta orientado a Apple Silicon (series M1, M2, M3 y M4 con memoria unificada de 16 GB o mas). No es un formato pensado para CUDA.
- Cabe en GPU de consumo: si, en Macs con memoria unificada de 16 GB o superior; en GPUs NVIDIA no es directamente utilizable sin conversion a otro formato.
- Opciones de despliegue: mlx_lm (comando `mlx_lm.generate`). No se indica soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Notas |
|---|---|---:|---:|---|---|
| Xylolabs gemma-4-12B-it-MLX-3bit | 11,9B | 256K (base) | 5,071 GB | apache-2.0 | KL WikiText-2 2,345752; top-1 46,72% |
| Xylolabs gemma-4-12B-it-MLX-4bit | 11,9B | 256K (base) | 6,896 GB | apache-2.0 | KL WikiText-2 1,145092; top-1 62,83% |
| Xylolabs gemma-4-12B-it-MLX-8bit | 11,9B | 256K (base) | 12,652 GB | apache-2.0 | KL WikiText-2 0,291552; top-1 84,32% |
| google/gemma-4-12B-it (BF16) | 11,9B | 256K | no disponible | apache-2.0 | Referencia de fidelidad |

## Limitaciones y advertencias

- Perdida de fidelidad acusada: la divergencia KL en WikiText-2 es de 2,345752 y la coincidencia top-1 cae al 46,72%, frente al 84,32% de la variante de 8 bits. El propio autor advierte que, en texto sin plantilla de chat, el modelo instruction-tuned da una KL alta en todos los anchos de bits.
- El uso previsto es con plantilla de chat: fuera de ella el comportamiento degrada de forma notable.
- Riesgo de alucinacion incrementado por la cuantizacion agresiva, especialmente en tareas de conocimiento factual y en idiomas distintos del ingles.
- Sesgos conocidos del modelo base: no se detallan en la informacion proporcionada; deben asumirse los habituales de los modelos entrenados con datos web a gran escala.
- Licencia apache-2.0 segun la model card, lo que permite uso comercial, pero conviene verificar los terminos del modelo base google/gemma-4-12B-it antes de desplegar en produccion.
- Dependencia del ecosistema MLX: no hay pesos GGUF ni safetensors estandar para otras plataformas, lo que limita el despliegue fuera de Apple Silicon.
- Sin datos publicados de benchmarks de tareas ni de latencia, por lo que la evaluacion en produccion requiere pruebas propias.
- Repositorio con cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso en comunidad ni validacion externa de las metricas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-it-MLX-3bit
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Variante 4 bits: https://huggingface.co/Xylolabs/gemma-4-12B-it-MLX-4bit
- Variante 6 bits: https://huggingface.co/Xylolabs/gemma-4-12B-it-MLX-6bit
- Variante 8 bits: https://huggingface.co/Xylolabs/gemma-4-12B-it-MLX-8bit
- Benchmarks completos: https://huggingface.co/Xylolabs/gemma-4-12B-it-MLX-3bit/blob/main/BENCHMARKS.md
- Repositorio de la tecnica de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento de Gemma 4 12B: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- Documentacion de Gemma: https://ai.google.dev/gemma/docs/core
- Informe tecnico: https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
