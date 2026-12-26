# Xylolabs/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF

## Resumen

NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF es la version cuantizada en formato GGUF del modelo NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 de NVIDIA, publicada por Xylolabs. El modelo base es un language model de 4B parametros con arquitectura hibrida de gated delta product (GDP) y atencion, disenado como "looped model": un bloque de capas compartido se aplica repetidamente entre 1 y 4 veces por token, de modo que la computa de inferencia se puede escalar en tiempo de ejecucion sin anadir parametros.

Esta variante GGUF esta pensada para su uso en llama.cpp y aporta cuantizaciones con imatrix y GPTQ (reconstruidas el 24 de diciembre de 2026). El modelo resolveria la necesidad de razonamiento de proposito general con una huella de memoria reducida (desde 1,83 GB en IQ3_XXS hasta 4,39 GB en Q8_0) y una ventana de contexto de hasta 256K tokens. Es relevante ahora porque NVIDIA ha liberado el checkpoint bajo licencia OpenMDW-1.1 y porque permite desplegar un modelo con modo de razonamiento en equipos de consumo, aunque requiere una build especifica de llama.cpp (PR 32766) no incluida en las releases oficiales.

El idioma soportado es exclusivamente ingles y el soporte de tool calling, vision o audio no se documenta en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped hybrid gated delta product (GDP) + attention, con Elastic Latent Recurrence |
| Parametros totales | 4.116.202.816 (4B) |
| Parametros activos | No disponible (no es MoE; el bloque de capas se comparte y se repite) |
| Longitud de contexto | Hasta 256K tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ3_M, IQ3_XXS |
| Idiomas soportados | Ingles (en) |
| Licencia | OpenMDW-1.1 (modelo base: other / openmdw-1.1) |
| Formato de pesos | GGUF (modelo base en safetensors/BF16) |

## Arquitectura y entrenamiento

Dory2.0 esta construido sobre una arquitectura hibrida que combina Gated DeltaProduct (GDP) con atencion, y se entrenamiento con Elastic Latent Recurrence. La innovacion principal es el bucle de capas compartido: el modelo aplica un bloque comun entre una y cuatro veces por token, lo que incrementa la computa por token sin aumentar el numero de parametros. El numero de bucles se configura en tiempo de inferencia mediante la clave `dory2.num_loops` (valores de 1 a 4; valor por defecto 4, si bien NVIDIA recomienda 2), lo que permite a un unico checkpoint servir a distintos presupuestos de computa.

La version GGUF de Xylolabs usa imatrix y GPTQ para construir las cuantizaciones, con interoperabilidad especifica en llama.cpp mediante el PR 32766. No se proporcionan en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, las fechas de corte de los datos de preentrenamiento o postentrenamiento (figuran como "TODO" en la model card), ni sobre el uso de RLHF o DPO.

## Capacidades

- Generacion de texto en ingles.
- Razonamiento de proposito general, con modo de razonamiento activable mediante `--reasoning on` en llama.cpp.
- Generacion de codigo: la model card incluye instrucciones para agentes de programacion que ejecutan el modelo en llama.cpp.
- Modo "thinking"/razonamiento con etiquetas think gestionado por el template Jinja (`--jinja`).
- Escalado de computa en inferencia mediante el numero de bucles (1 a 4), ajustable sin recargar pesos.
- Conversacional (pipeline tag: text-generation, tags conversational).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Razonamiento en equipos de consumo: con cuantizacion Q4_K_M (2,69 GB) el modelo cabe en GPUs de 4-8 GB de VRAM y ofrece modo de razonamiento, util para asistentes locales de analisis de texto.
- Generacion de codigo asistida por agentes: la model card incluye un flujo para que un agente de programacion compile llama.cpp con el PR 32766 y levante un servidor; puede usarse en pipelines locales de revision o generacion de codigo.
- Procesamiento de documentos largos: la ventana de hasta 256K tokens permite resumir o consultar documentos extensos en una sola pasada, aunque conviene verificar el rendimiento real a esa longitud.
- Analisis conversacional multi-turno: con `--jinja --reasoning on` y bucle 2, puede servir como backend de chat local con historial extenso.
- Investigacion sobre modelos con bucle: es una referencia practica para estudiar como el numero de bucles afecta a la KL divergencia y al coste de inferencia (la model card mide KL a 1, 2 y 4 loops).
- Despliegue en memoria limitada: las cuantizaciones IQ3_M (2,05 GB) e IQ3_XXS (1,83 GB) permiten ejecutar el modelo en hardware con poca RAM o VRAM, con mayor degradacion de precision.
- Evaluacion de cuantizaciones: BENCHMARKS.md compara 40 ficheros y metricas de KL y Top-1 frente a BF16, util para seleccionar el nivel de cuantizacion adecuado en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible. La model card si publica metricas de fidelidad de la cuantizacion frente al modelo BF16 (KL divergence media sobre WikiText-2, chat y texto retenido; Top-1 de acuerdo a 2 loops), medidas en una H200:

