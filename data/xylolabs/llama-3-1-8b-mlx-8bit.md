# Xylolabs/Llama-3.1-8B-MLX-8bit

## Resumen

Llama-3.1-8B-MLX-8bit es una cuantizacion en 8 bits del modelo base meta-llama/Llama-3.1-8B, publicada por Xylolabs en formato MLX para su uso con la libreria mlx-lm en hardware de Apple Silicon. No es un modelo nuevo ni un ajuste fino: se trata de los pesos base (no instruction-tuned) de Llama 3.1 8B convertidos y comprimidos con precision de 8 bits afina (grupos mixtos de 32, 64 y 128) y escalas, sesgos y normas en float16.

El modelo resuelve un problema practico de despliegue: ejecutar un transformer de 8.000 millones de parametros en Macs con memoria unificada, reduciendo el peso del checkpoint a 8,54 GB frente a los aproximadamente 16 GB del BF16 original, y con una perdida de fidelidad muy baja medida frente al mismo modelo en BF16 (KL de 0,000610 en WikiText-2 y 98,19 % de coincidencia top-1). Es relevante ahora porque el ecosistema MLX de Apple permite inferencia nativa y eficiente en chips M-series, y esta variante ofrece una alternativa de 8 bits reconstruida con OBS/GPTQ frente a cuantizaciones mas agresivas de 4 bits.

La ficha se centra en caracteristicas verificables del repositorio: tamano del checkpoint, esquema de cuantizacion, metricas de fidelidad frente a BF16, licencia y metodo de ejecucion. No se dispone de informacion sobre idiomas soportados ni de resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K) en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), cuantizado a 8 bits |
| Parametros totales | 8.000 millones (base: meta-llama/Llama-3.1-8B); recuento no verificado |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.1 8B soporta hasta 128K tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | 8 bits afina con grupos mixtos de 32, 64 y 128; escalas, sesgos y normas en float16; reconstruido con OBS/GPTQ |
| Idiomas soportados | no disponible |
| Licencia | Llama 3.1 Community License (con Acceptable Use Policy) |
| Formato de pesos | safetensors en formato MLX (libreria mlx, pipeline text-generation) |

Tamano del repositorio: 8,6 GB. Tamano del checkpoint 8-bit: 8,54 GB.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Llama 3.1 8B: un transformer decoder-only denso con atencion por grupos (GQA) y normalizacion RMSNorm, entrenado originalmente por Meta. Sobre esos pesos base, Xylolabs no realiza entrenamiento adicional; aplica un proceso de conversion a MLX y cuantizacion a 8 bits. La cuantizacion emplea precision afina con tamanos de grupo mixtos (32, 64 y 128) y mantiene escalas, sesgos y normas en float16 para preservar la precision numerica en las capas mas sensibles.

Segun la model card, la version 8-bit se reconstruyo el 7 de diciembre de 2026 con una tecnica OBS/GPTQ, lo que indica un metodo de cuantizacion post-entrenamiento basado en compensacion de errores (OBS, Optimal Brain Surgeon) y GPTQ para minimizar la divergencia respecto al modelo original. La fidelidad se evalua frente al mismo modelo en BF16 (meta-llama/Llama-3.1-8B@d04e592b): divergencia KL de 0,000610 y coincidencia top-1 del 98,19 % en WikiText-2 (80 fragmentos de 512 tokens), y KL de 0,000529 con top-1 del 98,39 % en texto retenido (40 fragmentos de 512 tokens). No se dispone de informacion sobre datos de entrenamiento originales, RLHF/DPO ni innovaciones adicionales mas alla del esquema de cuantizacion.

## Capacidades

- Generacion de texto autoregresiva con pesos base (no instruction-tuned), orientada a continuacion de prompts y tareas de modelado de lenguaje.
- Razonamiento y conocimiento general heredados de Llama 3.1 8B (sin datos de benchmarks en la informacion disponible).
- Generacion de codigo y matematicas como capacidades del modelo base, sin evaluacion publicada en esta ficha.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada (los pesos base no incorporan el ajuste de instrucciones de Llama 3.1 Instruct).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas en el repositorio).
- Capacidades especiales (vision, audio, modo thinking): no disponibles; es un modelo exclusivamente de texto.

## Casos de uso

