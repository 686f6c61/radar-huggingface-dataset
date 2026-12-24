# Xylolabs/Ministral-3-14B-Instruct-2512-MLX-8bit

## Resumen

Ministral-3-14B-Instruct-2512-MLX-8bit es una cuantizacion a 8 bits en formato MLX del modelo Mistral-3 14B Instruct (instantanea 2512) de Mistral AI, publicada por Xylolabs el 3 de diciembre de 2026 y actualizada el 23 de diciembre de 2026. El modelo base es `mistralai/Ministral-3-14B-Instruct-2512-BF16`, una variante instructiva de 14B parametros orientada a generacion de texto y conversacion.

La relevancia de esta version reside en que reduce el peso del modelo BF16 a 14,35 GB mediante cuantizacion afin de 8 bits con grupo de 64, manteniendo una divergencia KL media de 0,013054 y un 95,48% de acuerdo top-1 frente a la referencia BF16 en WikiText-2. Esto permite ejecutar un modelo de 14B en equipos Apple Silicon con 24 GB de memoria unificada, algo imposible con los pesos originales.

La ficha se centra en la cuantizacion MLX y en sus datos de fidelidad; los detalles de arquitectura, entrenamiento y benchmarks del modelo base son los heredados de Mistral-3 14B Instruct, y no estan documentados en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer (familia mistral3, segun tag del repo); detalles internos no disponibles |
| Parametros totales | 14B (segun denominacion del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 32K segun la tabla de hardware de la model card; 8K en configuraciones de 24 GB |
| Tipos de cuantizacion | 8-bit affine con grupo de 64, normas/escalas/sesgos en BF16; existe variante hermana 4-bit (OBS) de 7,82 GB |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (libreria mlx, pipeline text-generation) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del checkpoint BF16 `mistralai/Ministral-3-14B-Instruct-2512-BF16` (revision `e4cc0348`). La cuantizacion aplica 8 bits afines con tamano de grupo 64 sobre los pesos lineales, dejando las normas, escalas y sesgos en BF16. Segun la model card, el resultado ocupa 14,35 GB en el repositorio, frente a los 7,82 GB de la variante 4-bit (OBS) publicada por el mismo autor.

No se documenta en la informacion disponible la arquitectura interna concreta del modelo base (tipo de atencion, capas, dimensiones de embeddings), ni el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se describen innovaciones tecnicas del modelo base mas alla de la propia cuantizacion. La fidelidad de la cuantizacion se mide con divergencia KL media y acuerdo top-1 frente a la referencia BF16: 0,013054 y 95,48% en WikiText-2, y 0,007901 y 96,58% en prosa reservada.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, tag conversational).
- Razonamiento y codigo: capacidades inherentes al modelo base instructivo, aunque no se detallan en la informacion disponible.
- Etiquetas think: la model card no las menciona; no hay confirmacion de modo de razonamiento explicito.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; los idiomas no estan listados en el repo.
- Vision y audio: no se indican en la informacion disponible.

## Casos de uso

- Inferencia local en Apple Silicon: el modelo cabe en un MacBook Pro o Mac mini de 24 GB con contexto de 8K, lo que permite generar texto y mantener conversaciones sin conexion a la nube.
- Desarrollo y pruebas en portatil: con 36 GB o mas se dispone de 32K de contexto, util para prototipar aplicaciones de texto antes de desplegarlas en servidor.
- Procesamiento de documentos con contexto largo: la ventana de 32K en equipos de 48 GB o superior permite resumir o extraer informacion de articulos y contratos largos en local.
- Generacion de codigo asistida en el entorno del desarrollador: la integracion con `mlx_lm.generate` y `ml-explore/mlx-lm` facilita incorporar el modelo a flujos de autocompletado o generacion de fragmentos de codigo en un Mac.
- Chat de proposito general en entornos sin GPU dedicada: la cuantizacion 8-bit con 95,48% de acuerdo top-1 frente a BF16 hace viable un asistente conversacional local con calidad cercana a la referencia.
- Evaluacion comparativa de cuantizaciones: el par 8-bit/4-bit de Xylolabs y las curvas de divergencia KL permiten medir el compromiso entre tamano (14,35 GB frente a 7,82 GB) y fidelidad antes de elegir un despliegue en produccion.

## Benchmarks y rendimiento

Unicos datos publicados en la informacion disponible: fidelidad de cuantizacion frente a la referencia BF16.

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Prosa reservada KL | Prosa reservada top-1 |
|---|---:|---:|---:|---:|---:|
| MLX 8-bit (Xylolabs) | 14,35 GB | 0,013054 | 95,48% | 0,007901 | 96,58% |
| MLX 4-bit OBS (Xylolabs) | 7,82 GB | 0,028965 | 91,38% | 0,023139 | 92,43% |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 14,35 GB de pesos en 8 bits; la model card indica 24 GB de memoria unificada como minimo para encajar con 8K de contexto.
- Equipos recomendados (tabla del autor): MacBook Pro/Mac mini de 24 GB (contexto 8K); MacBook Pro de 36 GB, MacBook Pro/Mac mini de 48 GB, MacBook Pro/Mac Studio de 64 GB, Mac Studio de 128 GB y Mac Studio Ultra de 256 GB (contexto 32K).
- GPU consumer (NVIDIA/AMD): no disponible; el formato MLX esta orientado a Apple Silicon y no se mencionan opciones para CUDA.
- Opciones de despliegue: mlx_lm (`mlx_lm.generate --model Xylolabs/Ministral-3-14B-Instruct-2512-MLX-8bit --prompt "Hello"`) y el repositorio `ml-explore/mlx-lm`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento frente a BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ministral-3-14B-Instruct-2512-MLX-8bit (esta ficha) | 14B | hasta 32K (8K en 24 GB) | KL 0,013054; top-1 95,48% en WikiText-2 | Apache 2.0 | Hugging Face, descargas: 494, 1 like |
| Xylolabs Ministral-3-14B-Instruct-2512-MLX-4bit (OBS) | 14B | no disponible | KL 0,028965; top-1 91,38% en WikiText-2 | Apache 2.0 | Hugging Face, 7,82 GB |
| mistralai/Ministral-3-14B-Instruct-2512-BF16 (referencia) | 14B | no disponible | referencia (BF16) | no disponible en la informacion | Hugging Face, revision `e4cc0348` |

## Limitaciones y advertencias

- Es una cuantizacion, no un modelo nuevo: la calidad maxima queda acotada por el modelo base y por la perdida de cuantizacion (95,48% de acuerdo top-1 en WikiText-2, es decir, aproximadamente un 4,5% de tokens en los que difiere de la referencia BF16).
- El formato MLX esta pensado para Apple Silicon; no hay artefactos GGUF ni safetensors para CUDA en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `mistralai/Ministral-3-14B-Instruct-2512-BF16`, cuyo texto de licencia no se detalla en esta ficha.
- Los idiomas soportados no estan documentados; no se puede asumir cobertura multilingue sin verificar el modelo base.
- Riesgo de alucinacion: inherente a modelos de lenguaje de este tamano; no hay datos especificos para esta cuantizacion.
- Sesgos: no hay informacion sobre evaluaciones de sesgo o seguridad en la documentacion proporcionada.
- El contexto maximo depende del hardware: en equipos de 24 GB se limita a 8K, frente a 32K en configuraciones de 36 GB o superiores.
- El recuento de parametros del repo figura como no verificado por Hugging Face; el tamano de 14B es el del modelo base, no una medicion directa de los pesos cuantizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-MLX-4bit
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/ministral-3-14b-instruct-2512-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (dentro del repositorio del modelo)
