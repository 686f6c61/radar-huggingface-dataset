# Xylolabs/Llama-3.2-3B-Instruct-MLX-3bit

## Resumen

Llama-3.2-3B-Instruct-MLX-3bit es una version cuantizada a 3 bits del modelo meta-llama/Llama-3.2-3B-Instruct, publicada por Xylolabs en formato MLX para su ejecucion en Apple Silicon. El modelo original es un transformer autorregresivo de 3.21B parametros desarrollado por Meta, optimizado para casos de uso conversacionales multilingues, incluyendo tareas de recuperacion agentica y resumen, con una ventana de contexto de 128k tokens en la version sin cuantizar.

La cuantizacion reduce el peso de los ficheros a 1.68 GB, lo que permite ejecutar el modelo en equipos con memoria unificada limitada. El autor publica metricas de divergencia KL frente a la referencia en BF16, con una perdida de calidad medible pero acotada (KL medio de 0.097 en WikiText-2 y 81.71% de acuerdo top-1 en datos held-out), lo que lo posiciona como una opcion de compromiso para entornos con restricciones de memoria.

La relevancia actual radica en la popularizacion de inferencia local en Mac mediante MLX, donde las cuantizaciones agresivas permiten desplegar modelos de 3B en portatiles sin GPU dedicada, a costa de una degradacion de calidad que el autor documenta de forma transparente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo con Grouped-Query Attention (GQA) y embeddings compartidos |
| Parametros totales | 3.21B (modelo base); cuantizado a 3 bits |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128k tokens en el modelo base; 8k tokens en versiones cuantizadas segun la model card de Meta |
| Tipos de cuantizacion | 3-bit (este repositorio); el autor publica tambien 4-bit, 6-bit y 8-bit |
| Idiomas soportados | Ingles, aleman, frances, italiano, portugues, hindi, espanol y thai (oficialmente); entrenado en un conjunto mas amplio |
| Licencia | Llama 3.2 Community License (licencia comercial personalizada) |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base Llama 3.2 3B es un transformer autorregresivo con atencion de consulta agrupada (GQA), que mejora la escalabilidad de la inferencia reduciendo el numero de cabezas KV. Utiliza embeddings compartidos entre la capa de entrada y la de salida. Fue entrenado con hasta 9 billones (9T) de tokens de una mezcla de datos publicos en linea, con fecha de corte de conocimiento en diciembre de 2023. La version instruct se alineo mediante fine-tuning supervisado (SFT) y aprendizaje por refuerzo con retroalimentacion humana (RLHF).

La cuantizacion a 3 bits se realizo con el framework MLX de Apple, disenado para ejecucion eficiente en chips de la serie M. El autor documenta metricas de divergencia KL frente a la referencia BF16 en tres conjuntos (WikiText-2, chat y held-out), lo que permite evaluar el impacto de la cuantizacion agresiva. El modelo cuantizado mantiene 81.71% de acuerdo top-1 en datos held-out y supera una verificacion de respuestas (7/7), aunque con una degradacion notable respecto a las versiones de 4, 6 y 8 bits.

## Capacidades

- Generacion de texto y conversacion multi-turno en modo instruccion.
- Razonamiento y respuesta a preguntas en contexto largo (hasta 8k tokens en la version cuantizada).
- Generacion de codigo y texto tecnico.
- Capacidades multilingues en los 8 idiomas oficialmente soportados, incluido el espanol.
- Uso previsto para tareas agenticas de recuperacion y resumen segun la model card de Meta.
- No dispone de vision, audio ni modo de razonamiento extendido (thinking mode) en esta variante de texto.
- Soporte de tool calling no documentado explicitamente en la informacion disponible.

## Casos de uso

