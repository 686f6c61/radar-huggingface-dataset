# Xylolabs/Qwen2.5-7B-Instruct-1M-MLX-8bit

## Resumen

Xylolabs/Qwen2.5-7B-Instruct-1M-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo Qwen2.5-7B-Instruct-1M de Alibaba Qwen, pensada para ejecucion local eficiente en hardware Apple Silicon (chips de la serie M). El modelo base es un transformer decoder-only de 7.000 millones de parametros con una ventana de contexto extendida a 1 millon de tokens, orientado a generacion de texto conversacional e instrucciones. Esta version concreta aplica cuantizacion afina de 8 bits con grupo de 64 (g=64) y mantiene normas, escalas y sesgos en BF16, lo que reduce el peso del repositorio a 8,1 GB manteniendo una fidelidad muy alta respecto a la referencia BF16.

La relevancia de esta ficha radica en que ofrece una alternativa practica para desarrolladores que quieren desplegar un modelo de 7B con contexto de 1M en un MacBook o Mac Studio, sin depender de GPUs dedicadas. Segun la model card, la cuantizacion de 8 bits alcanza una divergencia KL media de 0,001335 y una tasa de acuerdo top-1 del 97,58 % frente a la referencia BF16 en WikiText-2, lo que la situa como una opcion casi sin perdida perceptible de calidad frente al modelo original.

