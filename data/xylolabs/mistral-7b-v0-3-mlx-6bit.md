# Xylolabs/Mistral-7B-v0.3-MLX-6bit

## Resumen
Mistral-7B-v0.3-MLX-6bit es una conversión cuantizada a 6 bits del modelo base Mistral-7B-v0.3 de Mistral AI, publicada por Xylolabs en formato MLX para su ejecución en el framework mlx-lm de Apple sobre hardware con Apple Silicon. El modelo original es un transformer decoder-only de 7.300 millones de parámetros con vocabulario extendido a 32.768 tokens, pensado para generación de texto autoregresiva. Esta versión cuantizada reduce el peso del repositorio a 6,1 GB, lo que permite ejecutar inferencia local en Macs con memoria unificada sin depender de GPUs dedicadas.

La relevancia de esta ficha reside en que ofrece una alternativa de despliegue ligera para desarrolladores que trabajan en macOS y necesitan un modelo base de tamaño medio con licencia permisiva. La cuantización a 6 bits mantiene una fidelidad elevada frente a la referencia BF16, con una divergencia KL de 0,001082 en WikiText-2 y una coincidencia top-1 del 98,26 % en parámetros predichos, según las métricas publicadas por el autor.

Al tratarse de una derivación cuantizada de un modelo base sin fine-tuning instructivo, no incorpora alineación conversacional ni mecanismos de moderación propios; su uso principal es como base para generación de texto y fine-tuning posterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral 7B v0.3) |
| Parametros totales | 7.300 millones (modelo base Mistral-7B-v0.3; declarados en el modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base Mistral 7B v0.3 soporta 32.768 tokens, pero este dato no figura en la ficha) |
| Tipos de cuantizacion | 6-bit (MLX), con variantes públicas del mismo autor en 3, 4 y 8 bits |
| Idiomas soportados | No disponible (la ficha del modelo no lista idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato nativo de MLX) |

## Arquitectura y entrenamiento
El modelo subyacente, Mistral-7B-v0.3, es un transformer decoder-only con 7.300 millones de parámetros y una arquitectura Mistral estándar: atención con mecanismos de sliding window y grouped-query attention, más un vocabulario ampliado a 32.768 tokens respecto a v0.2, lo que mejora la cobertura multilingüe y de código. Esta conversión cuantiza los pesos a 6 bits con la librería MLX, almacenándolos en safetensors y empaquetando los metadatos en config.json y el tokenizador del modelo base.

El autor no publica detalles del proceso de cuantización más allá de la etiqueta "6-bit" y el reporte de métricas de fidelidad frente a BF16. No hay información sobre el dataset de entrenamiento del modelo base en la ficha proporcionada (Mistral no lo documenta públicamente de forma completa), ni sobre métodos de alineación como RLHF o DPO; el modelo base no cuenta con versión instructiva en esta conversión. La innovación principal es la propia cuantización a 6 bits con MLX, que reduce el tamaño a 6,07 GB manteniendo una coincidencia top-1 frente a BF16 del 98,26 % en WikiText-2, 98,76 % en Chat y 98,35 % en datos held-out, con KL de 0,001082, 0,000843 y 0,000899 respectivamente.

## Capacidades
- Generación de texto autoregresiva en inglés (idiomas no listados en la ficha).
- Capacidad de completar y predecir texto en contextos largos, limitada por la ventana del modelo base (32.768 tokens según Mistral, aunque no verificado en la ficha de esta conversión).
- Base susceptible de fine-tuning para tareas específicas (instrucción, clasificación, resumen).
- No incorpora soporte de tool calling ni function calling de serie (es un modelo base, no instructivo).
- No dispone de modo de razonamiento (thinking) ni capacidades de visión o audio.
- Ejecución optimizada en Apple Silicon mediante MLX, con integración en mlx-lm.
- No dispone de mecanismos de moderación ni guardrails incorporados según la model card del modelo base.

## Casos de uso
- Generación de texto local en macOS: despliegue offline en portátiles con Apple Silicon para prototipado y demos, aprovechando el formato MLX y el bajo peso de 6,07 GB.
- Base para fine-tuning de dominio: al ser un modelo base apache-2.0, puede ajustarse a tareas concretas (atención al cliente, clasificación documental) y luego cuantizarse de nuevo.
- Asistente de autocompletado de código: uso como base para modelos especializados en código mediante fine-tuning, gracias al vocabulario ampliado de 32.768 tokens.
- Investigación sobre técnicas de cuantización: comparación de fidelidad entre las variantes 3, 4, 6 y 8 bits publicadas por el mismo autor para estudiar el compromiso tamaño-precision.
- Educación y experimentación en IA: análisis de cómo varía la calidad top-1 y KL en función del número de bits, con datos de referencia reproducibles.
- Prototipado de pipelines de generación en mlx-lm: integración mediante la CLI `mlx_lm.generate` para pruebas rápidas sin necesidad de GPUs o servidores remotos.
- Evaluación de inferencia local como alternativa a la nube: reducción de costes y privacidad de datos en escenarios con requisitos de confidencialidad.

