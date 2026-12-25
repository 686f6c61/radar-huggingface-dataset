# Xylolabs/Qwen3-8B-MLX-8bit

## Resumen

Xylolabs/Qwen3-8B-MLX-8bit es una cuantizacion en 8 bits del modelo Qwen/Qwen3-8B, empaquetada en formato MLX para su ejecucion en Apple Silicon mediante `mlx-lm`. El modelo original lo desarrolla el equipo Qwen, y Xylolabs (XylolabsInc) se encarga de convertir los pesos a MLX y cuantizarlos. El repositorio contiene un unico artefacto orientado a generacion de texto y conversacion, con un tamano total de 8,7 GB.

El problema que resuelve es practico: ejecutar un modelo de 8B en Mac con una perdida de calidad minima frente a los pesos BF16. Segun la tabla de exactitud incluida en la model card, la cuantizacion 8-bit de Xylolabs registra una divergencia KL de 0,000602 en WikiText-2 y un 98,82% de coincidencia top-1 con BF16, frente a valores como 0,051408 y 89,490% del variante 4-bit. Es relevante ahora porque permite desplegar el modelo de forma local en equipos Apple con memoria unificada, manteniendo el comportamiento del modelo base.

El modelo base Qwen3-8B pertenece a la familia Qwen3, orientada a razonamiento y uso conversacional, con soporte de modo de razonamiento ("thinking mode") activado por defecto y desactivable mediante configuracion de plantilla de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-8B); artefacto empaquetado para MLX |
| Parametros totales | No disponible en la informacion proporcionada (el recuento del repo no esta verificado y no se infiere del tamano de pesos) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 8-bit (MLX); el repositorio incluye variantes hermanas en 3-bit, 4-bit y 6-bit |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors para la libreria MLX (`mlx`, `safetensors`) |
| Tamano del repositorio | 8,7 GB |

## Arquitectura y entrenamiento

El artefacto es una conversion y cuantizacion de Qwen/Qwen3-8B a MLX con precision de 8 bits. Se apoya en la libreria MLX de Apple y en el framework `mlx-lm` para inferencia, y conserva la plantilla de chat del modelo base, incluyendo la opcion `enable_thinking`. La model card no detalla la arquitectura interna del modelo base (numero de capas, dimensiones ocultas, atencion) ni los datos de entrenamiento.

Sobre el proceso de conversion, la model card indica que Xylolabs convirtio los pesos a MLX y los cuantizo, con la licencia Apache 2.0 reproducida en `LICENSE` y los avisos pertinentes en `NOTICE`. Aporta una tabla de exactitud frente a BF16 sobre tres conjuntos: WikiText-2, Chat y Held-out. Para el 8-bit, los valores son KL 0,000602 / top-1 98,82% en WikiText-2, KL 0,000565 / top-1 99,10% en Chat y KL 0,000502 / top-1 99,06% en Held-out. El fichero CSV completo de referencia es `accuracy-by-size.csv` y el documento detallado de comparativas es `BENCHMARKS.md`.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline declarado (`text-generation`) y el tag `conversational`.
- Modo de razonamiento ("thinking") activado por defecto; puede desactivarse con `--chat-template-config '{"enable_thinking": false}'` en `mlx_lm.generate`.
- Razonamiento y seguimiento de instrucciones propios del modelo base Qwen3, segun su naturaleza.
- Ejecucion local en Apple Silicon mediante MLX y `mlx-lm`.
- Uso de la plantilla de chat del modelo base Qwen3.
- No se documentan en la informacion proporcionada capacidades de vision, audio, tool calling ni agentes.

## Casos de uso

- Inferencia local en Mac: ejecutar el modelo con `mlx_lm.generate` o `mlx_lm.chat` sobre Apple Silicon, aprovechando los 8,7 GB del artefacto para aprovechar la memoria unificada sin salida a red.
- Prototipado de asistentes conversacionales: usar `mlx_lm.chat --model Xylolabs/Qwen3-8B-MLX-8bit` como base para bots que requieran una perdida de calidad muy baja frente al modelo original (top-1 del 99,10% en el conjunto Chat).
- Evaluacion comparativa de cuantizaciones: emplear este repo junto con los variantes 3-bit, 4-bit y 6-bit de Xylolabs y los CSV de exactitud para decidir el equilibrio entre tamano (8,70 GB frente a 4,42 GB en 3-bit) y fidelidad.
- Generacion de texto de uso general en entornos privados: cuando los datos no pueden salir del equipo y no se dispone de una GPU dedicada, el formato MLX permite ejecutar el modelo en un Mac.
- Integracion en pipelines de desarrollo: la model card incluye un prompt para agentes de programacion y comandos de instalacion (`pip install mlx-lm==0.32.2`), lo que facilita su inclusion en scripts de automatizacion repetibles.
- Control de costes en inferencia: al ejecutarse en hardware propio y mantener un top-1 del 98,82% o superior segun el conjunto, sirve para tareas repetitivas de generacion sin coste por token.

