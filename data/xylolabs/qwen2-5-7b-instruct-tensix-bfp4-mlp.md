# Xylolabs/Qwen2.5-7B-Instruct-Tensix-BFP4-MLP

## Resumen

Qwen2.5-7B-Instruct-Tensix-BFP4-MLP es una cuantizacion del modelo Qwen2.5-7B-Instruct de Alibaba Qwen, publicada por Xylolabs y optimizada especificamente para las NPU Tensix de Tenstorrent. El modelo conserva la arquitectura y los pesos del modelo base, pero transforma las capas MLP a formato block floating point de 4 bits (bfloat4_b) y las capas de atencion a bfloat8_b, manteniendo el resto en bf16. Los pesos se almacenan como tiles nativos de Tensix (TT-NN), no como tensores convencionales de PyTorch, lo que condiciona todo el flujo de despliegue.

La relevancia de esta ficha es practica: no se trata de un modelo nuevo, sino de un artefacto de despliegue para hardware Tenstorrent (Blackhole y, por extension, la familia Tensix). Frente a un checkpoint estandar de Qwen2.5-7B-Instruct en safetensors, aqui el interes esta en la compresion (el folder bfp4 ocupa 6,269 GB empaquetado) y en la perdida de calidad medida como divergencia KL frente a BF16 (0,0470 para BFP4 y 0,00158 para BFP8 sobre 16.104 posiciones de texto en ingles y coreano).

El modelo hereda las capacidades del Qwen2.5-7B-Instruct original: generacion de texto, razonamiento, codigo, matematicas, soporte multilingue amplio (aunque la model card de esta cuantizacion declara solo `en`) y contexto largo de 32.768 tokens con generacion de hasta 8.192 tokens. La licencia es Apache 2.0, igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), cuantizado en block floating point para Tensix |
| Parametros totales | 7,6 mil millones (heredados del modelo base Qwen2.5-7B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (modelo base); 8.192 tokens de generacion |
| Tipos de cuantizacion | BFP4 (MLP bfloat4_b, atencion bfloat8_b, resto bf16); BFP8 (atencion y MLP bfloat8_b, resto bf16) |
| Idiomas soportados | `en` declarado en esta model card; el modelo base soporta multiples idiomas (no detallado aqui) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`tensix_pack.json`, `quant4.json`); no safetensors estandar de PyTorch, aunque el repo usa la tag `safetensors` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-7B-Instruct: un transformer decoder-only con atencion por grupos (GQA), RoPE, normalizacion RMSNorm y sesgos QKV, entrenado por el equipo Qwen con un corpus multilingue de varios billones de tokens y posteriormente alineado mediante instrucciones (SFT y preferencias). Esta publicacion no reentrena el modelo: aplica cuantizacion post-entrenamiento de tipo block floating point (BFP) con GPTQ, segun se deduce del nombre del repositorio de herramientas (`tensix-bfp-gptq`).

La innovacion tecnica es el formato de almacenamiento: los pesos se guardan como tiles Tensix (bloques de 32x32 propios de la arquitectura Tensix) con escalas compartidas por bloque, en lugar de tensores lineales. Esto permite cargar directamente en TT-NN y ejecutar en NPU Tenstorrent sin conversion en tiempo de ejecucion, a costa de requerir `tensix-runner` (version `e4361257` o posterior) o el desempaquetado a bf16 mediante `tensix_bfp.packed`. No se documentan datos de entrenamiento adicionales ni procesos de RLHF/DPO especificos de esta cuantizacion.

## Capacidades

- Generacion de texto conversacional y de instrucciones, heredada del Qwen2.5-7B-Instruct.
- Razonamiento, matematicas y generacion de codigo (capacidades del modelo base).
- Soporte de tool calling y function calling (propio del modelo base Instruct).
- Razonamiento multi-paso y uso en pipelines de agentes (modelo base).
- Capacidades multilingues amplias en el modelo base; esta cuantizacion declara solo `en` en su model card.
- No incluye vision ni audio: es un modelo puramente de texto.
- No se documenta modo de razonamiento explicito (thinking mode) en esta cuantizacion.

## Casos de uso

