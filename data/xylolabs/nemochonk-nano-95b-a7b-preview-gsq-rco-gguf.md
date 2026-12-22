# Xylolabs/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF es una cuantizacion mixta no uniforme en formato GGUF del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview (Mistral 5 Nano Preview), un modelo de mezcla de expertos (MoE) con 95.192 millones de parametros totales y 6.7B activos, desarrollado por Mistral en colaboracion con NVIDIA a traves de la Nemotron Coalition. Esta version, publicada por Xylolabs, aplica una asignacion de precision por tensor (GSQ-RCO) y refinamiento discreto de pesos sobre los 56 tensores de expertos MoE enrutados, ofreciendo cinco niveles de cuantizacion entre 28.2 GB y 44.2 GB para ejecucion en llama.cpp.

El modelo base esta disenado para cargas de trabajo de alto volumen con una huella de GPU reducida (una sola H100 o H200), una ventana de contexto de 1M de tokens, entrada multimodal (texto e imagen) y esfuerzo de razonamiento configurable (low, high, max). La cuantizacion de Xylolabs permite reducir el peso del modelo hasta aproximadamente 2.37 bits por peso (bpw) manteniendo una fidelidad medible frente a la referencia BF16 + MXFP4, lo que resulta relevante para escenarios con memoria limitada que no pueden alojar el modelo en su precision original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en transformer, 56 tensores de expertos enrutados |
| Parametros totales | 95.192.439.439 (95.2B) |
| Parametros activos | 6.7B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | GSQ-RCO IQ3_S (3.71 bpw), IQ3_XXS (3.41 bpw), IQ2_M (3.11 bpw), IQ2_XS (2.73 bpw), IQ2_XXS (2.37 bpw) |
| Idiomas soportados | Aproximadamente 50 (segun model card del modelo base); lista concreta no disponible |
| Licencia | Mistral 5 Ecosystem Open Weight License |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repo | 182.4 GB |
| Tokenizer | n4-v6 (~262k vocabulario) |
| Precision original del modelo base | MXFP4 |
| Hardware requerido (modelo base) | 1x H100 o 1x H200 (FP8) |
| Modalidades | Texto e imagen de entrada, texto de salida |
| Esfuerzo de razonamiento | Low / High / Max (por defecto High) |

## Arquitectura y entrenamiento

El modelo base es una arquitectura MoE con 95.2B parametros totales y 6.7B activos, lo que mantiene bajo el coste de inferencia pese al tamano total. Fue preentrenado conjuntamente por Mistral y NVIDIA a traves de la Nemotron Coalition. La model card del modelo base menciona capacidades de enrutamiento MoE con "latent shortcut MoE routing" en el ejemplo de ejecucion, aunque no se detallan los datos de entrenamiento (numero de tokens, composicion del dataset, RLHF/DPO) en la informacion disponible.

La version GGUF de Xylolabs aplica una cuantizacion de precision mixta no uniforme con asignacion por tensor (per-tensor precision allocation) y refinamiento discreto de pesos en los 56 tensores de expertos MoE enrutados, buscando igualar los niveles de tamano exactos. Las asignaciones por tensor se documentan en el directorio `tensor-allocation/` del repositorio. La evaluacion de precision se realizo en NVIDIA H200 con llama.cpp (`-ngl 99 -fa on -fit off`) frente a la referencia nativa BF16 + OCP MXFP4.

## Capacidades

- Generacion de texto y razonamiento con esfuerzo configurable (low, high, max) por peticion.
- Entrada multimodal: texto e imagen de entrada, texto de salida.
- Ventana de contexto de 1M tokens para documentos largos y sesiones agenticas extendidas.
- Capacidades multilingues en aproximadamente 50 idiomas.
- Generacion de codigo, resumen y traduccion segun el uso previsto declarado.
- Flujos agenticos y de multiples pasos (la model card recomienda descomponer tareas y definir herramientas).
- Compatibilidad con endpoints y llama.cpp.
- No se detalla en la informacion disponible el soporte explicito de tool calling ni function calling.

## Casos de uso

