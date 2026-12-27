# Xylolabs/Hy4.1-flash-INT4

## Resumen

Hy4.1-flash-INT4 es la version cuantizada a 4 bits de Hy4.1-flash, un modelo multimodal texto-imagen desarrollado originalmente por Tencent (familia Hunyuan) y cuantizado por Xylolabs para su uso en vLLM. El modelo base es un transformer de mezcla de expertos (MoE) con 220.000 millones de parametros totales, de los cuales solo 12.000 millones estan activos por token, e incluye 64.000 millones de parametros correspondientes a tablas Engram en memoria principal. Acepta entradas de texto e imagen y genera texto con una ventana de contexto de hasta 1.048.576 tokens.

La relevancia de esta version concreta reside en su eficiencia de despliegue: el repositorio ocupa 153,4 GB frente a los 215,4 GB de la cuantizacion INT4 oficial de Tencent, una reduccion de 62 GB, y con una divergencia KL entre un 32 % y un 41 % menor en las cuatro pruebas publicadas por el autor. Los pesos necesitan 90,4 GiB de VRAM y las tablas Engram 64,7 GB de memoria principal, de modo que una sola GPU H200 es suficiente para servirlo con vLLM a una longitud de contexto de 131.072 tokens.

El modelo incorpora modo de razonamiento (etiquetas think desactivables mediante `reasoning_effort: "no_think"`), soporte de tool calling con parsers dedicados (`hy_v4`) y decodificacion especulativa opcional mediante el metodo `dfly`. Se distribuye bajo la Tencent Hy License v1.0 y solo declara soporte de ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con backbone de 42 capas y tablas Engram |
| Parametros totales | 220B (91.749.579.309 en pesos del Hub; 220B incluyendo 64B de Engram segun el modelo base) |
| Parametros activos | 12B por token |
| Longitud de contexto | Hasta 1M tokens en el modelo base; 131.072 configurados en el ejemplo de despliegue |
| Tipos de cuantizacion | INT4 con `compressed-tensors` (formato de pesos del repo); existen variantes GGUF, MLX 4-bit, EXL3 3.0bpw, Sushi STQ 4bpw, Basalt, Strata y NVFP4 del mismo autor |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Tencent Hy License, Version 1.0 (`license:other`, `tencent-hy-license`) |
| Formato de pesos | safetensors (libreria vLLM, imagen `vllm/vllm-openai:hy41-flash`), con requisito de commit `a8a0566` de vLLM |

## Arquitectura y entrenamiento

El backbone linguistico tiene 42 capas entre densas y de mezcla de expertos; la model card disponible se interrumpe en la descripcion de las mismas, por lo que no se detallan la composicion exacta de capas ni el numero de expertos por bloque. El modelo incorpora tablas Engram, un mecanismo de memoria externa de 64.700 millones de parametros que se mantiene en RAM del host (64,7 GB) y no en VRAM, lo que explica la diferencia entre los parametros almacenados y el espacio necesario en GPU. El pipeline declarado es `image-text-to-text`, con torre de vision integrada y decodificacion nativa de imagenes a texto.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO. Si se documenta una innovacion tecnica clave: la decodificacion especulativa DFly2.1 (`method: "dfly"`, `num_speculative_tokens: 7`), que eleva el rendimiento de una peticion individual de 96 a 143 tokens por segundo segun cifras del autor. La cuantizacion se realizo con la toolchain `tensix-bfp-gptq` de Xylolabs, que reduce el tamano de pesos un 29 % respecto a la INT4 oficial manteniendo mejor fidelidad respecto a BF16.

## Capacidades

- Generacion de texto conversacional multi-turno con ventana de contexto de hasta 1M tokens (131.072 tokens en la configuracion de ejemplo).
- Comprension de imagenes: entrada nativa texto-imagen, orientada a tareas de conocimiento cotidiano y trabajo de escritorio.
- Razonamiento con modo thinking activable y desactivable por peticion (`reasoning_effort: "no_think"`), util para separar calidad razonada de latencia baja.
- Tool calling y function calling mediante `--tool-call-parser hy_v4` y `--enable-auto-tool-choice`, con parser de razonamiento `hy_v4`.
- Soporte de agentes y razonamiento en varios pasos, con casos declarados de "computer use" y desarrollo frontend.
- Multilingue limitado a ingles y chino segun los metadatos del Hub.
- Decodificacion especulativa DFly2.1 para acelerar la generacion autoregresiva.
- Compatibilidad con vLLM (imagen especifica `hy41-flash` o build con el commit `a8a0566`) y con SGLang segun el modelo base.

