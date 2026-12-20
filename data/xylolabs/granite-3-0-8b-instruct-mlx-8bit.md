# Xylolabs/granite-3.0-8b-instruct-MLX-8bit

## Resumen

`Xylolabs/granite-3.0-8b-instruct-MLX-8bit` es una cuantización de 8 bits en formato MLX del modelo `ibm-granite/granite-3.0-8b-instruct` de IBM, publicada por Xylolabs. Está pensada para ejecutar el modelo base en Apple Silicon mediante la librería `mlx` y `mlx-lm`, aprovechando la memoria unificada de los chips de Apple. El modelo base es un transformer causal de 8.000 millones de parámetros, ajustado para instrucciones y conversación.

La relevancia de esta ficha radica en que ofrece una alternativa de despliegue local en macOS con cuantización de 8 bits (grupo de 64, normas/escalas/sesgos en BF16) que mantiene una fidelidad muy alta frente a la referencia BF16: divergencia KL de 0,001185 y 98,24 % de acuerdo top-1 en WikiText-2. El repositorio ocupa 8,7 GB y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial y su integración en herramientas locales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal (modelo base: `ibm-granite/granite-3.0-8b-instruct`) |
| Parámetros totales | 8B (según el nombre del modelo base; no verificado en la información disponible) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | Hasta 32K según la tabla de hardware de la model card (8K en equipos de 16 GB) |
| Tipos de cuantización | 8 bits MLX (afín, grupo 64, normas/escalas/sesgos en BF16); existe variante 4 bits OBS del mismo autor |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato MLX), librería `mlx` |
| Tamaño del repositorio | 8,7 GB |
| Modelo base | `ibm-granite/granite-3.0-8b-instruct` (relación: quantized) |
| Pipeline | text-generation |
| Librería | mlx |

## Arquitectura y entrenamiento

El modelo es una cuantización del transformer causal `granite-3.0-8b-instruct` de IBM, ajustado para instrucciones y conversación. La cuantización emplea aritmética afín de 8 bits con grupos de 64 parámetros, manteniendo normas, escalas y sesgos en BF16 para preservar la precisión. El autor publica métricas de fidelidad frente a la referencia BF16: en WikiText-2, divergencia KL media de 0,001185 y 98,24 % de acuerdo top-1; en prosa reservada (held-out), KL de 0,001221 y 97,99 % de acuerdo top-1. La variante 4 bits OBS del mismo autor obtiene 0,0328 de KL y 92,45 % top-1 en WikiText-2, lo que muestra la mejora de fidelidad del formato de 8 bits.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas del modelo base más allá de la propia cuantización MLX.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Ajuste para instrucciones (variante `instruct` del modelo base).
- Ejecución local en Apple Silicon mediante `mlx-lm`.
- Contexto de hasta 32K tokens en equipos con 24 GB o más de memoria unificada (8K en equipos de 16 GB).
- No se documentan en la información disponible capacidades de visión, audio, tool calling, agentes o modo de razonamiento explícito.

## Casos de uso

- Asistente conversacional local en macOS: el modelo puede gestionar conversaciones multi-turno con hasta 32K tokens de contexto en MacBook Pro o Mac mini con 24 GB o más de memoria unificada, sin depender de servicios en la nube.
- Generación de texto en aplicaciones de escritorio para Apple Silicon: al ejecutarse con `mlx-lm`, se integra en apps nativas de macOS que requieren inferencia local y privacidad de datos.
- Prototipado e investigación en Mac: útil para evaluar el comportamiento del modelo base `granite-3.0-8b-instruct` sin necesidad de GPU dedicada, con fidelidad muy cercana a BF16 (98,24 % top-1 en WikiText-2).
- Procesamiento de documentos largos: con 32K tokens de contexto en equipos de 24 GB o más, permite resumir o analizar documentos extensos en local.
- Despliegue en entornos con requisitos de soberanía de datos: la licencia Apache 2.0 y la ejecución local facilitan su uso en escenarios donde los datos no pueden salir del dispositivo.
- Comparación de cuantizaciones: el par 8 bits / 4 bits OBS del mismo autor permite medir el compromiso entre tamaño (8,68 GB frente a 5,99 GB) y fidelidad en un mismo hardware.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la cuantización frente a la referencia BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.):

| Cuantización | Tamaño | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit (afín g=64, BF16) | 8,68 GB | 0,001185 | 98,24 % | 0,001221 | 97,99 % |
| Xylolabs MLX 4-bit (OBS) | 5,99 GB | 0,032784 | 92,45 % | 0,026210 | 91,43 % |

No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el repositorio ocupa 8,7 GB; la model card indica que el modelo cabe en 16 GB de memoria unificada con contexto de 8K, y en 24 GB o más con contexto de 32K.
- Equipos recomendados según la model card: MacBook Air / Mac mini (16 GB, contexto 8K); MacBook Pro / Mac mini (24 GB, 32K); MacBook Pro (36 GB, 32K); MacBook Pro / Mac mini (48 GB, 32K); MacBook Pro / Mac Studio (64 GB, 32K); Mac Studio (128 GB, 32K); Mac Studio Ultra (256 GB, 32K).
- GPU dedicadas (A100, H100, RTX 4090): no aplica; el formato MLX está orientado a Apple Silicon.
- Despliegue: `mlx-lm` (comando `mlx_lm.generate --model Xylolabs/granite-3.0-8b-instruct-MLX-8bit --prompt "Hello"`). No se documentan opciones como vLLM, llama.cpp u Ollama para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Tamaño |
|---|---|---|---|---|---|
| Xylolabs granite-3.0-8b-instruct MLX 8-bit | 8B | hasta 32K | MLX safetensors | Apache 2.0 | 8,68 GB |
| Xylolabs granite-3.0-8b-instruct MLX 4-bit (OBS) | 8B | hasta 32K | MLX safetensors | Apache 2.0 | 5,99 GB |
| ibm-granite/granite-3.0-8b-instruct (BF16) | 8B | no disponible | safetensors | Apache 2.0 | no disponible |

No se dispone en la información proporcionada de comparativas con modelos de otros autores de la misma categoría.

## Limitaciones y advertencias

- La cuantización introduce pérdida de fidelidad frente a BF16: KL de 0,001185 y 98,24 % de acuerdo top-1 en WikiText-2, lo que implica pequeñas divergencias en la generación.
- El formato MLX está restringido a Apple Silicon; no es directamente utilizable en GPUs NVIDIA o AMD.
- El contexto efectivo depende de la memoria unificada del equipo: 8K en equipos de 16 GB y 32K en equipos de 24 GB o más.
- No se documentan sesgos conocidos ni tasas de alucinación en la información disponible.
- Los idiomas soportados no están documentados en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y la cuantización deben cumplir las condiciones de atribución de dicha licencia.
- El recuento de parámetros de 8B proviene del nombre del modelo base y no está verificado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-3.0-8b-instruct-MLX-8bit
- Modelo base: https://huggingface.co/ibm-granite/granite-3.0-8b-instruct
- Variante 4 bits: https://huggingface.co/Xylolabs/granite-3.0-8b-instruct-MLX-4bit
- Guía de ejecución: https://modelzoo.xylolabs.com/m/granite-3.0-8b-instruct-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
