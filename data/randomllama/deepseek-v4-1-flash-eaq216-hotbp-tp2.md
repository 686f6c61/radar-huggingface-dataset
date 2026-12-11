# randomllama/DeepSeek-V4.1-Flash-EAQ216-HotBP-TP2

## Resumen

DeepSeek-V4.1-Flash-EAQ216-HotBP-TP2 es un repositorio de artefactos de calibración y perfiles de reproducción para el modelo DeepSeek-V4.1-Flash, un transformer de mezcla de expertos (MoE) dispersa desarrollado originalmente por DeepSeek. El repositorio lo publica el usuario randomllama y no contiene pesos del modelo, sino ficheros JSON de calibración de menos de 100 KiB y recetas de despliegue para reproducir un stack de precisión dinámica sobre dos NVIDIA DGX Spark (2 x GB10) con un límite físico de 546 GB/s de memoria LPDDR5x.

El objetivo es permitir la inferencia del modelo base cuantizado en EXL3 (2.9–3.0 bpw) con decodificación especulativa y reparto de precisión por componente (atención en FP8 E4M3, expertos calientes a 3.0 bpw, expertos fríos a 2.0 bpw, lm_head a 6.0/4.0 bpw) para alcanzar entre 1.151 y 1.272 GB/s de ancho de banda efectivo en concurrencia 1 y entre 2.188 y 2.326 GB/s en concurrencia 8, con un pool de contexto de 1M y cero errores Xid.

Es relevante porque documenta de forma empírica el ranking energético de enrutamiento por experto (40 capas x 384 expertos), coeficientes de una sonda de supervivencia especulativa en la capa 15 y auditorías de perturbación de logits, material poco habitual en cuantizaciones de MoE. La licencia del repositorio es Apache-2.0, mientras que los pesos base y los packs EXL3 upstream se distribuyen bajo MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE dispersa (sparse MoE), 40 capas x 384 expertos |
| Parametros totales | no disponible |
| Parametros activos | no disponible (top-64 expertos por token segun ranking energetico) |
| Longitud de contexto | pool de 1M (972K verificados en pruebas de aguja) |
| Tipos de cuantizacion | EXL3 a 2.0, 2.9, 3.0, 4.0 y 6.0 bpw; FP8 E4M3 (8.0 bpw) en atencion en prefill |
| Idiomas soportados | en, code |
| Licencia | Apache-2.0 (repositorio de artefactos); pesos base MIT |
| Formato de pesos | no incluidos en este repositorio (artefactos JSON y perfiles de lanzamiento); pesos base en EXL3 obtenidos por el usuario |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos dispersa con 40 capas y 384 expertos por capa, del que se activa un subconjunto top-64 por token. El repositorio no entrena el modelo, sino que aporta artefactos de calibración derivados de 25.841 tokens sin fuga: rankings de energía de enrutamiento por experto (suma de w al cuadrado) con curvas acumuladas de 384 puntos, donde el top-64 (16,7%) concentra el 69,63% de la energía (mínimo 61,49%, máximo 77,14%).

La innovación técnica principal es el stack de precisión dinámica por componente: los expertos calientes se mantienen a 3.0 bpw EXL3 con K=3 exacto, los fríos bajan a 2.0 bpw (EAQ-2.16) para recuperar 26,37 GiB por Spark, el experto compartido va a 4.0 bpw para habilitar el kernel grouped_mma3 (K<=4), la atención usa 3.0 bpw en decodificación y FP8 E4M3 a 8.0 bpw en prefill (17,50 dB, coseno 0,99965), y el lm_head emplea 6.0 bpw en el target y 4.0 bpw en el drafter (HeadK4, 20,84 dB, coseno 0,9959). Se incluye además una sonda de supervivencia especulativa en la capa 15 (AUROC 0,8012 en held-out) y una auditoría de perturbación de 64,64M de logits.

## Capacidades

- Generación de texto en inglés y código, con soporte de contexto largo de hasta 1M tokens.
- Razonamiento multi-paso y decodificación especulativa nativa mediante plano SASS mul1 y drafter HeadK4.
- Tool calling: los perfiles reportan 87,0% y 82,0% en Tool-Eval.
- Generación de código optimizada: 164,07 tok/s en el benchmark Gauntlet code200.
- Salida estructurada JSON de alta velocidad (156,13 tok/s en Peak JSON 384).
- Capacidades multilingües limitadas a inglés y código según los tags del repositorio.
- No se documentan capacidades de visión ni audio en la información disponible.

## Casos de uso

- Despliegue de inferencia de contexto largo en clústeres pequeños: el pool de 1M tokens con 972K verificados permite procesar documentos completos o repositorios de código en una sola ventana sobre dos DGX Spark.
- Generación de código en producción: con 164,07 tok/s en code200 y soporte de tool calling, encaja en pipelines de CI/CD que necesitan completar, revisar o transformar código con baja latencia.
- Servicio de agentes con múltiples pasos: la decodificación especulativa y el tool calling al 87% permiten cadenas de razonamiento y llamadas a herramientas en entornos con recursos limitados.
- Extracción de datos estructurados: la configuración Peak JSON 384 a 156,13 tok/s es adecuada para convertir texto no estructurado en JSON validado en lotes.
- Investigación en cuantización de MoE: los artefactos de ranking energético y las auditorías de logits permiten estudiar el impacto del reparto de bits por experto sin reentrenar.
- Reproducción de benchmarks de hardware: los perfiles TP=2 y las métricas de ancho de banda efectivo sirven para validar clústeres GB10 y comparar configuraciones de despliegue.
- Atención al cliente técnica con contexto largo: el modelo puede mantener conversaciones multi-turno sobre documentación extensa gracias a la ventana de 1M tokens.

