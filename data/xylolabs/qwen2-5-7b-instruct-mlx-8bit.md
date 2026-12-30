# Xylolabs/Qwen2.5-7B-Instruct-MLX-8bit

## Resumen

Xylolabs/Qwen2.5-7B-Instruct-MLX-8bit es una cuantizacion en 8 bits, orientada a Apple Silicon con el framework MLX, del modelo Qwen/Qwen2.5-7B-Instruct. El trabajo lo publica Xylolabs sobre el checkpoint instruct de Qwen2.5-7B (commit `a09a3545`), que es un transformer decoder-only de 7.000 millones de parametros disenado para generacion de texto conversacional.

El modelo conserva la ficha de chat del original (pipeline text-generation, licencia Apache 2.0) pero reduce el peso a unos 8,09 GB mediante cuantizacion afina de 8 bits con grupo 64 y normales, escalas y sesgos en BF16. Frente a la referencia BF16, la divergencia KL media en WikiText-2 es 0,00139 y la concordancia top-1 es 97,76%, lo que lo convierte en una opcion practica para ejecutar un modelo instruct de 7B en portatiles y mini PCs Mac sin salir del ecosistema MLX.

Es relevante ahora porque MLX permite aprovechar la memoria unificada de los chips Apple (M1 a M4 y familias Pro, Max y Ultra) para inferencia local con una API muy cercana a la de Hugging Face, y este checkpoint eleva la fidelidad respecto a la variante 4-bit (KL 0,03684) a cambio de duplicar aproximadamente el tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (causal LM) de la familia Qwen2 |
| Parametros totales | 7B (modelo base Qwen/Qwen2.5-7B-Instruct); no se publica desglose verificado del checkpoint cuantizado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K tokens segun la tabla de hardware del autor; el original declara hasta 128K |
| Tipos de cuantizacion | 8-bit affine con grupo g=64, escalas/normales/sesgos en BF16 |
| Idiomas soportados | no disponible en la ficha (heredados del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors para MLX (repo 8,1 GB) |
| Libreria de ejecucion | mlx (mlx-lm) |
| Tamano del repo | 8,1 GB (checkpoint de pesos ~8,09 GB) |
| Fecha de subida | 2026-12-03 (ultima actualizacion 2026-12-30) |

## Arquitectura y entrenamiento

Se trata de una cuantizacion post-entrenamiento (PTQ) del Qwen2.5-7B-Instruct original. El modelo base usa arquitectura transformer decoder-only con atencion causal, pre-layer normalization RMSNorm, RoPE y MLP SwiGLU, tipica de la serie Qwen2. La cuantizacion aplica un esquema de 8 bits con afinidad uniforme y grupo de 64, manteniendo en BF16 las normas, escalas y sesgos para no degradar las capas sensibles al rango numerico.

El autor no documenta datos de entrenamiento ni proceso de RLHF/DPO adicionales: la informacion sobre entrenamiento corresponde integramente al modelo base Qwen/Qwen2.5-7B-Instruct, cuyo detalle se puede consultar en la ficha original de Qwen. La innovacion practica de este repo es la evaluacion fidelidad-cuantizacion mediante divergencia KL y concordancia top-1 contra la referencia BF16, con un equilibrio orientado a calidad (8 bits) que contrasta con la variante 4-bit "OBS" publicada por el mismo autor.

## Capacidades

- Generacion de texto en modo conversacional e instruct (pipeline text-generation configurado por el autor).
- Razonamiento y resolucion de problemas multi-paso propios del Qwen2.5-Instruct base.
- Generacion de codigo y soporte de function calling / tool calling heredados del modelo base.
- Capacidades multilingues heredadas del base (el autor no detalla la lista de idiomas).
- Integracion en flujos de chat con contexto largo: hasta 32K segun la tabla de hardware del autor y hasta 128K en el modelo original.
- Ejecucion local en Apple Silicon mediante la libreria mlx-lm.
- No declara soporte de vision ni audio: es un checkpoint estrictamente de texto.

## Casos de uso

- Asistente de chat local en un portatil Mac: un MacBook Air o Mac mini con 16 GB puede servirlo con contexto de hasta 8K usando mlx-lm, sin enviar datos a la nube.
- Generacion de codigo en flujos de desarrollo en macOS: el modelo base soporta function calling, de modo que se puede integrar en scripts de autocompletado o revision de diff ejecutados en local.
- Automatizacion de tareas de texto largas (resumenes, extraccion de informacion, reescritura) en entornos con mas de 24 GB de memoria unificada, aprovechando el contexto de 32K.
- Prototipado de agentes conversacionales sobre Apple Silicon, con la opcion de razonamiento multi-paso del modelo Qwen2.5-Instruct.
- Procesamiento por lotes en entornos air-gapped o con requisitos de privacidad: al no requerir GPU NVIDIA ni conexion a servicios externos, encaja en flujos offline.
- Evaluacion comparativa de cuantizaciones: sirve como punto de referencia 8-bit para medir degradacion frente a la version 4-bit del mismo autor en tareas propias.
- Educacion e investigacion aplicada: ejecutar un instruct de 7B en proyectos de docencia de wlaciones neurales en Apple Silicon sin depender de infraestructura de cluster.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad frente a la referencia BF16, no resultados de MMLU/HumanEval/GSM8K:

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit (8-bit affine g=64) | 8,09 GB | 0,00139 | 97,76% | 0,00110 | 98,23% |
| Xylolabs MLX 4-bit (OBS) | 4,39 GB | 0,03684 | 91,01% | 0,02360 | 92,93% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria equivalente: ~8,09 GB de pesos en 8-bit; el autor indica encaje con respuesta en contexto variable.
- MacBook Air / Mac mini con 16 GB: soportado, con contexto de 8K tokens.
- MacBook Pro / Mac mini con 24 GB o mas: soportado, hasta 32K tokens de contexto.
- MacBook Pro, Mac Studio, Mac Studio Ultra (36, 48, 64, 128, 256 GB): soportado con contexto de 32K.
- GPU NVIDIA no es la via principal: el modelo usa MLX y esta empaquetado como safetensors con libreria mlx; no es un GGUF y, por tanto, no se carga directamente en llama.cpp, Ollama o vLLM sin conversion.
- Opciones de despliegue: `mlx-lm` (CLI `mlx_lm.generate` y API Python). El autor no publica latencia ni throughput medidos.
- Para usuarios en Apple Silicon: instalacion con `pip install -U mlx-lm` y descarga desde Hugging Face.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento |
|---|---:|---:|---|---|---|
| Xylolabs/Qwen2.5-7B-Instruct-MLX-8bit | 7B | 32K (seg. autor) | MLX safetensors | Apache 2.0 | KL 0,00139 vs BF16 |
| Xylolabs/Qwen2.5-7B-Instruct-MLX-4bit | 7B | no disponible | MLX safetensors | Apache 2.0 | KL 0,03684 vs BF16 |
| Qwen/Qwen2.5-7B-Instruct (orig.) | 7B | 128K | safetensors BF16 | Apache 2.0 | referencia BF16 |

No se dispone de datos comparativos completos frente a otros instruct de 7B (Llama 3.1 8B, Mistral 7B Instruct) en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos y riesgos de alucinacion: no vienen documentados en esta ficha; el modelo hereda los del Qwen2.5-7B-Instruct base y no hay evaluaciones especificas para la cuantizacion.
- La cuantizacion introduce una perdida medible de fidelidad (KL 0,00139 en WikiText-2) que, aunque pequena, puede notarse en tareas de razonamiento o codigo largas.
- El contexto practico en esta variante se limita a 32K segun el autor, por debajo de los 128K del modelo original.
- Dependencia de plataforma: el checkpoint esta en formato MLX y solo se carga con mlx-lm en Apple Silicon; no es portable directamente a CUDA, Ollama o llama.cpp.
- Licencia Apache 2.0: permite uso comercial, pero conserva las obligaciones de atribucion y avisos del proyecto de origen.
- Repositorio publicado recientemente (diciembre de 2026) y con pocas interacciones (309 descargas, 0 likes): el autor no detalla pruebas independientes externas.
- No dispone de listado de idiomas ni de evaluaciones de seguridad en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Variante 4-bit del mismo autor: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-MLX-4bit
- Guia del autor: https://modelzoo.xylolabs.com/m/qwen2.5-7b-instruct-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- IBM? no aplica; repositorio auxiliar referenciado por el autor: https://github.com/XylolabsInc/tensix-bfp-gptq
