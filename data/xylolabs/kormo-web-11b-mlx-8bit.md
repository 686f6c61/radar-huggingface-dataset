# Xylolabs/KORMo-Web-11B-MLX-8bit

## Resumen

KORMo-Web-11B-MLX-8bit es una cuantizacion en 8 bits para MLX de los pesos de lenguaje (solo texto) del modelo multimodal KORMo-VL/KORMo-Web-11B, publicado por Xylolabs. El modelo base es un decodificador de arquitectura estilo Llama con 10,76 mil millones de parametros, orientado a tareas de vision-lenguaje, con soporte para coreano e ingles. Esta version concreta elimina la parte de vision y distribuye unicamente los pesos del modelo de lenguaje en formato MLX cuantizado a 8 bits, pensados para ejecutarse con la libreria `mlx-lm` en hardware Apple Silicon.

La relevancia de esta ficha radica en que ofrece una alternativa de despliegue local en equipos con chip de Apple (M1/M2/M3/M4) sin necesidad de GPUs NVIDIA, manteniendo una fidelidad muy alta respecto al modelo original en BF16: la divergencia KL en WikiText-2 es de 0,000651 y la coincidencia top-1 del 98,74 %. El repositorio ocupa 11,4 GB y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial y su integracion en aplicaciones de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador estilo Llama (transformer) |
| Parametros totales | 10,76B (modelo base); pesos cuantizados a 8 bits en este repo |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX 8-bit (existe tambien una variante MLX 4-bit del mismo autor) |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX), 11,43 GB |

## Arquitectura y entrenamiento

El modelo base KORMo-VL/KORMo-Web-11B es un decodificador estilo Llama de 10,76B parametros, disenado originalmente como modelo image-text-to-text (vision-lenguaje). Esta version de Xylolabs extrae unicamente los pesos de lenguaje y los cuantiza a 8 bits en formato MLX para su uso con `mlx-lm`. La cuantizacion se ha evaluado frente al modelo en BF16 con tres conjuntos de referencia: WikiText-2, conversacion (Chat) y texto largo, obteniendo divergencias KL muy bajas (0,000651, 0,001227 y 0,000587 respectivamente) y coincidencias top-1 superiores al 98,7 % en los tres casos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal en la informacion proporcionada.

## Capacidades

- Generacion de texto en coreano e ingles.
- Razonamiento y conversacion multi-turno (etiqueta de pipeline: conversational).
- Capacidad de vision en el modelo base (image-text-to-text), aunque esta version MLX contiene solo los pesos de lenguaje, por lo que la funcionalidad multimodal no esta disponible en este repositorio.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a coreano e ingles.
- Modo de pensamiento (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes conversacionales en coreano e ingles: el modelo puede gestionar dialogos multi-turno gracias a su pipeline conversational y su entrenamiento bilingue, adecuado para atencion al cliente en mercados coreanos.
- Generacion de texto local en Mac: al estar cuantizado en MLX 8-bit, permite ejecutar inferencia en Apple Silicon sin GPU dedicada, ideal para prototipado y desarrollo en portatiles.
- Procesamiento de documentos en coreano: resumen y extraccion de informacion de textos largos, aprovechando la baja divergencia KL en la evaluacion de texto largo (0,000587).
- Chatbots integrados en aplicaciones de escritorio macOS: mediante `mlx-lm` se puede integrar el modelo en apps nativas con latencia baja y sin dependencias de la nube.
- Generacion de contenido editorial bilingue: redaccion y traduccion entre coreano e ingles en flujos de trabajo editoriales.
- Investigacion en cuantizacion: el repositorio incluye benchmarks detallados (BENCHMARKS.md) que lo convierten en referencia para estudiar el impacto de la cuantizacion 8-bit frente a 4-bit en modelos de ~11B.

## Benchmarks y rendimiento

Resultados de fidelidad frente al modelo en BF16 (proporcionados por el autor):

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Texto largo KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit (este repo) | 11,43 GB | 0,000651 | 98,740 % | 0,001227 | 98,804 % | 0,000587 | 98,900 % |
| MLX 4-bit | 6,56 GB | 0,048169 | 90,309 % | 0,101587 | 90,059 % | 0,037632 | 91,113 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM unificada estimada: aproximadamente 11,4 GB para los pesos en 8-bit, mas overhead de inferencia (se recomienda al menos 16 GB de memoria unificada en Apple Silicon).
- GPU recomendadas: chips Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con al menos 16 GB de memoria unificada. No es compatible con GPUs NVIDIA en este formato (MLX es exclusivo de Apple).
- Cabe en consumer GPU: si, en equipos Mac con 16 GB o mas de memoria unificada.
- Opciones de despliegue: `mlx-lm` (version 0.32.2 o superior) mediante `mlx_lm.generate` y `mlx_lm.chat`. No aplica vLLM, llama.cpp, Ollama ni TGI para este formato concreto.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KORMo-Web-11B-MLX-8bit (este) | 10,76B | No disponible | MLX 8-bit | Apache 2.0 | Hugging Face |
| KORMo-Web-11B-MLX-4bit | 10,76B | No disponible | MLX 4-bit | Apache 2.0 | Hugging Face |
| KORMo-VL/KORMo-Web-11B (base) | 10,76B | No disponible | BF16 | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Esta version contiene solo los pesos de lenguaje: no incluye el codificador de vision del modelo base, por lo que no puede procesar imagenes pese a que el pipeline tag del repo indique image-text-to-text.
- Solo soporta coreano e ingles; no hay evidencia de capacidades en castellano u otros idiomas.
- Riesgo de alucinacion inherente a los modelos de lenguaje de este tamano; no se han publicado evaluaciones especificas de factualidad.
- La longitud de contexto no esta documentada, lo que dificulta planificar aplicaciones que requieran ventanas largas.
- Requiere hardware Apple Silicon y la libreria `mlx-lm`; no es desplegable en infraestructura NVIDIA ni en entornos Linux con GPU convencional.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base KORMo-VL/KORMo-Web-11B antes de uso comercial, ya que la informacion disponible no detalla restricciones adicionales del autor original.
- Al ser una cuantizacion, existe una degradacion minima pero medible respecto al BF16 (KL de 0,000651 en WikiText-2).

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/KORMo-Web-11B-MLX-8bit
- Modelo base: https://huggingface.co/KORMo-VL/KORMo-Web-11B
- Variante 4-bit: https://huggingface.co/Xylolabs/KORMo-Web-11B-MLX-4bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/kormo-web-11b-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio Xylolabs (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
