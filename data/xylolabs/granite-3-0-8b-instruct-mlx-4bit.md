# Xylolabs/granite-3.0-8b-instruct-MLX-4bit

## Resumen

Xylolabs/granite-3.0-8b-instruct-MLX-4bit es una cuantizacion en 4 bits, en formato MLX, de ibm-granite/granite-3.0-8b-instruct: el modelo instructivo de 8.000 millones de parametros y 32K tokens de contexto de IBM. Es un modelo denso de tipo transformer, pensado para generacion de texto y conversacion, que su cuantizacion reduce a un repositorio de 6,0 GB con pesos en safetensors para su ejecucion en Apple Silicon mediante la biblioteca MLX y mlx-lm.

La cuantizacion no es uniforme: Xylolabs emplea cuantizacion mixta de 4, 6 y 8 bits (OBS, con cuantizacion affine y tamano de grupo g=64, manteniendo normas, escalas y sesgos en BF16). Segun la propia model card, este esquema mantiene una divergencia KL media de 0,03278 frente a la referencia BF16 en WikiText-2, con un 92,45 % de acuerdo top-1, lo que lo hace util para ejecutar un modelo de clase 8B en memoria unificada de 16-24 GB en Mac sin renunciar en exceso a la fidelidad del modelo base.

La relevancia actual, a fecha de diciembre de 2026, es practica: el modelo base tiene licencia Apache 2.0, la cuantizacion se publica con la misma licencia y el ecosistema MLX permite ejecutar modelos de este tamano en portatiles Apple. El repositorio tiene 330 descargas y 0 likes, por lo que su adopcion publica es todavia muy baja.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base granite-3.0-8b-instruct); cuantizacion MLX mixta de 4/6/8 bits con cuantizacion affine g=64 |
| Parametros totales | 8.000 millones (modelo base, etiqueta 8b); recuento del repositorio sin verificar: no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.000 tokens (32K) segun la tabla de hardware de la model card |
| Tipos de cuantizacion | 4 bits OBS con capas mixtas de 4, 6 y 8 bits; normas, escalas y sesgos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria MLX) |

Datos adicionales del repositorio: tamano del repo 6,0 GB (la model card indica 5,99 GB para la cuantizacion de 4 bits), pipeline text-generation, biblioteca mlx, modelo base ibm-granite/granite-3.0-8b-instruct (revision citada `5af56291`), creado el 2026-12-03 y actualizado el 2026-12-30.

## Arquitectura y entrenamiento

La arquitectura es la del modelo base granite-3.0-8b-instruct: un transformer denso autoregresivo de 8.000 millones de parametros, sin mezcla de expertos. Sobre ese modelo, Xylolabs aplica una cuantizacion post-entrenamiento implementada en MLX, con cuantizacion affine y grupos de 64 pesos, en la que algunas capas o tensores se conservan a 6 u 8 bits y otros bajan a 4 bits (esquema descrito como OBS, "4-bit/6-bit/8-bit mixed affine g=64", con normas, escalas y sesgos en BF16). No se han aportado en la informacion disponible datos sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset, ni la presencia de RLHF/DPO.

La innovacion tecnica destacable de este repositorio no esta en la arquitectura sino en el metodo de cuantizacion: la model card proporciona metricas de fidelidad frente a la referencia BF16 (divergencia KL media y acuerdo top-1 en WikiText-2 y en prosa de validacion), lo que permite comparar la cuantizacion de 4 bits con una variante de 8 bits del mismo autor (Xylolabs/granite-3.0-8b-instruct-MLX-8bit). No se menciona decodificacion especulativa, atencion lineal ni otras optimizaciones de inferencia en la informacion disponible.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, etiqueta conversational).
- Instrucciones y seguimiento de prompts, por su condicion de modelo instructivo derivado de granite-3.0-8b-instruct.
- Ventana de contexto de hasta 32K tokens, segun la tabla de hardware de la model card.
- Ejecucion local en Apple Silicon mediante MLX y mlx-lm.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision, audio o modo "thinking": no disponible en la informacion proporcionada.
- Cobertura multilingue concreta: no disponible (el campo de idiomas del repositorio no esta relleno).

## Casos de uso

- Asistentes locales de escritorio en macOS: con 32K tokens de contexto y 6,0 GB de pesos, el modelo puede sostener conversaciones largas con documentos pegados en el prompt dentro de una memoria unificada de 16-24 GB.
- Generacion de texto enriquecido en editores y herramientas nativas de Mac: la integracion via mlx-lm permite invocar el modelo como subproceso o servidor local para autocompletar correos, redactar resumenes o reescribir parrafos sin salir del equipo.
- Prototipado rapido de aplicaciones conversacionales: la cuantizacion de 4 bits con 5,99 GB permite arrancar un 8B instructivo en un MacBook Air de 16 GB, algo inviable con los pesos BF16.
- Investigacion sobre efectos de la cuantizacion: las metricas publicadas (KL 0,03278 en WikiText-2 y 92,45 % top-1) sirven como punto de referencia para comparar esquemas de cuantizacion mixta frente a cuantizacion uniforme.
- Procesamiento de lotes de documentos largos offline: con contexto de 32K y ejecucion local sin coste por token, es adecuado para tareas repetitivas de clasificacion o extraccion sobre lotes de textos de varias paginas.
- Docencia y formacion: permite ilustrar tecnicas de cuantizacion y despliegue de LLM en hardware de consumo, con el script de inicio rapido `mlx_lm.generate` y el par 4-bit/8-bit como comparativa didactica.
- Base para evaluar el pulso entre cuantizacion 4-bit y 8-bit en pipelines propios, midiendo si el 92,45 % de acuerdo top-1 es suficiente para la aplicacion antes de subir a la variante de 8,68 GB.

