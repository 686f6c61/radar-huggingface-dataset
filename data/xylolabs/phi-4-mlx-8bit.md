# Xylolabs/phi-4-MLX-8bit

## Resumen

phi-4-MLX-8bit es una cuantizacion en 8 bits del modelo microsoft/phi-4, publicada por Xylolabs y empaquetada para MLX, el framework de Apple para ejecutar modelos de forma nativa en chips Apple Silicon. El modelo original phi-4 es un transformer decoder-only de microsoft orientado a razonamiento y generacion de texto, con una ventana de contexto de hasta 32K tokens segun la documentacion del autor; esta variante lo adapta para inferencia local en Mac mediante cuantizacion afin de 8 bits con grupos de 64.

El problema que resuelve es el despliegue de phi-4 en hardware de consumo Apple sin renunciar a precision: segun los datos del autor, la cuantizacion 8-bit mantiene una divergencia KL media de 0,000678 y un acuerdo top-1 del 97,91 % frente a la referencia BF16 en WikiText-2, con un peso de 15,58 GB. La relevancia actual viene de que permite ejecutar un modelo de la clase de phi-4 en MacBook Pro o Mac mini con 24-64 GB de memoria unificada, algo que la version BF16 no permite de forma comoda en esos equipos.

La ficha se basa en la informacion disponible en Hugging Face y la model card del autor. No hay datos sobre idiomas soportados ni benchmarks de tareas (MMLU, HumanEval, etc.) en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia phi3, segun tags) |
| Parametros totales | No disponible en la informacion proporcionada |
| Parametros activos | No aplica (no es MoE; no disponible) |
| Longitud de contexto | 32K tokens (segun modelo base y tabla de hardware del autor); 8K en 24 GB de memoria unificada |
| Tipos de cuantizacion | 8 bits afin con grupo de 64, normas/escalas/sesgos en BF16 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Safetensors (libreria MLX) |
| Tamano del repo | 15,6 GB (pesos cuantizados: 15,58 GB segun el autor) |
| Modelo base | microsoft/phi-4 (revision 2db69c1c) |
| Libreria | mlx (ml-explore/mlx-lm) |
| Descargas | 275 |
| Likes | 0 |
| Fecha de creacion | 2026-12-03 |
| Ultima actualizacion | 2026-12-23 |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo base microsoft/phi-4, un transformer decoder-only etiquetado en los tags como phi3 y orientado a text-generation y conversacion. La publicacion no documenta detalles de entrenamiento (tokens, composicion del dataset, RLHF/DPO) ni presenta innovaciones arquitectonicas propias; no hay informacion disponible sobre esos apartados en la informacion proporcionada.

La unica tecnica especifica de esta publicacion es la cuantizacion post-entrenamiento: 8 bits afin con grupo de 64 y normas, escalas y sesgos mantenidos en BF16. El autor reporta para esta configuracion una divergencia KL media de 0,000678 (WikiText-2) y 0,000487 (texto held-out), con acuerdos top-1 del 97,91 % y 98,37 % respectivamente frente a la referencia BF16. Existe una variante 4-bit del mismo autor con cuantizacion OBS (8,57 GB), peor en estas metricas (KL 0,0221 en WikiText-2, top-1 92,37 %), lo que contextualiza el equilibrio tamano-precision de esta version 8-bit.

## Capacidades

- Generacion de texto autonomo y conversacional (pipeline text-generation, tag conversational).
- Modelo base phi-4: sus capacidades especificas de razonamiento, codigo y matematicas no estan documentadas en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el autor no declara idiomas soportados.
- Capacidad especial: inferencia nativa en Apple Silicon mediante MLX; sin vision ni audio documentados.
- Modo de razonamiento explicito: no disponible.

## Casos de uso

- Asistente local en MacBook Pro o Mac mini con 24 GB de memoria unificada: el modelo entra en 15,58 GB con contexto de 8K, permitiendo ejecutar un asistente conversacional sin enviar datos a servicios externos.
- Procesamiento de documentos largos en Mac Studio o MacBook Pro con 36-64 GB: con contexto de 32K se pueden resumir, analizar o extraer informacion de documentos extensos de forma local.
- Prototipado de aplicaciones de IA en desarrollo para macOS: la libreria mlx y el comando `mlx_lm.generate` permiten integrar la generacion de texto en pipelines de desarrollo sin configurar CUDA ni servidores GPU.
- Privacidad en entornos corporativos: al ejecutarse en memoria unificada local y con licencia MIT, encaja en escenarios donde los datos no pueden salir de los equipos (analisis de correos, actas, borradores internos).
- Generacion de texto offline en equipos de campo: un Mac portatil sin conectividad puede generar borradores, resumenes o respuestas a partir de notas locales gracias a la inferencia completamente local.
- Base para literatura de generacion: con etiqueta MIT y pesos safetensors MLX, se puede usar como punto de partida para ajuste fino en Apple Silicon sobre tareas especificas de dominio.
- Comparativa de calidades de cuantizacion en investigacion: el par 8-bit / 4-bit del mismo autor, con metricas KL y acuerdo top-1 publicadas, sirve para estudiar el impacto de la cuantizacion en modelos de la familia phi.

