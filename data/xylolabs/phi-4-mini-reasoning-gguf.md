# Xylolabs/Phi-4-mini-reasoning-GGUF

## Resumen

Xylolabs/Phi-4-mini-reasoning-GGUF es un conjunto de cuantizaciones GGUF calibradas con imatrix del modelo microsoft/Phi-4-mini-reasoning, publicadas por Xylolabs para su uso con llama.cpp. El modelo base es un transformer de razonamiento de aproximadamente 3.840 millones de parametros (3.836.021.856 segun los metadatos del Hub), pensado para tareas de razonamiento paso a paso, matematicas y generacion de texto conversacional.

El paquete cubre el rango completo de cuantizaciones, desde IQ1_S (1,14 GB) hasta Q8_0 (4,08 GB), lo que permite desplegar el modelo en GPU de consumo y en entornos con memoria limitada. La relevancia de esta publicacion radica en que el propio autor advierte de que este modelo pierde calidad de forma mas acusada que otros en cuantizaciones pequenas, por lo que recomienda Q8_0 (4,08 GB) o, en su defecto, Q6_K (3,25 GB), que conserva las capas 0 a 3 en Q8_0.

La licencia del repositorio es MIT y el repo ocupa 37,4 GB, con 39.791 descargas y 1 like en el momento de la consulta. La informacion disponible no incluye detalles sobre el entrenamiento del modelo base, sus idiomas soportados ni resultados de benchmarks estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Phi-4-mini-reasoning; detalles de arquitectura no disponibles en la informacion proporcionada) |
| Parametros totales | 3.836.021.856 (aproximadamente 3,84 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la ficha; el autor indica que Q8_0 cabe en una GPU de 12 GB con contexto de 32K |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, Q2_K, IQ3_S, IQ3_M, Q3_K_M, IQ4_NL, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (calibradas con imatrix) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es microsoft/Phi-4-mini-reasoning, un transformer de razonamiento de aproximadamente 3,84 mil millones de parametros. Esta publicacion no modifica la arquitectura: se limita a generar cuantizaciones GGUF calibradas con imatrix (matrices de importancia) para llama.cpp, a partir de la revision `0e3b1e2d` del modelo original.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO ni innovaciones tecnicas del modelo base en la informacion proporcionada. El autor publica tablas de fidelidad de las cuantizaciones frente al GGUF en BF16, medidas como divergencia KL media y acuerdo top-1 sobre WikiText-2, chat y texto held-out, pero no datos de entrenamiento.

Las cuantizaciones de mayor calidad (Q5_K_M, Q4_K_M, Q4_K_S e IQ4_XS) mantienen las capas 0 a 3 en Q6_K y su `ffn_down` en Q8_0; Q6_K mantiene las capas 0 a 3 en Q8_0 y logra aproximadamente la mitad de KL que un Q6_K plano.

## Capacidades

- Generacion de texto conversacional y razonamiento paso a paso, heredados del modelo base Phi-4-mini-reasoning.
- Razonamiento matematico y resolucion de problemas, segun la especializacion declarada del modelo base.
- Generacion de codigo y respuestas tecnicas (capacidad esperada del modelo base; no se detalla en la informacion proporcionada).
- Ejecucion local con llama.cpp mediante `llama-cli -hf Xylolabs/Phi-4-mini-reasoning-GGUF:Q8_0`.
- Compatibilidad con endpoints (tag `endpoints_compatible` en el Hub).
- Soporte de tool calling, agentes, vision, audio y modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en portatil o estacion de trabajo: con Q4_K_M (2,58 GB) o Q5_K_M (2,87 GB) el modelo cabe en GPU de consumo y permite razonamiento conversacional sin conexion a servicios externos.
- Despliegue en servidor con GPU de 12 GB: Q8_0 (4,08 GB) con contexto de 32K, recomendado por el autor para preservar la calidad del BF16.
- Prototipado de agentes y asistentes conversacionales en llama.cpp: el formato GGUF y la compatibilidad con endpoints facilitan integrarlo en pipelines existentes.
- Entornos con memoria muy restringida: las variantes IQ2_M (1,51 GB) o IQ3_M (2,02 GB) permiten ejecutar el modelo en equipos con poca VRAM, a costa de una perdida notable de fidelidad.
- Evaluacion comparativa de cuantizaciones: las tablas de KL y acuerdo top-1 permiten elegir el punto de equilibrio entre tamano y calidad para cada caso.
- Educacion e investigacion sobre cuantizacion: el repositorio incluye BENCHMARKS.md con archivos de otros publicadores, util para estudiar el impacto de imatrix y de los distintos esquemas de cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor si publica metricas de fidelidad de cada cuantizacion frente al GGUF en BF16 (divergencia KL media y acuerdo top-1):

| Cuantizacion | Tamano | En GPU | KL media | Top-1 |
|---|---:|---:|---:|---:|
| IQ1_S | 1,14 GB | 1,13 GB | 11,5468 | 1,37% |
| IQ2_M | 1,51 GB | 1,50 GB | 2,9507 | 38,58% |
| IQ3_M | 2,02 GB | 2,01 GB | 1,6869 | 55,06% |
| Q3_K_M | 2,12 GB | 2,11 GB | 1,3846 | 59,75% |
| IQ4_XS | 2,37 GB | 2,36 GB | 0,7862 | 68,63% |
| Q4_K_M | 2,58 GB | 2,57 GB | 0,6104 | 72,00% |
| Q5_K_M | 2,87 GB | 2,86 GB | 0,2830 | 79,69% |
| Q6_K | 3,25 GB | 3,25 GB | 0,1451 | 85,36% |
| Q8_0 | 4,08 GB | 4,08 GB | 0,0527 | 90,97% |

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos): de 1,13 GB (IQ1_S) a 4,08 GB (Q8_0), segun la tabla del autor; hay que sumar la memoria del contexto.
- Q8_0 cabe en una GPU de 12 GB con contexto de 32K, segun el autor.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, cualquier GPU consumer con 12 GB o mas (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090) puede ejecutar Q8_0 con contexto amplio, y GPUs con 4-6 GB pueden ejecutar Q4_K_M o Q5_K_M.
- Opciones de despliegue: llama.cpp (principal, con `llama-cli` y soporte de `-hf`), y cualquier runtime compatible con GGUF; el tag `endpoints_compatible` indica compatibilidad con endpoints del Hub.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Phi-4-mini-reasoning-GGUF | 3,84 mil millones | no disponible (32K en Q8_0 en 12 GB) | GGUF (IQ1_S a Q8_0) | MIT | Cuantizaciones imatrix del modelo de Microsoft |
| microsoft/Phi-4-mini-reasoning | 3,84 mil millones | no disponible | safetensors (modelo base) | MIT | Modelo original de Microsoft; referencia de calidad BF16 |
| Otras cuantizaciones GGUF de Phi-4-mini-reasoning | 3,84 mil millones | no disponible | GGUF | MIT | El autor incluye comparativas en BENCHMARKS.md |

