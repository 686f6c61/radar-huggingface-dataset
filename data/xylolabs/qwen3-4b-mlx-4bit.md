# Xylolabs/Qwen3-4B-MLX-4bit

## Resumen
Xylolabs/Qwen3-4B-MLX-4bit es una cuantización en 4 bits del modelo Qwen3-4B de Alibaba Qwen, empaquetada en formato MLX para su ejecución eficiente en Apple silicon mediante la librería mlx-lm. El repositorio ocupa 2,3 GB y contiene los pesos cuantizados junto con las métricas de fidelidad frente a la referencia BF16, publicadas por el propio autor.

El modelo resuelve el problema de ejecutar un LLM de 4.000 millones de parámetros en equipos con memoria unificada de Apple, reduciendo el peso de los pesos a 2,32 GB manteniendo un 89,18 % de coincidencia top-1 con la referencia BF16 en WikiText-2 y un 92,04 % en datos de chat. Es relevante ahora porque permite inferencia local de un modelo de razonamiento con modo thinking activado por defecto y hasta 32K de contexto en un Mac, sin GPU discreta ni servidor.

La ficha se centra en este artefacto cuantizado; las capacidades y arquitectura heredadas provienen de la model card del modelo base Qwen/Qwen3-4B, ya que el autor del quantizado no publica detalles de entrenamiento propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3-4B), cuantizado en 4 bits para MLX |
| Parametros totales | No disponible (el recuento de parámetros en Hugging Face está sin verificar; tamaño de repo 2,3 GB en 4 bits) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32K (según la tabla de hardware de la model card) |
| Tipos de cuantizacion | 4-bit (familia MLX 4-bit; el autor publica también variantes 3, 6 y 8 bits) |
| Idiomas soportados | No disponible en la información proporcionada (el modelo base es multilingüe) |
| Licencia | Apache 2.0 (misma que Qwen/Qwen3-4B; cambios listados en NOTICE) |
| Formato de pesos | Safetensors en formato MLX, librería mlx |

## Arquitectura y entrenamiento
El artefacto es una cuantización a 4 bits de los pesos de Qwen/Qwen3-4B mediante la herramienta de cuantización de MLX. No hay entrenamiento propio: el autor aplica cuantización sobre el modelo base y documenta la metodología de medición en BENCHMARKS.md, comparando su variante 4-bit con las versiones 6-bit y 8-bit del mismo autor y con la referencia BF16.

Las métricas publicadas muestran la degradación de fidelidad respecto a BF16: KL de 0,060429 y top-1 del 89,18 % en WikiText-2; KL de 0,047676 y top-1 del 92,04 % en chat; KL de 0,067858 y top-1 del 88,93 % en un conjunto held-out. Para referencia, la versión 8-bit del mismo autor alcanza KL de 0,001937 en WikiText-2, lo que indica que el 4-bit introduce la mayor parte del error de cuantización. En la versión 4-bit el autor mantiene activado por defecto el modo thinking del modelo base (etiquetas think) y permite desactivarlo mediante `enable_thinking: false`.

## Capacidades
- Generación de texto en modo conversacional y base, con pipeline text-generation y tags conversational.
- Razonamiento con modo thinking activado por defecto; puede deshabilitarse para respuestas directas.
- Soporte de chat multi-turno mediante `mlx_lm.chat`.
- Generación con prompts directos mediante `mlx_lm.generate`.
- Capacidades multilingües heredadas del modelo base (no se detallan idiomas en la información disponible).
- Ventana de contexto de hasta 32K tokens según la tabla de hardware del autor.
- Compatibilidad con el ecosistema MLX y mlx-lm en Apple silicon.
- Capacidad de ejecutarse en memoria unificada alta (128/256/512 GB en la tabla de hardware del autor).

## Casos de uso
- Asistente local en un Mac con chip Apple: ejecutar `mlx_lm.chat` con los 2,3 GB de pesos permite tener un chatbot de razonamiento sin servidor y sin GPU discreta.
- Razonamiento offline en portátil: con la ventana de 32K tokens, útil para resumir o razonar sobre documentos largos sin salir a la nube.
- Generación de texto en pipelines de investigación: el modelo base Qwen3-4B es conocido por capacidades de código y matemáticas; la cuantización 4-bit reduce el coste de iteración en Apple silicon.
- Prototipado rápido de aplicaciones conversacionales: el tag conversational y el modo chat permiten integrarse en un script local en pocas líneas.
- Despliegue en entornos con memoria unificada de 128 GB o más: la model card recomienda explícitamente el 4-bit para 128/256/512 GB de memoria, dejando margen para el modelo y el contexto.
- Evaluación de fidelidad de cuantizaciones: las métricas KL y top-1 publicadas permiten comparar el 4-bit frente a 3, 6 y 8 bits antes de adoptar una versión en producción.
- Fine-tuning o adaptación sobre MLX: la licencia Apache 2.0 permite uso comercial y derivados, siempre que se respete el NOTICE.

