# Xylolabs/MiniCPM5-2B-GGUF

## Resumen
MiniCPM5-2B-GGUF es la coleccion de cuantizaciones en formato GGUF de MiniCPM5-2B, un modelo Transformer denso de 2.516.756.480 parametros desarrollado por OpenBMB y empaquetado por Xylolabs para su uso con llama.cpp. El modelo base pertenece a la serie MiniCPM5, es el segundo de la familia tras MiniCPM5-1B y esta disenado para despliegue local en dispositivo, escenarios con recursos limitados y entornos de inferencia en CPU o GPU de gama alta consumer.

El problema que resuelve este repositorio es la brecha entre los pesos originales del modelo y las herramientas de inferencia ligera: Xylolabs genera hasta 22 niveles de cuantizacion con importance matrix (imatrix) y tecnicas OBS/GPTQ para mantener la precision frente al original en BF16, midiendo la distorsion con KL divergence sobre WikiText-2, datos de chat y texto reservado. Segun el autor, la cuantizacion Q4_K_M ocupa aproximadamente 1,5 GB y Q8_0 unos 2,68 GB, con una fidelidad de 0,001273 de KL media en Q8_0.

Su relevancia actual es que los quants permiten ejecutar un modelo de 2B con contexto amplio (hasta 32K segun el quickstart) en GPUs de 8 GB, lo que convierte al modelo en una opcion viable para agentes locales, asistentes de codigo integrados en editor o pipelines offline sin depender de API externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso |
| Parametros totales | 2.516.756.480 |
| Parametros activos | No disponible (modelo denso) |
| Longitud de contexto | 32.768 tokens (segun quickstart del autor) |
| Tipos de cuantizacion | Q8_0, MIX-Q6_K, MIX-Q5_K_M, MIX-Q5_K_S, MIX-Q4_K_M, MIX-IQ4_NL, MIX-Q4_K_S, MIX-Q4_0, MIX-IQ4_XS, MIX-Q3_K_L, MIX-Q3_K_M, MIX-IQ3_M, MIX-IQ3_S, MIX-Q3_K_S, IQ3_XXS, MIX-Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo base es un Transformer denso de 2B (MiniCPM5-2B), presentado por OpenBMB como escalado de la misma receta de entrenamiento usada en MiniCPM5-1B, con foco en despliegue en dispositivo y escenarios con recursos limitados. La model card del modelo base cita el MiniCPM Tech Report (arXiv:2506.07900) y otro paper adicional (arXiv:2602.09003), aunque los detalles de tokens de entrenamiento, composicion del dataset y etapas de RLHF/DPO no aparecen en la informacion proporcionada y deben consultarse en esos documentos.

Sobre los pesos originales, Xylolabs aplica conversion a GGUF con cuantizacion guiada por importance matrix y, en el registro de cambios del 7 de diciembre de 2026, reconstruye 15 de los niveles con OBS/GPTQ. La distorsion se reporta como KL divergence media frente a BF16 evaluada sobre WikiText-2, datos de chat y texto reservado, lo que permite ordenar tecnicamente que niveles mantienen calidad util frente a los que solo son adecuados en escenarios de memoria muy limitada (el autor marca con asterisco los niveles por debajo de 4,5 bits por peso).

## Capacidades
- Generacion de texto en contexto conversacional y multi-turno.
- Razonamiento de proposito general en el rango de 2B, con especial enfasis del autor en codigo, matematicas, entendimiento de contexto largo, tool calling y tareas agenticas.
- Soporte de tool calling y function calling (segun el autor del modelo base).
- Capacidad de ejecucion en modo agente con cadenas de varios pasos.
- Longitud de contexto manejable de hasta 32K tokens en los quants superiores.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se reportan capacidades de vision ni audio en el material disponible.

## Casos de uso
- Asistentes de codigo locales en editor: con Q4_K_M (~1,5 GB) el modelo cabe en una GPU de 8 GB con contexto de 32K, lo que permite autocompletado y chat sobre repositorios pequenos sin conexion a APIs externas.
- Atencion al cliente automatizada en entornos con privacidad: el modelo puede gestionar conversaciones multi-turno con contexto largo (hasta 32K tokens), manteniendo historicos extensos de cliente en servidores locales.
- Agentes de automatizacion en pipelines de CI/CD: el soporte de tool calling y tareas agenticas del modelo base permite invocar comandos, ejecutar consultas a APIs y encadenar pasos de revision y validacion.
- Prototipado rapido de chatbots embebidos: los quants IQ3/IQ2 permiten ejecutar el modelo en dispositivos de memoria reducida (menos de 1 GB de pesos), util para asistentes en Raspberry Pi, portatiles sin GPU o contenedores pequeños.
- Procesamiento offline de documentos largos: contextos de 32K permiten resumir, clasificar o extraer entidades sobre articulos, informes y transcripciones en entornos sin conectividad.
- Educacion y desarrollo de aplicaciones locales: el repo sirve como ejemplo tecnico de evaluacion de cuantizacion (KL divergence respecto a BF16) para elegir el nivel adecuado segun presupuesto de memoria y tolerancia a perdida de calidad.
- Inferencia en CPU con llama.cpp: al ser GGUF, el modelo puede ejecutarse con llama-cli o llama-server sobre CPU, adecuado para entornos de laboratorio o demos ligeras.

