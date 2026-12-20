# Xylolabs/Llama-3.2-3B-MLX-8bit

## Resumen

Llama-3.2-3B-MLX-8bit es una cuantizacion en 8 bits del modelo base meta-llama/Llama-3.2-3B, publicada por Xylolabs y empaquetada en formato MLX para su ejecucion en Apple Silicon. El modelo original es un transformer denso de 3.000 millones de parametros desarrollado por Meta, disenado para generacion de texto y tareas de razonamiento ligero en entornos con recursos limitados.

La aportacion de esta variante es la cuantizacion afin de 8 bits (grupo g=64, normas, escalas y sesgos en BF16) que reduce el peso del repositorio a 3,41 GB manteniendo una divergencia KL media de 0,001035 frente a la referencia BF16 en WikiText-2, con un 97,68 % de acuerdo top-1. Esto permite ejecutar el modelo con 32K de contexto en equipos Mac con 16 GB de memoria unificada o mas.

Es relevante para desarrolladores que quieran desplegar Llama 3.2 3B en local sobre macOS sin renunciar practicamente a la fidelidad numerica del modelo original, usando la libreria mlx-lm de Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Llama 3.2 3B) |
| Parametros totales | 3B (modelo base); recuento del repo sin verificar |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K (segun la model card) |
| Tipos de cuantizacion | 8-bit affine, grupo g=64, normas/escalas/sesgos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo subyacente es Llama 3.2 3B, un transformer denso de Meta con atencion causal estandar y 3.000 millones de parametros. Esta publicacion no entrena el modelo desde cero: parte de los pesos oficiales de meta-llama/Llama-3.2-3B (revision 13afe512) y aplica una cuantizacion post-entrenamiento en 8 bits para el runtime MLX de Apple.

La cuantizacion usa esquema affine con tamano de grupo 64, manteniendo normas, escalas y sesgos en BF16 para preservar precision. La model card reporta evaluacion de fidelidad frente a la referencia BF16 (KL media y acuerdo top-1 en WikiText-2 y prosa reservada), pero no detalla datos de entrenamiento, composicion del dataset ni si el modelo base uso RLHF o DPO. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto autoregresiva en ingles y otros idiomas del modelo base (idiomas no listados en la ficha).
- Razonamiento y respuesta a instrucciones heredados de Llama 3.2 3B.
- Generacion de codigo y matematicas basicas, limitada por el tamano de 3B.
- Soporte de tool calling y function calling segun las capacidades del modelo base (no verificado en esta ficha).
- Uso en agentes y razonamiento multi-paso limitado por el tamano del modelo.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documentan modos especiales (thinking, vision, audio) en esta publicacion.

## Casos de uso

- Asistente local en macOS: ejecutar el modelo con `mlx_lm.generate` en un MacBook Air de 16 GB para tareas de generacion de texto y resumen sin conexion a la nube, gracias a sus 32K de contexto y 3,41 GB de pesos.
- Prototipado rapido de aplicaciones de chat: usar el modelo como backend de pruebas en Apple Silicon antes de migrar a un despliegue en servidor, aprovechando la fidelidad casi BF16 (97,68 % top-1) de la cuantizacion 8-bit.
- Generacion de codigo asistida en local: integrar el modelo en editores o scripts de macOS para autocompletado y explicacion de fragmentos, con la ventaja de no enviar codigo a servicios externos.
- Procesamiento de documentos largos: aprovechar la ventana de 32K tokens para resumir o extraer informacion de articulos y contratos en un portatil con 16-24 GB de memoria unificada.
- Evaluacion de cuantizaciones: usar esta variante como referencia de calidad 8-bit frente a la version 4-bit de Xylolabs (KL 0,001035 frente a 0,035929) en estudios de compromiso precision/memoria.
- Automatizacion de tareas de texto en pipelines locales: clasificacion, reescritura y generacion de borradores dentro de flujos de trabajo en macOS sin dependencia de GPU dedicada.
- Educacion e investigacion: reproducir experimentos de cuantizacion MLX en equipos de consumo con memoria unificada de 16 GB o superior.

## Benchmarks y rendimiento

Datos de fidelidad frente a la referencia BF16 reportados en la model card:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit (affine g=64, BF16) | 3,41 GB | 0,001035 | 97,68 % | 0,001092 | 97,64 % |
| Xylolabs MLX 4-bit (OBS) | 1,85 GB | 0,035929 | 90,18 % | 0,036630 | 88,92 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 3,41 GB de pesos; la model card indica que cabe en Mac con 16 GB de memoria unificada o superior.
- GPU recomendadas: Apple Silicon (MacBook Air, Mac mini, MacBook Pro, Mac Studio, Mac Studio Ultra) con 16, 24, 36, 48, 64, 128 o 256 GB de memoria unificada.
- Cabe en GPU de consumo: si, en equipos Apple Silicon de gama de entrada con 16 GB; no esta pensado para GPU NVIDIA/AMD (formato MLX).
- Opciones de despliegue: mlx-lm (`mlx_lm.generate --model Xylolabs/Llama-3.2-3B-MLX-8bit`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Contexto maximo soportado en el hardware listado: 32K tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Llama-3.2-3B-MLX-8bit | 3B | 32K | MLX 8-bit | Llama 3.2 Community | KL 0,001035 vs BF16 |
| Xylolabs/Llama-3.2-3B-MLX-4bit | 3B | 32K (segun base) | MLX 4-bit (OBS) | Llama 3.2 Community | 1,85 GB, KL 0,035929 |
| meta-llama/Llama-3.2-3B | 3B | 32K | safetensors BF16 | Llama 3.2 Community | Referencia original |

No se dispone de datos comparativos con otros modelos de 3B (por ejemplo, Qwen o Gemma) en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en esta publicacion; hereda los del modelo base Llama 3.2 3B.
- Riesgo de alucinacion: presente, como en cualquier modelo de 3B; la cuantizacion 8-bit introduce una divergencia minima (KL 0,001035) pero no elimina el riesgo.
- Limitaciones de contexto o idioma: contexto de 32K; la lista de idiomas no esta disponible en la ficha.
- Restricciones de licencia: Llama 3.2 Community License con Acceptable Use Policy; revisar `LICENSE.txt` y `USE_POLICY.md` antes de uso comercial.
- Dependencia de plataforma: el formato MLX solo se ejecuta en Apple Silicon; no es portable a CUDA sin reconversion.
- Recuento de parametros sin verificar en el repositorio; no inferir tamano de pesos ni VRAM a partir de el.
- Modelo de 3B: rendimiento limitado en razonamiento complejo, matematicas avanzadas y tareas de codigo extensas.
- No se documentan datos de entrenamiento ni proceso de alineacion (RLHF/DPO) en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-MLX-8bit
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B
- Variante 4-bit: https://huggingface.co/Xylolabs/Llama-3.2-3B-MLX-4bit
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/llama-3.2-3b-mlx-8bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