- Inferencia en hardware Tenstorrent: el caso principal. Cargar el folder `bfp4-packed/` con `tensix-runner` para servir Qwen2.5-7B-Instruct en una NPU Tensix (por ejemplo, TT-QuietBox 2 con Blackhole), aprovechando el formato nativo de tiles y evitando conversion en tiempo de ejecucion.
- Despliegue con restricciones de memoria: el folder BFP4 empaquetado ocupa 6,269 GB frente a los 9,121 GB del BFP8, lo que permite alojar el modelo en configuraciones de memoria mas ajustadas del acelerador, a cambio de una KL de 0,0470 frente a BF16.
- Evaluacion de calidad de cuantizacion: usar la divergencia KL documentada (0,0470 BFP4 vs 0,00158 BFP8 sobre 16.104 posiciones) para decidir que formato emplear en produccion segun la tolerancia a degradacion.
- Generacion de codigo asistida en entornos con NPU: el modelo base soporta instrucciones de codigo y tool calling; la version BFP8, con KL muy baja, es la opcion conservadora para tareas donde la fidelidad importa.
- Prototipado de pipelines de agentes sobre Tensix: el contexto de 32.768 tokens del modelo base permite conversaciones multi-turno y documentos largos, aunque la cuantizacion anade ruido que conviene medir en la tarea concreta.
- Desempaquetado a bf16 para Transformers: usar `tensix_bfp.packed` para obtener un checkpoint bf16 y ejecutar en GPU/CPU con el ecosistema Hugging Face, como paso intermedio de validacion o para comparar contra el original.

## Benchmarks y rendimiento

La model card proporciona unicamente metricas de divergencia KL frente a BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.):

| Formato | Tamano empaquetado (GB) | KL media vs BF16 |
|---|---|---|
| BFP4 (MLP bfloat4_b, atencion bfloat8_b) | 6,269 | 0,0470 |
| BFP8 (atencion y MLP bfloat8_b) | 9,121 | 0,00158 |

La KL se calcula sobre 16.104 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano). No se han publicado resultados de benchmarks de tareas en la informacion disponible, ni resultados destacados en Blackhole (TT-QuietBox 2) segun la propia model card.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix (familia Blackhole, p. ej. TT-QuietBox 2). No es un modelo pensado para GPU convencional en su formato empaquetado.
- VRAM estimada en GPU: no disponible para el formato empaquetado; tras desempaquetar a bf16, el checkpoint ocupa del orden de 15 GB, por lo que cabria en GPUs con 24 GB o mas (RTX 4090, A100 40 GB, H100), aunque no se documenta rendimiento en ese escenario.
- Cabe en consumer GPU: solo tras desempaquetar a bf16 y con al menos 24 GB de VRAM; no hay soporte documentado de llama.cpp, Ollama ni GGUF para estos pesos.
- Opciones de despliegue: `tensix-runner` (version `e4361257` o posterior) para ejecucion nativa en Tensix; `tensix_bfp.packed` para desempaquetar a bf16 y usar Transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs Qwen2.5-7B-Instruct-Tensix-BFP4-MLP | 7,6 B | 32.768 | Tiles Tensix BFP4/BFP8 | Apache 2.0 | Solo para NPU Tenstorrent; KL 0,0470 (BFP4) |
| Qwen/Qwen2.5-7B-Instruct | 7,6 B | 32.768 | safetensors bf16 | Apache 2.0 | Modelo base original; referencia de calidad |
| Otras cuantizaciones de Qwen2.5-7B (GPTQ/AWQ/GGUF) | 7,6 B | 32.768 | safetensors, GGUF | Apache 2.0 | Orientadas a GPU/CPU; no comparables en formato con esta publicacion |

No se dispone de datos de rendimiento en tareas para comparar directamente con alternativas; la comparacion disponible es de formato y de divergencia KL.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia KL de 0,0470 frente a BF16, notablemente superior a la del BFP8 (0,00158); puede degradar tareas sensibles (matematicas, codigo, razonamiento fino).
- El formato de pesos son tiles Tensix empaquetados, no safetensors estandar: no se puede cargar con `transformers` directamente sin desempaquetar.
- Dependencia estricta de `tensix-runner` version `e4361257` o posterior; versiones anteriores no cargaran los pesos.
- La model card declara solo ingles (`en`), aunque el modelo base es multilingue; el soporte real de otros idiomas en esta cuantizacion no esta verificado.
- No hay resultados de benchmarks de tareas publicados, ni resultados en Blackhole; el rendimiento real en produccion debe medirse.
- Riesgo de alucinacion y sesgos heredados del modelo base Qwen2.5-7B-Instruct, no evaluados especificamente en esta cuantizacion.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar `NOTICE` por los cambios introducidos por Xylolabs.
- El repositorio ha cambiado de estructura varias veces (eliminacion de carpetas `bfp4/` y `bfp8/` sin empaquetar el 2026-12-12); scripts antiguos pueden romperse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio de herramientas tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runner tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- Paper Qwen2: https://arxiv.org/abs/2407.10671
- Benchmarks del autor: BENCHMARKS.md dentro del repositorio de Hugging Face
