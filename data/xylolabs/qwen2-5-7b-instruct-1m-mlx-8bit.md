# Xylolabs/Qwen2.5-7B-Instruct-1M-MLX-8bit

## Resumen

Qwen2.5-7B-Instruct-1M-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo Qwen/Qwen2.5-7B-Instruct-1M, publicada por Xylolabs. El modelo base, desarrollado por el equipo Qwen de Alibaba, es un transformer decoder-only de 7.615.616.512 parametros (7,6 mil millones) afinado para instrucciones y con una ventana de contexto extendida a 1 millon de tokens, lo que lo situa entre los modelos densos de tamano medio con mayor capacidad de contexto del ecosistema abierto.

Esta version concreta resuelve el problema de ejecutar el modelo en hardware Apple Silicon mediante el framework MLX. La cuantizacion es de 8 bits con granularidad de grupo de 64 y normas, escalas y sesgos mantenidos en BF16, lo que reduce el peso del repositorio a 8,1 GB (8,09 GB de pesos) frente a los aproximadamente 15 GB del modelo en BF16. La divergencia KL media respecto a la referencia BF16 es de 0,001335 en WikiText-2 y 0,001089 en prosa reservada, con una concordancia top-1 del 97,58 % y 98,08 % respectivamente.

El modelo es relevante porque permite desplegar un modelo de 7B con contexto de 1M en equipos de consumo con memoria unificada, algo que en BF16 requeriria hardware mucho mas capaz. La licencia Apache 2.0 facilita su uso comercial. El autor mantiene ademas una variante de 4 bits calibrada con OBS (Optimal Brain Surgeon) para escenarios con menos memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), cuantizado en MLX |
| Parametros totales | 7.615.616.512 (7,6 B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 1M tokens en el modelo base; en esta cuantizacion el autor documenta hasta 32K segun memoria del equipo (8K con 16 GB) |
| Tipos de cuantizacion | 8 bits afin con grupo de 64, normas/escalas/sesgos en BF16 |
| Idiomas soportados | no disponible (la model card no los enumera) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-7B-Instruct-1M es un transformer decoder-only denso de la familia Qwen2.5, con atencion por cabezas y las mejoras habituales de la serie (RoPE, RMSNorm, SwiGLU). La variante "-1M" extiende la ventana de contexto hasta 1 millon de tokens, lo que exige tecnicas de atencion eficiente y un ajuste especifico para mantener calidad en secuencias muy largas. El modelo esta afinado para instrucciones (instruction tuning) y conversacion.

Esta publicacion no entrena el modelo: aplica cuantizacion de 8 bits sobre los pesos BF16 del checkpoint `e28526f7` de Qwen. La calibracion de la variante de 4 bits del mismo autor emplea OBS (Optimal Brain Surgeon) con informacion de Hessiana; la version de 8 bits usa cuantizacion afin por grupos con parametros de normalizacion en BF16. El autor publica evaluacion de divergencia KL y concordancia top-1 frente a la referencia BF16 para validar la fidelidad de la cuantizacion. No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset ni si hubo RLHF/DPO).

## Capacidades

- Generacion de texto y conversacion multi-turno en el modelo base Qwen2.5-7B-Instruct-1M.
- Razonamiento y comprension de instrucciones, heredados del ajuste instructivo del modelo base.
- Procesamiento de contexto muy largo: el modelo base soporta hasta 1M tokens; en esta cuantizacion el autor documenta contextos practicos de 8K a 32K segun memoria unificada.
- Capacidades multilingues del modelo base (la model card de esta cuantizacion no las enumera).
- Soporte de tool calling y function calling: no documentado en la informacion disponible para esta cuantizacion; depende de las capacidades del modelo base.
- Capacidades de agente y razonamiento multi-paso: no documentadas en la informacion disponible.
- Capacidad especial: ninguna adicional documentada en esta model card.

## Casos de uso

