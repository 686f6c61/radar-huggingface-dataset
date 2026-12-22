# Xylolabs/Llama-3.1-8B-Instruct-MLX-4bit

## Resumen

Llama-3.1-8B-Instruct-MLX-4bit es una conversion cuantizada a 4 bits en formato MLX del modelo meta-llama/Llama-3.1-8B-Instruct, publicada por Xylolabs. El objetivo es ofrecer una version de 4,64 GB del modelo original de 8.000 millones de parametros que pueda ejecutarse de forma eficiente en hardware Apple Silicon mediante la libreria ml-explore/mlx-lm, manteniendo una fidelidad alta respecto al checkpoint BF16 de referencia.

El modelo conserva las capacidades del Llama 3.1 Instruct original: generacion de texto, razonamiento, codigo, soporte multilingue en ocho idiomas y una ventana de contexto de 128.000 tokens. La cuantizacion a 4 bits reduce el tamano del repositorio a 4,7 GB, lo que permite su despliegue en equipos con memoria unificada moderada (por ejemplo, Mac con 8-16 GB de RAM).

Es relevante ahora porque el ecosistema MLX esta creciendo como alternativa local en Apple Silicon, y esta ficha documenta el compromiso entre tamano y precision: segun la model card, la version 4-bit presenta una divergencia KL de 0,049 y una coincidencia top-1 del 88,53% en WikiText-2 frente al BF16, mientras que las variantes 6-bit y 8-bit del mismo autor alcanzan fidelidades mucho mayores a cambio de mas memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), cuantizado a 4 bits en formato MLX |
| Parametros totales | 8.000 millones (modelo base Llama-3.1-8B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base Llama 3.1) |
| Tipos de cuantizacion | 4-bit (esta variante); el autor publica tambien 3-bit, 6-bit y 8-bit |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th |
| Licencia | Llama 3.1 Community License (con Acceptable Use Policy) |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.1 8B Instruct: un transformer decoder-only con atencion por grupos (GQA) y normalizacion RMSNorm, entrenado por Meta con datos multilingues y ajustado con instrucciones y preferencias humanas (RLHF/DPO segun la documentacion publica de Llama 3.1). Esta version concreta no reentrena el modelo: Xylolabs convierte los pesos originales a MLX y los cuantiza a 4 bits, tal como indica la relacion `base_model_relation: quantized`.

La innovacion tecnica de esta ficha es la cuantizacion MLX a 4 bits, disenada para aprovechar la memoria unificada de Apple Silicon y la aceleracion Metal. La model card reporta metricas de fidelidad frente al BF16: divergencia KL de 0,049026 y top-1 del 88,53% en WikiText-2, KL de 0,045901 y top-1 del 91,61% en Chat, y KL de 0,046646 y top-1 del 89,28% en un conjunto held-out. El changelog indica que el checkpoint de 4,64 GB fue reemplazado el 2026-12-01.

## Capacidades

