# Xylolabs/Speed-2-Decider-Pro-NVFP4

## Resumen

Speed-2-Decider-Pro-NVFP4 es una version cuantizada en NVFP4 (W4A16, formato ModelOpt, block size 16) de sKT-Ai-Labs/Speed-2-Decider-Pro, publicada por Xylolabs. El modelo base es un Mixture-of-Experts (MoE) ligero entrenado desde cero para tomar decisiones tipadas: dado un estado actual y un conjunto de opciones etiquetadas, selecciona la opcion optima y devuelve probabilidades calibradas entre las alternativas.

Esta variante convierte los pesos del formato `Speed2CausalLM` al layout estandar `MixtralForCausalLM` para poder servirse en vLLM con soporte de cuantizacion FP4 de NVIDIA. Solo se cuantizan los expertos; embeddings, atencion y routers permanecen en mayor precision. El repositorio ocupa 0,625 GB, lo que permite desplegar el modelo en una GPU de 8 GB con margen para buffers de vLLM.

Su relevancia radica en que ofrece un modelo de decision especializado y de muy bajo coste computacional, util como componente interno en agentes y pipelines que necesitan resolver elecciones discretas con probabilidades calibradas, en lugar de recurrir a un LLM generalista de gran tamano para cada decision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), convertida de `Speed2CausalLM` a `MixtralForCausalLM` |
| Parametros totales | no disponible (recuento de parametros sin verificar en la informacion proporcionada) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona cache para contexto de 2K) |
| Tipos de cuantizacion | NVFP4 (W4A16, ModelOpt, block size 16); tambien existen variantes GGUF y MLX 3/4/6/8-bit del mismo modelo base |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 0,625 GB) |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts ligero entrenado desde cero especificamente para decisiones tipadas. La entrada sigue el formato de prompt con instrucciones, estado y una lista de `Options:` etiquetadas; la salida es la etiqueta seleccionada junto con probabilidades normalizadas sobre todas las opciones candidatas.

La version NVFP4 aplica cuantizacion W4A16 con formato ModelOpt y block size 16 exclusivamente a los expertos, dejando embeddings, atenciones y routers sin cuantizar. La conversion unifica las matrices de embedding de entrada y `lm_head` del modelo original (que tenian 5.967 de 262.162 filas con diferencias ligeras), usando `lm_head` para ambas. La actualizacion del 22 de diciembre de 2026 hizo que las capas que vLLM fusiona compartan una unica escala y elimino las escalas de activacion del archivo. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO.

## Capacidades

- Toma de decisiones tipadas: selecciona una opcion entre un conjunto etiquetado dado un estado y unas instrucciones.
- Estimacion de probabilidades calibradas sobre todas las opciones candidatas.
- Clasificacion binaria y multietiqueta expresada como opciones (`true`/`false`, enums, etc.).
- Soporte de conversaciones en formato prompt de chat con secciones `### User:` y `### Assistant:`.
- Compatible con transformers, text-generation-inference y vLLM.
- No orientado a generacion de texto general: la propia model card indica que no responde preguntas generales como la capital de un pais.

## Casos de uso

- Enrutamiento de decisiones en agentes: dado un estado y un conjunto de acciones posibles (por ejemplo, continuar, escalar o finalizar), el modelo devuelve la accion y sus probabilidades para decidir el siguiente paso del agente.
- Automatizacion de soporte con reglas de negocio: evaluar si procede un reembolso, cancelacion o escalado a humano tratando cada accion como una opcion etiquetada.
- Clasificacion multiclase ligera: categorizar tickets, correos o incidencias convirtiendo las categorias en opciones y usando la opcion con mayor probabilidad.
- Filtros de seguridad y moderacion: decisiones binarias tipo permitir/bloquear o apto/no apto con probabilidad asociada para fijar umbrales.
- Control de flujo en pipelines: seleccionar entre rutas alternativas de procesamiento segun el estado del pipeline, con bajo coste de inferencia al ser un modelo MoE cuantizado de 0,625 GB.
- Validacion y analisis de modelos: comparar la dispersion de probabilidades entre decisiones, util en evaluaciones internas y auditorias de decisiones automatizadas.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos contra BF16 con escalas de vLLM sobre 80 ventanas de WikiText-2, 39 de chat y 40 held-out de 512 tokens:

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | KL media | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 0,625 GB | 0,03052 | 0,02821 | 0,01950 | 0,02608 | 87,27 % |