## Benchmarks y rendimiento

| Métrica | P11 3.0-bpw | P17 T5 | P17.1 T7 (pre-1017) | P17.1 T7 (Mia-1017) |
|---|---:|---:|---:|---:|
| Maritime prose512 (tok/s) | 59,10 | 79,90 | 83,42 | 77,74 |
| Raft prose200 (tok/s) | 68,31 | 92,60 | 95,85 | 89,73 |
| Gauntlet code200 (tok/s) | 97,45 | 148,50 | 142,94 | 164,07 |
| Peak JSON 384 (tok/s) | 105,90 | 153,94 | 156,13 | 142,58 |
| Steady C4 / C8 (tok/s) | 151,7 / 203,9 | 233,5 / 282,2 | 223,9 / 280,3 | 184,3 / 247,6 |

Ancho de banda efectivo del clúster: 1.151–1.272 GB/s en C1 y 2.188–2.326 GB/s en C8. Tool-Eval: 87,0% y 82,0%. Sonda de supervivencia capa 15: AUROC 0,8012 frente a 0,7851 solo con confianza. HeadK4: coseno 0,9959, SQNR 20,84 dB, Delta_max 1,4127. No se publican resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: 95,24 GB por rango de base más 3,74 GB de overlays; quedan 14–16 GiB libres por Spark tras cargar 972K de contexto.
- GPU recomendadas: 2 x NVIDIA DGX Spark (GB10) para el perfil TP=2 documentado; también se mencionan GPUs Blackwell y GB10.
- No cabe en GPU de consumo convencional: requiere el clúster dual GB10 por el tamaño del modelo cuantizado y el pool de contexto.
- Opciones de despliegue: recetas de lanzamiento TP=2 con perfiles T5 (Balanced), T2 (Prose Peak) y T7 (Clean 2..36); el repositorio no documenta vLLM, llama.cpp ni Ollama.
- Latencia y throughput: 83,42 tok/s en prosa, 164,07 tok/s en código, 280,3 tok/s en C8; ancho de banda efectivo de hasta 2.326 GB/s.
- Límite físico de memoria: 546 GB/s de LPDDR5x por Spark, superado en agregado por el clúster dual.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash (base) | no disponible | no disponible | completa | MIT | Hugging Face (deepseek-ai) |
| DeepSeek-V4.1-Flash-EXL3-3.0bpw | no disponible | no disponible | EXL3 3.0 bpw | MIT | Hugging Face (Mia-AiLab) |
| DeepSeek-V4.1-Flash-1017-EXL3-EAQ-v1.1-2.9-bpw | no disponible | no disponible | EXL3 2.9 bpw | MIT | Hugging Face (Mia-AiLab) |
| Este repositorio (EAQ216-HotBP-TP2) | no disponible | 1M | artefactos de calibración | Apache-2.0 | Hugging Face (randomllama) |

No se dispone de datos de benchmarks comparativos frente a otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos: sin los packs EXL3 upstream de Mia-AiLab y los pesos base de DeepSeek, los artefactos no son utilizables.
- Los perfiles de lanzamiento están pensados para un clúster dual GB10 concreto; su traslado a otro hardware no está validado.
- Idiomas limitados a inglés y código; no se documenta soporte de castellano ni de otras lenguas.
- Riesgo de alucinación inherente al modelo base, no evaluado en los artefactos publicados.
- Las cuantizaciones agresivas (2.0 bpw en expertos fríos, 4.0 bpw en lm_head) introducen pérdida de fidelidad medida en 9,86–10,3 dB y 20,84 dB respectivamente.
- La licencia Apache-2.0 cubre solo los artefactos JSON y recetas; los pesos base y los packs EXL3 tienen licencia MIT y deben verificarse por separado antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria adicional.
- Los placeholders de red (192.168.100.1 y 192.168.100.2) deben sustituirse por direcciones reales; no se incluyen IPs privadas.

## Enlaces

- [Hugging Face: randomllama/DeepSeek-V4.1-Flash-EAQ216-HotBP-TP2](https://huggingface.co/randomllama/DeepSeek-V4.1-Flash-EAQ216-HotBP-TP2)
- [Modelo base: Mia-AiLab/DeepSeek-V4.1-Flash-EXL3-3.0bpw](https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-EXL3-3.0bpw)
- [Modelo base: Mia-AiLab/DeepSeek-V4.1-Flash-1017-EXL3-EAQ-v1.1-2.9-bpw](https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1017-EXL3-EAQ-v1.1-2.9-bpw)
- [GitHub: spark-1000gbs-moe](https://github.com/random-llama/spark-1000gbs-moe)
- [GitHub: dgx-spark-dsv41-1000gbs-recipe](https://github.com/random-llama/dgx-spark-dsv41-1000gbs-recipe)
- [Zenodo DOI: 10.5281/zenodo.25069232](https://doi.org/10.5281/zenodo.25069232)
- [ReceiptBench comparison](https://receiptbench.dev/compare?a=c849587b-a8e8-435c-9eb6-d2122078442e&b=bcaa79a4-d745-4582-9a17-88d3e8607397)
