# Omega-Factory/Qwen3-30B-A3B-Turbo-GGUF

## Resumen

Qwen3-30B-A3B-Turbo-GGUF es una version comprimida y cuantizada del modelo Qwen3-30B-A3B de Alibaba Qwen, publicada por Omega-Factory. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 26.906.671.104 parametros totales y aproximadamente 3.000 millones de parametros activos por token (denominacion A3B), del que se han podado expertos enrutados (de 128 a 112, top-8) antes de cuantizar a formatos GGUF Q4_K_M y Q8_0.

El objetivo de esta build es reducir el espacio en disco de 61,10 GB (BF16) a 16,79 GB en Q4_K_M (una reduccion del 72,5%) manteniendo el rendimiento del modelo base dentro del margen de error estadistico. La model card reporta evaluaciones emparejadas con intervalos de confianza del 95% y analisis McNemar de flips por item, lo que permite verificar que la compresion no degrada capacidades de forma medible en las tareas evaluadas.

Es relevante porque permite desplegar un modelo MoE de ~27.000 millones de parametros en hardware con menos memoria (la model card indica que cabe en un host con NVIDIA H200 y declara una longitud de contexto de 40.960 tokens), usando llama.cpp, llama-server u Ollama, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), 48 capas, 128 expertos enrutados reducidos a 112, top-8 |
| Parametros totales | 26.906.671.104 |
| Parametros activos | no disponible (la denominacion A3B sugiere ~3B activos, no confirmado en la informacion) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | GGUF Q4_K_M (recomendada) y Q8_0 |
| Idiomas soportados | en (segun metadatos del Hub) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Modelo base | Qwen/Qwen3-30B-A3B (revision ad44e777bcd18fa416d9da3bd8f70d33ebb85d39) |
| Tamano en disco | 16,79 GB (Q4_K_M) / 28,63 GB (Q8_0) |
| Tamano del repo | 45,4 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE con 48 capas y 128 expertos enrutados originalmente, de los que se han podado 16 (quedando 112) con enrutamiento top-8. El proceso de derivacion consiste en podar expertos del modelo base Qwen3-30B-A3B y despues cuantizar el resultado a GGUF. La model card aclara que el campo `base_model_relation` del Hub solo admite los valores adapter, finetune, merge y quantized, por lo que se ha marcado como "quantized" aunque la derivacion real sea poda mas cuantizacion.

No se proporcionan datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base. La model card incluye evaluaciones emparejadas contra el BF16 original con intervalos de confianza del 95% y analisis McNemar (flips "Broke" y "Fixed" por item) para demostrar que la compresion no introduce degradacion estadisticamente significativa. Se indica explicitamente que la compresion reduce huella en disco y memoria, no que anada capacidades nuevas.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Razonamiento y matematicas: evaluado en GSM8K (96,00%) y MATH-500 (51,00% en Q4_K_M).
- Conocimiento general: evaluado en ARC-MC (96,50% en Q4_K_M).
- Capacidad MoE con enrutamiento top-8 sobre 112 expertos, lo que reduce el coste de inferencia frente a un modelo denso de tamano equivalente.
- Contexto largo de hasta 40.960 tokens.
- Compatible con endpoints (tag endpoints_compatible) y con llama.cpp, llama-server y Ollama.
- Idiomas: ingles segun los metadatos; no se declaran otros idiomas.
- No se mencionan en la informacion disponible capacidades de vision, audio, tool calling ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Despliegue en servidor con GPU de gama alta: usando llama-server con `-ngl 99 -fa on` y el fichero Q4_K_M de 16,79 GB, se puede servir el modelo en un host con NVIDIA H200 con Flash Attention activado y contexto de hasta 40.960 tokens.
- Inferencia en estaciones de trabajo con VRAM limitada: el Q4_K_M de 16,79 GB permite cargar el modelo en GPUs consumer de 24 GB (por ejemplo RTX 4090) con offload completo de capas, algo inviable con el BF16 de 61,10 GB.
- Evaluacion de modelos en pipelines de investigacion: la model card proporciona evaluaciones emparejadas con intervalos de confianza y flips McNemar, por lo que es adecuado para estudios de impacto de cuantizacion sobre capacidades concretas.
- Chat interactivo con contexto largo: con temperatura 0,6-0,7 y min_p 0,01 (parametros recomendados por el autor), el modelo puede gestionar conversaciones multi-turno apoyandose en la ventana de 40.960 tokens.
- Razonamiento matematico asistido: con un 96% en GSM8K y un 51% en MATH-500 (nivel de dificultad superior), es util para resolucion de problemas aritmeticos y de competicion en aplicaciones de tutoria o generacion de ejercicios.
- Integracion via Ollama para prototipado rapido: el comando `ollama run hf.co/Omega-Factory/Qwen3-30B-A3B-Turbo-GGUF` permite levantar el modelo sin configuracion manual de llama.cpp, adecuado para demos y pruebas internas.
- Despliegue en entornos con restricciones de licencia: al ser Apache 2.0, puede usarse en productos comerciales sin las restricciones de licencias copyleft.

