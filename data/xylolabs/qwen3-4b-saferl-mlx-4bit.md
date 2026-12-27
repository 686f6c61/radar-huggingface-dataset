# Xylolabs/Qwen3-4B-SafeRL-MLX-4bit

## Resumen

Qwen3-4B-SafeRL-MLX-4bit es una cuantizacion en 4 bits del modelo Qwen3-4B-SafeRL, publicada por Xylolabs en formato MLX para su uso con la libreria mlx-lm en hardware Apple Silicon. El modelo base es un Qwen3 de 4.000 millones de parametros ajustado con refuerzo de seguridad (SafeRL) por el equipo de Qwen, y esta version reduce el peso en disco a 2,318 GB frente a los 4,274 GB de la variante de 8 bits.

Su relevancia practica radica en que permite ejecutar un modelo conversacional de la familia Qwen3 en Macs con memoria unificada modesta, manteniendo una fidelidad alta respecto al BF16 original: la cuantizacion de 4 bits consigue una divergencia KL media de 0,0644 y una coincidencia top-1 del 89,1 % en los corpus evaluados (WikiText-2, chat y prosa reservada). El contexto declarado por el autor es de 32.000 tokens.

El repositorio tiene un uso reducido (289 descargas, 0 likes en el momento de la consulta) y fue creado el 3 de diciembre de 2026, con ultima actualizacion el 26 de diciembre de 2026. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, segun el modelo base) |
| Parametros totales | 4B (según el nombre del modelo base; recuento sin verificar) |
| Parametros activos | No disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | 32.000 tokens (32K), indicado por el autor |
| Tipos de cuantizacion | 4 bits (MLX); el autor publica tambien versiones de 3, 6 y 8 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (libreria mlx-lm); tamano del repo 2,3 GB |

## Arquitectura y entrenamiento

No se dispone de detalles de arquitectura propios de esta publicacion: la model card solo indica que se trata de una cuantizacion de Qwen/Qwen3-4B-SafeRL con `base_model_relation: quantized` y libreria `mlx`. Por tanto, la arquitectura corresponde a la del modelo base Qwen3-4B (transformer denso de 4.000 millones de parametros) con un ajuste posterior de seguridad mediante aprendizaje por refuerzo (SafeRL), segun el nombre del modelo original.

La innovacion tecnica de esta version es el pipeline de cuantizacion de Xylolabs, que segun los datos de accuracy publicados logra menor divergencia KL que la cuantizacion RTN equivalente de mlx-lm. En concreto, su variante de 6 bits obtiene una KL media de 0,0044 frente a 0,0108 de mlx-lm 6-bit RTN, lo que sugiere un metodo de cuantizacion optimizado (posiblemente tipo GPTQ, dado que el enlace de assets apunta al repositorio `tensix-bfp-gptq` de Xylolabs). Los archivos de 3 y 4 bits se situan por debajo de 4,5 bits por peso (bpw).

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline `text-generation`, tags `conversational`).
- Razonamiento y generacion de codigo heredados del modelo base Qwen3-4B (no detallados en la model card).
- Capacidad de seguir instrucciones en un rango de contexto de 32K tokens.
- Compatibilidad directa con mlx-lm para inferencia local en Apple Silicon.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, function calling, modo thinking y vision: no disponibles en la informacion proporcionada.
- El ajuste SafeRL del modelo base esta orientado a reducir salidas daninas o no seguras; no se detallan los criterios exactos de seguridad aplicados.

## Casos de uso

- Asistente conversacional local en Mac: ejecutar un chatbot privado sin conexion con `mlx_lm.generate` o `mlx_lm.chat`, aprovechando los 32K tokens de contexto para conversaciones largas sin salir del portatil.
- Prototipado rapido de aplicaciones de IA en Apple Silicon: validar prompts, cadenas de razonamiento y plantillas de chat con un modelo de 4B que ocupa 2,3 GB, antes de llevar el desarrollo a produccion.
- Generacion de codigo asistida en un flujo de desarrollo individual: con el modelo servido via `mlx_lm.server`, integrarlo en editores o scripts locales para autocompletado y explicacion de codigo.
- Filtrado y reescritura de contenido con enfoque de seguridad: usar el ajuste SafeRL del modelo base para tareas de moderacion, resumen de contenido sensible o generacion con restricciones de seguridad en aplicaciones de bajo riesgo.
- Evaluacion de cuantizacion en investigacion: comparar la fidelidad de esta variante de 4 bits (KL media 0,0644, top-1 89,1 %) frente a las versiones de 3, 6 y 8 bits del mismo autor publicadas en el Model Zoo.
- Educacion y demostraciones offline: desplegar un asistente de 32K de contexto en aulas o entornos sin acceso a GPU, aprovechando la memoria unificada de los chips M-series.
- Resumen y extraccion de informacion de documentos largos: gracias a la ventana de 32K, procesar articulos, actas o informes de varias decenas de paginas en una sola pasada.