- Generacion de texto conversacional con formato de chat instruct.
- Razonamiento multi-paso y resolucion de problemas.
- Generacion y explicacion de codigo en varios lenguajes.
- Matematicas y calculo simbolico basico.
- Soporte multilingue en ocho idiomas (ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes).
- Ventana de contexto larga de 128.000 tokens, adecuada para documentos extensos y conversaciones multi-turno.
- Soporte de tool calling / function calling heredado del modelo base Llama 3.1 Instruct.
- Capacidad de agentes y razonamiento encadenado (multi-step reasoning) segun las capacidades del modelo base.
- No dispone de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede ejecutarse con `mlx_lm.chat` en Apple Silicon, gestionando conversaciones multi-turno con hasta 128.000 tokens de contexto sin depender de la nube.
- Generacion de codigo en el editor: integrado en flujos de desarrollo local, el modelo completa funciones, explica errores y sugiere refactorizaciones gracias a su entrenamiento en codigo y su soporte de tool calling.
- Procesamiento de documentos largos: con 128.000 tokens de contexto, permite resumir informes, extraer datos estructurados o responder preguntas sobre contratos y articulos extensos en una sola pasada.
- Atencion al cliente automatizada: el formato instruct y la ventana larga permiten mantener el historial de la conversacion y consultar bases de conocimiento en el mismo prompt.
- Traduccion y asistencia multilingue: los ocho idiomas soportados permiten tareas de traduccion, reescritura y atencion en espanol, frances, aleman, italiano, portugues, hindi y tailandes.
- Prototipado de agentes: el soporte de function calling y razonamiento multi-paso facilita construir agentes que consulten APIs o herramientas locales en un entorno de desarrollo.
- Analisis de datos y generacion de scripts: el modelo puede escribir scripts de Python o SQL y explicar su funcionamiento en un portatil con memoria unificada moderada.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad frente al checkpoint BF16 (divergencia KL y coincidencia top-1), no benchmarks academicos estandar como MMLU o HumanEval.

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 4,64 GB | 0,049026 | 88,53% | 0,045901 | 91,61% | 0,046646 | 89,28% |
| Xylolabs MLX 8-bit | 8,53 GB | 0,000373 | 99,147% | 0,000300 | 99,020% | 0,000483 | 98,588% |
| Xylolabs MLX 6-bit | 6,52 GB | 0,002071 | 97,995% | no disponible | no disponible | 0,002190 | 97,569% |
| Xylolabs MLX 3-bit | 4,22 GB | 0,098257 | 86,025% | no disponible | no disponible | 0,103999 | 84,873% |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el checkpoint ocupa 4,64 GB en disco; se recomienda al menos 8 GB de memoria unificada en Apple Silicon para cargar el modelo y mantener margen para el contexto.
- GPU recomendadas: Apple Silicon (series M1, M2, M3 y M4) con Metal; el formato MLX no esta pensado para GPU NVIDIA.
- Cabe en consumer GPU: si, en equipos Apple con 8 GB o mas de memoria unificada; no es compatible con CUDA de forma nativa.
- Opciones de despliegue: mlx-lm (version 0.32.2 segun la model card) con los comandos `mlx_lm.generate` y `mlx_lm.chat`; tambien puede integrarse en aplicaciones que usen la libreria MLX.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---:|---:|---|---|---|
| Xylolabs Llama-3.1-8B-Instruct MLX 4-bit | 8B | 128.000 | MLX safetensors 4-bit | Llama 3.1 | 4,64 GB; top-1 88,53% en WikiText-2 |
| Xylolabs Llama-3.1-8B-Instruct MLX 8-bit | 8B | 128.000 | MLX safetensors 8-bit | Llama 3.1 | 8,53 GB; top-1 99,147% en WikiText-2 |
| Xylolabs Llama-3.1-8B-Instruct MLX 6-bit | 8B | 128.000 | MLX safetensors 6-bit | Llama 3.1 | 6,52 GB; top-1 97,995% en WikiText-2 |
| meta-llama/Llama-3.1-8B-Instruct (BF16) | 8B | 128.000 | safetensors BF16 | Llama 3.1 | Modelo base de referencia, mayor huella de memoria |

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce una perdida de fidelidad medible: KL de 0,049 y top-1 del 88,53% en WikiText-2 frente al BF16, lo que puede afectar tareas sensibles a la precision.
- Riesgo de alucinacion inherente al modelo base Llama 3.1 8B Instruct, especialmente en tareas factuales y de razonamiento complejo.
- El formato MLX esta orientado a Apple Silicon; no es directamente ejecutable en GPU NVIDIA ni en entornos CUDA sin conversion adicional.
- La licencia Llama 3.1 Community License impone restricciones de uso comercial y una Acceptable Use Policy que deben revisarse antes de desplegar en produccion.
- El soporte multilingue se limita a los ocho idiomas declarados; el rendimiento en otros idiomas puede degradarse.
- El modelo no dispone de vision, audio ni modo de razonamiento explicito con etiquetas think.
- La model card advierte de que el checkpoint de 4,64 GB fue reemplazado el 2026-12-01; conviene verificar la version descargada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-MLX-4bit
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Variante 8-bit: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-MLX-6bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-MLX-3bit
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/llama-3.1-8b-instruct-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio MLX: https://github.com/ml-explore/mlx
