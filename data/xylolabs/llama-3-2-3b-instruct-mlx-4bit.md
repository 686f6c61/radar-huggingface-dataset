# Xylolabs/Llama-3.2-3B-Instruct-MLX-4bit

## Resumen

Llama-3.2-3B-Instruct-MLX-4bit es una cuantizacion en 4 bits del modelo meta-llama/Llama-3.2-3B-Instruct, publicada por Xylolabs y empaquetada en el formato MLX de Apple para su ejecucion sobre Apple Silicon. El modelo base es un transformer decoder-only de 3.212.749.824 parametros desarrollado por Meta, afinado para instrucciones y conversacion, con una ventana de contexto de 128.000 tokens (limitada a 32K en la tabla de hardware del autor).

El trabajo de Xylolabs no es un simple redondeo a 4 bits: emplea una cuantizacion mixta con calibracion Hessiana OBS (4-bit/6-bit/8-bit, affine con grupo de 64, normas, escalas y sesgos en BF16) y publica metricas de divergencia KL y acuerdo top-1 frente a la referencia BF16. El resultado ocupa 1,85 GB, lo que permite ejecutarlo en Macs con 16 GB de memoria unificada.

Es relevante para desarrolladores que quieren desplegar un modelo instruct de 3B en local sobre macOS sin GPU dedicada, con perdida de calidad medida y documentada, y como alternativa a las cuantizaciones GGUF para el ecosistema MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2), cuantizado en formato MLX |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens en el modelo base; 32K indicados en la tabla de hardware del autor |
| Tipos de cuantizacion | 4 bits mixta (4-bit/6-bit/8-bit, affine g=64, OBS Hessian), normas/escalas/sesgos en BF16 |
| Idiomas soportados | no disponible en la informacion proporcionada (el modelo base Llama 3.2 soporta oficialmente 8 idiomas) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only denso de la familia Llama 3.2, con 3.212.749.824 parametros, entrenado por Meta y posteriormente afinado por instrucciones (SFT + RLHF/DPO, segun la practica habitual de la familia, aunque los detalles concretos no se recogen en la informacion disponible). La model card de esta version no aporta datos sobre el numero de tokens de entrenamiento ni la composicion del dataset del modelo original.

La innovacion de esta publicacion esta en el proceso de cuantizacion: Xylolabs aplica una asignacion mixta de precision (4, 6 y 8 bits segun la sensibilidad de cada capa) calibrada con el metodo Hessian OBS, manteniendo normas, escalas y sesgos en BF16. El autor reporta divergencia KL media y acuerdo top-1 frente a la referencia BF16 sobre WikiText-2 y prosa reservada, lo que permite cuantificar la perdida de calidad de forma objetiva. El repo incluye ademas una variante de 8 bits (3,41 GB) como referencia de mayor fidelidad.

## Capacidades

- Generacion de texto y conversacion multi-turno en modo instruct.
- Razonamiento basico y respuesta a instrucciones complejas (heredado del modelo base).
- Generacion de codigo y tareas de matematicas elementales, con limitaciones propias de un modelo de 3B.
- Soporte de tool calling / function calling segun el formato de Llama 3.2 Instruct (no verificado en esta cuantizacion concreta).
- Capacidades multilingues del modelo base Llama 3.2 (8 idiomas oficiales), aunque no se documentan en esta ficha.
- No dispone de vision, audio ni modo de razonamiento explicito (thinking mode); es un modelo puramente de texto.

## Casos de uso

- Asistente local en macOS: ejecutable con `mlx_lm.generate` en un MacBook Air de 16 GB, ideal para prototipos de chat sin conexion y sin coste de API.
- Generacion de codigo en el editor: con 32K de contexto cabe un archivo o modulo completo; adecuado para autocompletado y explicacion de fragmentos en entornos de desarrollo sobre Apple Silicon.
- Clasificacion y extraccion de informacion: tareas de etiquetado, resumen y extraccion de entidades sobre documentos de hasta decenas de miles de tokens.
- Procesamiento por lotes en local: al ocupar solo 1,85 GB, permite mantener varias instancias o combinarlo con otros modelos en el mismo equipo.
- Educacion e investigacion: modelo ligero para experimentar con cuantizacion, evaluacion de divergencia KL y comparativas de fidelidad frente a BF16.
- Chatbot de soporte interno: respuestas a preguntas frecuentes sobre documentacion propia, con contexto suficiente para incluir manuales extensos.
- Evaluacion comparativa de cuantizaciones: el par 4-bit/8-bit del mismo autor facilita medir el impacto de la precision en la calidad de salida.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad frente a la referencia BF16 (no benchmarks de tareas como MMLU o HumanEval):

| Variante | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS | 1,85 GB | 0,034749 | 90,04% | 0,042642 | 89,80% |
| Xylolabs MLX 8-bit | 3,41 GB | 0,000924 | 98,02% | 0,001348 | 97,90% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM / memoria unificada: aproximadamente 1,85 GB de pesos; con overhead de contexto, cabe holgadamente en 16 GB.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). No esta pensado para GPU NVIDIA ni CUDA.
- Cabe en consumer GPU de Apple: MacBook Air y Mac mini de 16 GB en adelante, segun la tabla del autor.
- Opciones de despliegue: `mlx_lm` (libreria oficial), `mlx_lm.generate` y `mlx_lm.server` para API local. No es compatible con vLLM, llama.cpp, Ollama ni TGI sin conversion previa.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Llama-3.2-3B-Instruct-MLX-4bit | 3,21B | 128K (32K en tabla HW) | MLX safetensors 4-bit | llama3.2 | Hugging Face |
| Xylolabs Llama-3.2-3B-Instruct-MLX-8bit | 3,21B | 128K | MLX safetensors 8-bit | llama3.2 | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct (BF16) | 3,21B | 128K | safetensors BF16 | llama3.2 | Hugging Face |
| Cuantizaciones GGUF de Llama-3.2-3B (comunidad) | 3,21B | 128K | GGUF Q4_K_M, etc. | llama3.2 | Hugging Face |

La ventaja frente a GGUF es la integracion nativa con MLX y el uso optimo de memoria unificada en Apple Silicon; la desventaja es que no funciona fuera del ecosistema Apple.

## Limitaciones y advertencias

- Perdida de calidad medible: la divergencia KL de 0,035 y el 90% de acuerdo top-1 implican degradacion respecto a BF16, mas acusada en tareas sensibles a tokens poco probables.
- Sesgos: hereda los sesgos del modelo base Llama 3.2, no evaluados en esta cuantizacion.
- Alucinacion: riesgo propio de un modelo de 3B, especialmente en tareas de conocimiento factual y matematicas complejas.
- Contexto: aunque el modelo base soporta 128K, la tabla de hardware del autor indica 32K como contexto operativo practico.
- Idioma: la model card no documenta idiomas soportados; el rendimiento en castellano no esta verificado.
- Licencia llama3.2: permite uso comercial con condiciones (politica de uso aceptable de Meta y obligaciones de atribucion); conviene revisar los terminos antes de desplegar en produccion.
- Portabilidad: solo funciona con MLX en Apple Silicon; requiere conversion para otros runtimes.
- Madurez: 68 descargas y 0 likes en el momento de la consulta; es una publicacion reciente y poco validada por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-4bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-8bit
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del autor (herramientas de cuantizacion): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: BENCHMARKS.md en el repositorio del modelo
- Documentacion de MLX: https://github.com/ml-explore/mlx
