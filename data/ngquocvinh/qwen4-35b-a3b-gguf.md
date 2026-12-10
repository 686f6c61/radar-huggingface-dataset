# ngquocvinh/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo multimodal de tipo Mixture of Experts (MoE) desarrollado por Alibaba Qwen. Combina 35B parametros totales con solo 3B parametros activos por token, a los que se suman 20B parametros en una tabla de embeddings n-gram y 2B en un modulo MTP (multi-token prediction). Su rasgo mas distintivo es una ventana de contexto nativa de 1M tokens, pensada para tareas de contexto largo y procesamiento de documentos extensos.

La arquitectura es hibrida: combina capas Gated DeltaNet (un tipo de attention lineal con estado recurrente) con Qwen Sparse Attention, lo que reduce el coste computacional del contexto largo frente a un transformer denso clasico. Al ser multimodal (image-text-to-text), acepta imagenes y texto como entrada, lo que lo situa en la categoria de modelos vision-language con soporte de razonamiento y generacion.

Esta ficha describe la version cuantizada en GGUF publicada por el usuario ngquocvinh, pensada para inferencia local con llama.cpp. El repo incluye un conjunto amplio de cuantizaciones (desde Q8_0 hasta IQ2_XS) con mediciones de fidelidad frente a BF16 sobre WikiText-2, lo que permite elegir el equilibrio entre VRAM y calidad. La licencia Apache 2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: Gated DeltaNet + Qwen Sparse Attention, con modulo MTP |
| Parametros totales | 56.376.690.560 (56,4B, segun safetensors); 35B en el modelo base + 20B embeddings n-gram + 2B MTP |
| Parametros activos | 3B por token (MoE) |
| Longitud de contexto | 1M tokens nativo |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_XL, Q4_K_XL, IQ4_NL_XL, IQ4_XS_XL, Q5_1, Q5_K_M, Q3_K_XL, Q5_K_S, IQ3_M_XL, Q5_0, IQ3_XS_XL, Q4_K_M, IQ2_M_XL, Q4_1, Q4_K_S, IQ2_XS_XL, IQ4_NL, Q4_0, IQ4_XS, Q3_K_L, Q3_K_M, IQ3_M, IQ3_S, Q3_K_S, IQ3_XS (entre otras) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); pesos originales BF16 en el modelo base |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE con atencion hibrida. Las capas Gated DeltaNet aportan un mecanismo de attention lineal con estado recurrente que escala de forma mas eficiente con la longitud de contexto, mientras que Qwen Sparse Attention se encarga de la atencion selectiva sobre el contexto. El reparto de parametros es poco habitual: de los 35B del bloque principal, solo 3B se activan por token, y a ello se anaden 20B parametros en una tabla de embeddings n-gram (`per_layer_token_embd.weight`) y 2B en un modulo MTP para prediccion multi-token. El modelo dispone de 41 capas MoE.

No se dispone de informacion detallada sobre el volumen de tokens de entrenamiento, la composicion del dataset ni las fases de alineacion (RLHF/DPO) en la informacion proporcionada; la model card remite a la ficha oficial del modelo base para esos datos. La innovacion destacable, ademas de la atencion hibrida, es el uso de una tabla de embeddings n-gram de gran tamano que puede descargarse a RAM del sistema sin perder las capas MoE en GPU.

Las cuantizaciones GGUF se generaron directamente desde los pesos BF16 bloqueados, con una imatrix especifica del modelo de 64 chunks, y se midieron contra BF16 sobre particiones de validacion de WikiText-2.

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto de hasta 1M tokens.
- Procesamiento multimodal image-text-to-text: acepta imagenes junto con texto.
- Razonamiento y codigo: el modelo base esta orientado a tareas de codigo y matematicas (sin benchmarks publicados en esta ficha).
- Prediccion multi-token (MTP) para acelerar la decodificacion.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Modo thinking: no confirmado en la informacion disponible.

## Casos de uso

- Analisis de documentos extensos: con 1M tokens de contexto nativo, el modelo puede ingerir contratos, informes anuales o expedientes completos y responder preguntas sobre ellos sin trocear el texto, algo especialmente util en entornos legales y de auditoria.
- Procesamiento de imagenes en flujos documentales: al ser image-text-to-text, permite extraer informacion de capturas, formularios escaneados o diagramas y combinarla con el texto del contexto en una sola pasada.
- Inferencia local en estaciones de trabajo: las cuantizaciones IQ4_XS (18,1 GiB) e IQ3_M (15,0 GiB) caben en GPUs de consumo de 24 GB y 16 GB respectivamente, lo que permite desplegar un modelo de 35B en hardware asequible.
- Asistentes de codigo en local: el modelo base esta orientado a codigo; con Q4_K_XL (21,5 GiB) se puede integrar en un IDE o pipeline de CI/CD mediante llama.cpp, manteniendo los datos en la maquina.
- Investigacion sobre atencion lineal: la combinacion de Gated DeltaNet y Sparse Attention lo convierte en una plataforma para experimentar con arquitecturas hibridas y contextos de un millon de tokens.
- Despliegue con offload selectivo: la posibilidad de mover la tabla de embeddings n-gram de 20B a RAM (`-ot "per_layer_token_embd.weight=CPU"`) permite mantener las 41 capas MoE en GPU con 20-32 GiB de VRAM, util en servidores con GPU modesta y mucha RAM.
- Prototipado multimodal de bajo coste: al activar solo 3B parametros por token, el coste de inferencia por token es bajo en comparacion con un modelo denso de 35B, lo que abarata iteraciones de prueba y error.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card unicamente aporta mediciones de fidelidad de las cuantizaciones frente a BF16 sobre WikiText-2 (4x2.048 tokens, llama.cpp b12973):