- Continuacion de texto y autocompletado en local: con 8,54 GB de checkpoint, el modelo puede ejecutarse en Macs con memoria unificada suficiente mediante mlx-lm para tareas de generacion de texto sin depender de la nube.
- Prototipado de aplicaciones de lenguaje natural en Apple Silicon: sirve como modelo base para experimentar con prompts y pipelines en chips M-series usando la libreria mlx, aprovechando la aceleracion nativa.
- Evaluacion de fidelidad de cuantizacion: el repositorio incluye metricas KL y top-1 frente a BF16, por lo que puede usarse como referencia para comparar estrategias de cuantizacion (8-bit frente a 4-bit) en proyectos de despliegue.
- Generacion de codigo en entornos locales de desarrollo: al ser un modelo base de 8B, puede emplearse en tareas de continuacion de codigo, aunque sin ajuste de instrucciones requiere prompts bien estructurados.
- Base para ajuste fino posterior: al conservar los pesos base sin sesgo de instrucciones, es adecuado como punto de partida para fine-tuning con datos propios antes de cuantizar de nuevo.
- Despliegue en portatiles con memoria limitada: la version 8-bit reduce el peso a 8,54 GB, lo que facilita ejecutar el modelo en equipos con 16-32 GB de memoria unificada donde el BF16 completo resultaria mas ajustado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card si publica metricas de fidelidad de cuantizacion frente al mismo modelo en BF16:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Texto retenido KL | Texto retenido top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 8,54 GB | 0,000610 | 98,19 % | 0,000529 | 98,39 % |
| Xylolabs MLX 4-bit | 4,643319 GB | 0,037686 | 90,657 % | 0,025261 | 91,382 % |

Evaluacion realizada frente a meta-llama/Llama-3.1-8B@d04e592b en BF16, con 80 fragmentos de 512 tokens en WikiText-2 y 40 fragmentos de 512 tokens en texto retenido, con token BOS 128000 por fragmento.

## Requisitos de hardware

- VRAM/memoria estimada: el checkpoint pesa 8,54 GB; se recomienda al menos 10-12 GB de memoria unificada libre para inferencia con overhead de KV cache y buffers.
- GPU recomendadas: hardware Apple Silicon (chips M-series) con soporte MLX; la model card no especifica modelos concretos.
- GPU consumer: no se indica compatibilidad con GPUs NVIDIA/AMD, ya que el formato es MLX y depende de Apple Silicon; no hay datos sobre ejecucion en RTX 4090 u otras.
- Opciones de despliegue: mlx-lm (version 0.32.2 segun la model card), con comando `mlx_lm.generate --model Xylolabs/Llama-3.1-8B-MLX-8bit --prompt "..."`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este repositorio (existe una variante GGUF aparte).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Llama-3.1-8B-MLX-8bit | 8B (recuento no verificado) | no disponible | KL 0,000610 / top-1 98,19 % frente a BF16 (WikiText-2) | Llama 3.1 Community License | Hugging Face, formato MLX (8,54 GB) |
| Xylolabs/Llama-3.1-8B-MLX-4bit | 8B (recuento no verificado) | no disponible | KL 0,037686 / top-1 90,657 % frente a BF16 | Llama 3.1 Community License | Hugging Face, formato MLX (4,64 GB) |
| meta-llama/Llama-3.1-8B | 8B | no disponible en esta ficha | referencia BF16 | Llama 3.1 Community License | Hugging Face |
| Xylolabs/Llama-3.1-8B-GGUF | 8B (recuento no verificado) | no disponible | no disponible | Llama 3.1 Community License | Hugging Face, formato GGUF |

## Limitaciones y advertencias

- Al ser pesos base sin ajuste de instrucciones, el modelo no sigue instrucciones de forma nativa ni esta optimizado para dialogos; requiere prompts de continuacion o un fine-tuning posterior.
- Riesgo de alucinacion: como cualquier modelo de lenguaje de 8B, puede generar contenido incorrecto; no hay evaluaciones de fidelidad factual en la informacion disponible.
- Sesgos conocidos: no se documentan en la ficha; los sesgos del modelo base Llama 3.1 8B se heredan sin modificacion.
- Limitaciones de contexto e idioma: no se especifica la ventana de contexto efectiva tras la cuantizacion ni los idiomas soportados en la informacion proporcionada.
- Restricciones de licencia: Llama 3.1 Community License y Acceptable Use Policy; el uso comercial esta sujeto a los terminos de dicha licencia, no es una licencia permisiva tipo Apache/MIT.
- Dependencia de plataforma: el formato MLX esta orientado a Apple Silicon; para otros entornos conviene usar la variante GGUF o los pesos originales.
- Precaucion de produccion: no se han publicado datos de latencia, throughput ni benchmarks de tareas; conviene validar el rendimiento en el hardware objetivo antes de desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-MLX-8bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Llama-3.1-8B-MLX-4bit
- Variante GGUF: https://huggingface.co/Xylolabs/Llama-3.1-8B-GGUF
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/llama-3.1-8b-mlx-8bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio Tensix BFP GPTQ de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Metricas completas (CSV): https://huggingface.co/Xylolabs/Llama-3.1-8B-MLX-8bit/blob/main/accuracy-by-size.csv
- Informe de benchmarks: https://huggingface.co/Xylolabs/Llama-3.1-8B-MLX-8bit/blob/main/BENCHMARKS.md
