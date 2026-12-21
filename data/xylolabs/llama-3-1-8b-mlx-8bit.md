# Xylolabs/Llama-3.1-8B-MLX-8bit

## Resumen

Llama-3.1-8B-MLX-8bit es una cuantizacion en 8 bits del modelo base Llama-3.1-8B de Meta, publicada por Xylolabs y empaquetada especificamente para la libreria MLX de Apple (mlx-lm), orientada a la ejecucion local en hardware de silicio de Apple. Se trata de pesos base, no ajustados por instrucciones, convertidos y cuantizados por Xylolabs con precision afin de 8 bits y escalas en float16.

El modelo resuelve el problema de desplegar un LLM de 8.000 millones de parametros en equipos Apple (Mac con Apple Silicon) con una perdida de calidad minima respecto al modelo original en BF16: segun la propia model card, la divergencia KL frente a BF16 es de 0,000610 en WikiText-2 y la coincidencia top-1 es del 98,19 %, con un tamano de checkpoint de 8,54 GB. Es relevante porque permite inferencia local de un modelo de la familia Llama 3.1 con contexto largo sin depender de GPUs NVIDIA ni de servicios en la nube.

La ficha se basa en la informacion publicada en Hugging Face y en la model card del autor; los datos no presentes se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.1), cuantizado a 8 bits en formato MLX |
| Parametros totales | 8B (modelo base Llama-3.1-8B; recuento de parametros no verificado en el repo) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.1 soporta 128K tokens, dato no confirmado en la model card) |
| Tipos de cuantizacion | 8 bits afin con tamanos de grupo mixtos (32, 64 y 128) y escalas, sesgos y normas en float16; existe tambien una variante MLX 4-bit y una GGUF del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Llama 3.1 Community License (con Acceptable Use Policy) |
| Formato de pesos | safetensors en formato MLX (libreria mlx-lm); tamano del repo 8,6 GB |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint base `meta-llama/Llama-3.1-8B` (referencia de commit `d04e592b` citada en la model card). La arquitectura subyacente es la de Llama 3.1: transformer decoder-only denso de 8.000 millones de parametros, con atencion por grupos (GQA) y tokenizador BPE de Llama 3. No se ha realizado ajuste por instrucciones ni alineamiento adicional: son pesos base.

La innovacion tecnica de esta publicacion es el proceso de cuantizacion: pesos en 8 bits afin con tamanos de grupo mixtos (32, 64 y 128), escalas, sesgos y normas en float16, y una reconstruccion de los pesos 8-bit mediante OBS/GPTQ segun el changelog del 7 de diciembre de 2026. El autor publica metricas de fidelidad frente al mismo modelo en BF16: divergencia KL de 0,000610 y coincidencia top-1 del 98,19 % en WikiText-2 (80 fragmentos de 512 tokens), y KL de 0,000529 con top-1 del 98,39 % en texto held-out (40 fragmentos de 512 tokens). No se dispone de informacion sobre el dataset de entrenamiento original de Llama 3.1 en la informacion proporcionada.

## Capacidades

- Generacion de texto autoregresiva en ingles y otros idiomas (idiomas exactos no disponibles).
- Modelo base sin ajuste por instrucciones: no esta optimizado para seguir instrucciones ni para conversacion por defecto; requiere prompting de continuacion o un ajuste posterior.
- Razonamiento, codigo y matematicas heredados de Llama 3.1-8B, aunque no se publican evaluaciones especificas en la model card.
- Soporte de tool calling / function calling: no disponible en esta variante base (las capacidades de tool calling de Llama 3.1 se asocian a las variantes instruct).
- Soporte de agentes y razonamiento multi-paso: no disponible en esta variante base.
- Capacidades multilingues: no disponibles como dato verificado.
- Ejecucion nativa en Apple Silicon mediante MLX (mlx-lm), con cuantizacion 8-bit que reduce el peso del checkpoint a 8,54 GB.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el modelo se ejecuta con `mlx_lm.generate` sobre chips M-series, aprovechando la aceleracion de MLX y un checkpoint de 8,54 GB que cabe en la memoria unificada de equipos de 16 GB o mas.
- Prototipado de aplicaciones de generacion de texto en desarrollo: al ser un modelo base, es adecuado para experimentar con tecnicas de prompting de continuacion, few-shot y evaluacion de fidelidad de cuantizacion antes de pasar a una variante instruct.
- Fine-tuning posterior en local: los pesos cuantizados en MLX permiten adaptar el modelo a dominios concretos con herramientas de MLX en equipos Apple, sin necesidad de GPUs dedicadas.
- Evaluacion comparativa de cuantizaciones: el autor publica metricas de KL y top-1 frente a BF16 y frente a su variante 4-bit, lo que lo convierte en una referencia practica para medir el impacto de la cuantizacion en tareas reales.
- Servicio de generacion de texto en entornos sin GPU NVIDIA: al usar MLX, se puede integrar en pipelines de inferencia en macOS o en servidores con Apple Silicon, evitando dependencias de CUDA.
- Investigacion sobre fidelidad de cuantizacion: los datos de WikiText-2 y held-out permiten reproducir experimentos de divergencia KL entre precisiones y tamanos de grupo.
- Generacion de texto en aplicaciones de escritorio para macOS: el formato MLX y la libreria mlx-lm facilitan la integracion en apps nativas con memoria unificada compartida entre CPU y GPU.

