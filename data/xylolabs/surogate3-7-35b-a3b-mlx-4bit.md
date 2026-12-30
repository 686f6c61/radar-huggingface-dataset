# Xylolabs/Surogate3.7-35B-A3B-MLX-4bit

## Resumen

Surogate3.7-35B-A3B-MLX-4bit es una cuantizacion en 4 bits para MLX del modelo surogate/Surogate3.7-35B-A3B, publicada por Xylolabs el 4 de diciembre de 2026. El modelo base es una arquitectura MoE (tag: qwen3_5_moe) con 35.000 millones de parametros totales y 3.000 millones activos, y esta cuantizacion esta pensada para ejecutarse en Apple Silicon mediante la libreria mlx-lm.

Su relevancia practica es que reduce el repositorio a 21,4 GB, lo que permite ejecutar el modelo en MacBook Pro de 36 GB de memoria unificada con una ventana de contexto de 32K, algo inviable con el modelo en precision completa o con la variante en 8 bits (36,83 GB). La cuantizacion utiliza un esquema mixto 4-bit/6-bit/8-bit con grupo affine g=64 y normas, escalas y sesgos en BF16, y el autor reporta una divergencia KL media de 0,02667 frente a la referencia BF16 en WikiText-2, con un 93,07% de acuerdo en el primer token.

La model card no proporciona datos sobre el proceso de entrenamiento, idiomas soportados, datos de entrenamiento ni benchmarks estandar como MMLU o HumanEval, por lo que la ficha se limita a los datos verificables de la cuantizacion y del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (arquitectura base etiquetada como qwen3_5_moe; el modelo base no detalla tipo de atencion) |
| Parametros totales | 35B (325B en el nombre del modelo base; 35.000 millones) |
| Parametros activos | 3B (según el nombre A3B) |
| Longitud de contexto | 32K (memoria de la tabla de hardware de la model card) |
| Tipos de cuantizacion | 4-bit mixed affine g=64 (4-bit/6-bit/8-bit), normas, escalas y sesgos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, libreria mlx) |
| Pipeline | image-text-to-text |
| Tamano del repo | 21,4 GB |
| Descargas | 299 |
| Likes | 0 |
| Creado | 2026-12-04 |
| Actualizado | 2026-12-30 |

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts de 35B parametros totales con 3B activos por token, según la nomenclatura A3B. La etiqueta de arquitectura de Hugging Face indica qwen3_5_moe, pero la model card no detalla el numero de expertos, el mecanismo de enrutamiento, la dimension oculta ni si la atencion es estandar o con optimizaciones tipo GQA o atencion lineal. Tampoco se documenta la composicion del dataset de entrenamiento, el numero de tokens vistos, ni si hubo fases de RLHF o DPO.

La innovacion que documenta esta publicacion concreta es la cuantizacion: Xylolabs aplica un esquema mixto de precision (4-bit para bloques principales, con precision 6-bit y 8-bit en capas seleccionadas) con grupos affine de tamano 64 y mantiene normas, escalas y sesgos en BF16. Esto produce una cuantizacion con calidad superior a un 4-bit puro, segun la comparacion con la referencia BF16 en WikiText-2 y en prosa reservada. No hay informacion sobre el metodo de calibracion ni sobre la tecnica OBS mencionada (si es calibracion basada en observacion o un algoritmo de optimizacion de pesos); aparece solo como etiqueta en la taboa de benchmarks.

## Capacidades

- Generacion de texto y razonamiento conversacional con formato multi-turno, segun el tag conversational y la pipeline image-text-to-text.
- Capacidad multimodal de imagen-a-texto (image-text-to-text) según el pipeline declarado en Hugging Face.
- No hay declaracion explicita de soporte de tool calling o function calling.
- No hay declaracion explicita de soporte de agentes o razonamiento multi-paso en la model card.
- Soporte multilingue no disponible: el campo de idiomas no esta relleno.
- Capacidad especial no disponible: no se documenta modo thinking, vision shell, audio ni otras modalidades.
- Interoperabilidad con mlx-lm y el Model Zoo de Xylolabs mediante comandos de linea de comandos.

## Casos de uso