| Cuantizacion | Tamano | KL, 1 loop | KL, 2 loops | KL, 4 loops | Top-1, 2 loops |
|---|---:|---:|---:|---:|---:|
| Xylolabs Q8_0 | 4,39 GB | 0,0010 | 0,0010 | 0,0010 | 98,5% |
| Xylolabs Q6_K | 3,39 GB | 0,0023 | 0,0022 | 0,0022 | 97,7% |
| Xylolabs Q5_K_M | 3,03 GB | 0,0041 | 0,0038 | 0,0038 | 97,2% |
| Xylolabs Q4_K_M | 2,69 GB | 0,0087 | 0,0082 | 0,0081 | 96,0% |
| Xylolabs IQ4_XS | 2,40 GB | 0,0203 | 0,0190 | 0,0175 | 94,0% |
| Xylolabs Q3_K_M | 2,29 GB | 0,0238 | 0,0226 | 0,0220 | 93,3% |
| Xylolabs IQ3_M | 2,05 GB | 0,0439 | 0,0402 | 0,0374 | 91,0% |
| Xylolabs IQ3_XXS | 1,83 GB | 0,0842 | 0,0754 | 0,0695 | 88,1% |

Xylolabs afirma que cada tamano tiene menor KL que los ficheros de otros publicadores del mismo tamano (0,0082 frente a 0,0174 en Q4_K_M). No se aportan resultados de tareas downstream para comparar con modelos similares.

## Requisitos de hardware

- VRAM estimada: entre 1,83 GB (IQ3_XXS) y 4,39 GB (Q8_0) solo para los pesos; la recomendacion practica es anadir margen para la cache KV dada la ventana de hasta 256K tokens.
- GPU recomendadas: la model card cita mediciones en una NVIDIA H200 para la evaluacion de KL; la build de llama.cpp usa `GGML_CUDA=ON`, por lo que es compatible con GPUs NVIDIA CUDA.
- Consumer GPU: si, cabe en GPUs de consumo de 4-8 GB de VRAM con cuantizaciones Q4_K_M o inferiores; las variantes Q3/IQ3 estan pensadas para memoria limitada.
- Mac: la model card indica usar la build de Apple Silicon del modelo base de NVIDIA.
- Despliegue: llama.cpp (obligatorio compilar el PR 32766; ninguna release oficial ejecuta aun este modelo), mediante llama-server. Para la version BF16 puede usarse el ecosistema estandar de transformers, pero no se detallan comandos.
- Latencia y throughput: no disponibles. El coste de inferencia escala con el numero de bucles (1 a 4), de modo que el usuario puede intercambiar precisión/calidad por velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF (este) | 4B | 256K | OpenMDW-1.1 | GGUF via Hugging Face, requiere llama.cpp PR 32766 | Looped, 1-4 bucles configurables |
| NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 | 4B | 256K | OpenMDW-1.1 | BF16 en Hugging Face | Modelo base en precision completa |
| Otros ficheros GGUF de terceros del mismo modelo | 4B | 256K | OpenMDW-1.1 | no disponible | Xylolabs afirma menor KL a igual tamano (0,0082 vs 0,0174 en Q4_K_M) |

No se dispone en la informacion proporcionada de modelos alternativos de la misma categoria (mismo tamano o misma tarea) con especificaciones verificables para una comparativa mas amplia.

## Limitaciones y advertencias

- Solo soporta ingles; el rendimiento en castellano no esta documentado.
- No hay soporte documentado de tool calling, vision ni audio.
- La ejecucion requiere una build especifica de llama.cpp (PR 32766); las releases oficiales no ejecutan este modelo aun, lo que complica el despliegue en produccion.
- Las cuantizaciones por debajo de 4,5 bpw (Q3_K_M, IQ3_M, IQ3_XXS) estan destinadas a entornos con restriccion de memoria y muestran una degradacion notable (KL hasta 0,0842 en IQ3_XXS).
- No se documentan datos de entrenamiento, fechas de corte ni procedimiento de alineacion (RLHF/DPO), lo que limita la evaluacion de sesgos y riesgos de alucinacion.
- Licencia OpenMDW-1.1: conviene revisar las condiciones del acuerdo antes de uso comercial; la model card remite a LICENSE y NOTICE.
- El numero de bucles por defecto (4) no es el recomendado por NVIDIA (2); un uso con el valor por defecto puede aumentar latencia sin mejoras documentadas de calidad.
- No hay resultados de benchmarks downstream (MMLU, HumanEval, GSM8K) que permitan juzgar la calidad absoluta del modelo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Pagina del desarrollador Nemotron: https://developer.nvidia.com/nemotron
- Discord NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Texto de la licencia: https://raw.githubusercontent.com/OpenMDW/OpenMDW/refs/heads/main/1.1/LICENSE.OpenMDW-1.1
- PR de llama.cpp: https://github.com/ggml-org/llama.cpp/pull/32766
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper referenciado en tags: arxiv:2610.12582 (no se incluye URL directa en la informacion disponible)