- Atencion al cliente automatizada: conversaciones multi-turno con contexto de hasta 1M tokens, adecuado para historiales largos y copilotos de soporte en produccion de alto volumen gracias a los 6.7B parametros activos.
- Generacion de codigo en produccion: el modelo puede integrarse en pipelines de desarrollo y revision de codigo; su bajo coste de inferencia por token lo hace viable para volumen alto.
- Resumen y analisis de documentos largos: la ventana de 1M tokens permite procesar informes extensos sin troceado agresivo.
- Traduccion multilingue: cobertura de aproximadamente 50 idiomas para localizacion y traduccion automatica.
- Flujos agenticos de multiples pasos: descomposicion de tareas con esfuerzo de razonamiento max para tareas complejas y low para llamadas sensibles a latencia.
- Procesamiento de documentos con imagen: entrada multimodal para extraccion de informacion de capturas, formularios o diagramas.
- Investigacion y ajuste local: investigadores pueden ejecutar y afinar un modelo de clase frontier en una sola GPU H100 o H200.
- Despliegue en memoria limitada: las variantes IQ2 (28.2-37.0 GB) permiten ejecutar el modelo en entornos con menos VRAM a costa de mayor divergencia KL.

## Benchmarks y rendimiento

Resultados de fidelidad de la cuantizacion medidos en NVIDIA H200 con llama.cpp frente a la referencia BF16 + MXFP4 (WikiText-2 80x512, Mistral v15 chat 40x512 y texto reservado 40x512):

| Cuantizacion | Tamano | bpw | Mean KL | Mean top-1 | Answers | Sanity |
|---|---:|---:|---:|---:|---:|---:|
| GSQ-RCO IQ3_S | 44.179 GB | 3.71 | 0.024837 | 93.91% | 7/7 | 5/5 |
| GSQ-RCO IQ3_XXS | 40.567 GB | 3.41 | 0.054200 | 92.06% | 7/7 | 5/5 |
| GSQ-RCO IQ2_M | 37.031 GB | 3.11 | 0.078835 | 90.31% | 7/7 | 5/5 |
| GSQ-RCO IQ2_XS | 32.437 GB | 2.73 | 0.117522 | 88.34% | 7/7 | 5/5 |
| GSQ-RCO IQ2_XXS | 28.207 GB | 2.37 | 0.165314 | 85.60% | 7/7 | 5/5 |

No se han publicado en la informacion disponible resultados de benchmarks del modelo base (MMLU, HumanEval, GSM8K u otros); la seccion de benchmarks de la model card original queda truncada.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 28.2 GB (IQ2_XXS) y 44.2 GB (IQ3_S) solo para los pesos; hay que sumar la memoria de la cache KV, especialmente con contexto de 1M tokens.
- GPU recomendadas: el modelo base requiere 1x H100 o 1x H200 (FP8); las cuantizaciones ligeras pueden caber en GPUs con 48 GB o menos segun la variante.
- Cabe en GPU de consumo: las variantes IQ2 (28.2-37.0 GB) podrian ejecutarse en GPUs de consumo de 32-48 GB (por ejemplo, RTX 5090 de 32 GB con IQ2_XXS, o RTX 4090 de 24 GB solo con cuantizaciones aun mas agresivas no listadas); no se confirma en la informacion disponible.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), con `-ngl 99 -fa on -fit off`; compatible con endpoints. No se mencionan vLLM, Ollama ni TGI para esta version GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF | 95.2B totales / 6.7B activos | 1M tokens | Mistral 5 Ecosystem Open Weight License | GGUF en Hugging Face |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95.2B totales / 6.7B activos | 1M tokens | Mistral 5 Ecosystem Open Weight License | Pesos originales MXFP4 en Hugging Face |
| Otras cuantizaciones GGUF del mismo base | 95.2B totales / 6.7B activos | 1M tokens | Mistral 5 Ecosystem Open Weight License | No disponibles en la informacion proporcionada |

No se dispone de datos de modelos comparables de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce divergencia respecto a la referencia: Mean KL de 0.0248 en IQ3_S hasta 0.1653 en IQ2_XXS, con caida de top-1 del 93.91% al 85.60%.
- Las variantes por debajo de 4.5 bpw estan pensadas para entornos con memoria limitada y sacrifican precision.
- Riesgo de alucinacion inherente a modelos de lenguaje; la model card del base advierte que no esta disenado para diagnostico medico, asesoramiento legal ni decisiones de alto riesgo sin revision humana.
- Restricciones de licencia: Mistral 5 Ecosystem Open Weight License; es necesario revisar LICENSE.md antes de uso comercial.
- El contexto de 1M tokens incrementa sustancialmente el consumo de memoria de la cache KV.
- No se detallan sesgos conocidos ni limitaciones por idioma en la informacion disponible.
- La model card original aparece truncada en la seccion de benchmarks, por lo que faltan datos de rendimiento del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio de herramientas Tensix BFP GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF/blob/main/accuracy-by-size.csv
- LICENSE.md: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF/blob/main/LICENSE.md
