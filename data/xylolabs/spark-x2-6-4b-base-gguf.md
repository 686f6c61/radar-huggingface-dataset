# Xylolabs/Spark-X2.6-4B-Base-GGUF

## Resumen

Spark-X2.6-4B-Base-GGUF es una recopilación de cuantizaciones en formato GGUF, publicada por Xylolabs, del modelo base XHToken/Spark-X2.6-4B-Base (revisión `ec7af5e1`). El propósito de esta ficha es ofrecer los pesos del modelo compilados y calibrados con la técnica imatrix para su uso directo en `llama.cpp`, desde `IQ1_S` (1,22 GB) hasta `Q8_0` (4,38 GB), cubriendo así un rango amplio de presupuestos de memoria.

El modelo base cuenta con 4.112.079.360 parámetros (aproximadamente 4,11 mil millones) y está orientado a generación de texto conversacional y tareas de texto generales. Con licencia Apache 2.0 y compatibilidad con endpoints estándar, resulta relevante ahora porque permite ejecutar un modelo de 4B en GPUs de gama consumidora de 8 GB o superior, e incluso en Macs con Apple Silicon, manteniendo hasta 32K de contexto con la cuantización `Q8_0`.

Al tratarse de una conversión cuantizada, la innovación principal no está en la arquitectura del modelo sino en la calibración imatrix, que preserva la fidelidad respecto a la referencia BF16 con métricas de divergencia KL y coincidencia top-1 publicadas para cada cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer de 4,11B parámetros; arquitectura exacta no publicada en la ficha del GGUF) |
| Parametros totales | 4.112.079.360 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 32K (según notas de hardware con `Q8_0`) |
| Tipos de cuantizacion | GGUF: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, IQ3_XXS, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, Q4_K_S, IQ4_NL, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (calibrado con imatrix), compatible con llama.cpp |

## Arquitectura y entrenamiento

La ficha corresponde a una conversión cuantizada del modelo base XHToken/Spark-X2.6-4B-Base, no al entrenamiento original. No se proporcionan detalles sobre la arquitectura del transformer base, la composición del dataset, el número de tokens de entrenamiento ni si se aplicó RLHF o DPO. La información disponible confirma una arquitectura de tipo transformer con 4,11B de parámetros, pero no especifica si incorpora innovaciones como atención lineal, SSM o decodificación especulativa.

La contribución técnica de esta ficha reside en la cuantización con calibración imatrix, que reduce el error de aproximación frente a la referencia BF16. Se publican métricas objetivas de fidelidad (divergencia KL media y acuerdo top-1) sobre WikiText-2 y prosa reservada para cada nivel de cuantización, lo que permite seleccionar el compromiso tamaño/calidad de forma informada. Por ejemplo, `Q4_K_M` (2,60 GB) alcanza 91,21 % de top-1 en WikiText-2 con KL 0,032, mientras que `Q8_0` (4,38 GB) llega al 98,44 % de top-1 con KL 0,0019.

## Capacidades

- Generación de texto conversacional en modo base (no se indica ajuste por instrucciones).
- Compatibilidad con `llama.cpp` y endpoints estándar (`endpoints_compatible`).
- Ejecución en CPU/GPU mediante la librería `llama.cpp`.
- Contexto de hasta 32K tokens (con `Q8_0`).
- Cuantizaciones desde 1,22 GB (IQ1_S) hasta 4,38 GB (Q8_0) para distintos presupuestos de memoria.
- Metadatos de calibración imatrix publicados por cuantización.
- No se documentan capacidades de tool calling, agentes, visión, audio o modo de razonamiento explícito en la ficha.

## Casos de uso

