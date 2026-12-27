# Xylolabs/Qwen2.5-7B-MLX-8bit

## Resumen

Qwen2.5-7B-MLX-8bit es la cuantizacion en 8 bits para MLX (el framework de Apple para Apple Silicon) del modelo base Qwen/Qwen2.5-7B, publicada por Xylolabs. El modelo original lo desarrolla Alibaba Qwen y es un transformer denso de 7.000 millones de parametros orientado a generacion de texto, conversacion, razonamiento y codigo. La version de Xylolabs aplica cuantizacion afina de 8 bits (grupo de 64) con normas, escalas y sesgos en BF16, de modo que el peso del repositorio queda en 8,09 GB frente a los aproximadamente 15 GB del original en BF16.

Es relevante porque permite ejecutar un modelo de 7B con calidad practicamente identica al BF16 (97,73 % de acuerdo top-1 en WikiText-2) en ordenadores Apple con un unico SoC y memoria unificada. Se empaqueta como contrapartida al modelo de 4 bits (OBS) del mismo autor, que ocupa 4,39 GB pero pierde exactamente 91,15 % de acuerdo top-1.

La ficha se publica en diciembre de 2026 y cuenta con 315 descargas y 0 likes. La licencia es Apache 2.0, igual que el modelo base, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen2, `qwen2`), cuantizado a 8 bits con MLX |
| Parametros totales | 7B (heredados de Qwen/Qwen2.5-7B, segun el autor) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K afirman en la tabla de hardware del autor; no se especifica en la configuracion del repo. El modelo base admite hasta 128K en Qwen2.5, pero aqui solo se valida 8K-32K segun memoria |
| Tipos de cuantizacion | 8-bit affine, group size 64, normas/escalas/sesgos en BF16 (y disponible 4-bit OBS en otro repo) |
| Idiomas soportados | no disponible en la model card (el modelo base Qwen2.5 soporta multiidioma, incluido castellano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX, para `mlx-lm`) |
| Tamano del repo | 8,1 GB (pesos cuantizados: 8,09 GB) |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen2.5-7B sin modificaciones estructurales: transformer decoder-only denso con atencion de tipo Grouped Query Attention (GQA), RMSNorm y capas MLP SwiGLU. Xylolabs no reentrena el modelo; aplica una cuantizacion post-entrenamiento de tipo affine de 8 bits por bloques de 64 pesos, manteniendo normas, escalas y sesgos en BF16 para preservar la precision. Los pesos se almacenan en safetensors con el layout nativo de MLX.

No se proporcionan datos de entrenamiento por parte de Xylolabs. El base Qwen2.5-7B fue entrenado por Alibaba Qwen con el corpus Qwen2.5 (que no se detalla en esta card) y con tecnicas de post-entrenamiento (RLHF y SFT), pero esta informacion no aparece en el repositorio consultado. La contribucion original de Xylolabs es la cuantizacion validada mediante divergencia KL y acuerdo top-1 frente a la referencia BF16: 0,001196 de KL media y 97,73 % de top-1 en WikiText-2; 0,000872 y 97,99 % en prosa retenida.

## Capacidades

- Generacion de texto autoregresiva, con modo conversacional declarado en las etiquetas del repo.
- Razonamiento y resolucion de problemas matematicos de uso general, segun las capacidades del base Qwen2.5-7B.
- Generacion de codigo en lenguajes habituales (heredada del base Qwen2.5).
- Soporte de tool calling y function calling, heredado del base Qwen2.5 (no verificado en esta cuantizacion).
- Contexto de 8K a 32K en funcion de la memoria unificada disponible en el Mac.
- Capacidad multilingue del base Qwen2.5 (mas de 29 idiomas), aunque la card del repo no lo declara explicitamente.
- No soporta vision ni audio: es text-only.
- Ejecucion nativa en Apple Silicon via `mlx-lm`, con una linea de comando (`mlx_lm.generate`) para inferencia basica.

## Casos de uso

- Asistente conversacional local en MacBook Air de 16 GB: el modelo cabe con contexto de 8K, permitiendo un chatbot de uso personal sin enviar datos a la nube. Adecuado porque la cuantizacion pierde solo 0,1 % de KL frente a BF16.
- Generacion de codigo asistida en editores o IDE en Apple Silicon: 32K de contexto permiten pegar un modulo completo y recibir refactors o tests, y el soporte de tool calling heredado permite integrarlo con agentes.
- Procesado de documentos y correo con contexto medio (8K-32K): extraccion de entidades, resumenes y clasificacion en pipelines locales por privacidad.
- Prototipado rapido de agentes en desarrollo: la inferencia via `mlx_lm.generate` y la compatibilidad con `mlx-lm` permiten iterar sin infraestructura GPU.
- Analisis de logs y trazas de aplicaciones en portatiles de desarrollador: 32K de contexto cubren ficheros medianos y la calidad cercana a BF16 evita errores de parseo.
- Evaluacion offline de prompts y respuestas para investigacion en NLP: al ser Apache 2.0 y ejecutarse en local, se puede reproducir sin depender de APIs externas.
- Despliegue en Mac Studio (64-128 GB) como servidor de inferencia local para equipos pequenos, utilizando `mlx_lm` como backend HTTP.