El modelo se publica bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales, y se distribuye en formato safetensors compatible con la libreria mlx y con ml-explore/mlx-lm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 7B (modelo base Qwen2.5-7B-Instruct-1M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1M tokens en el modelo base; en esta cuantizacion MLX la model card indica contexto practico de 8K con 16 GB de memoria unificada y 32K con 24 GB o mas |
| Tipos de cuantizacion | 8-bit affine con grupo g=64, normas/escalas/sesgos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-7B-Instruct-1M es un transformer decoder-only de la familia Qwen2, con atencion causal estandar y 7.000 millones de parametros. La variante "1M" de Qwen2.5 extiende la ventana de contexto hasta 1 millon de tokens mediante tecnicas de escalado de posiciones (RoPE) y ajuste especifico para contextos largos. El modelo ha sido ajustado con instrucciones (Instruct) y, segun la documentacion publica de Qwen, combina datos de preentrenamiento multilingues con fases de ajuste supervisado y optimizacion por preferencias.

Esta publicacion concreta de Xylolabs no reentrena el modelo: aplica cuantizacion de 8 bits en MLX sobre los pesos del checkpoint Qwen/Qwen2.5-7B-Instruct-1M (revision e28526f7). La cuantizacion usa cuantizacion afina con grupo de 64 y mantiene las normas, escalas y sesgos en BF16 para preservar la precision numerica en las capas mas sensibles. La evaluacion de fidelidad se realizo midiendo divergencia KL media y acuerdo top-1 frente a la referencia BF16 en WikiText-2 y en prosa retenida.

## Capacidades

- Generacion de texto conversacional y seguimiento de instrucciones en un solo turno y multi-turno.
- Razonamiento y resolucion de problemas de complejidad media, incluyendo matematicas basicas y logicas.
- Generacion y comprension de codigo en varios lenguajes.
- Manejo de contextos muy largos en el modelo base (hasta 1M tokens), aunque en esta cuantizacion MLX el contexto practico depende de la memoria unificada disponible (8K con 16 GB, 32K con 24 GB o mas segun la model card).
- Soporte de conversaciones con rol de sistema, usuario y asistente.
- Capacidades multilingues heredadas del modelo base (idiomas concretos no disponibles en la informacion proporcionada).
- No se ha documentado en esta publicacion soporte explicito de tool calling, function calling, vision, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Asistente local en MacBook: ejecucion de un chatbot conversacional de 7B con cuantizacion de 8 bits en un MacBook Air o Mac mini con 16 GB de memoria unificada, usando mlx_lm.generate como interfaz de linea de comandos. La cuantizacion 8-bit mantiene calidad casi identica a BF16 (KL 0,0013) y cabe en memoria sin necesidad de GPU dedicada.
- Procesamiento de documentos largos en local: con 24 GB o mas de memoria unificada y el contexto extendido del modelo base, se pueden analizar contratos, informes o transcripciones extensas directamente en un Mac Studio sin enviar datos a la nube.
- Generacion de codigo en entornos de desarrollo para macOS: integracion del modelo en editores o scripts locales para autocompletado, explicacion de fragmentos y refactorizacion, aprovechando la licencia Apache 2.0 para uso comercial.
- Prototipado de aplicaciones conversacionales: uso del modelo como backend de pruebas en una app macOS o en un servidor local para validar prompts y flujos antes de migrar a un despliegue en GPU.
- Investigacion en cuantizacion y fidelidad: comparacion de la cuantizacion 8-bit de Xylolabs (KL 0,001335) frente a la 4-bit OBS (KL 0,028371) publicada por el mismo autor, como caso de estudio de compromisos entre tamano y calidad.
- Analisis de texto y resumenes en flujos de trabajo offline: procesamiento por lotes de correos, articulos o notas en un Mac mini con 16 GB, donde el modelo 8-bit reduce el consumo de memoria un 50 % respecto a BF16 aproximadamente.
- Educacion y demostraciones: ejecucion de un modelo instructivo de 7B en aulas o talleres con hardware Apple, sin necesidad de infraestructura de GPU.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de cuantizacion frente a la referencia BF16 (no benchmarks de tareas como MMLU o HumanEval). Los datos disponibles son:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 8,09 GB | 0,001335 | 97,58 % | 0,001089 | 98,08 % |
| Xylolabs MLX 4-bit (OBS) | 4,39 GB | 0,028371 | 91,71 % | 0,021682 | 93,14 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada recomendada segun la model card: 16 GB para contexto de 8K; 24 GB, 36 GB, 48 GB, 64 GB, 128 GB o 256 GB para contexto de 32K.
- Tamano del repositorio: 8,1 GB, por lo que el modelo cabe en un MacBook Air o Mac mini con 16 GB de memoria unificada.
- GPU recomendadas: hardware Apple Silicon (MacBook Air, MacBook Pro, Mac mini, Mac Studio, Mac Studio Ultra). No esta pensado para GPUs NVIDIA o AMD, ya que usa el formato MLX.
- Opciones de despliegue: libreria mlx y ml-explore/mlx-lm; comando de ejemplo `mlx_lm.generate --model Xylolabs/Qwen2.5-7B-Instruct-1M-MLX-8bit --prompt "Hello"`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-7B-Instruct-1M-MLX-8bit | 7B | 1M (base); 8K-32K practico en MLX | 8-bit affine g=64 | 8,09 GB | Apache 2.0 | Hugging Face, MLX |
| Xylolabs/Qwen2.5-7B-Instruct-1M-MLX-4bit | 7B | 1M (base); practico segun memoria | 4-bit OBS | 4,39 GB | Apache 2.0 | Hugging Face, MLX |
| Qwen/Qwen2.5-7B-Instruct-1M (BF16) | 7B | 1M | BF16 | no disponible en la informacion | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base publicadas por Xylolabs y al modelo original de Qwen. No se dispone de datos comparativos con otros modelos de 7B en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion de 8 bits introduce una divergencia KL media de 0,001335 frente a BF16; aunque es baja, no es cero y puede acumularse en tareas sensibles a precision numerica.
- El contexto practico en MLX esta limitado por la memoria unificada (8K con 16 GB, 32K con 24 GB o mas), muy por debajo del contexto de 1M del modelo base; no se debe asumir que el modelo cuantizado soporte 1M en hardware consumer.
- El modelo esta restringido al ecosistema MLX y hardware Apple Silicon; no es directamente ejecutable en GPUs NVIDIA/AMD sin conversion adicional.
- Riesgo de alucinacion y sesgos heredados del modelo base Qwen2.5-7B-Instruct-1M; no se documentan evaluaciones de sesgo ni de seguridad en la informacion disponible.
- Idiomas soportados no disponibles en la informacion proporcionada; conviene validar el comportamiento en castellano antes de usarlo en produccion.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento extendido en esta publicacion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5 tiene sus propios terminos que conviene revisar.
- El recuento de parametros de la ficha de Hugging Face esta sin verificar; no se deben inferir tamanos de pesos ni VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-1M-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct-1M
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-1M-MLX-4bit
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen2.5-7b-instruct-1m-mlx-8bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
