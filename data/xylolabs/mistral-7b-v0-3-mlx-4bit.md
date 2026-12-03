# Xylolabs/Mistral-7B-v0.3-MLX-4bit

## Resumen

Mistral-7B-v0.3-MLX-4bit es una cuantización de precisión mixta del modelo base mistralai/Mistral-7B-v0.3, publicada por Xylolabs y orientada a la librería MLX de Apple para ejecución en silicio de la serie M. El modelo conserva la arquitectura transformer decoder-only del Mistral original (7.248.023.552 parámetros) y reduce el peso del repositorio a 4,2 GB mediante cuantización afín de 4 y 6 bits, lo que permite ejecutar un modelo de 7B en equipos con memoria unificada modesta.

La propuesta de valor no es el modelo en sí, sino el esquema de cuantización: aplica 6 bits a `v_proj` y `down_proj` en el primer y último octavo de las capas, y 4 bits al resto, con escalas y normas en bfloat16, optimizado mediante OBS de Hessiano completo en dos pasadas y reajuste de escalas y sesgos. El autor reporta una divergencia KL frente a BF16 de 0,017051 en WikiText-2 con un 93,00% de acuerdo top-1, lo que sitúa la pérdida de calidad en un rango bajo para una compresión de aproximadamente 4 bits.

Es relevante para desarrolladores que quieran desplegar Mistral-7B v0.3 de forma local en macOS con Apple Silicon sin renunciar a la licencia Apache-2.0 del original, y que necesiten un equilibrio medido entre tamaño en disco, fidelidad respecto a BF16 y facilidad de integración con `mlx-lm`. El contexto, los idiomas y los datos de entrenamiento heredan las características del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Mistral-7B-v0.3) |
| Parametros totales | 7.248.023.552 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | Afin de 4 bits (grupo 64) en la mayoria de capas; afin de 6 bits (grupo 64) en `v_proj` y `down_proj` del primer y ultimo octavo de capas; escalas y normas en bfloat16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (misma que mistralai/Mistral-7B-v0.3) |
| Formato de pesos | Safetensors para MLX (libreria `mlx`) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del checkpoint mistralai/Mistral-7B-v0.3, por lo que la arquitectura subyacente es la del transformer decoder-only de Mistral 7B, con atención de ventana deslizante y las innovaciones propias del modelo original. No se ha reentrenado ni ajustado el modelo: los pesos se derivan directamente del checkpoint BF16 mediante un proceso de cuantizacion.

El proceso de cuantizacion combina precisión mixta (4 bits en la mayor parte de la red, 6 bits en `v_proj` y `down_proj` de las capas extremas) con optimizacion OBS de Hessiano completo en dos pasadas y un reajuste posterior de escalas y sesgos. Las escalas y las normas se mantienen en bfloat16. El autor documenta el esquema como `e46` (mixed-precision 4-bit/6-bit affine) y publica curvas de divergencia KL y acuerdo top-1 frente a BF16 para justificar la eleccion de precision. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni fases de RLHF o DPO, ya que estos datos pertenecen al modelo base y no se detallan en la model card de la cuantizacion.

## Capacidades

- Generacion de texto autoregresiva, heredada del modelo base Mistral-7B-v0.3.
- Razonamiento y respuesta a instrucciones en la medida en que lo soporte el checkpoint base.
- Generacion de codigo y matematicas, sujeto a las capacidades del modelo original.
- Soporte de tool calling y function calling: no documentado en la model card de la cuantizacion.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no documentadas.
- Ejecucion nativa en Apple Silicon mediante MLX y `mlx-lm`.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el modelo se ejecuta con `mlx-lm` sobre memoria unificada, lo que permite generar texto en un portatil o Mac mini sin GPU dedicada y con un peso en disco de 4,2 GB.
- Prototipado rapido de aplicaciones de generacion de texto: al estar empaquetado para MLX y con un comando de una linea (`mlx_lm.generate`), sirve para validar prompts y flujos antes de pasar a un despliegue en servidor.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye metricas de KL y top-1 frente a BF16, por lo que es util como referencia para comparar esquemas de compresion en modelos de 7B.
- Asistentes de escritorio o herramientas CLI en macOS: el tamaño reducido y la integracion con MLX facilitan embeber el modelo en utilidades locales de resumen, reescritura o generacion de borradores.
- Fines educativos y de investigacion: permite estudiar el efecto de la precision mixta 4/6 bits sobre la fidelidad de un transformer de 7B sin necesidad de infraestructura de GPU.
- Desarrollo offline y entornos con requisitos de privacidad: al ejecutarse localmente, los datos no salen del equipo, lo que encaja en flujos donde no se permite enviar texto a APIs externas.
- Base para ajuste fino ligero en MLX: al mantener la licencia Apache-2.0 y el formato safetensors, puede servir como punto de partida para experimentos de adaptacion en Apple Silicon (siempre que el pipeline de MLX lo soporte).

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion frente a BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K). Se reproducen a continuacion los datos disponibles:

| Quant | Tamano | WikiText-2 KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|
| MLX 8-bit | 7,70 GB | 0,000401 | 98,68% | 0,000544 | 98,59% |
| MLX 4-bit | 4,20 GB | 0,017051 | 93,00% | 0,016665 | 92,97% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 4,2 GB de pesos en disco; en ejecucion, la memoria unificada necesaria es del orden de 5-6 GB contando overhead de MLX y cache KV.
- GPU recomendadas: no aplica GPU dedicada; el modelo esta pensado para Apple Silicon (series M1, M2, M3, M4 y posteriores) con memoria unificada suficiente.
- Cabe en GPU consumer: si el entorno es Apple Silicon, si; en GPU NVIDIA no es el formato objetivo (los pesos son MLX, no GGUF ni safetensors estandar para CUDA).
- Opciones de despliegue: `mlx-lm` (libreria oficial), con el comando `mlx_lm.generate`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/Mistral-7B-v0.3-MLX-4bit | 7,25B | No disponible | 4/6 bits MLX | 4,20 GB | Apache-2.0 | Hugging Face (49 descargas) |
| Xylolabs/Mistral-7B-v0.3-MLX-8bit | 7,25B | No disponible | 8 bits MLX | 7,70 GB | Apache-2.0 | Hugging Face |
| mistralai/Mistral-7B-v0.3 (BF16) | 7,25B | No disponible | BF16 | ~14,5 GB (estimado) | Apache-2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo autor y al checkpoint base, ya que la informacion proporcionada no incluye otros modelos comparables de la misma categoria en formato MLX. El 4-bit ofrece una reduccion de tamano de aproximadamente el 45% frente al 8-bit a costa de un aumento de la KL de 0,000401 a 0,017051 y una caida del acuerdo top-1 de 98,68% a 93,00%.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de fidelidad respecto a BF16: KL de 0,017051 y 93,00% de acuerdo top-1 en WikiText-2, lo que puede traducirse en degradacion en tareas sensibles a matices.
- Los sesgos conocidos del modelo base no se documentan en la model card de la cuantizacion; deben consultarse en la ficha de mistralai/Mistral-7B-v0.3.
- Riesgo de alucinacion inherente al modelo base; la cuantizacion puede amplificarlo en contextos largos o dominios especializados.
- Idioma y contexto: no se especifican en la informacion disponible; se heredan del modelo base y deben verificarse antes de usarlo en produccion multilingue.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda revisar el archivo `NOTICE` del repositorio por si el autor anade condiciones adicionales.
- El formato es exclusivo de MLX: no es directamente portable a CUDA, vLLM o llama.cpp sin conversion previa.
- Solo 49 descargas y 0 likes en el momento de la consulta: ecosistema pequeno, menor probabilidad de soporte comunitario y de validacion independiente.
- No hay garantia de soporte a tool calling, agentes o modos especiales, al no estar documentados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-MLX-4bit
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.3
- Variante 8-bit del mismo autor: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-MLX-8bit
- Libreria MLX: https://github.com/ml-explore/mlx
- CSV de precision por tamano: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-MLX-4bit/blob/main/accuracy-by-size.csv
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
