# Xylolabs/Surogate3.7-35B-A3B-MLX-4bit

## Resumen

Surogate3.7-35B-A3B-MLX-4bit es una cuantizacion de 4 bits para Apple Silicon, en formato MLX, del modelo base surogate/Surogate3.7-35B-A3B. La publica Xylolabs, un tercero que no es el autor original del modelo, y esta pensada para ejecutar un modelo de mezcla de expertos de aproximadamente 34.660 millones de parametros totales en equipos con memoria unificada desde 36 GB. El pipeline declarado es text-generation y la libreria de ejecucion es mlx.

El modelo base es un MoE de la familia qwen3_5_moe, segun la etiqueta de arquitectura del repositorio, con nomenclatura A3B que sugiere del orden de 3.000 millones de parametros activos por token, aunque ese dato no aparece confirmado en la informacion disponible. La cuantizacion aplica calibracion Hessian OBS con precisiones mixtas (4, 6 y 8 bits) en grupos de 64, manteniendo normas, escalas y sesgos en BF16, y se publica junto a una variante de 8 bits del mismo autor.

Su relevancia practica es que permite desplegar un MoE de 35B en portatiles y equipos de sobremesa de Apple sin GPU dedicada, con una perdida de fidelidad medida frente a la referencia BF16 (KL media de 0,0267 en WikiText-2 y acuerdo top-1 del 93,07 %). La licencia declarada es Apache 2.0, lo que facilita el uso comercial, aunque se heredan las condiciones y limitaciones del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (etiqueta qwen3_5_moe); detalles internos no disponibles |
| Parametros totales | 34.660.608.768 (34,66 B) |
| Parametros activos | no disponible (la nomenclatura A3B sugiere unos 3 B activos, sin confirmar) |
| Longitud de contexto | 32K segun la tabla de hardware de la model card; contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | MLX 4 bits con precision mixta 4/6/8 bits, affine g=64, normas/escalas/sesgos en BF16; existe variante MLX 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

El repositorio es una cuantizacion, no un entrenamiento nuevo. El modelo base surogate/Surogate3.7-35B-A3B se distribuye con arquitectura de mezcla de expertos etiquetada como qwen3_5_moe, con 34,66 mil millones de parametros totales y un patron de activacion dispersa por token. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones de decodificacion del modelo original.

La innovacion tecnica de esta publicacion esta en el proceso de cuantizacion: se aplica calibracion Hessian OBS (Optimal Brain Surgeon) que asigna 4, 6 u 8 bits por capa o grupo segun su sensibilidad, con grupos de 64 elementos y parametros de normalizacion, escalas y sesgos conservados en BF16. El resultado ocupa 21,39 GB frente a los 36,83 GB de la variante de 8 bits. La evaluacion se hace midiendo divergencia KL media y acuerdo top-1 contra la referencia BF16 sobre WikiText-2 y prosa reservada.

## Capacidades

- Generacion de texto conversacional y continuacion de texto, segun el pipeline declarado (text-generation, conversational).
- Razonamiento y generacion de codigo: no confirmado explicitamente en la informacion disponible; depende de las capacidades del modelo base.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el repositorio no declara idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.
- Ejecucion local en Apple Silicon mediante MLX, con contexto de hasta 32K segun la model card.

## Casos de uso