| Servido en vLLM | Redondeo de pesos | Perplejidad WikiText-2 | Perplejidad held-out |
|---|---|---:|---:|
| Xylolabs NVFP4, NVIDIA DGX Spark | solo pesos | 485,3 | 2044,3 |
| BF16, NVIDIA DGX Spark | - | 481,7 | 2014,4 |

Adicionalmente: en 180 preguntas de decision, el archivo NVFP4 coincide con BF16 en 167 casos; con activaciones de 4 bits, la perplejidad en DGX Spark fue 491,0 y 2125,2 y la coincidencia con BF16 fue de 165 de 180. La model card advierte de que la perplejidad sobre texto ordinario es alta incluso en BF16 porque el modelo esta entrenado para decisiones, no para lenguaje general.

## Requisitos de hardware

- Peso del repositorio: 0,625 GB; la cache para un contexto de 2K ocupa menos de 0,1 GB.
- VRAM recomendada: 8 GB teniendo en cuenta los buffers de vLLM.
- Caben en GPU de consumo (8 GB o mas), ademas de NVIDIA DGX Spark, donde fue validado.
- Despliegue principal: vLLM con `--quantization modelopt_fp4` (validado en vLLM 0.35.0rc1.dev499 sobre DGX Spark); el modelo base y otras variantes estan disponibles tambien en GGUF y MLX para otros entornos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tamano | Contexto | Licencia | Notas |
|---|---|---:|---:|---|---|
| Xylolabs/Speed-2-Decider-Pro-NVFP4 | MoE, NVFP4 W4A16 | 0,625 GB | 2K (cache mencionada) | Apache-2.0 | conversion de MixtralForCausalLM para vLLM |
| sKT-Ai-Labs/Speed-2-Decider-Pro | MoE (`Speed2CausalLM`) | no disponible | no disponible | no disponible | modelo base en BF16 |
| Speed-2-Decider-Pro GGUF | MoE cuantizado GGUF | no disponible | no disponible | no disponible | otra cuantizacion del mismo base |
| Speed-2-Decider-Pro MLX 3/4/6/8-bit | MoE cuantizado MLX | no disponible | no disponible | no disponible | variantes para Apple Silicon |

## Limitaciones y advertencias

- No es un modelo de proposito general: no responde preguntas generales (la model card cita explicitamente el ejemplo de la capital de un pais).
- La perplejidad sobre texto ordinario es muy alta aunque sea el BF16 de referencia; la evaluacion debe hacerse en tareas de decision, no de lenguaje.
- Solo se han cuantizado los expertos; embeddings, atencion y routers se mantienen sin cuantizar, por lo que la reduccion de tamano es parcial respecto al modelo base.
- El archivo fue reemplazado el 22 de diciembre de 2026 (escalas compartidas entre capas fusionadas y sin escalas de activacion); descargas anteriores no son compatibles con vLLM.
- La matriz de embedding de entrada reutiliza `lm_head`, lo que introduce diferencias frente al modelo original en 5.967 filas de 262.162.
- Con activaciones de 4 bits el rendimiento degrada respecto a la version solo de pesos (perplejidad 2125,2 frente a 2044,3 y 165/180 frente a 167/180 en coincidencia).
- No hay informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion mas alla de lo indicado.
- Licencia Apache-2.0: uso comercial permitido siempre que se cumplan sus condiciones de atribucion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-NVFP4
- Modelo base: https://huggingface.co/sKT-Ai-Labs/Speed-2-Decider-Pro
- Variante GGUF: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-GGUF
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-MLX-8bit
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-MLX-4bit
- Variante MLX 3-bit: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-MLX-3bit
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/speed-2-decider-pro-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
