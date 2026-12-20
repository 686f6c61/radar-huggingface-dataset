# Xylolabs/Cosmos3-Nano-Text-MLX-8bit

## Resumen

Cosmos3-Nano-Text-MLX-8bit es una cuantizacion en 8 bits del modelo nvidia/Cosmos3-Nano, publicada por Xylolabs para su ejecucion en Apple Silicon mediante el framework MLX. El modelo base pertenece a la familia Cosmos3 de NVIDIA y esta etiquetado con arquitectura Qwen3 en los metadatos de la ficha, orientado a generacion de texto y conversacion.

La relevancia de esta publicacion radica en que permite ejecutar un modelo de la familia Cosmos3 en equipos Apple con memoria unificada, desde un MacBook Air de 16 GB (con contexto limitado a 8K) hasta un Mac Studio Ultra de 256 GB (con contexto de 32K). La cuantizacion emplea esquema affine de 8 bits con grupo de tamano 64 y normas, escalas y sesgos en BF16, lo que reduce la divergencia KL frente a la referencia BF16 a 0,001394 en WikiText-2.

El repositorio ocupa 8,70 GB y se distribuye en formato safetensors compatible con mlx-lm. El autor publica tambien una variante de 4 bits (OBS) de 4,72 GB como alternativa de menor huella de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (segun tags de la ficha) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 32K (8K en equipos de 16 GB de memoria unificada) |
| Tipos de cuantizacion | 8 bits affine, grupo g=64, normas/escalas/sesgos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La ficha identifica el modelo base como nvidia/Cosmos3-Nano, etiquetado con la arquitectura Qwen3 en los tags del repositorio. Esta publicacion es una cuantizacion post-entrenamiento: no se ha reentrenado el modelo, sino que se han cuantizado los pesos a 8 bits mediante un esquema affine con grupo de tamano 64, manteniendo normas, escalas y sesgos en BF16 para preservar la precision numerica.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO. La evaluacion publicada por Xylolabs se centra en la fidelidad de la cuantizacion frente a la referencia BF16, medida como divergencia KL media y acuerdo top-1 en WikiText-2 y en prosa reservada (held-out).

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, tag conversational).
- Razonamiento y generacion de codigo: no confirmado en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no especificados).
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Ejecucion nativa en Apple Silicon mediante MLX y mlx-lm.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede ejecutarse con `mlx_lm.generate` en un MacBook Air de 16 GB con contexto de 8K, lo que permite prototipar chatbots privados sin conexion a la nube.
- Generacion de texto en portatiles Apple: con 8,70 GB de pesos, cabe en equipos de 24 GB o mas con contexto completo de 32K, adecuado para redaccion y resumen de documentos largos.
- Procesamiento por lotes en Mac Studio: en configuraciones de 64 GB o superiores se puede mantener el contexto de 32K y procesar lotes de peticiones con mlx-lm.
- Evaluacion de cuantizacion: el modelo sirve como referencia practica para estudiar el impacto de la cuantizacion 8-bit frente a 4-bit (divergencia KL de 0,001394 frente a 0,023282 en WikiText-2).
- Desarrollo y depuracion de pipelines MLX: util para validar integraciones con mlx-lm antes de desplegar variantes de menor precision.
- Inferencia en entornos con restricciones de conectividad: al ejecutarse localmente en Apple Silicon, es apto para escenarios donde los datos no pueden salir del dispositivo.

## Benchmarks y rendimiento

Metricas de fidelidad de cuantizacion publicadas por el autor frente a la referencia BF16:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| MLX 8-bit (affine g=64, BF16 normas/escalas/sesgos) | 8,70 GB | 0,001394 | 98,08% | 0,001197 | 98,31% |
| MLX 4-bit (OBS) | 4,72 GB | 0,0232825 | 92,75% | 0,0195975 | 93,70% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 8,70 GB de pesos en 8 bits; el autor indica que cabe en equipos Apple desde 16 GB de memoria unificada.
- Equipos recomendados por el autor:
  - MacBook Air / Mac mini de 16 GB: cabe con contexto de 8K.
  - MacBook Pro / Mac mini de 24 GB: contexto de 32K.
  - MacBook Pro de 36 GB, 48 GB y 64 GB: contexto de 32K.
  - Mac Studio de 64 GB, 128 GB y 256 GB: contexto de 32K.
- GPU NVIDIA (A100, H100, RTX 4090): no aplica directamente, al ser un formato MLX para Apple Silicon.
- Opciones de despliegue: mlx-lm (`mlx_lm.generate`), segun las instrucciones del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano | Licencia | Formato |
|---|---|---|---|---|---|
| Xylolabs/Cosmos3-Nano-Text-MLX-8bit | no disponible | 32K (8K en 16 GB) | 8,70 GB | other | safetensors MLX |
| Xylolabs/Cosmos3-Nano-Text-MLX-4bit | no disponible | no disponible | 4,72 GB | other | safetensors MLX |
| nvidia/Cosmos3-Nano (referencia BF16) | no disponible | no disponible | no disponible | other | no disponible |

La variante 4-bit ofrece menor huella (4,72 GB) a costa de mayor divergencia KL (0,023282 frente a 0,001394 en WikiText-2). No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia es "other": es necesario revisar los terminos del modelo base nvidia/Cosmos3-Nano antes de cualquier uso comercial.
- Los idiomas soportados no estan documentados en la ficha.
- No hay informacion sobre sesgos, riesgo de alucinacion ni evaluaciones de seguridad.
- La cuantizacion introduce degradacion numerica respecto a BF16; la variante 8-bit reduce esta perdida de forma notable frente a la 4-bit.
- El formato MLX esta orientado a Apple Silicon; no es directamente desplegable en GPUs NVIDIA sin conversion.
- El contexto se limita a 8K en equipos de 16 GB de memoria unificada.
- La ficha no verifica el recuento de parametros; no se deben inferir tamanos de pesos o VRAM a partir de el.
- El modelo base es Cosmos3-Nano de NVIDIA, pero esta ficha describe la cuantizacion de terceros (Xylolabs), no el modelo original.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Cosmos3-Nano-Text-MLX-8bit
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Nano
- Variante 4-bit: https://huggingface.co/Xylolabs/Cosmos3-Nano-Text-MLX-4bit
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/cosmos3-nano-text-mlx-8bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de herramientas: https://github.com/XylolabsInc/tensix-bfp-gptq