## Benchmarks y rendimiento

La model card publica metricas de exactitud de la cuantizacion frente a BF16 (KL y coincidencia top-1):

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 8,70 GB | 0,000602 | 98,82% | 0,000565 | 99,10% | 0,000502 | 99,06% |
| Xylolabs MLX 6-bit | 6,655 GB | 0,002370 | 97,91% | - | - | 0,001966 | 98,27% |
| Xylolabs MLX 4-bit | 4,716887 GB | 0,051408 | 89,490% | 0,035699 | 93,127% | 0,041108 | 91,873% |
| Xylolabs MLX 3-bit | 4,419 GB | 0,115225 | 86,42% | - | - | 0,096281 | 87,94% |

No se han publicado resultados de benchmarks del tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM equivalente: no disponible como cifra oficial; el repositorio ocupa 8,7 GB, por lo que conviene reservar memoria unificada adicional para el contexto y el estado de inferencia.
- Hardware objetivo: Apple Silicon (chips M de Apple), dado que el formato es MLX.
- GPU discreta: no aplica de forma nativa; MLX esta orientado a silicio de Apple, no a A100, H100 ni RTX 4090.
- Encaje en GPU de consumo: no hay datos para GPU NVIDIA/AMD en la informacion proporcionada.
- Opciones de despliegue: `mlx-lm` version 0.32.2 (el prefijo `mlx_lm` de la model card menciona un 0.32.2, que probablemente se refiera a la version de la libreria), con comandos `mlx_lm.generate` y `mlx_lm.chat`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Cuantizacion | Tamano | WikiText-2 top-1 | Chat top-1 | Licencia |
|---|---|---:|---:|---:|---|
| Xylolabs/Qwen3-8B-MLX-8bit (este) | 8-bit MLX | 8,70 GB | 98,82% | 99,10% | Apache 2.0 |
| Xylolabs/Qwen3-8B-MLX-6bit | 6-bit MLX | 6,655 GB | 97,91% | - | Apache 2.0 |
| Xylolabs/Qwen3-8B-MLX-4bit | 4-bit MLX | 4,716887 GB | 89,490% | 93,127% | Apache 2.0 |
| Xylolabs/Qwen3-8B-MLX-3bit | 3-bit MLX | 4,419 GB | 86,42% | - | Apache 2.0 |

No se ofrecen comparativas frente a modelos de otros proveedores en la informacion disponible.

## Limitaciones y advertencias

- No se documentan sesgos, riesgos de alucinacion ni limitaciones linguisticas especificas en la model card.
- Al ser una cuantizacion de 8 bits, introduce una pequena divergencia frente a BF16 (KL 0,000602 en WikiText-2, top-1 98,82%), aunque mucho menor que las variantes de 4-bit y 3-bit.
- La ejecucion esta limitada a MLX/mlx-lm y a silicio de Apple; no se proporcionan pesos para otras arquitecturas en este repo.
- El recuento de parametros del repo no esta verificado; no deben inferirse cifras de parametros ni de VRAM a partir del tamano de los pesos.
- La lista de idiomas soportados figura como no disponible, por lo que no se puede confirmar la calidad multilingue.
- Licencia Apache 2.0 y avisos en `NOTICE`; revisar dichos textos antes de un despliegue comercial, ya que el autor indica que ha convertido y cuantizado los pesos.
- El modelo base es Qwen3-8B, y las condiciones originales de Qwen3 pueden afectar al uso derivado; verificar la licencia del modelo base.
- La model card menciona el modo de razonamiento activado por defecto; si no se desactiva, las respuestas pueden incluir etiquetas think adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3-8B-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3-8B-MLX-6bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3-8B-MLX-3bit
- Repositorio de origin: https://github.com/XylolabsInc/tensix-bfp-gptq
- mlx-lm: https://github.com/ml-explore/mlx-lm
- MLX: https://github.com/ml-explore/mlx
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/qwen3-8b-mlx-8bit/
- Fichero de exactitud: ./accuracy-by-size.csv (relativo al repo)
- Documento de benchmarks: ./BENCHMARKS.md (relativo al repo)