## Casos de uso

- Agente de automatizacion de escritorio ("computer use"): el modelo procesa capturas de pantalla y decide acciones sobre interfaces, con parser de tool calling nativo para invocar herramientas y longitud de contexto suficiente para mantener el historial de pasos de una tarea larga.
- Asistente de desarrollo frontend: genera codigo HTML/CSS/JS a partir de descripciones y capturas de diseno, con razonamiento activado en tareas de depuracion y desactivado en completado rapido.
- Atencion al cliente bilingue ingles-chino: mantiene conversaciones multi-turno con hasta 131.072 tokens de contexto, lo que permite adjuntar manuales o historiales extensos sin truncamiento.
- Analisis documental con imagenes: extraccion de informacion de capturas, diagramas o formularios combinados con texto, usando el pipeline `image-text-to-text` en una API compatible con OpenAI servida por vLLM.
- Generacion aumentada por recuperacion (RAG) de gran volumen: la ventana de 1M tokens del modelo base permite inyectar corpus extensos; en despliegue practico con INT4 se trabaja en 131.072 tokens equilibrando VRAM y calidad.
- Razonamiento por lotes con throughput moderado: con `--max-num-seqs 16` y decodificacion especulativa DFly, adecuado para tareas internas donde una H200 debe servir varias peticiones concurrentes.
- Evaluacion de calidad de cuantizaciones: util como referencia en pipelines de investigacion que comparan claves KL frente a BF16 en textos propios, WikiText-2 y salidas de modo thinking.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las metricas de fidelidad de cuantizacion (divergencia KL respecto al modelo BF16 en una H200; cuanto mas baja, mejor) y el porcentaje Top-1 de coincidencia de token:

| Cuantizacion | Tamano | KL, respuestas propias | KL, WikiText-2 | KL, held-out | KL, thinking | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs INT4 | 153,4 GB | 0,0303 | 0,0511 | 0,0513 | 0,0304 | 96,4 % |
| Tencent INT4 | 215,4 GB | 0,0515 | 0,0815 | 0,0750 | 0,0487 | 95,4 % |

Doce con `dfly` y 7 tokens especulativos, el rendimiento de una peticion individual pasa de 96 a 143 tokens por segundo. No se han publicado resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM necesaria: 90,4 GiB para los pesos INT4 en GPU, mas 64,7 GB de memoria principal (RAM del host) para las tablas Engram.
- GPU recomendadas: una NVIDIA H200 es suficiente segun el ejemplo oficial; no se documentan configuraciones con A100, H100 de 80 GB o GPUs consumer.
- GPU consumer: no cabe en tarjetas consumer actuales dado el requisito de 90,4 GiB de VRAM mas 64,7 GB de RAM; no disponible ninguna referencia de ejecucion en RTX 4090 o similares.
- Despliegue: vLLM (imagen `vllm/vllm-openai:hy41-flash` o build con el commit `a8a0566`), backend de atencion `FLASHMLA_SPARSE`, `--max-num-seqs 16`, `--gpu-memory-utilization 0.92`. El modelo base cita tambien SGLang y Transformers.
- Rendimiento observado: 96 tokens/s por peticion sin especulacion y 143 tokens/s con DFly2.1 y 7 tokens candidatos en una H200; latencia y throughput agregado para lotes no disponibles.
- Formatos alternativos del mismo autor (GGUF, MLX 4-bit, EXL3, Sushi STQ, Basalt, Strata, NVFP4) pueden facilitar despliegues en entornos distintos de vLLM, aunque sus requisitos no se detallan en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano repo | Calidad de cuantizacion | Licencia | Disponibilidad |
|---|---|---|---:|---|---|---|
| Xylolabs Hy4.1-flash-INT4 (este) | 220B totales (12B activos, 64B Engram) | 1M (131.072 configurados) | 153,4 GB | KL 0,0303-0,0513; Top-1 96,4 % | Tencent Hy License v1.0 | Hugging Face, vLLM |
| Tencent Hy4.1-flash-INT4 | 220B totales | 1M | 215,4 GB | KL 0,0487-0,0815; Top-1 95,4 % | Tencent Hy License v1.0 | Hugging Face |
| Xylolabs Hy4.1-flash-NVFP4 | 220B totales | 1M | no disponible | Mas preciso que INT4 pero mas lento en prompts largos | Tencent Hy License v1.0 | Hugging Face |
| Xylolabs Hy4.1-flash-GGUF / MLX 4-bit / EXL3 3.0bpw / Sushi STQ 4bpw / Basalt / Strata | 220B totales | 1M | no disponible | no disponible | Tencent Hy License v1.0 | Hugging Face |

