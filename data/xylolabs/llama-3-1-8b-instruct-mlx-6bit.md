# Xylolabs/Llama-3.1-8B-Instruct-MLX-6bit

## Resumen

Llama-3.1-8B-Instruct-MLX-6bit es una version cuantizada a 6 bits del modelo instructivo Llama 3.1 8B de Meta, publicada por Xylolabs en formato MLX para ejecucion en Apple Silicon. El paquete pesa 6,525 GB y usa cuantizacion OBS/GPTQ con `group_size=64`, lo que da 6,50 bits efectivos por peso. El modelo base es `meta-llama/Llama-3.1-8B-Instruct` (revision `0e9e39f249a1`), un transformer autoregresivo de 8.000 millones de parametros con atencion de consulta agrupada (GQA) y 128.000 tokens de contexto.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 8B con contexto largo en portatiles y equipos Mac con memoria unificada modesta, manteniendo una fidelidad alta frente al BF16 de referencia: un KL de 0,002071 en WikiText-2 y un 98,00 % de coincidencia top-1. La cuantizacion se aplica a los modulos de atencion y MLP de las 32 capas, mientras que las normalizaciones se mantienen en float16.

La model card incluye comparativas internas con las variantes de 8, 4 y 3 bits del mismo autor, lo que permite elegir el equilibrio entre memoria y precision. La libreria de ejecucion es `mlx-lm` y el pipeline es generacion de texto conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo con GQA (familia Llama 3.1) |
| Parametros totales | 8B (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens |
| Tipos de cuantizacion | 6-bit affine (g64) via OBS/GPTQ; 6,50 bits efectivos por peso |
| Idiomas soportados | Ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes (segun model card de Meta) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (MLX), 2 shards |
| Tamano del repositorio | 6,525 GB |
| Libreria | mlx-lm |
| Fecha de creacion | 2026-12-05 |
| Descargas | 475 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo base es Llama 3.1 8B Instruct, un transformer autoregresivo con atencion de consulta agrupada (GQA) para mejorar la escalabilidad de la inferencia. Segun la model card de Meta, fue entrenado sobre mas de 15 billones de tokens de una mezcla nueva de datos publicos en linea, con fecha de corte de conocimiento en diciembre de 2023. El ajuste instructivo se realizo mediante supervised fine-tuning (SFT) y reinforcement learning with human feedback (RLHF).

La version de Xylolabs no reentrena el modelo: convierte los pesos a MLX y aplica cuantizacion OBS/GPTQ con `group_size=64`. El esquema de precision por modulo es el siguiente: `embed_tokens` y `lm_head` en 6-bit affine (g64); las proyecciones `q`, `k`, `v` y `o` de la atencion en las 32 capas en 6-bit affine (g64); las proyecciones `gate`, `up` y `down` del MLP en las 32 capas en 6-bit affine (g64); y las normalizaciones en float16. El resultado son 6,525 GB de pesos con 6,50 bits efectivos por parametro.

## Capacidades

- Generacion de texto conversacional multi-turno en ocho idiomas (ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes).
- Razonamiento y respuesta a instrucciones, con alineacion via SFT y RLHF.
- Generacion de codigo, segun las modalidades de salida declaradas por Meta (texto y codigo).
- Ventana de contexto de 128.000 tokens, adecuada para documentos largos y conversaciones extensas.
- Capacidad de ejecucion local en Apple Silicon mediante MLX, con cuantizacion de 6 bits que reduce el uso de memoria.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede atender conversaciones multi-turno en un portatil con memoria unificada, gracias a los 6,525 GB de pesos en 6 bits y a `mlx-lm`.
- Procesamiento de documentos largos: con 128.000 tokens de contexto, puede resumir o extraer informacion de contratos, informes o expedientes sin trocear el texto.
- Generacion de codigo en entornos de desarrollo locales: permite completar y revisar codigo en un flujo offline, sin enviar datos a servicios externos.
- Traduccion y atencion multilingue: soporta ocho idiomas declarados, lo que cubre casos de soporte en espanol, frances, aleman, italiano, portugues, hindi y tailandes.
- Prototipado de aplicaciones de IA en Apple Silicon: sirve para validar pipelines de generacion de texto con MLX antes de pasar a produccion.
- Educacion e investigacion: permite experimentar con modelos de 8B cuantizados en equipos de sobremesa, comparando la fidelidad de 6 bits frente a BF16 con las metricas KL y top-1 publicadas.
- Clasificacion y extraccion de informacion en lotes: el tamano reducido facilita ejecutar inferencias por lotes en local con latencia aceptable.

## Benchmarks y rendimiento

Los datos publicados en la model card comparan la cuantizacion de Xylolabs frente a la referencia BF16 de `meta-llama/Llama-3.1-8B-Instruct` (`bos=128000`, `step=256`):

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 8,532 | 0,000373 | 99,15 | 0,000483 | 98,59 | 6/7 |
| Xylolabs MLX 6-bit | 6,525 | 0,002071 | 98,00 | 0,002190 | 97,57 | 6/7 |
| Xylolabs MLX 4-bit | 4,643 | 0,049026 | 88,53 | 0,046646 | 89,28 | 6/7 |
| Xylolabs MLX 3-bit | 4,221 | 0,098257 | 86,02 | 0,103999 | 84,87 | 5/7 |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K para esta cuantizacion concreta. La model card remite a `BENCHMARKS.md` para una comparativa completa con rivales de la comunidad y lineas base RTN.

## Requisitos de hardware

- VRAM/memoria: los pesos ocupan 6,525 GB; con overhead de ejecucion (KV cache y activaciones) se recomienda al menos 8 GB de memoria unificada, y 16 GB para contextos largos cerca de 128.000 tokens.
- GPU recomendadas: equipos Apple Silicon (series M1, M2, M3 y M4) con memoria unificada; no es un formato para GPU NVIDIA, ya que MLX esta disenado para Apple Silicon.
- Cabe en consumer hardware: si, en Mac con 8 GB o mas de memoria unificada; para contexto largo conviene 16 GB o mas.
- Opciones de despliegue: `mlx-lm` (libreria oficial de ejecucion); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Llama-3.1-8B-Instruct-MLX-6bit | 8B | 128k | MLX 6-bit (safetensors) | Llama 3.1 Community | Hugging Face, 475 descargas |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128k | BF16 safetensors | Llama 3.1 Community | Hugging Face (oficial) |
| Xylolabs MLX 8-bit (mismo autor) | 8B | 128k | MLX 8-bit | Llama 3.1 Community | Hugging Face |
| Xylolabs MLX 4-bit (mismo autor) | 8B | 128k | MLX 4-bit | Llama 3.1 Community | Hugging Face |

Frente al BF16 oficial, la version 6-bit reduce el peso de 16 GB aproximados a 6,525 GB con una perdida de fidelidad medida de 0,002071 de KL en WikiText-2. Frente a la variante de 4 bits del mismo autor, la 6-bit cuesta 1,882 GB mas pero sube la coincidencia top-1 de 88,53 % a 98,00 %. La variante de 8 bits ofrece 99,15 % de top-1 con 8,532 GB.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; el modelo base de Meta puede heredar sesgos de sus datos de entrenamiento.
- Riesgo de alucinacion: presente en modelos de 8B; la cuantizacion a 6 bits introduce ademas una degradacion medible (KL de 0,002071 frente a BF16).
- Limitaciones de contexto e idioma: el contexto maximo es de 128.000 tokens; los idiomas declarados son ocho, con posible menor calidad fuera de ellos.
- Restricciones de licencia: Llama 3.1 Community License, con politica de uso aceptable (`USE_POLICY.md`); conviene revisar las condiciones para uso comercial y las obligaciones de atribucion ("Built with Llama").
- Caveat de produccion: el formato MLX solo funciona en Apple Silicon; no es portable a GPU NVIDIA ni a entornos Linux con CUDA.
- La cuantizacion de 3 bits del mismo autor baja a 5/7 en answer check, por lo que no se recomienda para tareas sensibles a la precision.
- El recuento de parametros del repositorio no esta verificado; no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-MLX-6bit
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/llama-3.1-8b-instruct-mlx-6bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Licencia Llama 3.1: https://github.com/meta-llama/llama-models/blob/main/models/llama3_1/LICENSE
- Repositorio de Llama 3: https://github.com/meta-llama/llama3
- Llama recipes: https://github.com/meta-llama/llama-recipes
- Paper referenciado (arxiv:2204.05149): https://arxiv.org/abs/2204.05149
