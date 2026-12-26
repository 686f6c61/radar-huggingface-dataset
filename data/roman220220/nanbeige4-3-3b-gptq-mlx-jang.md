# roman220220/Nanbeige4.3-3B-gptq-mlx-jang

## Resumen

Nanbeige4.3-3B-gptq-mlx-jang es una conversión cuantizada en formato MLX, mediante GPTQ y el pipeline quant-ternary, del modelo Nanbeige4.3-3B publicado por Nanbeige. Se trata de un modelo de texto de 3.000 millones de parámetros con arquitectura de transformer con bucle (looped transformer): ejecuta sus 22 capas dos veces por token, lo que le confiere mayor profundidad computacional sin aumentar el número de parámetros. Está orientado a tareas agénticas, uso de herramientas y razonamiento opcional con etiquetas think.

La conversión la firma roman220220 (IPSupport LLC) y reduce los pesos BF16 originales de 8,3 GB a un repositorio de 3,9 GB con cuantización mixta: 8 bits en atención, 6 bits en el MLP y grupo de cuantización de 64. Soporta inglés y chino de forma oficial, aunque la calibración incluyó también ruso, japonés y cinco idiomas europeos. Su licencia es Apache 2.0, la misma del modelo base, lo que abre el uso comercial sin restricciones adicionales.

La relevancia de esta ficha radica en que permite ejecutar un modelo agéntico de 3B en Apple Silicon mediante mlx-lm con una degradación muy contenida respecto al BF16 (KL de 0,024 en wikitext, 0,013 en código y 0,015 en seis idiomas), y con soporte nativo de tool calling en la versión 0.32.2 de mlx-lm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (22 capas ejecutadas dos veces por token) |
| Parametros totales | 3B (según el nombre del modelo; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el autor menciona validación con 4096 tokens en fp32) |
| Tipos de cuantizacion | GPTQ mixta: 8 bits en atención, 6 bits en MLP, grupo de 64; embeddings y matriz de salida a 8 bits con redondeo simple; escalas y sesgos en BF16 |
| Idiomas soportados | Inglés (en) y chino (zh) oficialmente; calibración con ruso, japonés y cinco idiomas europeos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX, librería mlx) |

## Arquitectura y entrenamiento

El modelo base es un transformer con bucle: sus 22 capas se aplican dos veces por token, una técnica que incrementa la profundidad efectiva del cómputo manteniendo el presupuesto de parámetros en 3B. La model card no detalla la composición del dataset de preentrenamiento, el número de tokens vistos, ni si hubo RLHF o DPO; solo se indica que el modelo tiene razonamiento opcional con etiquetas think y capacidad de tool calling.

La fase de cuantización sí está descrita con precisión. Se aplicó GPTQ con 8 bits para atención y 6 bits para el MLP, grupo de 64, embeddings y matriz de salida a 8 bits con redondeo simple, y escalas y sesgos redondeados a BF16 antes de elegir los códigos para que GPTQ corrija también ese error. La calibración usó 384 muestras de 512 tokens: un 25 % de wikitext-2, un 25 % de código Python y un 50 % de prompts y respuestas humanas de Aya en inglés, ruso, chino, japonés y cinco idiomas europeos, en el formato de chat del modelo. El pipeline empleado es quant-ternary. El autor advierte que un redondeo simple a 6 bits en atención y 4 en MLP es mucho peor en este modelo (KL de 0,25 / 0,14 / 0,52). Como validación previa, mlx-lm se comparó contra el código de Transformers sobre los pesos BF16 con 4096 tokens en fp32, obteniendo un KL de 3e-5.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento opcional con etiquetas think, desactivable mediante `chat_template_kwargs` con `enable_thinking: false`.
- Tool calling y function calling nativo, verificado con mlx-lm 0.32.2.
- Razonamiento multi-paso orientado a agentes.
- Generación de código, aritmética, SQL y JSON (comprobado en 18 prompts de prueba).
- Resumen de documentos y extracción de hechos.
- Diagnóstico de logs.
- Capacidad multilingüe limitada fuera de inglés y chino; el autor advierte que puede producir palabras y símbolos anómalos en idiomas débiles si no se aplican top-k y min-p.

## Casos de uso