## Benchmarks y rendimiento

No hay benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion proporcionada. El autor publica metricas de fidelidad de cuantizacion frente a la referencia BF16:

| Metric | Xylolabs MLX 8-bit | Xylolabs MLX 4-bit (OBS) |
|---|---:|---:|
| Tamano | 15,58 GB | 8,57 GB |
| WikiText-2 KL media | 0,000678 | 0,022090 |
| WikiText-2 top-1 | 97,91 % | 92,37 % |
| Held-out KL media | 0,000487 | 0,011095 |
| Held-out top-1 | 98,37 % | 95,12 % |

## Requisitos de hardware

- Memoria unificada estimada para inferencia: 15,58 GB de pesos mas overhead de ejecucion; el autor indica compatibilidad con equipos desde 24 GB de memoria unificada.
- Mac recomendados segun la tabla del autor:
  - 24 GB (MacBook Pro / Mac mini): encaja con contexto de 8K.
  - 36 GB (MacBook Pro): encaja con contexto de 32K.
  - 48 GB (MacBook Pro / Mac mini): encaja con contexto de 32K.
  - 64 GB (MacBook Pro / Mac Studio): encaja con contexto de 32K.
  - 128 GB (Mac Studio): encaja con contexto de 32K.
  - 256 GB (Mac Studio Ultra): encaja con contexto de 32K.
- GPU NVIDIA (A100, H100, RTX 4090): no aplica ni esta soportado; los pesos son MLX y el objetivo es Apple Silicon.
- Opciones de despliegue: mlx-lm con el comando `mlx_lm.generate --model Xylolabs/phi-4-MLX-8bit --prompt "Hello"`; el enlace a la guia del Model Zoo de Xylolabs aparece en la model card. No hay informacion sobre vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Cuantizacion | Tamano | Plataforma | Licencia | Metricas |
|---|---|---|---:|---|---|
| Xylolabs/phi-4-MLX-8bit | 8-bit afin, g=64 | 15,58 GB | MLX / Apple Silicon | MIT | KL 0,000678; top-1 97,91 % (WT-2) |
| Xylolabs/phi-4-MLX-4bit | 4-bit OBS | 8,57 GB | MLX / Apple Silicon | MIT | KL 0,022090; top-1 92,37 % (WT-2) |
| microsoft/phi-4 (BF16) | Ninguna | No disponible | No disponible | MIT (modelo base) | Referencia BF16 |

La comparativa con otros formatos de cuantizacion para GPU u otros modelos de tamano similar no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion: aunque pequena en 8-bit, la KL media de 0,000678 y el top-1 de 97,91 % implican cierta perdida respecto al BF16 en generacion abierta, especialmente en tareas sensibles a valores exactos.
- Riesgo de alucinacion: como modelo de generacion de texto sin datos de evaluacion de fiabilidad en la informacion disponible, no se puede caracterizar su tasa de alucinacion; en produccion conviene validar salidas.
- Idiomas: no hay informacion sobre idiomas soportados ni calidad multilingue; no se puede asumir buen rendimiento fuera del ingles.
- Restricciones de licencia: licencia MIT declarada tanto para esta publicacion como para el modelo base; no se han encontrado en la informacion proporcionada restricciones adicionales, aunque no se detalla ningun anexo de uso.
- Plataforma unica: esta publicacion es de MLX y requiere Apple Silicon; no es directamente desplegable en GPUs NVIDIA ni en servidores Linux convencionales sin conversion de pesos.
- Contexto limitado por hardware: en equipos de 24 GB de memoria unificada la tabla del autor reduce el contexto a 8K en lugar de 32K.
- Tamano de parametros no verificado: el recuento de parametros aparece marcado como no verificado en la metadata de Hugging Face; no se han inferido estimaciones de tamano a partir de el.
- Adopcion baja: 275 descargas y 0 likes a fecha de la actualizacion, lo que limita la evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/phi-4-MLX-8bit
- Modelo base: https://huggingface.co/microsoft/phi-4
- Variante 4-bit del mismo autor: https://huggingface.co/Xylolabs/phi-4-MLX-4bit
- Guia de ejecucion del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/phi-4-mlx-8bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de assets del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