No se dispone de datos de rendimiento de modelos alternativos en la informacion proporcionada para establecer una comparativa cuantitativa mas alla del modelo base.

## Limitaciones y advertencias

- El autor advierte explicitamente de que este modelo pierde mas calidad en cuantizaciones pequenas que otros; por debajo de Q5_K_M la fidelidad cae de forma acusada (Q4_K_M: KL 0,6104 y 72,00% top-1; IQ2_M: KL 2,9507 y 38,58% top-1).
- Las cuantizaciones IQ1 e IQ2 tienen una fidelidad muy baja (top-1 inferior al 40%) y no son adecuadas para tareas de razonamiento fiables.
- La licencia MIT del repositorio cubre los archivos de cuantizacion; conviene revisar LICENSE y NOTICE del repositorio y la licencia del modelo base microsoft/Phi-4-mini-reasoning antes de uso comercial.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion mas alla de lo implicito en un modelo de razonamiento de 3,84 mil millones de parametros.
- No hay resultados de benchmarks estandar publicados en la informacion disponible, por lo que no se puede verificar el rendimiento en tareas concretas mas alla de las metricas de fidelidad de cuantizacion.
- La longitud de contexto no se detalla en la ficha; el dato de 32K proviene de la nota sobre requisitos de hardware para Q8_0.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-GGUF
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-reasoning
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/phi-4-mini-reasoning-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Benchmarks comparativos (BENCHMARKS.md): incluido en el repositorio de Hugging Face
- Graficas de fidelidad: accuracy-mean-kl-dark.png y accuracy-top1-dark.png en el repositorio