## Benchmarks y rendimiento

Los unicos datos publicados son de fidelidad de cuantizacion frente al BF16 del modelo base (divergencia KL y coincidencia top-1). No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | KL media | Top-1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Xylolabs MLX 3-bit | 1,713 GB | 0,2443 | 0,2109 | 0,2205 | 0,2252 | 80,7 % |
| **Xylolabs MLX 4-bit** | **2,318 GB** | **0,0644** | **0,0620** | **0,0669** | **0,0644** | **89,1 %** |
| Xylolabs MLX 6-bit | 3,366 GB | 0,0048 | 0,0043 | 0,0041 | 0,0044 | 97,3 % |
| mlx-lm 6-bit RTN | 3,366 GB | 0,0114 | 0,0099 | 0,0112 | 0,0108 | 95,9 % |
| Xylolabs MLX 8-bit | 4,274 GB | 0,0020 | 0,0016 | 0,0020 | 0,0019 | 97,9 % |

La variante de 4 bits reduce el almacenamiento un 45,8 % respecto a la de 8 bits (2,318 GB frente a 4,274 GB) a costa de una KL media de 0,0644 y una coincidencia top-1 del 89,1 %.

## Requisitos de hardware

- Inferencia solo en Apple Silicon mediante mlx-lm; los pesos ocupan 2,318 GB en memoria, de modo que caben en cualquier Mac con 8 GB de memoria unificada o superior.
- En consumer GPU NVIDIA/AMD no es directamente ejecutable: el formato MLX es especifico de Apple; para esas plataformas habria que usar el modelo base en GGUF u otro formato.
- Despliegue con mlx-lm (`mlx_lm.generate`, `mlx_lm.chat`, `mlx_lm.server` segun la documentacion de mlx-lm); soporte en vLLM, llama.cpp, Ollama o TGI: no disponible para formato MLX.
- Contexto completo de 32K: la memoria adicional correspondiente al KV cache no esta cuantificada en la model card y dependera del tamano del lote y de la longitud real de la secuencia.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano de pesos | KL media (cuant.) | Licencia | Disponibilidad |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| Xylolabs Qwen3-4B-SafeRL-MLX-4bit (este) | 4B | 32K | 2,318 GB | 0,0644 | Apache 2.0 | Hugging Face (289 descargas) |
| Xylolabs Qwen3-4B-SafeRL-MLX-3bit | 4B | 32K | 1,713 GB | 0,2252 | Apache 2.0 | Hugging Face |
| Xylolabs Qwen3-4B-SafeRL-MLX-6bit | 4B | 32K | 3,366 GB | 0,0044 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B-SafeRL (BF16, base) | 4B | no disponible en esta informacion | no disponible | referencia BF16 | Apache 2.0 | Hugging Face |

No hay datos en la informacion proporcionada para comparar con modelos de otros proveedores de tamano similar (por ejemplo, variantes de 4B de otras familias) en terminos de benchmarks de tarea.

## Limitaciones y advertencias

- Exclusividad de plataforma: los pesos MLX requieren Apple Silicon y la libreria mlx-lm; no son utilizables en CUDA sin reconvertir al modelo base.
- Perdida de fidelidad: la KL media de 0,0644 y el 89,1 % de top-1 implican desviaciones apreciables respecto al BF16, mas visibles en tareas sensibles a tokens exactos (codigo, cifras, nombres propios).
- Riesgo de alucinacion: es un modelo de 4B; no hay evaluaciones de factualidad publicadas para esta cuantizacion.
- Sesgos y seguridad: el modelo base tiene ajuste SafeRL, pero no se documentan los sesgos ni los criterios de seguridad; no debe asumirse que el filtrado de seguridad sea completo.
- Idiomas y contexto: no se especifican los idiomas soportados ni el comportamiento del modelo en contextos de 32K con cuantizacion de 4 bits.
- Adopcion reducida y escasa validacion comunitaria: 289 descargas y 0 likes; conviene validar el modelo en el caso de uso concreto antes de integrarlo.
- Licencia Apache 2.0: permite uso comercial, pero las consideraciones de uso responsable del modelo base Qwen3 no se detallan en la model card.
- El recuento de parametros y el tamano no estan verificados por el autor de la model card; los datos de memoria se basan en el tamano del archivo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-SafeRL
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-MLX-3bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-MLX-8bit
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-4b-saferl-mlx-4bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de referencia del metodo: https://github.com/XylolabsInc/tensix-bfp-gptq