## Benchmarks y rendimiento

La model card no incluye benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Los unicos datos publicados son metricas de fidelidad de cuantizacion frente al modelo en BF16:

| Modelo | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 8,54 GB | 0,000610 | 98,19 % | 0,000529 | 98,39 % |
| Xylolabs MLX 4-bit | 4,64 GB | 0,037686 | 90,657 % | 0,025261 | 91,382 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el checkpoint ocupa 8,54 GB; con overhead de ejecucion en MLX se recomienda al menos 16 GB de memoria unificada en Apple Silicon para contexto moderado.
- GPU recomendadas: chips Apple M-series (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con memoria unificada suficiente; no es compatible de forma nativa con GPUs NVIDIA porque el formato es MLX.
- Cabe en consumer GPU: si, en equipos Apple con 16 GB o mas de memoria unificada; en GPUs NVIDIA consumer no aplica directamente por el formato MLX (habria que usar la variante GGUF del mismo autor).
- Opciones de despliegue: mlx-lm (version 0.32.2 citada en la model card), con `mlx_lm.generate`; el autor ofrece tambien una variante GGUF para llama.cpp/Ollama y una variante MLX 4-bit.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Llama-3.1-8B-MLX-8bit | 8B | no disponible | KL 0,000610 / top-1 98,19 % (WikiText-2 vs BF16) | Llama 3.1 Community License | Hugging Face, formato MLX |
| Xylolabs/Llama-3.1-8B-MLX-4bit | 8B | no disponible | KL 0,037686 / top-1 90,657 % (WikiText-2 vs BF16) | Llama 3.1 Community License | Hugging Face, formato MLX |
| Xylolabs/Llama-3.1-8B-GGUF | 8B | no disponible | no disponible | Llama 3.1 Community License | Hugging Face, formato GGUF |
| meta-llama/Llama-3.1-8B (BF16) | 8B | 128K (segun documentacion de Llama 3.1) | referencia BF16 | Llama 3.1 Community License | Hugging Face, safetensors |

## Limitaciones y advertencias

- Es un modelo base, no ajustado por instrucciones: no responde de forma fiable a instrucciones conversacionales sin prompting adecuado o sin un ajuste posterior.
- Riesgo de alucinacion inherente a los modelos de 8B en tareas de conocimiento abierto; no hay evaluaciones publicadas que lo cuantifiquen.
- Sesgos conocidos: no se documentan en la model card; hereda los sesgos del modelo base Llama 3.1-8B.
- Limitaciones de contexto e idioma: no se especifican en la informacion proporcionada; el contexto maximo debe verificarse en la documentacion de Llama 3.1.
- Restricciones de licencia: Llama 3.1 Community License y Acceptable Use Policy; el uso comercial esta sujeto a los terminos de dicha licencia, incluida la clausula de 700 millones de usuarios mensuales y las restricciones de la politica de uso aceptable.
- Caveat de produccion: el formato MLX solo es ejecutable de forma nativa en Apple Silicon; para despliegues en servidores x86 con GPU NVIDIA hay que usar la variante GGUF o convertir los pesos.
- La cuantizacion 8-bit introduce una divergencia minima pero no nula frente a BF16 (KL 0,000610 en WikiText-2); en tareas sensibles a la precision conviene validar con datos propios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-MLX-8bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Llama-3.1-8B-MLX-4bit
- Variante GGUF: https://huggingface.co/Xylolabs/Llama-3.1-8B-GGUF
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/llama-3.1-8b-mlx-8bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de herramientas de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Fichero de benchmarks completo: https://huggingface.co/Xylolabs/Llama-3.1-8B-MLX-8bit/blob/main/BENCHMARKS.md
- Fichero de precision por tamano: https://huggingface.co/Xylolabs/Llama-3.1-8B-MLX-8bit/blob/main/accuracy-by-size.csv