## Benchmarks y rendimiento
La model card del repo incluye una metrica de fidelidad de cuantizacion (KL divergence media frente a BF16 sobre WikiText-2, chat y texto reservado). Se reproducen las filas principales:

| Quant | Tamano (bytes) | Mean KL |
|---|---|---|
| Q8_0 | 2.679.709.600 | 0,001273 |
| MIX-Q6_K | 2.070.183.840 | 0,004240 |
| MIX-Q5_K_M | 1.808.043.936 | 0,010614 |
| MIX-Q5_K_S | 1.771.474.848 | 0,012008 |
| MIX-Q4_K_M | 1.561.284.512 | 0,026337 |
| MIX-IQ4_NL | 1.500.934.048 | 0,032991 |
| MIX-Q4_K_S | 1.496.678.048 | 0,042862 |
| MIX-IQ4_XS | 1.433.337.760 | 0,053595 |
| MIX-Q3_K_M | 1.291.407.264 | 0,077293 |
| MIX-Q2_K | 1.039.921.056 | 0,310792 |
| IQ2_M | 969.752.224 | 0,776187 |
| IQ1_S | 691.928.736 | 8,323533 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) para MiniCPM5-2B ni comparaciones numericas con modelos similares. El autor remite a BENCHMARKS.md del propio repositorio para un ranking Top-1 por tamano y a la model card del modelo base para las reclamaciones de SOTA en la categoria 2B.

## Requisitos de hardware
- VRAM estimada para inferencia: los pesos van desde ~692 MB (IQ1_S) hasta ~2,68 GB (Q8_0); a ello hay que sumar la cache KV para el contexto, que con 32K tokens y 2B anade del orden de 1-3 GB segun configuracion (dato no especificado por el autor).
- GPU recomendadas: el autor indica que Q8_0 cabe en una GPU de 8 GB con contexto de 32K, por lo que tarjetas con 8 GB o mas (RTX 3060/3070/4060/4070, RTX 4090, A10, A100, H100) son adecuadas; modelos con 4-6 GB pueden usar quants Q4 o inferiores.
- Cabe en GPU consumer: si, en la mayoria de GPUs consumer actuales, con Q4_K_M o inferiores para tarjetas de 4-6 GB y Q8_0 en modelos de 8 GB en adelante.
- Opciones de despliegue: llama.cpp (llama.cpp b12847 o superior segun el autor, con llama-cli -hf Xylolabs/MiniCPM5-2B-GGUF:Q4_K_M), llama-server, Ollama (formato GGUF compatible), y endpoints compatibles (tag endpoints_compatible).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MiniCPM5-2B-GGUF (este repo) | 2,52 B | Hasta 32K (segun quickstart) | Apache-2.0 | GGUF | 22 niveles de cuantizacion con imatrix y OBS/GPTQ |
| MiniCPM5-1B | No disponible en la informacion | No disponible | No disponible | No disponible | Version previa de la serie MiniCPM5 citada por el autor |
| Modelos 4B comparables (mencionados por el autor) | ~4 B | No disponible | No disponible | No disponible | El autor afirma competitividad general en el rango |

No se dispone de datos numericos de modelos alternativos concretos (Qwen2.5, Llama 3.2 u otras familias pequenas) en la informacion proporcionada, por lo que la comparativa cuantitativa queda como no disponible.

## Limitaciones y advertencias
- El repositorio es un empaquetado de cuantizaciones, no el modelo original; las afirmaciones de SOTA en la categoria 2B provienen de la model card de OpenBMB y no se han verificado con benchmarks independientes en la informacion disponible.
- La calidad cae notablemente en niveles por debajo de 4,5 bits por peso: por ejemplo, IQ1_S reporta 8,32 de KL media frente a 0,001273 de Q8_0, lo que implica perdida severa de fidelidad y riesgo alto de alucinacion o incoherencia.
- No se documentan sesgos conocidos ni composicion del dataset de entrenamiento en la informacion proporcionada.
- Los idiomas soportados no estan documentados en este repo; conviene validar calidad en castellano antes de uso en produccion.
- Riesgo de alucinacion inherente a modelos de 2B: no debe usarse como fuente unica de verdad en tareas criticas sin verificacion.
- La licencia Apache-2.0 permite uso comercial, pero es necesario conservar los avisos de licencia y el archivo NOTICE generado por Xylolabs.
- Requiere llama.cpp b12847 o superior; versiones anteriores pueden presentar comportamiento incorrecto con los quants MIX.
- El contexto efectivo de 32K esta limitado por el presupuesto de memoria: al aumentar contexto, el consumo de cache KV crece y puede obligar a reducir el nivel de cuantizacion de los pesos.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-2B-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B/tree/42433e90dad95123ab87729fd7011e7110629556
- MiniCPM5-1B: https://huggingface.co/openbmb/MiniCPM5-1B
- Demo online: https://huggingface.co/spaces/openbmb/MiniCPM5-2B-Demo
- MiniCPM Tech Report: https://arxiv.org/pdf/2506.07900
- Paper adicional citado en tags: arxiv:2602.09003
- Repositorio GitHub de MiniCPM: https://github.com/OpenBMB/MiniCPM
- Documentacion MiniCPM (chino): https://openbmb.cn/docs/
- UltraData: https://ultradata.openbmb.cn/
- Guia del model zoo de Xylolabs: https://modelzoo.xylolabs.com/m/minicpm5-2b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
