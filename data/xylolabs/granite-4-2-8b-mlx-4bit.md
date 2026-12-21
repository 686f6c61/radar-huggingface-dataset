# Xylolabs/granite-4.2-8b-MLX-4bit

## Resumen

`Xylolabs/granite-4.2-8b-MLX-4bit` es una cuantizacion a 4 bits en formato MLX del modelo base `ibm-granite/granite-4.2-8b` de IBM, publicada por Xylolabs para ejecucion en Apple Silicon. El modelo resuelve el problema de desplegar un modelo de 8.000 millones de parametros en equipos Mac con memoria unificada limitada (desde 16 GB), manteniendo una fidelidad alta respecto a la referencia en BF16.

La cuantizacion emplea una mezcla de precisiones (4-bit/6-bit/8-bit) con calibracion OBS basada en el hessiano y grupos de cuantizacion de tamano 64, con normas, escalas y sesgos en BF16. El repositorio ocupa 6,5 GB y la model card reporta una divergencia KL de 0,0817 y un 90,02 % de acuerdo top-1 frente al modelo BF16 en WikiText-2.

Es relevante porque permite ejecutar localmente un modelo conversacional de la familia Granite en portatiles y equipos de escritorio Mac sin GPU dedicada, mediante la libreria `mlx-lm`, con una ventana de contexto reportada de 32K tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia Granite; no se detalla en la informacion proporcionada) |
| Parametros totales | 8B (segun el nombre del modelo base `granite-4.2-8b`; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | 4-bit MLX con mezcla 4-bit/6-bit/8-bit, calibracion OBS (Hessian), grupos afines g=64, normas/escalas/sesgos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo base `ibm-granite/granite-4.2-8b` (tipo de transformer, numero de capas, atencion, etc.), ni los datos de entrenamiento, numero de tokens, composicion del dataset o tecnicas de alineacion como RLHF o DPO. Tampoco se indica si el modelo base emplea mecanismos como decodificacion especulativa o atencion lineal.

Lo que si se documenta es el proceso de cuantizacion: se parte del checkpoint BF16 `ibm-granite/granite-4.2-8b` (revision `a7042144`) y se aplica una cuantizacion MLX de 4 bits con calibracion OBS (Optimal Brain Surgeon, basada en el hessiano) y precision mixta (4-bit/6-bit/8-bit) con grupos afines de tamano 64, manteniendo normas, escalas y sesgos en BF16. La evaluacion de fidelidad se realiza comparando la divergencia KL media y el acuerdo top-1 frente a la referencia BF16 en WikiText-2 y en prosa reservada (held-out).

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Granite 4.2 8B, aunque no se detallan en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; la model card no lista idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.
- Ejecucion local en Apple Silicon mediante `mlx-lm`.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede ejecutarse en un MacBook Air o Mac mini con 16 GB de memoria unificada con 32K de contexto, lo que permite mantener conversaciones multi-turno con historial extenso sin conexion a la nube.
- Prototipado de aplicaciones de IA en Apple Silicon: desarrolladores que trabajan en macOS pueden integrar el modelo via `mlx-lm` para pruebas rapidas de prompts y flujos conversacionales antes de desplegar en produccion.
- Generacion de texto y resumenes en local: con 6,5 GB de pesos, es adecuado para tareas de redaccion, resumen y extraccion de informacion en entornos donde no se permite enviar datos a servicios externos.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye metricas de KL y top-1 frente a BF16, lo que lo convierte en un punto de referencia para estudiar el impacto de la cuantizacion 4-bit en modelos de 8B.
- Investigacion en eficiencia de inferencia: la mezcla 4-bit/6-bit/8-bit con calibracion OBS es un caso de estudio para tecnicas de cuantizacion post-entrenamiento en el ecosistema MLX.
- Despliegue en equipos de sobremesa Mac Studio: con 64 GB o mas de memoria unificada se puede ejecutar el modelo junto con otras cargas de trabajo, manteniendo 32K de contexto.
- Base para fine-tuning o adaptacion local: al estar bajo licencia Apache 2.0 y en formato safetensors MLX, puede servir como punto de partida para ajustes en macOS.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de la cuantizacion frente al modelo BF16 de referencia (divergencia KL media y acuerdo top-1):

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS | 6,55 GB | 0,081666 | 90,02 % | 0,044837 | 91,72 % |
| Xylolabs MLX 8-bit | 9,34 GB | 0,0094806 | 97,12 % | 0,0042579 | 97,5 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 6,5 GB; la model card indica que cabe desde 16 GB de memoria unificada en Apple Silicon.
- Hardware recomendado (segun la model card):
  - MacBook Air / Mac mini con 16 GB: cabe, contexto 32K.
  - MacBook Pro / Mac mini con 24 GB: cabe, contexto 32K.
  - MacBook Pro con 36 GB: cabe, contexto 32K.
  - MacBook Pro / Mac mini con 48 GB: cabe, contexto 32K.
  - MacBook Pro / Mac Studio con 64 GB: cabe, contexto 32K.
  - Mac Studio con 128 GB: cabe, contexto 32K.
  - Mac Studio Ultra con 256 GB: cabe, contexto 32K.
- GPU dedicadas (A100, H100, RTX 4090): no aplica; el formato MLX esta orientado a Apple Silicon y no se documenta soporte en CUDA.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate --model Xylolabs/granite-4.2-8b-MLX-4bit --prompt "Hello"`). No se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Tamano | Licencia | Fidelidad vs BF16 |
|---|---|---|---|---|---|---|
| Xylolabs MLX 4-bit (este) | 8B (base) | 32K | MLX safetensors | 6,55 GB | Apache 2.0 | KL 0,0817 / top-1 90,02 % (WikiText-2) |
| Xylolabs MLX 8-bit | 8B (base) | 32K | MLX safetensors | 9,34 GB | Apache 2.0 | KL 0,00948 / top-1 97,12 % (WikiText-2) |
| ibm-granite/granite-4.2-8b (BF16) | 8B | no disponible | safetensors | no disponible | Apache 2.0 | referencia |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion 4-bit introduce degradacion medible: 0,0817 de KL y 90,02 % de acuerdo top-1 en WikiText-2 frente a BF16, lo que puede afectar a tareas sensibles a la precision.
- El modelo solo esta disponible en formato MLX, por lo que no es directamente utilizable en GPUs NVIDIA/AMD ni en entornos CUDA sin conversion.
- No se documentan los idiomas soportados; no se puede asumir un rendimiento multilingue sin verificar el modelo base.
- No se documentan capacidades de tool calling, agentes ni modo thinking; conviene validarlas contra la model card del modelo base antes de usarlo en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas en la informacion disponible.
- Sesgos conocidos: no disponible.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base `ibm-granite/granite-4.2-8b`.
- El recuento de parametros no esta verificado por la plataforma; el tamano de 8B proviene del nombre del modelo base.
- El repositorio tiene pocas descargas (236) y 0 likes en el momento de la consulta, lo que limita la validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/granite-4.2-8b-MLX-4bit
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Version 8-bit emparejada: https://huggingface.co/Xylolabs/granite-4.2-8b-MLX-8bit
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/granite-4.2-8b-mlx-4bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de herramientas Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (relativo al repositorio): https://huggingface.co/Xylolabs/granite-4.2-8b-MLX-4bit/blob/main/BENCHMARKS.md