## Benchmarks y rendimiento

El autor publica unicamente metricas de fidelidad frente al original BF16 en WikiText-2 y en un conjunto de prosa retenida. No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible para esta cuantizacion.

| Modelo | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 8,09 GB | 0,001196 | 97,73 % | 0,000872 | 97,99 % |
| Xylolabs MLX 4-bit (OBS) | 4,39 GB | 0,032929 | 91,15 % | 0,015313 | 93,55 % |

No se han publicado resultados de benchmarks de capacidad (razonamiento, codigo, matematicas) en la informacion disponible. Para esos datos habria que consultar la model card del modelo base Qwen/Qwen2.5-7B.

## Requisitos de hardware

- VRAM/unified memory: 8,09 GB de pesos; con overhead de KV cache y activaciones, 16 GB de memoria unificada en Mac (Air o mini) permiten contexto de 8K; 24 GB o mas permiten 32K segun la tabla del autor. En Mac Studio de 128-256 GB se puede servir con 32K sin problemas.
- GPU recomendadas: exclusivamente Apple Silicon (series M1, M2, M3 y M4, incluidos Max y Ultra). No esta pensado para CUDA/AMD GPU; para estas existen otras cuantizaciones.
- Cabe en consumer GPU: si, en cualquier Mac Apple Silicon. No aplica a RTX 4090 ni similares porque MLX usa Metal, no CUDA.
- Opciones de despliegue: `mlx-lm` (recomendado por el autor), servidor MLX-LM, y en general cualquier runtime compatible con MLX. Ollama y llama.cpp no pueden cargar pesos MLX; para esos casos habria que usar una cuantizacion GGUF equivalente.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependen del chip (M2 vs M3 Max) y del contexto. En M2 Max y contexto de 8K, con un modelo 7B en 8 bits y memory bandwidth alto, es razonable esperar decenas de tokens por segundo, pero no hay medicion oficial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-7B-MLX-8bit | 7B densos, 8-bit | 8K-32K segun RAM | Similar a BF16 (97,73 % top-1 en WikiText-2) | Apache 2.0 | Hugging Face, MLX |
| Xylolabs/Qwen2.5-7B-MLX-4bit (OBS) | 7B densos, 4-bit | 8K-32K | Inferior (91,15 % top-1) | Apache 2.0 | Hugging Face, MLX |
| Qwen/Qwen2.5-7B (BF16) | 7B densos | hasta 128K | Referencia | Apache 2.0 | Hugging Face, transformers / vLLM |
| Llama 3.1 8B Instruct | 8B densos | 128K | Comparable en categoria | Llama Community License | Hugging Face, amplio soporte |

La comparativa con Llama 3.1 8B es orientativa: no se han obtenido benchmarks cruzados en la informacion disponible. La ventaja de esta version es el peso reducido (8,09 GB frente a ~15 GB en BF16) con perdida minima, apta para Mac de 16 GB.

## Limitaciones y advertencias

- Es una cuantizacion: no se garantiza paridad exacta con el BF16 en tareas de razonamiento largo o codigo complejo, aunque la divergencia KL medida es muy baja.
- Sesgos: hereda los del modelo base Qwen2.5-7B, no evaluados en esta card.
- Alucinacion: no hay evaluacion especifica; el riesgo es el mismo que en el base (7B, no es un 30B o 70B).
- Idioma: la card no declara idiomas soportados; el uso en castellano es posible por herencia del base, pero no esta validado aqui.
- Contexto: la tabla de hardware solo avala 32K; usos por encima (hasta 128K del base) no estan validados y pueden provocar degradacion o consumo de memoria excesivo.
- Restricciones de licencia: Apache 2.0, sin restricciones comerciales mas alla del aviso de copyright.
- Plataforma: solo Apple Silicon. No se puede usar en servidores Linux con NVIDIA ni en Windows.
- El modelo no maneja vision, audio ni herramientas externas fuera del texto y tool calling heredado.
- Repositorio con 0 likes y 315 descargas a la fecha de la ficha: comunidad pequena, menos validacion externa que la cuantizacion oficial de Qwen o llama.cpp.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
- Cuantizacion 4-bit emparejada: https://huggingface.co/Xylolabs/Qwen2.5-7B-MLX-4bit
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/qwen2.5-7b-mlx-8bit/
- Repositorio `mlx-lm`: https://github.com/ml-explore/mlx-lm
- Repositorio del proyecto de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la card): https://huggingface.co/Xylolabs/Qwen2.5-7B-MLX-8bit/blob/main/BENCHMARKS.md
