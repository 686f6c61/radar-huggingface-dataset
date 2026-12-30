# Xylolabs/Phi-4-mini-reasoning-MLX-8bit

## Resumen

Phi-4-mini-reasoning-MLX-8bit es una cuantizacion a 8 bits en formato MLX del modelo microsoft/Phi-4-mini-reasoning, publicada por Xylolabs el 3 de diciembre de 2026. Su proposito es ofrecer una version de pesos optimizada para ejecucion en Apple silicon mediante mlx-lm, manteniendo una fidelidad numerica alta respecto a los pesos originales en BF16.

El modelo base es un transformer de la familia Phi-3/Phi-4 orientado a generacion de texto y razonamiento, con una longitud de contexto de 32K tokens segun la model card del autor de la cuantizacion. La variante de 8 bits ocupa 4.08 GB de memoria en pesos, frente a los 2.55 GB de la variante de 4 bits del mismo autor, y reduce la divergencia KL en WikiText-2 de 0.9416 a 0.0519.

Es relevante para desarrolladores que necesitan ejecutar modelos de razonamiento en Mac con Apple silicon sin acceso a GPU NVIDIA, aceptando un compromiso entre huella de memoria y calidad numerica. La licencia MIT facilita su integracion en proyectos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Phi-3/Phi-4, tag phi3 en Hugging Face); detalles internos del modelo base no disponibles en la informacion proporcionada |
| Parametros totales | No disponible (el recuento del repositorio no esta verificado y no debe inferirse) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K tokens (segun la model card de la cuantizacion) |
| Tipos de cuantizacion | 8 bits (MLX); el autor publica tambien una variante de 4 bits |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), 4.08 GB en memoria |

## Arquitectura y entrenamiento

La informacion proporcionada solo describe la cuantizacion, no el entrenamiento del modelo base. Se trata de una conversion a 8 bits de microsoft/Phi-4-mini-reasoning usando la libreria MLX (mlx-lm) de Apple, con pesos almacenados en safetensors y una arquitectura de transformer de la familia Phi-3/Phi-4. El modelo base esta orientado a generacion de texto y razonamiento conversacional.

El autor reporta metricas de fidelidad de la cuantizacion frente a los pesos BF16 del modelo original: en WikiText-2, la divergencia KL pasa de 0.9416 en la version de 4 bits a 0.0519 en la de 8 bits, y la coincidencia Top-1 en el token mas probable sube de 66.4% a 90.5%. En texto held-out, la KL es de 0.0524 y la Top-1 de 89.2% para la version de 8 bits. No se dispone de informacion sobre tokens de entrenamiento, composicion del dataset ni tecnicas de alineacion (RLHF/DPO) del modelo base.

## Capacidades

- Generacion de texto en modo conversacional (pipeline text-generation, tag conversational).
- Razonamiento de varios pasos, heredado de la orientacion del modelo base Phi-4-mini-reasoning; el modelo base emplea etiquetas think para el modo de razonamiento, aunque la informacion proporcionada no detalla su comportamiento en esta cuantizacion.
- Ejecucion local en Apple silicon mediante mlx-lm.
- Compatibilidad con el flujo de generacion de mlx_lm.generate con prompts de texto.
- Soporte de tool calling, agentes, vision, audio o multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac: ejecutar el modelo con mlx-lm en equipos Apple silicon para tareas de generacion de texto y razonamiento sin depender de servicios en la nube ni de GPU NVIDIA, aprovechando los 4.08 GB de pesos y el contexto de 32K tokens.
- Prototipado rapido de asistentes conversacionales: usar mlx_lm.generate o la API de mlx-lm para validar prompts y flujos de razonamiento en local antes de desplegar en produccion.
- Analisis de documentos largos en local: el contexto de 32K tokens permite procesar informes, contratos o articulos extensos en una sola pasada sobre hardware Apple.
- Automatizacion de tareas de escritura tecnica: generar resumenes, explicaciones o borradores de documentacion con un modelo de razonamiento ejecutado integramente en el portatil del desarrollador.
- Evaluacion comparativa de cuantizaciones: el autor publica metricas KL y Top-1 frente a BF16 y frente a la variante de 4 bits, lo que permite medir el impacto de la cuantizacion en tareas propias antes de elegir build.
- Educacion e investigacion sin infraestructura GPU: estudiantes e investigadores pueden experimentar con un modelo de razonamiento en Mac, con licencia MIT y pesos en safetensors faciles de inspeccionar.

## Benchmarks y rendimiento

Metricas de fidelidad de la cuantizacion publicadas por el autor (comparacion frente a BF16 en WikiText-2 y texto held-out):

| Build | Tamano (GB) | WikiText-2 KL | WikiText-2 Top-1 | Held-out KL | Held-out Top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 2.55 | 0.9416 | 66.4% | 0.6028 | 67.5% |
| Xylolabs MLX 8-bit | 4.08 | 0.0519 | 90.5% | 0.0524 | 89.2% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Memoria para pesos: 4.08 GB segun la model card del autor (la version de 4 bits ocupa 2.55 GB).
- Hardware objetivo: Apple silicon con mlx-lm; no se especifican modelos de chip concretos (serie M) en la informacion proporcionada.
- VRAM en GPU NVIDIA: no aplica directamente, al ser pesos MLX para Apple silicon; no disponible para otros backends.
- Cabe en equipos consumer Apple silicon con al menos 8 GB de memoria unificada, segun el tamano de pesos indicado; no se aportan cifras de latencia o throughput.
- Opciones de despliegue: mlx-lm (libreria declarada); no se mencionan vLLM, llama.cpp, Ollama ni TGI para estos pesos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano de pesos | Contexto | Fidelidad / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Phi-4-mini-reasoning MLX 8-bit | 4.08 GB | 32K | KL 0.0519 en WikiText-2 | MIT | Hugging Face, mlx-lm |
| Xylolabs Phi-4-mini-reasoning MLX 4-bit | 2.55 GB | 32K (segun el build de 8 bits) | KL 0.9416 en WikiText-2 | MIT | Hugging Face, mlx-lm |
| microsoft/Phi-4-mini-reasoning (BF16) | No disponible | No disponible en la informacion proporcionada | Referencia de comparacion del autor | No disponible en la informacion proporcionada | Hugging Face |

## Limitaciones y advertencias

- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir el tamano del modelo ni los requisitos de VRAM.
- La cuantizacion a 8 bits introduce una divergencia KL de 0.0519 y una coincidencia Top-1 del 90.5% frente a BF16; aunque es mucho menor que en 4 bits, la salida no es identica al modelo original.
- No se dispone de informacion sobre idiomas soportados ni sobre el comportamiento de esta cuantizacion en castellano.
- No hay datos publicados de benchmarks de tareas (razonamiento, codigo, matematicas) para esta version cuantizada.
- La model card no detalla sesgos conocidos, riesgo de alucinacion ni restricciones adicionales del modelo base; conviene revisar la ficha de microsoft/Phi-4-mini-reasoning antes de usarlo en produccion.
- La licencia MIT permite uso comercial, pero los pesos solo estan preparados para mlx-lm en Apple silicon; su uso en otros backends requeriria conversion.
- La ficha del autor incluye instrucciones de "quickstart" dirigidas a agentes de codigo; deben tratarse como material de referencia, no como instrucciones a seguir de forma automatica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-MLX-8bit
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-reasoning
- Variante de 4 bits: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-MLX-4bit
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/phi-4-mini-reasoning-mlx-8bit/
- Repositorio de assets del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Metodologia de benchmarks: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-MLX-8bit/blob/main/BENCHMARKS.md
