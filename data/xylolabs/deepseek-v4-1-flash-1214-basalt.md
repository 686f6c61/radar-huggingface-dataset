# Xylolabs/DeepSeek-V4.1-Flash-1214-Basalt

## Resumen

DeepSeek-V4.1-Flash-1214-Basalt es un checkpoint cuantizado del modelo multimodal DeepSeek-V4.1-Flash-1214, publicado por Xylolabs el 15 de diciembre de 2026. El modelo base ha sido desarrollado por DeepSeek AI y emplea una arquitectura de mezcla de expertos (MoE) con capacidades de vision, segun los tags de la model card (pipeline `image-text-to-text`).

La cuantizacion Basalt es un formato propietario de empaquetado en un unico fichero (extension `.basalt`) disenado especificamente para estaciones de trabajo NVIDIA Blackwell. El pack empaqueta el tronco y la cabeza en `Q8_0`, los embeddings en `Q6_K`, los expertos enrutados en formato trellis `PAIR1`, un drafter de decodificacion especulativa en `MXFP8` y la vision en BF16. Segun la model card, el repo ocupa 609,6 GB.

Es relevante porque permite ejecutar un modelo multimodal de gran tamano en GPUs Blackwell de escritorio mediante una herramienta dedicada (`basalt`), con variantes adicionales ya publicadas en GGUF, NVFP4 y MLX (3 y 4 bits). El modelo tiene 93.323 descargas y licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo MoE multimodal (vision + texto) con drafter especulativo DSpark |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Basalt STQ: `Q8_0` tronco y cabeza, `Q6_K` embeddings, `Q5_K` Engram, `MXFP8` drafter, BF16 vision, `PAIR1` trellis en expertos enrutados; packs STQ-2.7bpw y STQ-1.75bpw |
| Idiomas soportados | no disponible (no especificado en la model card) |
| Licencia | MIT |
| Formato de pesos | `.basalt` (Basalt v8 STQ, fichero unico); variantes en GGUF, NVFP4, MLX-4bit y MLX-3bit |

## Arquitectura y entrenamiento

La model card no detalla los datos de entrenamiento ni las tecnicas de post-entrenamiento (RLHF/DPO) del modelo base DeepSeek-V4.1-Flash-1214. Si se indica que el modelo es un checkpoint cuantizado del mismo: un MoE multimodal con vision, con decodificacion especulativa mediante un drafter denominado DSpark (cuantizado en `MXFP8`) y una componente llamada Engram (cuantizada en `Q5_K`).

La diferenciacion principal de esta publicacion es el formato Basalt v8 STQ, orientado a NVIDIA Blackwell. Combina cuantizacion de bajo bit en los expertos (trellis `PAIR1`, por debajo de 4,5 bits por peso en los packs de 2,7 y 1,75 bpw) con pesos mas exigentes en tronco y cabeza (`Q8_0`) y vision en BF16. La model card reporta una evaluacion de precision de los expertos enrutados frente al modelo original en 2x NVIDIA H200, midiendo divergencia KL en WikiText-2, chat y texto reservado (8.176 tokens por split, 40 prompts greedy), con un "answer check" de 40/40 en ambos packs.

## Capacidades

- Generacion de texto y razonamiento conversacional
- Capacidades de vision dado el pipeline `image-text-to-text` y la presencia de pesos de vision en BF16
- Agentes y tareas de terminal (medido en Terminal-Bench 4.1 y Terminal-Bench Science 0.1)
- Decodificacion especulativa integrada via el drafter DSpark
- Capacidades multilingues: no disponibles en la informacion proporcionada
- Tool calling y function calling: no disponibles en la informacion proporcionada

## Casos de uso

- Ejecucion local en estaciones de trabajo Blackwell: el pack `.basalt` se sirve con `basalt serve` en una o varias GPUs (por ejemplo `--gpu 0,1 --gpu-mode split`), lo cual permite desplegar el modelo sin cluster.
- Asistentes de codigo orientados a terminal: el modelo destaca en Terminal-Bench (61,1 en Terminal-Bench 4.1) y puede integrarse en flujos con un agente que ejecute tareas de shell.
- Tareas cientificas y de analisis: Terminal-Bench Science 0.1 (46,5) indica utilidad en workflows tecnicos con comandos y herramientas.
- Analisis de imagenes acompanadas de texto: al soportar input imagen-texto, encaja en pipelines de descripcion o extraccion de informacion visual.
- Servicio multi-turno con decodificacion especulativa: el drafter DSpark acelera la generacion sin reentrenar el modelo.
- Pipeline de evaluacion comparado con DeepSeek-V4.1-Flash-1214 nativo: se pueden comparar KL divergences frente al original en WikiText-2 y chat segun la model card.

