# Xylolabs/gpt-oss-20b-MLX-3bit

## Resumen

`Xylolabs/gpt-oss-20b-MLX-3bit` es una cuantizacion de 3 bits del modelo `openai/gpt-oss-20b`, publicada por Xylolabs y orientada a ejecucion local en Apple Silicon mediante la libreria MLX (`mlx-lm`). El modelo base es un transformer de tipo Mixture-of-Experts (MoE) de 21.000 millones de parametros totales y 3,6 mil millones activos, entrenado por OpenAI y publicado con licencia Apache 2.0. La cuantizacion aplica OBS/GPTQ con un mapa de precision heterogeneo: los expertos MoE se comprimen a 3 bits, las proyecciones de atencion y `lm_head` a 6 bits, embeddings y routers a 8 bits, y las normalizaciones y sesgos se mantienen en BF16.

La relevancia de esta variante concreta es de eficiencia: reduce el peso del repositorio a unos 10,0 GB (9,981 GB segun la model card) frente a los 11,5-12,1 GB de las versiones MLX de 4, 6 y 8 bits del mismo autor, lo que permite cargar el modelo en equipos con memoria unificada limitada. El coste es una perdida medible de fidelidad respecto a la referencia: la divergencia KL en WikiText-2 pasa de 0,0508 (8 bits) a 0,0968 (3 bits), y la coincidencia top-1 baja de 86,03 % a 77,58 %. Aun asi, la comprobacion cualitativa de chat (7 preguntas greedy) mantiene 7/7 respuestas correctas.

Es importante senalar que esta ficha describe una cuantizacion, no un modelo nuevo: las capacidades, arquitectura y limitaciones heredan del `gpt-oss-20b` original, y el formato de pesos es especifico de MLX, por lo que no es directamente portable a llama.cpp, vLLM o TGI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), segun el modelo base `openai/gpt-oss-20b` |
| Parametros totales | 21B (modelo base); el recuento de parametros del repo cuantizado no esta verificado |
| Parametros activos | 3,6B (modelo base) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 3-bit affine (gs=64) en expertos MoE; 6-bit affine (gs=64) en atencion y `lm_head`; 8-bit affine (gs=64) en embeddings y routers; BF16 lossless en RMSNorms, attention sinks y biases. Metodo OBS/GPTQ |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (`library_name: mlx`), tamano de repo 10,0 GB |

## Arquitectura y entrenamiento

El modelo base `gpt-oss-20b` es un transformer con capas de mezcla de expertos, disenado por OpenAI para razonamiento, tareas agenticas y casos de uso locales o especializados con baja latencia. La model card original indica que los pesos MoE se post-entrenaron con cuantizacion MXFP4, lo que permite ejecutar el 20b en torno a 16 GB de memoria en el formato nativo. El modelo se entreno sobre el formato de respuesta `harmony` de OpenAI y, segun la documentacion, debe usarse exclusivamente con ese formato para funcionar correctamente.