## Benchmarks y rendimiento

Resultados de evaluaciones emparejadas publicados en la model card (muestra de 200 items por tarea):

| Variante | Tamano en disco | Compresion | ARC-MC | GSM8K | MATH-500 |
|---|---:|---|---:|---:|---:|
| Base-BF16 | 61,10 GB | 1,00x | 96,00% | 96,00% | 50,50% |
| Q8_0 | 28,63 GB | 2,13x | 95,50% (-0,50 pp) | 96,00% (+0,00 pp) | 51,50% (+1,00 pp) |
| Q4_K_M (recomendada) | 16,79 GB | 3,64x | 96,50% (+0,50 pp) | 96,00% (+0,00 pp) | 51,00% (+0,50 pp) |

Intervalos de confianza al 95% para Q4_K_M frente a BF16:

| Capacidad | Base | Esta build | Cambio | IC 95% |
|---|---:|---:|---:|---:|
| ARC-MC | 96,00% | 96,50% | +0,50 pp | [-0,48, 1,48] |
| GSM8K | 96,00% | 96,00% | +0,00 pp | [-1,88, 1,88] |
| MATH-500 | 50,50% | 51,00% | +0,50 pp | [-4,00, 5,00] |

Analisis McNemar de flips por item (Q4_K_M): ARC-MC 193/200 correctos frente a 192/200 del base (0 rotos, 1 arreglado); GSM8K 192/200 frente a 192/200 (0 rotos, 0 arreglados); MATH-500 102/200 frente a 101/200 (10 rotos, 11 arreglados). La model card advierte que los IC que cruzan cero indican que la build no se puede separar estadisticamente del BF16 en ese tamano de muestra, no que el comportamiento sea identico en todos los prompts.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como medicion de VRAM; la model card aclara que el tamano del artefacto es uso en disco, no requisito de VRAM, y que la memoria en ejecucion y la KV cache dependen de la arquitectura, backend, batch y longitud de contexto.
- GPU recomendadas: NVIDIA H200 (host de evaluacion declarado en la model card). El fichero Q4_K_M de 16,79 GB cabe en GPUs de 24 GB o superiores con offload completo; el Q8_0 de 28,63 GB requiere GPUs de 32 GB o mas (por ejemplo A100 40 GB, H100, H200).
- Cabe en GPU consumer: si, el Q4_K_M en RTX 4090 (24 GB) con `-ngl 99` y Flash Attention; el Q8_0 no cabe en 24 GB.
- Opciones de despliegue: llama.cpp (`llama-cli`), llama-server, Ollama; compatible con endpoints.
- Parametros de ejecucion recomendados: `-ngl 99 -fa on` para offload completo con Flash Attention; temperatura 0,0 y semilla 42 para evaluacion determinista; temperatura 0,6-0,7 y min_p 0,01 para chat interactivo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Formato | Licencia | Notas |
|---|---:|---:|---|---|---|
| Qwen3-30B-A3B-Turbo-GGUF (Q4_K_M) | 26,9 B | 40.960 | GGUF | Apache 2.0 | 16,79 GB en disco, expertos podados de 128 a 112 |
| Qwen/Qwen3-30B-A3B (BF16) | 26,9 B | no disponible | safetensors | Apache 2.0 | 61,10 GB, modelo base sin podar |
| Qwen3-30B-A3B-Turbo-GGUF (Q8_0) | 26,9 B | 40.960 | GGUF | Apache 2.0 | 28,63 GB, mayor fidelidad que Q4_K_M |

No se dispone de datos sobre otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La model card indica explicitamente que no se reclama que la capacidad perdida por la poda de expertos pueda restaurarse.
- Los benchmarks se han medido con muestras de 200 items por tarea; los intervalos de confianza que cruzan cero no prueban equivalencia de comportamiento en todos los prompts.
- El modelo base esta orientado a ingles segun los metadatos del Hub; el rendimiento en otros idiomas no esta documentado.
- La poda de expertos (de 128 a 112) puede afectar a dominios especializados no cubiertos por ARC-MC, GSM8K y MATH-500.
- Riesgo de alucinacion: no se documenta en la model card; aplica el riesgo habitual de los modelos de lenguaje.
- El campo `base_model_relation` del Hub figura como "quantized" aunque la derivacion real sea poda mas cuantizacion, lo que puede confundir a herramientas que dependan de ese metadato.
- El tamano del artefacto no equivale a requisito de VRAM; es necesario perfilar el uso real de memoria con la longitud de contexto y el batch previstos.
- Licencia Apache 2.0: sin restricciones comerciales conocidas, pero conviene revisar la licencia del modelo base en el enlace indicado.

## Enlaces

- Hugging Face: https://huggingface.co/Omega-Factory/Qwen3-30B-A3B-Turbo-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B/blob/main/LICENSE
- Pagina de release de Omega Factory: https://omega-factory.ai/models/qwen3-30b-a3b-turbo-gguf-v1
- Benchmarks y receipts: https://omega-factory.ai/models/qwen3-30b-a3b-turbo-gguf-v1
