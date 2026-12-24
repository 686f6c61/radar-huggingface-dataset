# Xylolabs/Llama-3.2-3B-Instruct-MLX-3bit

## Resumen

Llama-3.2-3B-Instruct-MLX-3bit es una version cuantizada a 3 bits del modelo meta-llama/Llama-3.2-3B-Instruct, publicada por Xylolabs y empaquetada en formato MLX para su ejecucion en hardware de Apple (chips de la serie M). El modelo base es un transformer autorregresivo de 3.21 mil millones de parametros desarrollado por Meta, afinado con SFT y RLHF para casos de uso conversacionales y agenticos.

La variante de Xylolabs reduce el peso del modelo a 1.68 GB mediante cuantizacion de 3 bits, lo que permite ejecutarlo en equipos con memoria unificada limitada (portatiles Mac, Mac mini, etc.). Es relevante para desarrolladores que necesitan desplegar un asistente de chat o un componente de razonamiento en local sobre Apple Silicon sin depender de la nube, aceptando una perdida de precision medible frente al modelo en BF16.

La ficha se centra en la version cuantizada; los datos de arquitectura, entrenamiento y capacidades provienen del modelo base de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo con Grouped-Query Attention (GQA) y embeddings compartidos |
| Parametros totales | 3.21B (modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128k en el modelo base; 8k en la version cuantizada segun la model card de Meta |
| Tipos de cuantizacion | 3 bits (esta version); el autor publica tambien 4, 6 y 8 bits |
| Idiomas soportados | Ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes (oficialmente) |
| Licencia | Llama 3.2 Community License (acuerdo comercial personalizado) |
| Formato de pesos | MLX (safetensors), 1.68 GB |
| Libreria | mlx |
| Tamano del repo | 1.7 GB |
| Fecha de creacion | 2026-12-08 |
| Descargas | 421 |

## Arquitectura y entrenamiento

El modelo base Llama 3.2 3B Instruct es un transformer autorregresivo con atencion de consulta agrupada (GQA) y embeddings compartidos entre la capa de entrada y la de salida, lo que reduce el numero de parametros efectivos. Meta lo entreno sobre hasta 9 billones de tokens de una mezcla nueva de datos publicos en linea, con fecha de corte de conocimiento en diciembre de 2023. El ajuste de instrucciones combina SFT y RLHF para alinear el comportamiento con preferencias humanas de utilidad y seguridad.

La version de Xylolabs aplica cuantizacion de 3 bits sobre los pesos del modelo base y los convierte al formato MLX, orientado a inferencia en Apple Silicon. El autor reporta metricas de fidelidad frente a la referencia BF16: KL de 0.097052 en WikiText-2 con top-1 del 85.86%, KL de 0.104113 en un conjunto de chat con top-1 del 86.78%, y KL de 0.112110 en un conjunto held-out con top-1 del 81.71%. La model card advierte explicitamente que esta cuantizacion esta por debajo de 4.5 bits por peso y esta pensada para entornos con memoria limitada.

## Capacidades

- Generacion de texto conversacional multi-turno en ocho idiomas oficiales.
- Razonamiento y respuesta a instrucciones gracias al ajuste SFT + RLHF del modelo base.
- Generacion de codigo y texto tecnico (el modelo base es texto/codigo).
- Soporte de aplicaciones agenticas: recuperacion de conocimiento y resumen, segun la model card de Meta.
- Capacidad multilingue oficial en ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes.
- No dispone de vision, audio ni modo de razonamiento explicito (thinking mode).
- No se documenta soporte de tool calling ni function calling en la informacion disponible.

## Casos de uso

- Asistente de chat local en macOS: el modelo se ejecuta con `mlx_lm.generate` sobre Apple Silicon y sirve como chatbot privado sin conexion a la nube, con 1.68 GB de peso que caben en cualquier Mac con 8 GB de memoria unificada.
- Prototipado rapido de aplicaciones conversacionales: desarrolladores que quieren iterar prompts y flujos de dialogo en local antes de pasar a un modelo mayor en produccion, usando la API de mlx-lm.
- Resumen de documentos en portatiles: con hasta 8k de contexto en la version cuantizada, es adecuado para resumir articulos, correos o informes de longitud media en un MacBook.
- Clasificacion y extraccion de informacion en lote: procesar cientos de textos cortos en local para tareas de etiquetado o extraccion estructurada, aprovechando que no hay coste por token.
- Educacion y demos offline: entornos docentes o talleres donde no se permite acceso a internet y se necesita un LLM funcional en hardware de consumo.
- Componente de pipelines agenticos ligeros: como generador de subtareas o reformulador de consultas dentro de un sistema mayor, siempre que no se requiera tool calling nativo.
- Evaluacion comparativa de cuantizaciones: el autor publica variantes de 3, 4, 6 y 8 bits con metricas KL y top-1, lo que permite medir el compromiso tamano/precision en un caso real.

## Benchmarks y rendimiento

Metricas de fidelidad frente a la referencia BF16 publicadas por el autor:

| Version | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 1.68 GB | 0.097052 | 85.86% | 0.104113 | 86.78% | 0.112110 | 81.71% | 7/7 |
| Xylolabs MLX 4-bit | 1.85 GB | 0.037574 | 90.15% | 0.041731 | 91.31% | 0.050510 | 87.10% | no disponible |
| Xylolabs MLX 6-bit | 2.77 GB | 0.001929 | 97.65% | 0.002904 | 97.80% | 0.002717 | 96.71% | 7/7 |
| Xylolabs MLX 8-bit | 3.41 GB | 0.001313 | 98.14% | 0.001379 | 98.69% | 0.001863 | 97.75% | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible para esta version cuantizada.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 1.7-2 GB solo para pesos en 3 bits; con overhead de contexto y KV cache, entre 2 y 3 GB para ventanas moderadas.
- Hardware objetivo: chips de Apple Silicon (serie M1, M2, M3, M4) con memoria unificada; el formato MLX no esta pensado para GPU NVIDIA.
- Cabe en GPU de consumo: si, en cualquier Mac con 8 GB o mas de memoria unificada; tambien en iPhone/iPad con memoria suficiente segun las limitaciones de mlx.
- Opciones de despliegue: `mlx_lm.generate` y `mlx_lm.server` de ml-explore/mlx-lm; no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI sin conversion previa a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- El autor referencia una guia de ejecucion en Model Zoo (modelzoo.xylolabs.com) para el despliegue.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Llama-3.2-3B-Instruct-MLX-3bit | 3.21B | 8k (cuantizado) | 3 bits MLX | Llama 3.2 Community | Hugging Face, MLX |
| Xylolabs Llama-3.2-3B-Instruct-MLX-4bit | 3.21B | 8k (cuantizado) | 4 bits MLX | Llama 3.2 Community | Hugging Face, MLX |
| meta-llama/Llama-3.2-3B-Instruct (BF16) | 3.21B | 128k | 16 bits | Llama 3.2 Community | Hugging Face |
| Xylolabs Llama-3.2-3B-Instruct-MLX-8bit | 3.21B | 8k (cuantizado) | 8 bits MLX | Llama 3.2 Community | Hugging Face, MLX |

La version de 3 bits es la mas pequena del conjunto (1.68 GB) a costa de una caida notable de fidelidad (top-1 de 85.86% frente a 98.14% en 8 bits). Para memoria muy limitada es la opcion mas agresiva; para calidad cercana al original conviene la de 6 u 8 bits.

## Limitaciones y advertencias

- Perdida de precision significativa: con 3 bits por peso, la KL frente a BF16 es de 0.097 en WikiText-2 y el top-1 baja al 85.86%; el propio autor la etiqueta como "below 4.5 bits per weight: for memory-limited use".
- Contexto reducido: la version cuantizada de Llama 3.2 limita el contexto a 8k tokens, frente a 128k del modelo base en BF16.
- Riesgo de alucinacion: inherente al modelo base de 3B; en tareas de conocimiento factual puede inventar datos, especialmente tras la cuantizacion agresiva.
- Sesgos: el modelo base hereda sesgos de los datos de entrenamiento; no se documentan analisis especificos para esta cuantizacion.
- Restricciones de licencia: Llama 3.2 Community License es un acuerdo comercial personalizado con politica de uso aceptable (USE_POLICY.md); es necesario revisar sus terminos antes de uso comercial y respetar la atribucion "Built with Llama".
- Compatibilidad limitada: el formato MLX solo funciona en el ecosistema Apple (mlx-lm); no se puede cargar directamente en vLLM, llama.cpp u Ollama.
- Idiomas: aunque el modelo base soporta ocho idiomas oficiales, la cuantizacion a 3 bits puede degradar mas el rendimiento en idiomas distintos del ingles.
- Estado estatico: el modelo base tiene corte de conocimiento en diciembre de 2023 y no se actualiza.
- No se documenta soporte de tool calling ni function calling, lo que limita su uso en pipelines agenticos que dependan de llamadas a herramientas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-3bit
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Version 4-bit: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-4bit
- Version 6-bit: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-6bit
- Version 8-bit: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-8bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/llama-3.2-3b-instruct-mlx-3bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia Llama 3.2: https://github.com/meta-llama/llama-models/blob/main/models/llama3_2/LICENSE
- Repositorio Llama Models: https://github.com/meta-llama/llama-models/blob/main/README.md
- Recetas Llama: https://github.com/meta-llama/llama-recipes
- Benchmarks detallados: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-3bit/blob/main/BENCHMARKS.md