## Benchmarks y rendimiento
Las métricas publicadas son de fidelidad frente a la referencia BF16, no benchmarks clásicos (MMLU, HumanEval, GSM8K):

| Variante | Tamaño | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 2,32 GB | 0,060429 | 89,18 % | 0,047676 | 92,04 % | 0,067858 | 88,93 % |
| Xylolabs MLX 6-bit | 3,366 GB | 0,004043 | 97,16 % | no disponible | no disponible | 0,003486 | 97,42 % |
| Xylolabs MLX 8-bit | 4,274 GB | 0,001937 | 97,88 % | 0,001214 | 98,56 % | 0,001736 | 97,89 % |
| Xylolabs MLX 3-bit | 2,039 GB | 0,157093 | 84,89 % | no disponible | no disponible | 0,138248 | 85,34 % |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware
- VRAM equivalente en Apple silicon: 2,32 GB de pesos en 4-bit; la model card prescribe 128, 256 o 512 GB de memoria unificada para esta variante con contexto 32K.
- GPU recomendadas: Apple silicon con memoria unificada de 128 GB o superior según la tabla del autor; no se documentan targets NVIDIA en la información disponible.
- ¿Cabe en consumer GPU? No aplica en el sentido de NVIDIA; requiere Apple silicon con MLX. No hay datos para GPU discretas en la información disponible.
- Opciones de despliegue: mlx-lm (comandos `mlx_lm.generate` y `mlx_lm.chat`), integrado en el repositorio ml-explore/mlx-lm; también hay una guía en modelzoo.xylolabs.com.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento documentado |
|---|---|---|---|---:|---|
| Xylolabs/Qwen3-4B-MLX-4bit | 4B (cuantizado 4-bit) | 32K | Apache 2.0 | MLX safetensors | KL 0,060 en WikiText-2; top-1 89,18 % |
| Xylolabs/Qwen3-4B-MLX-8bit | 4B (cuantizado 8-bit) | 32K (según tabla del autor) | Apache 2.0 | MLX safetensors | KL 0,001937; top-1 97,88 % |
| Xylolabs/Qwen3-4B-MLX-6bit | 4B (cuantizado 6-bit) | 32K (según tabla del autor) | Apache 2.0 | MLX safetensors | KL 0,004043; top-1 97,16 % |
| Xylolabs/Qwen3-4B-MLX-3bit | 4B (cuantizado 3-bit) | 32K (según tabla del autor) | Apache 2.0 | MLX safetensors | KL 0,157093; top-1 84,89 % |
| Qwen/Qwen3-4B (base BF16) | 4B | 32K (heredado) | Apache 2.0 | Safetensors BF16 | Referencia de fidelidad |

No se han incluido modelos comparables de otros autores porque la información disponible solo documenta las variantes del mismo autor y el modelo base. Alternativas GGUF o de otros cuantizadores de Qwen3-4B no aparecen en la búsqueda web.

## Limitaciones y advertencias
- La fidelidad respecto a BF16 es limitada: top-1 del 89,18 % en WikiText-2 y del 88,93 % en held-out; el 4-bit introduce un error de cuantización sensiblemente mayor que el 6-bit o el 8-bit del mismo autor.
- El recuento de parámetros en Hugging Face está sin verificar y no debe usarse para inferir tamaño de pesos o VRAM; el dato fiable es el tamaño del repo (2,3 GB).
- Solo se documenta ejecución en Apple silicon mediante MLX; no hay soporte ni instrucciones para GPU NVIDIA, vLLM, llama.cpp u Ollama en la información disponible.
- Las capacidades de idioma no están documentadas en la ficha del cuantizado; hay que remitirse al modelo base para conocer la cobertura multilingüe.
- Riesgo de alucinación inherente al modelo base no evaluado en la documentación de esta cuantización.
- Licencia Apache 2.0 con cambios listados en NOTICE: cualquier uso comercial o redistribución debe conservar el NOTICE y las atribuciones.
- La model card advierte que el modelo piensa por defecto; para respuestas directas hay que pasar `--chat-template-config '{"enable_thinking": false}'`.
- No se han publicado benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible; la evaluación es solo de fidelidad de cuantización.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Guía de ejecución del model zoo: https://modelzoo.xylolabs.com/m/qwen3-4b-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio MLX: https://github.com/ml-explore/mlx
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3-4B-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3-4B-MLX-6bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3-4B-MLX-3bit
- Repositorio de assets y herramientas del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