Esta variante de Xylolabs no reentrena el modelo: convierte y cuantiza los pesos del checkpoint `openai/gpt-oss-20b` (revision `6cee5e81ee83`) mediante OBS/GPTQ con un esquema de precision por grupo de capas. Los expertos (`gate_proj`, `up_proj`, `down_proj`) se cuantizan a 3 bits con grupo de 64, las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj` junto con `lm_head` a 6 bits, y `embed_tokens` y los routers a 8 bits. Las normalizaciones RMSNorm, los attention sinks y los sesgos permanecen en BF16 sin perdida. El resultado son pesos MLX destinados a `mlx-lm` y a Apple Silicon; no se proporcionan detalles sobre el dataset de calibracion, el numero de tokens de entrenamiento ni si hubo RLHF o DPO en el modelo base dentro de la informacion disponible.

## Capacidades

- Generacion de texto conversacional y razonamiento, heredadas del `gpt-oss-20b` base.
- Esfuerzo de razonamiento configurable (bajo, medio, alto) segun la model card original, para ajustar latencia y calidad.
- Cadena de pensamiento completa accesible (etiquetas think), pensada para depuracion y no para mostrarse al usuario final.
- Soporte nativo de function calling y tool calling.
- Capacidades agenticas: navegacion web y ejecucion de codigo Python segun la documentacion de OpenAI.
- Salidas estructuradas (Structured Outputs).
- Ajuste fino (fine-tuning) permitido por la licencia Apache 2.0.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision y audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el objetivo principal de esta variante es ejecutar un MoE de 21B en Macs con memoria unificada limitada (16-24 GB) mediante `mlx_lm.generate`, aprovechando que solo 3,6B de parametros estan activos por token.
- Prototipado de agentes con tool calling: el modelo base soporta function calling y salidas estructuradas, por lo que puede integrarse en flujos agenticos locales antes de escalar a infraestructura de produccion.
- Asistentes conversacionales con razonamiento ajustable: permite seleccionar esfuerzo de razonamiento bajo para respuestas rapidas o alto para tareas complejas, util en entornos de desarrollo sin GPU dedicada.
- Generacion y revision de codigo en local: con ejecucion de Python y salidas estructuradas, es adecuado para tareas de scripting y analisis de datos en portatiles Apple.
- Evaluacion comparativa de cuantizaciones: este checkpoint sirve como referencia de 3 bits para medir el compromiso entre tamano (9,981 GB) y fidelidad (KL 0,0968 en WikiText-2) frente a las variantes de 4, 6 y 8 bits del mismo autor.
- Investigacion sobre cuantizacion OBS/GPTQ en MoE: el mapa de precision heterogeneo documentado permite estudiar el impacto de comprimir expertos a 3 bits mientras se preserva atencion y routers en mayor precision.
- Despliegue en entornos con restricciones de memoria: cuando 12 GB de pesos no caben pero 10 GB si, esta variante es la unica opcion MLX del autor por debajo de 4,5 bits por peso.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad frente a la referencia (expertos MXFP4 nativos, capas no expertas en BF16) medidas en `mlx-lm` sobre WikiText-2 (80x512), chat (37x512), held-out (40x512) y una comprobacion greedy de 7 preguntas de chat (la referencia obtiene 7/7).

| Cuantizacion | Tamano (GB) | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 9,981 | 0,096789 | 77,58 % | 0,173936 | 74,75 % | 0,102711 | 80,40 % | 7/7 |
| Xylolabs MLX 4-bit | 11,468 | 0,090175 | 78,58 % | 0,140215 | 77,64 % | 0,098732 | 82,03 % | 7/7 |
| Xylolabs MLX 6-bit | 11,772 | 0,063642 | 83,55 % | 0,086693 | 84,29 % | 0,065725 | 86,83 % | 7/7 |
| Xylolabs MLX 8-bit | 12,076 | 0,050752 | 86,03 % | 0,070100 | 85,93 % | 0,051645 | 88,58 % | 7/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible para esta cuantizacion. Las metricas anteriores miden divergencia respecto al modelo base, no capacidad absoluta.

## Requisitos de hardware

- VRAM/memoria estimada: el repo pesa 10,0 GB y la model card indica 9,981 GB de pesos; con overhead de ejecucion en MLX, se necesita memoria unificada en el rango de 12-16 GB.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4 con memoria unificada suficiente); esta variante MLX no esta pensada para NVIDIA.
- Cabe en GPU consumer Apple: si, en equipos con 16 GB o mas de memoria unificada; en configuraciones de 16 GB el margen es ajustado.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate --model Xylolabs/gpt-oss-20b-MLX-3bit --prompt "Hello"`). No es compatible directamente con vLLM, llama.cpp, Ollama o TGI sin conversion de formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota: el modelo base `gpt-oss-20b` esta disenado para ejecutarse en torno a 16 GB de memoria en su formato MXFP4 nativo; esta cuantizacion reduce el peso pero anade perdida de precision.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano de pesos | Fidelidad (WikiText-2 KL) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/gpt-oss-20b-MLX-3bit | 21B totales / 3,6B activos (base) | No disponible | 9,981 GB | 0,096789 | Apache 2.0 | MLX (Hugging Face) |
| Xylolabs/gpt-oss-20b-MLX-4bit | 21B totales / 3,6B activos (base) | No disponible | 11,468 GB | 0,090175 | Apache 2.0 | MLX (Hugging Face) |
| Xylolabs/gpt-oss-20b-MLX-8bit | 21B totales / 3,6B activos (base) | No disponible | 12,076 GB | 0,050752 | Apache 2.0 | MLX (Hugging Face) |
| openai/gpt-oss-20b | 21B totales / 3,6B activos | No disponible | No disponible (MXFP4 nativo, ~16 GB de memoria) | Referencia | Apache 2.0 | Transformers, MLX y otros |

La comparativa se limita a variantes del mismo modelo base porque no se dispone de datos de modelos alternativos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de fidelidad significativa: la cuantizacion a 3 bits en expertos degrada la coincidencia top-1 en WikiText-2 del 86,03 % (8 bits) al 77,58 %, y la KL en chat sube de 0,0701 a 0,1739. Es la variante menos precisa de la familia Xylolabs MLX.
- Solo MLX: los pesos estan en formato MLX safetensors y requieren `mlx-lm` y hardware Apple Silicon; no son directamente utilizables en ecosistemas NVIDIA ni en servidores de inferencia habituales.
- Formato harmony obligatorio: segun la model card original, el modelo base solo funciona correctamente con el formato de respuesta `harmony`; usarlo con otras plantillas de chat puede producir resultados incorrectos.
- Cadena de pensamiento expuesta: la etiqueta think da acceso completo al razonamiento, pero la documentacion advierte de que no debe mostrarse a usuarios finales.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada; la degradacion por cuantizacion puede incrementarlo respecto al modelo base.
- Idiomas soportados: no disponibles; no se puede asumir cobertura multilingue sin verificacion.
- Longitud de contexto: no disponible en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial sin copyleft; se debe conservar el aviso de licencia y la atribucion a OpenAI como autor del modelo base.
- Recuento de parametros del repo cuantizado sin verificar: no debe inferirse VRAM a partir de ese dato.
- Adopcion muy baja: 521 descargas y 0 likes en el momento de la consulta, lo que implica poca validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-3bit
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Variante 8-bit: https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-6bit
- Variante 4-bit: https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-4bit
- Guia de ejecucion de Xylolabs Model Zoo: https://modelzoo.xylolabs.com/m/gpt-oss-20b-mlx-3bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Paper del modelo base (arXiv:2508.10925): https://arxiv.org/abs/2508.10925
- Blog de OpenAI sobre gpt-oss: https://openai.com/index/introducing-gpt-oss/
- Guias de gpt-oss: https://cookbook.openai.com/topic/gpt-oss
- Sitio de gpt-oss: https://gpt-oss.com
- Repositorio de OpenAI gpt-oss: https://github.com/openai/gpt-oss
- Formato harmony: https://github.com/openai/harmony
- Repositorio de Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
