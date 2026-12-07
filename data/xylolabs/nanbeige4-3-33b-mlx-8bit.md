# Xylolabs/Nanbeige4.3-33B-MLX-8bit

## Resumen

Nanbeige4.3-33B-MLX-8bit es una cuantización en 8 bits del modelo Nanbeige4.3-33B, publicada por Xylolabs especificamente para Apple Silicon mediante la libreria MLX. El modelo base lo desarrolla Nanbeige y cuenta con 33.118.977.024 parametros (aproximadamente 33B), lo que lo situa en la franja de modelos grandes que requieren hardware con memoria unificada considerable. Esta version cuantizada pesa 35,2 GB en el repositorio y esta pensada para ejecutarse en Macs con 64 GB o mas de memoria unificada.

El problema que resuelve esta publicacion es doble: por un lado, permite ejecutar un modelo de 33B en hardware de consumo Apple sin GPU dedicada; por otro, ofrece una calibracion cuidadosa (cuantizacion afin de 8 bits con grupo de 64, normas, escalas y sesgos en BF16) que preserva la fidelidad respecto al original en BF16, con una divergencia KL media de 0,008497 en WikiText-2 y un 96,64% de coincidencia top-1. Es relevante para desarrolladores que trabajan en portatiles o estaciones Mac y necesitan un modelo conversacional de gama alta sin depender de la nube.

La ficha se centra en esta variante cuantizada, pero incluye datos del modelo base cuando la informacion lo permite. Los detalles sobre arquitectura interna, datos de entrenamiento y capacidades especificas del Nanbeige4.3-33B no estan disponibles en la informacion proporcionada, por lo que se indican como tal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia llama segun tags) |
| Parametros totales | 33.118.977.024 |
| Parametros activos | no disponible |
| Longitud de contexto | 32K (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 8-bit affine (grupo de 64, normas/escalas/sesgos en BF16); existe variante 4-bit OBS |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo base Nanbeige4.3-33B mas alla de la etiqueta "llama" en los tags de Hugging Face, que sugiere una arquitectura tipo transformer decoder-only de la familia Llama. Tampoco se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Estos datos corresponden al modelo base y no se reproducen en la model card de esta cuantizacion.

La innovacion tecnica destacable de esta publicacion es el proceso de cuantizacion: se aplica cuantizacion afin de 8 bits con tamano de grupo 64, manteniendo normas, escalas y sesgos en BF16 para reducir la perdida de precision. La model card reporta metricas de fidelidad frente a la referencia BF16 (divergencia KL y coincidencia top-1) sobre WikiText-2 y prosa reservada, lo que permite evaluar el coste de la cuantizacion de forma cuantitativa. La variante 4-bit asociada utiliza calibracion Hessian OBS.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation).
- Conversacion multi-turno, segun el tag "conversational".
- Ejecucion local en Apple Silicon mediante MLX.
- Capacidad de razonamiento, codigo o matematicas: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Asistente conversacional local en Mac: con 32K de contexto y 35,2 GB de pesos, el modelo puede mantener conversaciones largas directamente en un MacBook Pro o Mac Studio de 64 GB, sin enviar datos a servicios externos.
- Prototipado de aplicaciones de texto en portatiles Apple: desarrolladores que necesitan un modelo de 33B para pruebas de prompts y evaluacion de calidad pueden usar `mlx_lm.generate` sin infraestructura GPU.
- Generacion de documentacion y resumenes extensos: la ventana de 32K permite procesar articulos, informes o transcripciones largas en una sola pasada.
- Investigacion sobre cuantizacion: la publicacion incluye metricas de fidelidad (KL, top-1) que la hacen util como referencia para estudiar el impacto de la cuantizacion 8-bit frente a 4-bit en modelos de 33B.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en local con licencia Apache 2.0, encaja en escenarios donde no se permite enviar texto a APIs externas.
- Evaluacion comparativa de modelos en Mac: util para equipos que comparan el rendimiento de modelos de 33B en hardware Apple frente a alternativas en la nube.
- Fine-tuning o adaptacion posterior: al estar en formato MLX safetensors, puede servir como base para experimentos de ajuste en el ecosistema MLX (siempre que el tooling lo soporte).

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion frente a la referencia BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K). Se reproducen a continuacion.

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| MLX 8-bit (esta publicacion) | 35,19 GB | 0,008497 | 96,64% | 0,005817 | 97,31% |
| MLX 4-bit (OBS) | 19,13 GB | 0,081926 | 88,49% | 0,060831 | 90,56% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 35,2 GB de pesos en 8-bit; se recomienda al menos 64 GB de memoria unificada para dejar margen al contexto y a la cache KV.
- GPU recomendadas: Apple Silicon con memoria unificada de 64 GB o superior (MacBook Pro, Mac Studio, Mac Studio Ultra).
- Cabe en GPU de consumo: si, en equipos Apple Silicon; no se indica compatibilidad con GPUs NVIDIA consumer en esta publicacion (formato MLX).
- Opciones de despliegue: MLX (`mlx_lm.generate`); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

Tabla de encaje segun la model card:

| Hardware | Memoria unificada | Modelo | Contexto |
|---|---:|---|---:|
| MacBook Pro / Mac Studio | 64 GB | Nanbeige4.3-33B-MLX-8bit | 32K |
| Mac Studio | 128 GB | Nanbeige4.3-33B-MLX-8bit | 32K |
| Mac Studio Ultra | 256 GB | Nanbeige4.3-33B-MLX-8bit | 32K |

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Nanbeige4.3-33B-MLX-8bit (esta publicacion) | 33,1B | 32K | MLX safetensors 8-bit | Apache 2.0 | Hugging Face |
| Nanbeige4.3-33B-MLX-4bit (Xylolabs) | 33,1B | 32K | MLX safetensors 4-bit | Apache 2.0 | Hugging Face |
| Nanbeige4.3-33B (base, BF16) | 33,1B | no disponible | safetensors BF16 | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento en tareas para comparar con modelos de otros autores; la comparativa se limita a las variantes del mismo modelo publicadas por Xylolabs y al modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser una cuantizacion del modelo base, hereda los sesgos de este.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; es un riesgo inherente a los modelos generativos de este tamano.
- Limitaciones de contexto o idioma: contexto documentado de 32K; los idiomas soportados no estan especificados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de los datasets de entrenamiento originales.
- La cuantizacion introduce una perdida de fidelidad medible (KL 0,008497 y top-1 96,64% en WikiText-2); para tareas sensibles a la precision puede ser preferible el modelo en BF16.
- El formato MLX limita el despliegue a Apple Silicon; no es directamente portable a GPUs NVIDIA ni a servidores x86 convencionales.
- La model card no documenta el proceso de entrenamiento ni evaluaciones de seguridad; para produccion se recomienda validacion propia.
- El numero de descargas (63) y likes (0) es bajo, lo que sugiere poca validacion comunitaria hasta la fecha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Nanbeige4.3-33B-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Nanbeige4.3-33B-MLX-4bit
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Repositorio de herramientas de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/Xylolabs/Nanbeige4.3-33B-MLX-8bit/blob/main/BENCHMARKS.md