## Benchmarks y rendimiento

Resultados del modelo base (DeepSeek-V4.1-Flash-1214) reportados en la model card:

| Benchmark | DS-V4.1-Flash-1214 | DS-V4.1-Flash-1017 | Minimax M4 | Kimi K3.1 Pro | GPT 6.2 Sol | Claude Opus 5.5 |
|---|---:|---:|---:|---:|---:|---:|
| Terminal-Bench 4.1 | 61,1 | 39,2 | 56,6 | 68,2 | 61,5 | 66,4 |
| Terminal-Bench Science 0.1 | 46,5 | 11,3 | 42,9 | 38,1 | 67,1 | 63,0 |

Metricas de cuantizacion (expertos enrutados frente al modelo original, en 2x H200):

| Pack | Tamano fichero | Cargado | WikiText-2 KL | Chat KL | Held-out KL | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| STQ-2.7bpw | 337,92 GB | 188,8 GiB | 0,095238 | 0,053625 | 0,075499 | 40/40 |
| STQ-1.75bpw | 271,72 GB | 127,1 GiB | 0,285300 | 0,162303 | 0,172852 | 40/40 |

## Requisitos de hardware

- VRAM estimada: 188,8 GiB (STQ-2.7bpw) y 127,1 GiB (STQ-1.75bpw) segun los datos de carga de la model card.
- GPUs recomendadas: NVIDIA Blackwell (el formato esta orientado a esta generacion); la model card menciona H200 para las mediciones de precision de la cuantizacion.
- Consumer GPU: no cabe en GPUs de consumo habituales por el tamano de memoria requerido, salvo configuraciones con multiples GPUs o variantes adicionales de menor tamano.
- Despliegue: herramienta `basalt` con `basalt serve <fichero>.basalt`, con soporte de reparto multi-GPU (`--gpu-mode split`).
- Latencia y throughput: no disponibles; la model card no los reporta.

## Comparativa con modelos similares

| Modelo | Tamano / formato | Categoria | Licencia | Notas |
|---|---|---|---|---|
| Xylolabs STQ-2.7bpw | 337,92 GB fichero, 188,8 GiB cargado | Cuantizacion del mismo base | MIT | Menor KL (0,095 en WikiText-2) |
| Xylolabs STQ-1.75bpw | 271,72 GB fichero, 127,1 GiB cargado | Cuantizacion del mismo base | MIT | Menor huella, mayor KL (0,285) |
| DeepSeek-V4.1-Flash-1214 (base, original) | No cuantizado | Modelo de referencia | MIT | Referencia de calidad y de benchmarks |
| DeepSeek-V4.1-Flash-1017 | Version anterior | Misma familia | MIT | Menor rendimiento (39,2 vs 61,1 en Terminal-Bench 4.1) |
| Alternativas en otros formatos de Xylolabs (GGUF, NVFP4, MLX) | No disponible | Mismo base en otras cuantizaciones | MIT | Enlaces en la model card |

## Limitaciones y advertencias

- La model card no documenta sesgos ni evaluaciones de seguridad.
- Riesgo de alucinacion: no evaluado explicitamente en la informacion proporcionada; cualquier modelo de texto puede alucinar en dominios fuera de su entrenamiento.
- Sesgos linguisticos y cobertura de idiomas: no disponibles.
- Restriccion de licencia: MIT permite uso comercial, pero conviene revisar la licencia y condiciones del modelo base DeepSeek-V4.1-Flash-1214.
- Dependencia de hardware: el formato `.basalt` esta orientado a NVIDIA Blackwell y requiere la herramienta `basalt`; no es un checkpoint estandar de transformers.
- La cuantizacion introduce divergencia respecto al original; el pack STQ-1.75bpw presenta mayor KL (0,285) que STQ-2.7bpw (0,095).
- No hay informacion sobre tool calling, agentes multi-paso o capacidades de razonamiento estructurado especificas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-Basalt
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Version anterior del base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- DeepSeek-V4.1-Flash: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Guia Model Zoo: https://modelzoo.xylolabs.com/m/deepseek-v4.1-flash-1214-basalt/
- Repositorio basalt: https://github.com/jesdga95/basalt
- Packs alternativos: GGUF https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-GGUF · NVFP4 https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-NVFP4 · MLX-4bit https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-MLX-4bit · MLX-3bit https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-MLX-3bit · STQ-2.7bpw https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw · STQ-1.75bpw https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-Sushi-STQ-1.75bpw
- Web DeepSeek: https://www.deepseek.com/ · Chat: https://chat.deepseek.com/