No se dispone de datos en la informacion proporcionada sobre modelos comparables de otros desarrolladores con arquitectura MoE multimodal de tamano similar.

## Limitaciones y advertencias

- La cuantizacion INT4 introduce divergencia respecto al modelo BF16: KL entre 0,0303 y 0,0513 y Top-1 del 96,4 %, lo que implica un 3,6 % de discrepancias en el token predicho; las tareas sensibles a precision deben validarse frente al modelo de referencia.
- Idiomas declarados exclusivamente ingles y chino: el rendimiento en castellano u otros idiomas no esta garantizado ni medido.
- Riesgo de alucinacion inherente a modelos de lenguaje de gran tamano; no se publican evaluaciones de factualidad en la informacion disponible.
- La model card de la cuantizacion no detalla sesgos conocidos; el codigo de la licencia Tencent Hy v1.0 debe revisarse antes de uso comercial, ya que impone condiciones adicionales especificas.
- La decodificacion especulativa DFly y el backend `FLASHMLA_SPARSE` requieren versiones concretas de vLLM (commit `a8a0566` o imagen `hy41-flash`): un despliegue con otra version puede fallar o degradar el rendimiento.
- El despliegue exige atencion al consumo de memoria del host: las tablas Engram ocupan 64,7 GB de RAM ademas de los 90,4 GiB de VRAM, un requisito facilmente infravalorado en entornos contenedorizados.
- El modo de razonamiento (etiquetas think) incrementa latencia y consumo de tokens; debe desactivarse explicitamente con `reasoning_effort: "no_think"` cuando no sea necesario.
- Los datos de velocidad (96 y 143 tokens/s) corresponden a una unica peticion en H200 y no informan de latencia con batching concurrente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Hy4.1-flash-INT4
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Cuantizacion INT4 oficial de Tencent: https://huggingface.co/tencent/Hy4.1-flash-INT4
- Variante NVFP4 de Xylolabs: https://huggingface.co/Xylolabs/Hy4.1-flash-NVFP4
- GGUF: https://huggingface.co/Xylolabs/Hy4.1-flash-GGUF
- MLX 4-bit: https://huggingface.co/Xylolabs/Hy4.1-flash-MLX-4bit
- EXL3 3.0bpw: https://huggingface.co/Xylolabs/Hy4.1-flash-EXL3-3.0bpw
- Sushi STQ 4bpw: https://huggingface.co/Xylolabs/Hy4.1-flash-Sushi-STQ-4bpw
- Basalt: https://huggingface.co/Xylolabs/Hy4.1-flash-Basalt
- Strata: https://huggingface.co/Xylolabs/Hy4.1-flash-Strata
- Repositorio de la toolchain de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Commit de vLLM requerido: https://github.com/vllm-project/vllm/commit/a8a0566cc6225723bf522cc023754ee02259dda3
- Web oficial de Tencent Hy: https://hy.tencent.ai/research/hy4-flash
- GitHub de Tencent Hunyuan Hy4.1-flash: https://github.com/Tencent-Hunyuan/Hy4.1-flash
- ModelScope: https://modelscope.cn/models/Tencent-Hunyuan/Hy4.1-flash
- AtomGit: https://ai.gitcode.com/tencent_hunyuan/Hy4.1-flash
- README en chino del modelo base: https://huggingface.co/tencent/Hy4.1-flash/blob/main/README_CN.md
- Benchmarks de cuantizacion (archivo del repo): https://huggingface.co/Xylolabs/Hy4.1-flash-INT4/blob/main/BENCHMARKS.md
- Valores fuente de precision por tamano: https://huggingface.co/Xylolabs/Hy4.1-flash-INT4/blob/main/accuracy-by-size.csv
