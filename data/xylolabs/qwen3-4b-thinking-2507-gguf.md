# Xylolabs/Qwen3-4B-Thinking-2507-GGUF

## Resumen

Xylolabs/Qwen3-4B-Thinking-2507-GGUF es un conjunto de cuantizaciones GGUF del modelo Qwen/Qwen3-4B-Thinking-2507, publicado por Xylolabs para su uso con llama.cpp. El modelo base, desarrollado por el equipo Qwen de Alibaba, es un transformer denso de 4.022.468.096 parametros orientado a generacion de texto con modo de razonamiento (thinking mode), y esta disenado para tareas de razonamiento multi-paso, matematicas y codigo en un formato compacto que cabe en GPU de consumo.

La relevancia de esta publicacion reside en la escalera de cuantizaciones calibradas con imatrix que ofrece, desde Q2_K (1.67 GB) hasta Q8_0 (4.28 GB), junto con variantes IQ de bajo bit por peso (hasta IQ1_S con 2.099 bpw) pensadas para entornos con memoria limitada. El autor publica ademas metricas de divergencia KL y acuerdo top-1 frente a la referencia BF16, lo que permite evaluar la perdida de fidelidad de cada nivel de cuantizacion antes de desplegar.

El modelo base Qwen3-4B-Thinking-2507 forma parte de la familia Qwen3 en su revision de julio de 2025, con licencia Apache 2.0, lo que facilita su uso comercial. Esta ficha describe tanto el modelo base como las cuantizaciones publicadas en este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3) |
| Parametros totales | 4.022.468.096 (4B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32K segun la tabla de hardware del autor; contexto nativo del modelo base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0, IQ4_NL, IQ2_XXS, IQ3_M, IQ3_S, IQ3_XXS, IQ2_M, IQ2_S, IQ2_XS, IQ1_S, IQ1_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna ni el proceso de entrenamiento del modelo base; solo indica que se trata de una cuantizacion de Qwen/Qwen3-4B-Thinking-2507 (commit 768f209d). Por la denominacion de la familia Qwen3 y el tamano de 4B, se trata de un transformer denso con modo de razonamiento explicito, pero los detalles de capas, atencion, numero de tokens de entrenamiento y etapas de RLHF/DPO no estan disponibles en la informacion proporcionada.

La innovacion tecnica destacable de esta publicacion es el proceso de cuantizacion: las variantes GGUF se han calibrado con imatrix (importance matrix), una tecnica que pondera la cuantizacion segun la importancia de los pesos para la distribucion de activaciones, mejorando la fidelidad respecto a cuantizaciones sin calibrar. El autor publica metricas de divergencia KL y acuerdo top-1 frente a la referencia BF16 sobre WikiText-2 y prosa reservada, lo que permite trazar la curva de degradacion por nivel de bits.

## Capacidades

- Generacion de texto conversacional en modo chat.
- Razonamiento multi-paso mediante modo thinking (el modelo base emplea etiquetas think para delimitar el razonamiento interno).
- Razonamiento matematico y resolucion de problemas.
- Generacion y analisis de codigo.
- Soporte de conversaciones multi-turno.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Razonamiento matematico en local: el modelo puede resolver problemas de varios pasos en modo thinking sobre una GPU de consumo; con Q4_K_M (2.50 GB) cabe holgadamente en una RTX 3060 de 12 GB y permite desplegar un asistente de matematicas sin conexion.
- Asistencia de codigo en estaciones de trabajo sin GPU dedicada: con IQ2_XXS (1.247 GB) o IQ3_S (1.900 GB) se puede ejecutar en CPU o en GPUs integradas para autocompletado y explicacion de fragmentos de codigo.
- Chatbot de soporte tecnico con contexto largo: la ventana de 32K documentada por el autor permite mantener conversaciones multi-turno con historial extenso o documentos adjuntos de tamano medio.
- Prototipado rapido de agentes: al ser un modelo de 4B con modo razonamiento, sirve para validar pipelines de agentes en llama.cpp antes de escalar a modelos mayores, con coste de inferencia minimo.
- Procesamiento por lotes en servidores sin GPU: las variantes IQ1/IQ2 permiten ejecutar clasificacion, resumen o extraccion de informacion sobre grandes volumenes de texto en CPU con un consumo de memoria inferior a 2 GB.
- Educacion e investigacion: su licencia Apache 2.0 y su tamano compacto lo hacen adecuado para experimentos academicos de razonamiento, evaluacion de cuantizaciones o ajuste fino ligero en entornos con recursos limitados.
- Despliegue en dispositivos edge: con Q2_K (1.67 GB) o IQ1_M (1.127 GB) puede integrarse en mini-PC o dispositivos con 4-8 GB de RAM para asistentes locales.

## Benchmarks y rendimiento

El autor no publica resultados en benchmarks estandar (MMLU, HumanEval, GSM8K). En su lugar, publica metricas de fidelidad de la cuantizacion frente a la referencia BF16:

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out |
|---|---:|---:|---:|---:|---:|
| Q2_K | 1.67 GB | 0.309184 | 76.69% | 0.376487 | 74.98% |
| Q3_K_M | 2.08 GB | 0.098871 | 86.38% | 0.111466 | 86.72% |
| IQ4_XS | 2.27 GB | 0.034857 | 91.54% | 0.036137 | 91.71% |
| Q4_K_S | 2.38 GB | 0.034398 | 91.89% | 0.035464 | 91.90% |
| Q4_K_M | 2.50 GB | 0.029217 | 92.47% | 0.031708 | 92.19% |
| Q5_K_M | 2.89 GB | 0.010457 | 95.20% | 0.012350 | 95.46% |
| Q6_K | 3.31 GB | 0.004391 | 96.83% | 0.005375 | 96.82% |
| Q8_0 | 4.28 GB | 0.001171 | 98.28% | 0.001327 | 98.22% |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1.1 GB (IQ1_M) y 4.3 GB (Q8_0) solo para los pesos; hay que anadir la cache KV para el contexto, que a 32K puede requerir varios GB adicionales.
- GPU recomendadas segun el autor: RTX 4090/3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada (48 GB), H100 (80 GB), RTX PRO 6000 (96 GB) y Mac Studio M5 Max (128 GB), todas con Q8_0 y contexto de 32K.
- Cabe en GPU de consumo: si, practicamente cualquier GPU con 6 GB o mas puede ejecutar Q4_K_M o Q5_K_M; con 8-12 GB se puede usar Q8_0 con contexto amplio.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama y cualquier frontend compatible con GGUF. El repositorio esta marcado como endpoints_compatible.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Thinking-2507-GGUF | 4B | 32K (segun autor) | Apache 2.0 | GGUF | Cuantizaciones imatrix desde Q2_K hasta Q8_0 e IQ1 |
| Qwen/Qwen3-4B-Thinking-2507 (base) | 4B | no disponible | Apache 2.0 | safetensors | Modelo original en BF16 |
| Otras cuantizaciones GGUF de Qwen3-4B-Thinking-2507 | 4B | no disponible | Apache 2.0 | GGUF | Escaleras alternativas publicadas por otros autores; no se dispone de datos comparativos |

No se dispone de datos de benchmarks de capacidad que permitan comparar el rendimiento del modelo con alternativas de la misma categoria.

## Limitaciones y advertencias

- Las cuantizaciones por debajo de 4.5 bpw (marcadas como pending en la model card) estan pensadas para entornos con memoria limitada y pueden degradar notablemente la calidad; Q2_K presenta un KL de 0.309 y solo 76.69% de acuerdo top-1.
- No se han publicado evaluaciones de sesgo, toxicidad o alucinacion para este modelo ni para sus cuantizaciones.
- El modelo base es de 4B parametros, por lo que su capacidad de razonamiento es limitada en comparacion con modelos mayores; el modo thinking puede alargar las respuestas y aumentar la latencia.
- La longitud de contexto de 32K figura en la tabla de hardware del autor, pero no se detalla si es el contexto nativo del modelo base ni como se comporta a contextos muy largos.
- Los idiomas soportados no estan documentados en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar los terminos del modelo base Qwen3-4B-Thinking-2507 antes de desplegarlo en produccion.
- Algunas variantes IQ figuran como "pending" en la model card, lo que sugiere que sus resultados de evaluacion aun no estan disponibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- llama.cpp: https://github.com/ggml-org/llama.cpp
