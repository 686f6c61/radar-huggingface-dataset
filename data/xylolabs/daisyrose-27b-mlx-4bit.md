# Xylolabs/DaisyRose-27B-MLX-4bit

## Resumen

DaisyRose-27B-MLX-4bit es una cuantización en 4 bits del modelo RadixArk/DaisyRose-27B, publicada por Xylolabs y empaquetada en el formato nativo de MLX para su ejecución con `mlx-lm` sobre hardware de Apple (silicio M1/M2/M3/M4). El modelo base es un transformer de la familia Qwen 3.5 (según la etiqueta `qwen3_5`) con 27.000 millones de parámetros nominales, y esta conversión conserva únicamente los pesos de texto: la torre de visión del modelo original se ha omitido.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 27B en un Mac con memoria unificada moderada (el repo ocupa 15,5 GB), a costa de una pérdida de precisión medida y documentada por el autor: una divergencia KL media frente a BF16 de 0,0191 en WikiText-2 y un 93,52 % de acuerdo top-1. Es, por tanto, una opción práctica para desarrollo local y prototipado en macOS, no para despliegues de producción en GPU.

No se dispone de información sobre el proceso de entrenamiento del modelo base, su composición de datos, sus idiomas soportados ni sus benchmarks de tareas (MMLU, HumanEval, GSM8K). Todos esos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen 3.5 (etiqueta `qwen3_5`); detalles internos no disponibles |
| Parametros totales | 27B nominales (según el nombre del modelo; recuento sin verificar) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit (MLX); existe también una variante 8-bit del mismo autor |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (`mlx`, `safetensors`), 15,5 GB en el repo |
| Modelo base | RadixArk/DaisyRose-27B |
| Libreria de inferencia | `mlx-lm` (versión recomendada 0.32.2) |
| Modalidad | Solo texto (la torre de visión del modelo base se omite en la conversión) |

## Arquitectura y entrenamiento

El modelo base RadixArk/DaisyRose-27B es un transformer de 27B parámetros de la familia Qwen 3.5, según la etiqueta `qwen3_5` presente en el repositorio. Esta publicación no es un modelo entrenado desde cero, sino una conversión de pesos: Xylolabs ha tomado los pesos de texto del modelo base, los ha convertido al formato MLX y los ha cuantizado a 4 bits. La conversión descarta explícitamente la torre de visión, de modo que el resultado es un modelo estrictamente de texto.

No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre innovaciones técnicas del modelo base (decodificación especulativa, atención lineal, etc.). La única métrica de calidad publicada por el autor es la divergencia KL media frente a BF16 y el acuerdo top-1, que se detallan en la sección de rendimiento.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Ejecución local en macOS mediante `mlx-lm`, con comandos `mlx_lm.generate` y `mlx_lm.chat`.
- Capacidad de razonamiento, código y matemáticas: no documentada en la información disponible.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas (idiomas no disponibles).
- Capacidades especiales (modo thinking, visión, audio): la visión está explícitamente excluida en esta conversión; no hay información sobre otras.

## Casos de uso

- Asistente conversacional local en macOS: el modelo puede ejecutarse con `mlx_lm.chat` sobre un Mac con Apple Silicon, gestionando conversaciones multi-turno sin conexión a servicios en la nube, gracias a que los pesos en 4 bits ocupan 15,5 GB y caben en memoria unificada de 24-32 GB.
- Prototipado de aplicaciones de texto en desarrollo: los desarrolladores pueden integrar el modelo en scripts Python con `mlx-lm` para probar prompts, plantillas y flujos conversacionales antes de pasar a un modelo mayor o a un despliegue en servidor.
- Generación de texto por lotes en local: uso de `mlx_lm.generate` para tareas de redacción, resumen o transformación de texto en entornos sin GPU dedicada, aprovechando la aceleración de MLX en Apple Silicon.
- Evaluación comparativa de cuantizaciones: el autor publica métricas KL frente a BF16 para 4-bit y 8-bit, lo que permite usar esta ficha como referencia para decidir entre ambas variantes según el presupuesto de memoria y la tolerancia a pérdida de precisión.
- Investigación sobre cuantización: el repositorio sirve como caso de estudio de cuantización 4-bit en MLX con métricas de divergencia KL documentadas (0,0191 en WikiText-2), útil para investigar el impacto de la cuantización en modelos de 27B.
- Uso educativo y de experimentación: al estar bajo Apache 2.0 y ser ejecutable en hardware de consumo Apple, es adecuado para aulas, talleres y experimentos de investigación con presupuesto limitado.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse completamente en local, el modelo es apto para procesar texto sensible sin enviar datos a terceros.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la cuantización frente al modelo en BF16 (divergencia KL media, menor es mejor, y acuerdo top-1) en tres conjuntos: WikiText-2, chat y texto reservado (held-out).

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 15,49 GB | 0,019141 | 93,52 % | 0,030330 | 94,82 % | 0,037781 | 93,60 % |
| Xylolabs MLX 8-bit | 28,58 GB | 0,001034 | 97,89 % | 0,002293 | 98,62 % | 0,001117 | 98,54 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: los pesos en 4 bits ocupan 15,49 GB; con overhead de contexto y activaciones, se recomienda al menos 20-24 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: hardware Apple Silicon (M1/M2/M3/M4, especialmente variantes Pro, Max o Ultra con 24 GB o más de memoria unificada). No está pensado para GPU NVIDIA/AMD, ya que el formato es MLX.
- Cabe en GPU de consumo: sí, en Macs con Apple Silicon y memoria unificada suficiente; no aplica a GPU de consumo NVIDIA en este formato.
- Opciones de despliegue: `mlx-lm` (versión 0.32.2 recomendada), con `mlx_lm.generate` y `mlx_lm.chat`. No se documentan opciones para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/DaisyRose-27B-MLX-4bit | 27B nominales | No disponible | MLX 4-bit, 15,49 GB | Apache 2.0 | Solo texto; KL 0,0191 en WikiText-2 |
| Xylolabs/DaisyRose-27B-MLX-8bit | 27B nominales | No disponible | MLX 8-bit, 28,58 GB | Apache 2.0 | Solo texto; KL 0,001034 en WikiText-2 |
| RadixArk/DaisyRose-27B | 27B nominales | No disponible | Pesos originales (BF16) | No disponible | Modelo base; incluye torre de visión |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- La cuantización 4-bit introduce pérdida de precisión medible: divergencia KL de 0,0191 en WikiText-2 y acuerdo top-1 del 93,52 %, frente a 0,001034 y 97,89 % en la variante 8-bit.
- La torre de visión del modelo base se ha omitido: el modelo no procesa imágenes.
- No hay información sobre sesgos, idiomas soportados ni comportamiento multilingüe.
- Riesgo de alucinación: no documentado; al ser un modelo de 27B cuantizado, es esperable un comportamiento similar al del modelo base, pero no hay datos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar el archivo `NOTICE` del repositorio, que documenta la conversión y cuantización realizadas por Xylolabs.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es directamente portable a GPU NVIDIA sin reconversión.
- El recuento de parámetros de 27B procede del nombre del modelo y no está verificado; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- El modelo tiene un uso muy limitado en la comunidad (198 descargas, 0 likes) y no se han publicado benchmarks de tareas, lo que dificulta evaluar su calidad frente a alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/DaisyRose-27B-MLX-4bit
- Modelo base: https://huggingface.co/RadixArk/DaisyRose-27B
- Variante 8-bit: https://huggingface.co/Xylolabs/DaisyRose-27B-MLX-8bit
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio de la herramienta de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/DaisyRose-27B-MLX-4bit/blob/main/BENCHMARKS.md
