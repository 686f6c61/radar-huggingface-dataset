# Xylolabs/granite-4.2-30b-MLX-4bit

## Resumen

granite-4.2-30b-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo ibm-granite/granite-4.2-30b de IBM, publicada por Xylolabs. El objetivo es permitir la ejecucion del modelo de 30 mil millones de parametros en Apple Silicon con memoria unificada, manteniendo una fidelidad razonable respecto a la referencia en BF16. El repositorio ocupa 21,5 GB y los pesos suman 29.276.770.304 parametros reales segun los safetensors.

La cuantizacion emplea una estrategia mixta de 4, 6 y 8 bits con calibracion OBS (Optimal Brain Surgeon basada en Hessiano) y escalas, sesgos y normalizaciones en BF16, con grupo de cuantizacion de tamano 64. Segun la model card, esta configuracion alcanza una divergencia KL media de 0,053661 y un 90,90% de coincidencia top-1 frente a la referencia BF16 en WikiText-2, y 0,031955 de KL y 93,08% top-1 en prosa reservada.

Es relevante para desarrolladores que quieran desplegar un modelo conversacional de gran tamano en portatiles y estaciones de trabajo Mac sin GPU dedicada, con contexto declarado de hasta 32K tokens en configuraciones desde 36 GB de memoria unificada. La licencia Apache 2.0 del modelo base facilita el uso comercial, aunque la ficha del modelo base no aporta detalles adicionales de arquitectura o entrenamiento en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer de IBM Granite; no detallado en la informacion) |
| Parametros totales | 29.276.770.304 (29,28 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K tokens (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | MLX 4-bit mixto (4/6/8 bits, affine, grupo 64, OBS con Hessiano); existe variante MLX 8-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base granite-4.2-30b (tipo de transformer, numero de capas, dimensiones de atencion o si incorpora innovaciones como atencion lineal). Lo que si se documenta es el proceso de cuantizacion: se parte del checkpoint `9e668ce1` de ibm-granite/granite-4.2-30b y se aplica una cuantizacion afina mixta de 4, 6 y 8 bits con calibracion OBS basada en la matriz de Hessiano, manteniendo normas, escalas y sesgos en BF16 y un tamano de grupo de 64.

La evaluacion de fidelidad se realizo comparando la distribucion de probabilidad del modelo cuantizado contra la referencia BF16 mediante divergencia KL media y acuerdo top-1, tanto en WikiText-2 como en un conjunto de prosa reservada. No se aportan datos sobre el dataset de entrenamiento original, el numero de tokens vistos, ni si hubo fases de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, tag conversational).
- Razonamiento y respuesta a instrucciones, heredados del modelo base Granite 4.2 de IBM.
- Capacidad de ejecucion local en Apple Silicon mediante la libreria MLX.
- Contexto de hasta 32K tokens segun la tabla de hardware de la model card.
- Soporte de tool calling, agentes o modos de razonamiento extendido: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponible.
- Cobertura multilingue: no disponible.

## Casos de uso

- Asistente de codigo en local para desarrolladores con Mac: el modelo puede ejecutarse con `mlx_lm.generate` en un MacBook Pro de 36 GB y usarse como ayudante de programacion sin enviar codigo a la nube, aprovechando el contexto de 32K para incluir varios ficheros.
- Prototipado de chatbots conversacionales en estaciones de trabajo Apple: con 48-64 GB de memoria unificada se puede servir un modelo de 30B en 4 bits para pruebas de producto con conversaciones multi-turno.
- Procesamiento de documentos largos: los 32K tokens de contexto permiten resumir informes, contratos o articulos extensos en un solo paso en un Mac Studio.
- Analisis de datos y generacion de SQL en entornos con requisitos de privacidad: al ejecutarse localmente, encaja en flujos donde los datos no pueden salir del dispositivo.
- Evaluacion comparativa de cuantizaciones: util para investigadores que quieran medir el impacto de la cuantizacion 4-bit OBS frente a la variante 8-bit del mismo autor usando las metricas KL y top-1 publicadas.
- Educacion e investigacion en hardware Apple: sirve como banco de pruebas para estudiar latencia, throughput y calidad en MLX con modelos de ~30B.
- Despliegue en CI/CD de pruebas de calidad de modelos: permite ejecutar comprobaciones de regresion de prompts en runners macOS con memoria suficiente.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion frente a la referencia BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K). Se reproducen a continuacion los datos disponibles:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| MLX 8-bit (affine g=64, BF16) | 31,11 GB | 0,004315 | 97,45% | 0,002718 | 97,95% |
| MLX 4-bit OBS (mixto 4/6/8, g=64, BF16) | 21,52 GB | 0,053661 | 90,90% | 0,031955 | 93,08% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el repositorio pesa 21,5 GB; la model card indica que encaja en Mac con 36 GB de memoria unificada o superior.
- Hardware compatible segun la model card:
  - MacBook Pro 36 GB: encaja, contexto 32K.
  - MacBook Pro / Mac mini 48 GB: encaja, contexto 32K.
  - MacBook Pro / Mac Studio 64 GB: encaja, contexto 32K.
  - Mac Studio 128 GB y Mac Studio Ultra 256 GB: encaja, contexto 32K.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas por este formato MLX; para CUDA habria que usar otra cuantizacion del modelo base.
- Cabe en consumer hardware Apple Silicon de gama alta; no esta pensado para GPUs de consumo NVIDIA en este formato.
- Opciones de despliegue: `mlx_lm` (comando `mlx_lm.generate` documentado en la model card). Otros runners (llama.cpp, Ollama, vLLM, TGI) no estan indicados para este repositorio MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/granite-4.2-30b-MLX-4bit | 29,28 B | 32K | MLX 4-bit mixto (21,5 GB) | Apache 2.0 | Objeto de esta ficha |
| Xylolabs/granite-4.2-30b-MLX-8bit | 29,28 B (mismo base) | 32K (segun model card del autor) | MLX 8-bit (31,11 GB) | Apache 2.0 | Mayor fidelidad (KL 0,0043 en WikiText-2) a cambio de mas memoria |
| ibm-granite/granite-4.2-30b | 29,28 B | no disponible | BF16 (referencia) | Apache 2.0 | Modelo original sin cuantizar; requiere mucha mas memoria |
| Alternativas de ~30B en 4 bits para Apple Silicon | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- La cuantizacion 4-bit introduce perdida de calidad medible: 90,90% de acuerdo top-1 en WikiText-2 frente al 97,45% de la variante 8-bit; para tareas sensibles a la precision puede ser preferible la version 8-bit o el modelo en BF16.
- El formato MLX solo funciona en Apple Silicon; no es portable a CUDA ni a CPU convencional sin reconversion.
- No se documentan sesgos especificos del modelo base en la informacion disponible; al ser un derivado de Granite 4.2, hereda los sesgos y riesgos de alucinacion del modelo original.
- Cobertura de idiomas no declarada: no se puede garantizar un rendimiento adecuado en castellano sin evaluacion previa.
- El contexto maximo documentado es de 32K tokens en la tabla de hardware; no se confirma si el modelo base soporta ventanas mayores.
- Aunque la licencia es Apache 2.0, conviene revisar los terminos del modelo base y de IBM Granite para uso comercial en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion independiente de las metricas publicadas.
- No se aportan datos de tool calling, agentes ni modos de razonamiento; no asumir estas capacidades sin verificarlas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/granite-4.2-30b-MLX-4bit
- Variante 8-bit del mismo autor: https://huggingface.co/Xylolabs/granite-4.2-30b-MLX-8bit
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-30b
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