- Ejecucion local en MacBook Pro de 36 GB: el modelo cuantizado en 4-bit ocupa 21,39 GB, por lo que cabe en memoria unificada con margen para 32K de contexto, lo que permite usarlo en inferencia local sin GPU dedicada.
- Aplicaciones conversacionales de texto e imagen en escritorio: la pipeline image-text-to-text sugiere uso en casos donde el usuario aporta una imagen y pide descripcion o analisis, combinado con dialogo multi-turno.
- Prototipado rapido en Apple Silicon con mlx_lm: el comando generate permite lanzar inferencia en una linea tras instalar mlx-lm, util para probar prompts sin infraestructura de servidores.
- Evaluacion de calidad de cuantizacion: investigadores que necesitan medir el efecto de una cuantizacion 4-bit sobre un MoE de 35B tienen la tabla de KL media y top-1 en WikiText-2 y prosa reservada como referencia.
- Aplicaciones con presupuesto de memoria ajustado: frente a la variante de 8 bits (36,83 GB), la de 4-bit permite desplegar en Mac mini de 48 GB y Mac Studio de 64 GB con margen para el sistema operativo y otros procesos.
- Integracion en flujos de desarrollo mediante agentes: la model card incluye un prompt para que un agente de codigo ejecute la carga del modelo en mlx-lm, orientado a entornos de desarrollo asistido.

## Benchmarks y rendimiento

Los unicos datos de evaluacion publicados son los relativos a la fidelidad de la cuantizacion frente a la referencia BF16 del modelo base, sobre WikiText-2 y un conjunto de prosa reservada (held-out).

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS | 21,39 GB | 0,02667 | 93,07% | 0,04180 | 92,94% |
| Xylolabs MLX 8-bit | 36,83 GB | 0,01269 | 95,15% | 0,01456 | 95,72% |

La model card remite a BENCHMARKS.md del repositorio para el resto de datos, pero no se incluyen resultados de benchmarks de tareas como MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- Memoria unificada necesaria: la tabla del autor indica que la variante 4-bit cabe en MacBook Pro de 36 GB, MacBook Pro o Mac mini de 48 GB, MacBook Pro o Mac Studio de 64 GB, Mac Studio de 128 GB y Mac Studio Ultra de 256 GB.
- Contexto soportado en todas esas configuraciones: 32K tokens, segun la misma taboa.
- GPU dedicadas (A100, H100, RTX 4090): no disponibles, ya que la publicacion esta orientada exclusivamente a Apple Silicon con MLX.
- Integracion en GPU consumer: no aplica dentro del formato MLX; no hay pesos GGUF ni cuantizaciones para llama.cpp/Ollama en esta publicacion.
- Opciones de despliegue: mlx-lm (comando mlx_lm.generate) y el Model Zoo de Xylolabs.
- Latencia y throughput: no disponibles.
- Almacenamiento: 21,4 GB de repositorio, necesario para descargar los safetensors.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos alternativos de tamano y arquitectura comparables en la documentacion proporcionada. La unica comparativa disponible es interna, entre la variante 4-bit y la 8-bit del mismo modelo.

| Modelo | Parametros | Contexto | KL WikiText-2 | Top-1 WikiText-2 | Licencia | Tamano |
|---|---:|---:|---:|---:|---|---:|
| Surogate3.7-35B-A3B-MLX-4bit | 35B totales / 3B activos | 32K | 0,02667 | 93,07% | Apache 2.0 | 21,39 GB |
| Surogate3.7-35B-A3B-MLX-8bit | 35B totales / 3B activos | no disponible | 0,01269 | 95,15% | Apache 2.0 | 36,83 GB |
| Modelos similares de terceros | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; la model card no documenta sesgos ni composicion del dataset del modelo base.
- Riesgo de alucinacion: no documentado; no hay evaluaciones de facts o verdicidad en la documentacion.
- Idiomas: no disponibles; no se indica que idiomas soporta ni si el rendimiento es homogeneo entre ellos.
- Licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con las obligaciones habituales de atribucion y aviso. No se mencionan restricciones adicionales del autor del modelo base.
- Perdida de calidad por cuantizacion: el 4-bit tiene un KL de 0,02667 frente a 0,01269 de la variante 8-bit en WikiText-2, y un top-1 de 93,07% frente a 95,15%. Tareas sensibles a precision numerica (codigo, matematicas) pueden degradarse mas que la media de prosa.
- Dependencia de plataforma: los pesos son MLX y no son compatibles directamente con vLLM, TGI ni llama.cpp; solo funcionan en Apple Silicon o con toolchains MLX.
- Contexto limitado a 32K en la tabla de hardware, sin informacion sobre si el modelo base soporta mas contexto con otras configuraciones.
- Almacenamiento y memoria: 21,4 GB de descarga y 21,39 GB en memoria, lo que exige al menos 36 GB de memoria unificada en la practica.
- No hay informacion sobre el metodo exacto de cuantizacion mixta ni reproducibilidad de la calibracion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Surogate3.7-35B-A3B-MLX-4bit
- Modelo base: https://huggingface.co/surogate/Surogate3.7-35B-A3B
- Variante 8-bit: https://huggingface.co/Xylolabs/Surogate3.7-35B-A3B-MLX-8bit
- Model Zoo de Xylolabs (guia): https://modelzoo.xylolabs.com/m/surogate3.7-35b-a3b-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados en el repositorio: BENCHMARKS.md (referenciado en la model card, sin URL directa)