- Asistentes conversacionales locales en Mac: el modelo puede gestionar dialogos multi-turno con hasta 8k tokens de contexto en un portatil Apple Silicon, gracias a su tamano de 1.68 GB que cabe en memoria unificada de 8 GB.
- Resumen de documentos: con 8k tokens de contexto, es adecuado para resumir articulos, correos o informes de longitud media en entornos sin conexion.
- Generacion de codigo asistida en editores locales: su tamano reducido permite integrarlo en flujos de autocompletado en IDE sin depender de la nube.
- Prototipado rapido de aplicaciones de chat: ideal para validar prompts y flujos conversacionales en desarrollo antes de escalar a modelos mayores.
- Traduccion y asistencia multilingue: soporta espanol, frances, aleman, italiano, portugues, hindi y thai, util para herramientas internas de traduccion.
- Educacion y tutoria offline: puede desplegarse en aulas o entornos con conectividad limitada para responder preguntas sobre material didactico.
- Extraccion de informacion estructurada: util para clasificar y resumir tickets o formularios en pipelines ligeros donde no se requiere maxima precision.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad frente a la referencia BF16 (no benchmarks estandar como MMLU o HumanEval):

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 1.68 GB | 0.097052 | 85.86% | 0.104113 | 86.78% | 0.112110 | 81.71% | 7/7 |
| Xylolabs MLX 4-bit | 1.85 GB | 0.037574 | 90.15% | 0.041731 | 91.31% | 0.050510 | 87.10% | no disponible |
| Xylolabs MLX 6-bit | 2.77 GB | 0.001929 | 97.65% | 0.002904 | 97.80% | 0.002717 | 96.71% | 7/7 |
| Xylolabs MLX 8-bit | 3.41 GB | 0.001313 | 98.14% | 0.001379 | 98.69% | 0.001863 | 97.75% | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 1.68 GB para los pesos en 3 bits, mas overhead de activaciones y cache KV; en la practica requiere entre 2 y 3 GB de memoria unificada.
- GPU recomendadas: chips Apple Silicon (serie M1, M2, M3, M4) con al menos 8 GB de memoria unificada; el formato MLX no esta pensado para GPU NVIDIA.
- Cabe en GPU consumer: si, en equipos Mac con memoria unificada de 8 GB o superior; no es directamente ejecutable en GPUs NVIDIA sin conversion previa a otro formato.
- Opciones de despliegue: mlx-lm (libreria oficial de Apple), mediante el comando `mlx_lm.generate --model Xylolabs/Llama-3.2-3B-Instruct-MLX-3bit --prompt "Hello"`. No compatible directamente con vLLM, llama.cpp, Ollama ni TGI sin conversion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs Llama-3.2-3B-Instruct MLX 3-bit | 3.21B | 8k (cuantizado) | 3-bit | 1.68 GB | Llama 3.2 Community | Hugging Face (MLX) |
| Xylolabs Llama-3.2-3B-Instruct MLX 4-bit | 3.21B | 8k (cuantizado) | 4-bit | 1.85 GB | Llama 3.2 Community | Hugging Face (MLX) |
| Xylolabs Llama-3.2-3B-Instruct MLX 8-bit | 3.21B | 8k (cuantizado) | 8-bit | 3.41 GB | Llama 3.2 Community | Hugging Face (MLX) |
| meta-llama/Llama-3.2-3B-Instruct (BF16) | 3.21B | 128k | 16-bit | ~6.4 GB | Llama 3.2 Community | Hugging Face |

La comparativa con modelos de otros fabricantes (Qwen, Gemma, Phi) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 3 bits degrada notablemente la calidad frente a la referencia BF16: el acuerdo top-1 cae al 81.71% en held-out, frente al 97.75% de la version 8-bit.
- El contexto efectivo se reduce a 8k tokens en las versiones cuantizadas, frente a 128k del modelo base.
- Riesgo de alucinacion inherente a modelos de 3B, especialmente en tareas de razonamiento complejo o conocimiento factual.
- Sesgos potenciales derivados de los datos de entrenamiento no documentados en detalle; la model card de Meta recomienda evaluar el despliegue de forma responsable.
- Restricciones de licencia: Llama 3.2 Community License incluye una politica de uso aceptable (USE_POLICY.md) que debe cumplirse; no es una licencia de codigo abierto estandar.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es portable directamente a GPUs NVIDIA o AMD.
- El modelo es estatico (entrenado con datos hasta diciembre de 2023) y no tiene acceso a informacion posterior.
- No se documentan capacidades de tool calling ni modo de razonamiento extendido para esta variante.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-3bit
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/llama-3.2-3b-instruct-mlx-3bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Licencia Llama 3.2: https://github.com/meta-llama/llama-models/blob/main/models/llama3_2/LICENSE
- Repositorio llama-recipes: https://github.com/meta-llama/llama-recipes
- Repositorio llama-models: https://github.com/meta-llama/llama-models/blob/main/README.md
- Referencia arXiv 2204.05149: https://arxiv.org/abs/2204.05149
- Referencia arXiv 2405.16406: https://arxiv.org/abs/2405.16406
