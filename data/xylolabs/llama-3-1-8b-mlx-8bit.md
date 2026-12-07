# Xylolabs/Llama-3.1-8B-MLX-8bit

## Resumen

Llama-3.1-8B-MLX-8bit es una cuantizacion en 8 bits del modelo base Llama 3.1 8B de Meta, publicada por Xylolabs y empaquetada especificamente para el framework MLX de Apple. El modelo conserva la arquitectura original de Llama 3.1 (transformer decoder-only denso de 8.030.261.248 parametros) y aplica una cuantizacion afin de 8 bits con tamano de grupo 64, manteniendo escalas, sesgos y capas de normalizacion en bfloat16. Resuelve el problema de ejecutar un modelo de 8B en hardware Apple Silicon con una perdida de calidad muy reducida respecto al BF16 original.

La relevancia de esta ficha radica en su perfil de precision: segun los datos del autor, la divergencia KL frente al BF16 es de 0,001399 en WikiText-2 y la coincidencia top-1 es del 98,06%, con un tamano de repo de 8,53 GB. Es, por tanto, una opcion practica para inferencia local en Mac con `mlx-lm`, aunque no es un modelo afinado para instrucciones: se trata de los pesos base, no de una variante instruct.

El modelo se distribuye bajo la Llama 3.1 Community License y esta pensado para generacion de texto en el ecosistema MLX. No incluye datos de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible; las unicas metricas publicadas son de fidelidad de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.1) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.1 soporta 128K tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | 8 bits afin, group size 64, escalas/sesgos/normas en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo es una conversion a MLX del checkpoint base `meta-llama/Llama-3.1-8B` (referencia `d04e592b`), sin reentrenamiento ni afinado adicional. La arquitectura es la de Llama 3.1: transformer decoder-only denso con atencion por cabezas agrupadas, normalizacion RMSNorm y activacion SwiGLU. Xylolabs aplica cuantizacion afin de 8 bits con tamano de grupo 64 y mantiene en bfloat16 las escalas, los sesgos y las capas de normalizacion, lo que preserva la estabilidad numerica de la inferencia.

No se dispone de informacion sobre el dataset de entrenamiento original mas alla de lo que publica Meta para Llama 3.1, ni sobre procesos de RLHF o DPO en esta variante (es un modelo base, no instruct). La innovacion tecnica de esta publicacion es la propia cuantizacion y su evaluacion de fidelidad: el autor reporta divergencia KL y coincidencia top-1 frente al BF16 en WikiText-2 (80 chunks de 512 tokens) y en texto held-out (40 chunks de 512 tokens), con token BOS 128000 por chunk.

## Capacidades

- Generacion de texto autoregresiva a partir de pesos base (no instruidos): requiere prompting de completado, no de instrucciones.
- Razonamiento y conocimiento general heredados del modelo base Llama 3.1 8B.
- Generacion de codigo y matematicas en tanto que capacidades del modelo base (sin datos de benchmark especificos en esta ficha).
- Soporte de tool calling / function calling: no confirmado para esta variante base; el modelo base Llama 3.1 lo soporta en su version instruct.
- Soporte de agentes y razonamiento multi-paso: no garantizado en pesos base sin afinado.
- Capacidades multilingues: no disponibles como dato explicito; el modelo base Llama 3.1 es multilingue, pero no se detalla en esta ficha.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Inferencia local en Apple Silicon: ejecutar generacion de texto en Mac con `mlx-lm` aprovechando la cuantizacion de 8 bits para reducir memoria sin perder practicamente calidad (98,06% de coincidencia top-1 frente a BF16).
- Prototipado de completado de texto: usar los pesos base para tareas de continuacion, resumen extractivo o generacion de borradores donde no se requiere seguir instrucciones estrictas.
- Evaluacion de cuantizaciones: servir como referencia de alta fidelidad para comparar con la variante de 4 bits del mismo autor (4,64 GB) en experimentos de calidad frente a tamano.
- Generacion de codigo asistida en local: integrar el modelo en editores o scripts de macOS para autocompletado y generacion de fragmentos, con la salvedad de que al ser base conviene guiar el prompt con ejemplos.
- Pipelines de investigacion reproducibles: usar el checkpoint MLX para experimentos que necesiten un Llama 3.1 8B ligero y determinista en hardware Apple, con metricas de fidelidad documentadas.
- Despliegue en entornos con memoria limitada: aprovechar los 8,53 GB del repo para correr el modelo en equipos con menos VRAM unificada que la necesaria para BF16.

## Benchmarks y rendimiento

| Metrica | MLX 8-bit (8,53 GB) | MLX 4-bit (4,64 GB) |
|---|---:|---:|
| WikiText-2 KL | 0,001399 | 0,037686 |
| WikiText-2 top-1 | 98,06% | 90,657% |
| Held-out KL | 0,001207 | 0,025261 |
| Held-out top-1 | 98,20% | 91,382% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 8,5 GB para los pesos en 8 bits, mas overhead de activaciones y cache KV.
- GPU recomendadas: hardware Apple Silicon (M1/M2/M3/M4 en sus variantes con suficiente memoria unificada); el framework MLX esta optimizado para estos chips.
- Cabe en consumer GPU: si, en equipos Apple con al menos 16 GB de memoria unificada; en GPUs NVIDIA no es el formato nativo (MLX no esta pensado para CUDA).
- Opciones de despliegue: `mlx-lm` (version 0.32.2 segun la model card); para otras plataformas existe la variante GGUF del mismo autor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Llama-3.1-8B-MLX-8bit | 8,03B | no disponible | 8-bit MLX | Llama 3.1 | Hugging Face |
| Xylolabs/Llama-3.1-8B-MLX-4bit | 8,03B | no disponible | 4-bit MLX | Llama 3.1 | Hugging Face |
| Xylolabs/Llama-3.1-8B-GGUF | 8,03B | no disponible | GGUF | Llama 3.1 | Hugging Face |
| meta-llama/Llama-3.1-8B (BF16) | 8,03B | 128K (segun Meta) | BF16 | Llama 3.1 | Hugging Face |

## Limitaciones y advertencias

- Es un modelo base, no instruct: no sigue instrucciones de forma fiable sin ejemplos o formatos de prompt adecuados.
- Riesgo de alucinacion inherente al modelo base Llama 3.1 8B; no hay datos de mitigacion especificos en esta variante.
- Sesgos conocidos: no documentados en la informacion proporcionada; hereda los del modelo base.
- Limitaciones de idioma: no se detallan idiomas soportados en la ficha.
- Restricciones de licencia: Llama 3.1 Community License y Acceptable Use Policy; revisar condiciones para uso comercial y requisitos de atribucion.
- Dependencia del ecosistema MLX: no es directamente portable a CUDA sin conversion; para otras plataformas usar la variante GGUF.
- No hay benchmarks de tareas publicados, por lo que la evaluacion de calidad funcional queda pendiente de pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Llama-3.1-8B-MLX-4bit
- Variante GGUF: https://huggingface.co/Xylolabs/Llama-3.1-8B-GGUF
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