- Agente de código local en macOS: gracias a sus 3,9 GB de pesos y a mlx-lm, puede servir una API compatible con OpenAI en un Mac para autocompletar, generar SQL o escribir scripts Python sin salir del equipo.
- Asistente con razonamiento activable: el modo thinking permite reservar cómputo extra para problemas aritméticos o de diagnóstico de logs y desactivarlo en consultas rutinarias para reducir latencia.
- Automatización con herramientas: su soporte de tool calling lo hace adecuado para pipelines donde el modelo debe invocar funciones externas, como consultas a bases de datos o llamadas a APIs REST.
- Generación de JSON estructurado: la prueba del autor sobre JSON y SQL sugiere uso en extracción de datos y validación de esquemas en flujos de integración.
- Atención al cliente bilingüe inglés-chino: sus idiomas oficiales cubren conversaciones multi-turno en ambos mercados, con la ventaja de ejecutarse en local.
- Análisis de logs y diagnóstico de errores: el modelo fue evaluado específicamente en diagnósticos a partir de logs, un caso típico de soporte técnico interno.
- Prototipado de agentes en investigación: su tamaño reducido permite iterar rápidamente sobre prompts y herramientas sin coste de infraestructura GPU.

## Benchmarks y rendimiento

El autor no publica benchmarks estándar (MMLU, HumanEval, GSM8K), sino una comparación de calidad frente al BF16 con 20 muestras de 512 tokens por dominio:

| Texto | PPL BF16 | PPL esta build | KL | Mismo token top |
|---|---|---|---|---|
| wikitext | 37,638 | 37,704 (+0,2 %) | 0,0238 | 93,6 % |
| código | 5,394 | 5,428 (+0,6 %) | 0,0131 | 96,8 % |
| seis idiomas | 61,683 | 61,724 (+0,1 %) | 0,0145 | 94,5 % |

El autor recomienda comparar el KL en lugar de la perplejidad, ya que esta se mueve entre un 1 % y un 2 % por efectos numéricos. Además se hicieron 18 prompts cualitativos (código, aritmética, SQL, JSON, un resumen, cinco hechos, un log y tool calls) con resultados no cuantificados. No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- Repositorio de 3,9 GB en disco, apto para equipos con Apple Silicon y memoria unificada de 8 GB o superior; el consumo real de memoria no está medido.
- No hay datos de VRAM estimada para GPU NVIDIA ni de latencia o throughput medidos; el autor indica explícitamente que la velocidad en Mac no se ha medido todavía.
- Despliegue principal con mlx-lm 0.32.2 o superior; existe también una versión GGUF en el repositorio Nanbeige4.3-3B-GGUF-jang-imatrix para usar con llama.cpp y Ollama.
- El autor recomienda usar los parámetros de muestreo `--temp 0.6 --top-p 0.95 --top-k 40 --min-p 0.05` al servir con `mlx_lm.server`.
- No se dispone de información sobre despliegue en vLLM o TGI para este formato MLX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / libreria | Licencia | Observaciones |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-gptq-mlx-jang | 3B (bucle 22 capas x2) | no disponible | MLX safetensors, 3,9 GB | Apache 2.0 | Cuantizado GPTQ mixto, agentico, tool calling |
| Nanbeige4.3-3B (base) | 3B | no disponible | BF16, 8,3 GB | Apache 2.0 | Métrica de referencia frente a la que se mide el KL |
| Nanbeige4.3-3B-GGUF-jang-imatrix | 3B | no disponible | GGUF | Apache 2.0 | Misma familia cuantizada para llama.cpp |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El pensamiento en modo thinking puede extenderse miles de tokens en algunos prompts, lo que encarece la generación.
- Sin `--top-k` y `--min-p`, el modelo puede emitir palabras y símbolos anómalos, especialmente en idiomas distintos del inglés y el chino.
- Los idiomas oficiales son solo inglés y chino; el rendimiento en español, francés, alemán, ruso o japonés no está cuantificado.
- Riesgo de alucinación no evaluado; el autor solo menciona comprobaciones cualitativas con hechos.
- Conversión de terceros: el autor no entrenó el modelo y declina responsabilidad sobre salidas o daños.
- La licencia Apache 2.0 permite uso comercial, pero debe respetarse también el aviso de licencia y términos del modelo base.
- La longitud de contexto no se detalla en la ficha; la ventana de 4096 tokens solo aparece en una prueba numérica.
- El modelo no tiene descargas ni valoraciones registradas, y la velocidad de inferencia no está medida.

## Enlaces

- [Repositorio Hugging Face de la cuantización MLX](https://huggingface.co/roman220220/Nanbeige4.3-3B-gptq-mlx-jang)
- [Modelo base Nanbeige/Nanbeige4.3-3B](https://huggingface.co/Nanbeige/Nanbeige4.3-3B)
- [Versión GGUF Nanbeige4.3-3B-GGUF-jang-imatrix](https://huggingface.co/roman220220/Nanbeige4.3-3B-GGUF-jang-imatrix)
- [Pipeline de cuantización quant-ternary](https://github.com/rromenskyi/quant-ternary)
- [Dataset Aya usado para calibración](https://huggingface.co/datasets/CohereLabs/aya_dataset)
- [LLMTray](https://www.ipsupport.us/llmtray/)
- [IPSupport Code](https://ipsupport-llc.github.io/ipsupport-code/)