## Benchmarks y rendimiento
Los únicos datos cuantitativos publicados corresponden a métricas de fidelidad frente a la referencia BF16, no a benchmarks de tareas estándar (MMLU, HumanEval, GSM8K).

| Modelo | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 6,07 GB | 0,001082 | 98,26 % | 0,000843 | 98,76 % | 0,000899 | 98,35 % |
| Xylolabs MLX 8-bit | 7,70 GB | 0,000534 | 98,74 % | 0,000475 | 99,06 % | 0,000659 | 98,86 % |
| Xylolabs MLX 4-bit | 4,20 GB | 0,017594 | 93,20 % | 0,012895 | 94,82 % | 0,016213 | 93,12 % |
| Xylolabs MLX 3-bit | 3,528 GB | 0,057627 | 89,64 % | 0,044853 | 90,94 % | 0,040110 | 90,55 % |

No se han publicado resultados de benchmarks de tareas estándar en la información disponible.

## Requisitos de hardware
- VRAM/memoria unificada estimada: entre 7 y 8 GB para cargar los 6,07 GB de pesos más overhead de KV cache y runtime en MLX.
- Hardware recomendado: Mac con Apple Silicon (M1, M2, M3, M4) con al menos 16 GB de memoria unificada; funciona en modelos con 8 GB configurando un contexto moderado.
- No está diseñado para GPUs NVIDIA/AMD; aunque los pesos son safetensors, el formato MLX requiere Apple Silicon o el backend MLX específico.
- Despliegue: mlx-lm (CLI `mlx_lm.generate`), sin soporte nativo esperado en vLLM, llama.cpp, Ollama ni TGI (no se indica en la ficha).
- Latencia y throughput: no disponibles en la información proporcionada.
- El tamaño del repositorio (6,1 GB) implica descargas rápidas y poca presión sobre el almacenamiento en disco.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| Mistral-7B-v0.3-MLX-6bit (este) | 7,3B | No disponible en ficha (base: 32.768) | 6-bit MLX | Apache 2.0 | Apple Silicon / MLX |
| Mistral-7B-v0.3-MLX-8bit (Xylolabs) | 7,3B | No disponible en ficha | 8-bit MLX | Apache 2.0 | Apple Silicon / MLX |
| Mistral-7B-v0.3-MLX-4bit (Xylolabs) | 7,3B | No disponible en ficha | 4-bit MLX | Apache 2.0 | Apple Silicon / MLX |
| mistralai/Mistral-7B-v0.3 (original) | 7,3B | 32.768 | BF16/FP16 | Apache 2.0 | GPU/CPU genérica |

La comparativa principal es frente a las variantes del mismo autor: la versión de 6 bits ocupa un punto intermedio entre 4 y 8 bits, con fidelidad top-1 superior al 98 % frente al 93,2 % de la variante 4-bit y 98,74 % de la 8-bit, a cambio de 6,07 GB vs 4,20 GB y 7,70 GB respectivamente.

## Limitaciones y advertencias
- Es un modelo base sin fine-tuning instructivo: no está alineado para conversación, respuestas seguras ni seguimiento de instrucciones complejas.
- La model card del modelo base advierte explícitamente de la ausencia de mecanismos de moderación; no debe desplegarse en entornos que requieran guardrails sin capas adicionales.
- Riesgo de alucinación propio de los modelos base de 7B, sin alineación específica.
- El modelo está optimizado para MLX y Apple Silicon; su uso en otras plataformas requiere conversión desde safetensors, lo cual no está documentado en la ficha.
- No se publican idiomas soportados ni evaluación multilingüe en la ficha de esta conversión.
- No hay datos de contexto en la ficha; aunque el modelo base declara 32.768 tokens, conviene verificar la configuración de MLX al desplegar.
- Licencia Apache 2.0: permite uso comercial sin restricciones relevantes, siempre que se conserve el aviso de licencia.
- La cuantización a 6 bits introduce una divergencia KL pequeña pero no nula (0,001082 en WikiText-2); en aplicaciones sensibles a precisión puede preferirse la variante de 8 bits.
- No se han publicado resultados de benchmarks de tareas estándar; la evaluación de calidad se limita a métricas de fidelidad frente a BF16.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-MLX-6bit
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.3
- Variante 8-bit: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-MLX-4bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-MLX-3bit
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/mistral-7b-v0.3-mlx-6bit/
- Repositorio mlx-lm (ml-explore): https://github.com/ml-explore/mlx-lm
- Repositorio del autor (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Métricas detalladas: BENCHMARKS.md en el repositorio del modelo
- Librería mistral-inference: https://github.com/mistralai/mistral-inference