| Fichero | Tamano (GB) | GPU / RAM (GiB) | KLD medio | Top-1 vs BF16 | Delta PPL |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 60,0 | 35,6 / 20,3 | 0,0230 | 93,92% | +0,17% |
| Q6_K | 51,3 | 27,5 / 20,3 | 0,0296 | 92,91% | -0,15% |
| Q5_K_XL | 48,2 | 24,6 / 20,3 | 0,0290 | 93,27% | -0,51% |
| Q4_K_XL | 44,8 | 21,5 / 20,3 | 0,0469 | 91,35% | +0,54% |
| IQ4_XS_XL | 42,4 | 19,3 / 20,3 | 0,0559 | 90,59% | +0,04% |
| IQ3_M_XL | 39,3 | 16,4 / 20,3 | 0,1182 | 86,67% | +3,98% |
| IQ2_M_XL | 35,8 | 13,1 / 20,3 | 0,2642 | 80,02% | +12,26% |
| IQ4_XS | 31,0 | 18,1 / 10,7 | 0,1067 | 87,44% | +1,74% |
| IQ3_M | 27,7 | 15,0 / 10,7 | 0,2029 | 81,59% | +3,96% |

Las cuantizaciones Q3_K_S, Q3_K_M y Q3_K_L muestran una degradacion severa (Top-1 en torno al 71-72%, Delta PPL superior al 47%), por lo que el autor recomienda evitarlas.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos en GPU, sin contar KV cache):
  - Q8_0: 35,6 GiB.
  - Q6_K: 27,5 GiB.
  - Q5_K_XL: 24,6 GiB.
  - Q4_K_XL: 21,5 GiB.
  - IQ4_XS_XL: 19,3 GiB.
  - IQ3_M_XL: 16,4 GiB.
  - IQ2_M_XL: 13,1 GiB.
- RAM adicional: entre 10,7 y 20,3 GiB segun la cuantizacion, necesaria para la tabla de embeddings n-gram si se descarga a CPU.
- GPU recomendadas: A100 80 GB o H100 para Q8_0 sin offload; RTX 4090 (24 GB) para Q5_K_XL o Q4_K_XL; RTX 4080/4090 con 16 GB para IQ3_M_XL; GPUs de 16 GB o menos con IQ2_M_XL.
- Cabe en GPU de consumo: si, desde una RTX 4060 Ti de 16 GB (IQ2_M_XL) hasta una RTX 4090 de 24 GB (Q5_K_XL).
- Opciones de despliegue: llama.cpp (libreria del repo), con soporte de `-ot` para offload selectivo, `--n-cpu-moe` y `--cpu-moe`; compatible con endpoints de Hugging Face. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles. El autor indica que el setup mas rapido en una sola GPU consiste en descargar la tabla n-gram a RAM y mantener las 41 capas MoE en GPU, pero no aporta cifras de tokens por segundo.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base en la informacion proporcionada, por lo que la comparativa se limita a caracteristicas estructurales. Alternativas plausibles de la misma categoria (MoE con contexto largo) serian modelos como Mixtral 8x7B o DeepSeek-V2, aunque no se dispone de sus especificaciones exactas en esta ficha.

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B | 35B (+20B embeddings, +2B MTP) | 3B | 1M | Apache 2.0 | BF16, GGUF |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se dispone de informacion sobre sesgos conocidos del modelo base ni sobre su comportamiento en idiomas distintos del ingles; los idiomas soportados figuran como no disponibles.
- Riesgo de alucinacion inherente a los modelos generativos; no hay evaluaciones de factualidad en la informacion disponible.
- Las cuantizaciones de baja precision (IQ2_M_XL, IQ3_M) degradan notablemente la calidad: Top-1 del 80-81% frente a BF16 y Delta PPL de +4% a +12%. Para produccion se recomienda Q4_K_XL o superior.
- Las cuantizaciones Q3_K_S, Q3_K_M y Q3_K_L presentan una perdida de calidad severa (Top-1 en torno al 71-72%) y el propio autor desaconseja su uso.
- El contexto de 1M tokens es nativo del modelo base, pero en la practica el KV cache necesario puede superar la VRAM disponible; el autor recomienda reservar 1,5-3 GiB adicionales.
- El offload de la tabla de embeddings n-gram a RAM reduce el uso de VRAM pero puede aumentar la latencia por acceso a memoria del sistema.
- No se confirma soporte de tool calling, agentes o modo thinking en la informacion disponible; conviene verificarlo contra la model card oficial antes de disenar un pipeline que dependa de ello.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base Qwen4-35B-A3B por si anaden restricciones adicionales.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ngquocvinh/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Analisis de cuantizacion (imagen): reproducibility/quantization-analysis.png
- Mediciones de fidelidad (TSV): reproducibility/fidelity-measurements.tsv
- Manifiesto de reproducibilidad: reproducibility/manifest.md