- Asistente conversacional local en portatil: con 21,4 GB de pesos cabe en un MacBook Pro de 36 GB de memoria unificada y permite mantener conversaciones multi-turno con hasta 32K de contexto sin conexion a servicios externos.
- Prototipado y evaluacion de modelos MoE en escritorio: investigadores que quieran estudiar el comportamiento de un MoE de 35B en hardware Apple pueden usar esta cuantizacion como aproximacion fiel al BF16, con un acuerdo top-1 del 93 % medido.
- Generacion de texto y redaccion asistida en flujos offline: adecuado para entornos con requisitos de privacidad donde los datos no deben salir del equipo, gracias a la ejecucion totalmente local.
- Procesamiento de documentos largos: la ventana de 32K permite resumir o extraer informacion de contratos, informes o articulos de decenas de paginas en una sola pasada.
- Base para ajuste fino ligero o experimentacion con adaptadores: al estar en safetensors y con licencia Apache 2.0, sirve como punto de partida para experimentos sobre MLX, aunque el soporte de entrenamiento no esta documentado en esta ficha.
- Despliegue en Mac mini o Mac Studio como servicio interno: con 48 GB o mas de memoria unificada se puede mantener el modelo cargado y servir peticiones de un equipo pequeno mediante mlx_lm.
- Comparacion de calidad de cuantizacion: util para medir el impacto de 4 bits frente a 8 bits en una carga concreta antes de decidir el despliegue en produccion.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de cuantizacion frente a la referencia BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Metrica | MLX 8 bits | MLX 4 bits OBS |
|---|---:|---:|
| Tamano | 36,83 GB | 21,39 GB |
| KL media WikiText-2 | 0,012688 | 0,026673 |
| Top-1 WikiText-2 | 95,15 % | 93,07 % |
| KL media held-out | 0,014562 | 0,041799 |
| Top-1 held-out | 95,72 % | 92,94 % |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- Memoria unificada minima: 36 GB para el modelo de 4 bits con contexto de 32K, segun la tabla del autor.
- Equipos validados por el autor: MacBook Pro de 36, 48 y 64 GB; Mac mini de 48 GB; Mac Studio de 64, 128 y 256 GB.
- GPU dedicadas (A100, H100, RTX 4090): no aplica directamente, ya que el formato MLX esta orientado a Apple Silicon; para CUDA habria que recurrir al modelo base en otro formato.
- Cabe en equipos de consumo Apple de gama alta; no esta pensado para GPUs de consumo NVIDIA en este formato.
- Despliegue: mlx_lm (comando `mlx_lm.generate`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Surogate3.7-35B-A3B-MLX-4bit (este) | 34,66 B totales | 32K | MLX 4 bits, Apple Silicon | Apache 2.0 | Hugging Face |
| Surogate3.7-35B-A3B-MLX-8bit | 34,66 B totales | 32K | MLX 8 bits, Apple Silicon | Apache 2.0 | Hugging Face |
| surogate/Surogate3.7-35B-A3B (base) | 34,66 B totales | no disponible | BF16, GPU o Apple Silicon | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento en tareas para comparar con modelos de otras familias; la comparacion se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- Es una cuantizacion de 4 bits: introduce degradacion medible frente a BF16, con KL media de 0,0418 en datos held-out y acuerdo top-1 del 92,94 %, superior a la de la variante de 8 bits.
- Solo funciona con MLX en Apple Silicon; no es portable a CUDA ni a CPU x86 sin conversion adicional.
- El repositorio no declara idiomas soportados, por lo que el rendimiento multilingue es incierto.
- No hay informacion sobre sesgos, alineacion ni riesgo de alucinacion especificos del modelo base en la informacion proporcionada; se deben asumir los riesgos habituales de un modelo de lenguaje.
- El modelo base no documenta en esta ficha su dataset de entrenamiento ni procesos de RLHF, lo que limita la evaluacion de riesgos para produccion.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base y de los datos de entrenamiento antes de un uso comercial.
- El autor de la cuantizacion es un tercero (Xylolabs), no el desarrollador original; la trazabilidad del proceso de calibracion depende de su documentacion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del artefacto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Surogate3.7-35B-A3B-MLX-4bit
- Modelo base: https://huggingface.co/surogate/Surogate3.7-35B-A3B
- Variante MLX 8 bits: https://huggingface.co/Xylolabs/Surogate3.7-35B-A3B-MLX-8bit
- Repositorio de herramientas de cuantizacion del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