Nota: no se dispone de informacion sobre soporte de tool calling ni de agentes en esta ficha, por lo que no se recomienda emplear este modelo en pipelines que dependan de esas capacidades sin verificarlas contra el modelo base.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion proporcionada son las metricas de fidelidad de la cuantizacion frente a la referencia BF16:

| Variante | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL prosa de validacion | Top-1 prosa de validacion |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS (mixe 4/6/8 bits, g=64, BF16 en normas/escalas/sesgos) | 5,99 GB | 0,03278 | 92,45 % | 0,02621 | 91,43 % |
| Xylolabs MLX 8-bit | 8,68 GB | 0,00119 | 98,24 % | 0,00122 | 97,99 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible para este repositorio ni se comparan contra otros modelos de 8B.

## Requisitos de hardware

- Tamano de pesos: 5,99 GB para la cuantizacion de 4 bits (repo de 6,0 GB); la variante de 8 bits ocupa 8,68 GB.
- Memoria unificada en Apple Silicon, segun la model card: MacBook Air o Mac mini de 16 GB, MacBook Pro o Mac mini de 24, 36, 48 y 64 GB, Mac Studio de 64 y 128 GB y Mac Studio Ultra de 256 GB, todos con contexto de 32K.
- Cabe en GPU de consumo: no se ha publicado compatibilidad con CUDA ni con GPUs NVIDIA (RTX 4090, A100, H100), ya que el formato es MLX y esta orientado a Apple Silicon.
- Opciones de despliegue: mlx-lm (`mlx_lm.generate --model Xylolabs/granite-3.0-8b-instruct-MLX-4bit --prompt "Hello"`), con instalacion previa via `pip install -U mlx-lm`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.
- Requisito adicional: para el contexto de 32K hay que reservar memoria para la cache KV, no solo para los pesos de 5,99 GB; la model card asocia el modelo a equipos de 16 GB o mas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/granite-3.0-8b-instruct-MLX-4bit | 8B (base) | 32K | MLX safetensors, 5,99 GB | Apache 2.0 | KL 0,03278 / top-1 92,45 % (WikiText-2) | Hugging Face, 330 descargas, 0 likes |
| Xylolabs/granite-3.0-8b-instruct-MLX-8bit | 8B (base) | no disponible en esta ficha | MLX, 8,68 GB | no indicada (la del base es Apache 2.0) | KL 0,00119 / top-1 98,24 % | Hugging Face |
| ibm-granite/granite-3.0-8b-instruct | 8B | 32K (heredado por la variante MLX) | BF16 safetensors | Apache 2.0 | Referencia de las metricas KL | Hugging Face, repo oficial de IBM |

Otras alternativas de la misma clase (modelos de 7-8B instructivos cuantizados para Apple Silicon) no se han documentado en la informacion proporcionada: no disponible.

## Limitaciones y advertencias

- La cuantizacion de 4 bits introduce una deriva medible: 0,03278 de KL y un 7,55 % de desacuerdo top-1 respecto al BF16 en WikiText-2, mayor en tareas generativas largas o codigo.
- Sesgos conocidos del modelo base: no disponibles en la informacion proporcionada. Se recomienda auditar el modelo base de IBM antes de uso en produccion.
- Riesgo de alucinacion: no documentado para esta cuantizacion; al ser un derivado cuantizado de un 8B, se espera un comportamiento similar al base, con el ruido adicional de la cuantizacion.
- Idiomas soportados: no disponibles; no consta que el modelo base cubra un conjunto de idiomas amplio, por lo que conviene validar el castellano antes de usarlo.
- Ambito de ejecucion restringido: el formato MLX solo se ejecuta en Apple Silicon con el ecosistema MLX/mlx-lm; no es directamente compatible con CUDA, vLLM ni llama.cpp.
- Capacidades no verificadas: tool calling, agentes, vision y modo de razonamiento no estan documentados en esta ficha.
- Licencia: Apache 2.0, permite uso comercial con atribucion y sin garantias; el modelo se ofrece "tal cual".
- Alcance del recuento de parametros sin verificar: el tamano de 8B proviene del nombre del modelo base; no se ha comprobado sobre los pesos cuantizados.
- Repositorio de terceros con muy baja adopcion (330 descargas, 0 likes): conviene validar la integridad de los pesos y la reproducibilidad de las metricas de KL antes de integrarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-3.0-8b-instruct-MLX-4bit
- Modelo base: https://huggingface.co/ibm-granite/granite-3.0-8b-instruct
- Variante de 8 bits: https://huggingface.co/Xylolabs/granite-3.0-8b-instruct-MLX-8bit
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/granite-3.0-8b-instruct-mlx-4bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- BENCHMARKS.md del repositorio: https://huggingface.co/Xylolabs/granite-3.0-8b-instruct-MLX-4bit/blob/main/BENCHMARKS.md