- Asistente local en Mac: ejecutar un modelo de 7B con contexto largo directamente en un MacBook o Mac mini con 16 GB o mas de memoria unificada mediante `mlx_lm.generate`, sin depender de la nube.
- Analisis de documentos extensos: procesar contratos, informes o articulos largos en una sola pasada aprovechando el contexto extendido del modelo base, limitado en la practica por la memoria del equipo (8K-32K documentados).
- Prototipado rapido de aplicaciones conversacionales: usar la API de MLX para iterar sobre prompts y flujos de chat en local antes de desplegar en servidor.
- Investigacion sobre cuantizacion: comparar la fidelidad de la version de 8 bits (KL 0,001335) frente a la de 4 bits (KL 0,028371) del mismo autor para estudiar el compromiso tamano-calidad.
- Generacion de texto asistida en entornos sin GPU dedicada: aprovechar Apple Silicon para tareas de redaccion, resumen o reescritura con un modelo instructivo de calidad.
- Evaluacion de modelos de contexto largo en hardware de consumo: probar el comportamiento del modelo base -1M en tareas de recuperacion de informacion dentro de ventanas largas, con las limitaciones de memoria documentadas.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de la cuantizacion frente a la referencia BF16 (divergencia KL y concordancia top-1), no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Xylolabs MLX 8-bit | Xylolabs MLX 4-bit (OBS) |
|---|---:|---:|
| Tamano | 8,09 GB | 4,39 GB |
| WikiText-2 KL | 0,001335 | 0,028371 |
| WikiText-2 top-1 | 97,58 % | 91,71 % |
| Held-out KL | 0,001089 | 0,021682 |
| Held-out top-1 | 98,08 % | 93,14 % |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- Memoria unificada estimada: 8,09 GB de pesos; con 16 GB el autor documenta contexto de 8K; con 24 GB o mas, contexto de 32K.
- Equipos recomendados por el autor: MacBook Air, Mac mini (16 GB), MacBook Pro, Mac Studio (24-256 GB).
- Cabe en GPU de consumo Apple Silicon; no esta pensado para GPU NVIDIA (formato MLX).
- Despliegue: `mlx_lm.generate` (libreria MLX). No compatible directamente con vLLM, llama.cpp, Ollama o TGI, que requieren otros formatos (GGUF, safetensors estandar).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-7B-Instruct-1M-MLX-8bit | 7,6 B | 1M (base); 8K-32K practico | MLX safetensors 8-bit | Apache 2.0 | Cuantizacion 8-bit, KL 0,001335 |
| Xylolabs/Qwen2.5-7B-Instruct-1M-MLX-4bit | 7,6 B | idem | MLX safetensors 4-bit | Apache 2.0 | Cuantizacion 4-bit OBS, KL 0,028371, 4,39 GB |
| Qwen/Qwen2.5-7B-Instruct-1M (base) | 7,6 B | 1M | safetensors BF16 | Apache 2.0 | Referencia sin cuantizar, ~15 GB |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento cualitativo con otras alternativas.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de fidelidad: la concordancia top-1 del 8-bit es del 97,58 % en WikiText-2, por lo que no es identica al modelo BF16.
- El contexto practico en esta cuantizacion queda limitado por la memoria del equipo (8K con 16 GB, 32K con 24 GB o mas), muy por debajo del 1M del modelo base.
- Formato MLX exclusivo para Apple Silicon; no es portable a GPU NVIDIA ni a stacks estandar de servidor.
- Riesgo de alucinacion inherente al modelo base; no se documentan mitigaciones adicionales.
- Sesgos conocidos del modelo base no documentados en esta model card.
- Idiomas soportados no especificados en la informacion disponible.
- Uso comercial permitido por la licencia Apache 2.0, sin restricciones adicionales documentadas.
- Modelo con pocas descargas (60) y sin likes: ecosistema de validacion limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-1M-MLX-8bit
- Variante 4-bit del mismo autor: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-1M-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct-1M
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card, ruta relativa al repo del modelo): ./BENCHMARKS.md