- Ejecución local en GPU de 8 GB: con `Q4_K_M` (2,60 GB) o `Q5_K_M` (2,98 GB) el modelo cabe holgadamente en VRAM, permitiendo prototipado de texto generativo en equipos consumidores sin acceso a clústeres.
- Despliegue en Apple Silicon: la ficha indica compatibilidad con Macs con hasta 32K de contexto usando `Q8_0` (4,38 GB), adecuado para asistentes locales de escritorio.
- Generación de texto en entornos con memoria limitada: `IQ2_M` (1,64 GB) o `Q3_K_M` (2,17 GB) permiten servir el modelo en dispositivos con poca RAM manteniendo un acuerdo top-1 razonable (73-86 %).
- Investigación en cuantización: las métricas KL/top-1 publicadas por nivel permiten estudiar la degradación de calidad en modelos de 4B y validar estrategias imatrix.
- Sistemas conversacionales embebidos: la etiqueta `conversational` sugiere uso en diálogos multi-turno, aunque al ser modelo base conviene evaluar ajuste previo.
- Prototipado de pipelines de generación de texto en CI/CD: la simplicidad de `llama-cli -hf` facilita integraciones reproducibles y versionadas por hash de revisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K, etc.). Únicamente se aportan métricas de fidelidad de cuantización frente a la referencia BF16:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| IQ1_S | 1,22 GB | 4,099 | 17,57 % | 4,896 | 10,64 % |
| IQ1_M | 1,28 GB | 2,995 | 28,91 % | 2,730 | 24,28 % |
| IQ2_XXS | 1,39 GB | 1,265 | 51,68 % | 1,280 | 48,22 % |
| IQ2_XS | 1,49 GB | 0,732 | 62,47 % | 0,768 | 59,72 % |
| IQ2_S | 1,55 GB | 0,474 | 69,50 % | 0,503 | 67,25 % |
| IQ2_M | 1,64 GB | 0,340 | 73,36 % | 0,336 | 72,43 % |
| Q2_K | 1,79 GB | 0,342 | 73,60 % | 0,328 | 72,89 % |
| IQ3_XXS | 1,80 GB | 0,190 | 79,71 % | 0,168 | 80,67 % |
| IQ3_S | 1,98 GB | 0,130 | 83,03 % | 0,107 | 84,42 % |
| IQ3_M | 2,04 GB | 0,111 | 84,41 % | 0,093 | 85,75 % |
| Q3_K_M | 2,17 GB | 0,087 | 86,20 % | 0,074 | 86,87 % |
| IQ4_XS | 2,38 GB | 0,039 | 90,56 % | 0,031 | 91,35 % |
| Q4_K_S | 2,43 GB | 0,037 | 90,67 % | 0,031 | 91,32 % |
| IQ4_NL | 2,48 GB | 0,037 | 90,72 % | 0,030 | 91,49 % |
| Q4_K_M | 2,60 GB | 0,032 | 91,21 % | 0,027 | 92,02 % |
| Q5_K_M | 2,98 GB | 0,011 | 94,84 % | 0,008 | 95,36 % |
| Q6_K | 3,38 GB | 0,005 | 96,63 % | 0,003 | 97,25 % |
| Q8_0 | 4,38 GB | 0,002 | 98,44 % | 0,001 | 98,93 % |

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~1,5 GB (`IQ1_S`) y ~4,5 GB (`Q8_0`), según cuantización, más overhead de contexto KV.
- GPU recomendadas: GPUs de 8 GB o superiores (la documentación indica que el modelo cabe en GPUs de 8 GB+ con `Q8_0`). Compatible con RTX 4090, A100 o H100 sin limitaciones de memoria, aunque no se especifican requisitos mínimos.
- Cabe en consumer GPU: sí, en GPUs de 8 GB o más (nota explícita del autor). Compatible con Apple Silicon, hasta 32K de contexto en `Q8_0`.
- Opciones de despliegue: `llama.cpp` (motor oficial del formato); ejemplo de uso con `llama-cli -hf Xylolabs/Spark-X2.6-4B-Base-GGUF:Q4_K_M`. No se documentan otras opciones.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La ficha no incluye comparaciones con otros modelos de la misma categoría (por ejemplo, otros transformers de 4B cuantizados en GGUF). No se tabulan alternativas.

## Limitaciones y advertencias

- Al ser un modelo base (no ajustado por instrucciones), puede no responder correctamente a formatos conversacionales sin prompting específico o fine-tuning posterior.
- Las cuantizaciones extremas (IQ1_S, IQ1_M) muestran un acuerdo top-1 muy reducido (17,57 % y 28,91 % en WikiText-2), lo que implica pérdida notable de calidad; no se recomienda su uso en producción.
- No se documentan idiomas soportados ni composición del dataset de entrenamiento, lo que impide garantizar calidad multilingüe o libre de sesgos específicos.
- Riesgo de alucinación inherente a los modelos de lenguaje de 4B parámetros; no hay evaluación de robustez publicada.
- Licencia Apache 2.0: uso comercial permitido, pero se recomienda verificar los términos de la ficha del modelo base (XHToken/Spark-X2.6-4B-Base) y atribuir conforme a la licencia.
- No hay métricas de benchmarks estandarizados (MMLU, HumanEval, GSM8K) que permitan comparar el modelo en tareas de razonamiento o código.
- Al tratarse de pesos GGUF, las prestaciones dependen del motor `llama.cpp`; otros motores compatibles con GGUF pueden variar en soporte de cuantizaciones IQ.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/Xylolabs/Spark-X2.6-4B-Base-GGUF
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B-Base
- Guía de ejecución Model Zoo: https://modelzoo.xylolabs.com/m/spark-x2.6-4b-base-gguf/
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de la infraestructura de cuantización Xylolabs: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg (referenciado en la model card)
