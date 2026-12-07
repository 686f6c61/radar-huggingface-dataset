# Xylolabs/gemma-4-26B-A4B-GGUF

## Resumen

Gemma 4 26B A4B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por Google, del que Xylolabs publica una cuantización GGUF Q4_K_M lista para su uso con llama.cpp en CUDA, Metal y CPU. El nombre "A4B" indica que, pese a contar con unos 25.200 millones de parámetros totales, solo activa aproximadamente 4.000 millones por token, lo que reduce el coste computacional de la inferencia manteniendo una calidad propia de un modelo de mayor tamaño.

Esta ficha concreta corresponde al repositorio de cuantización, no al modelo original: Xylolabs distribuye un único archivo de pesos de 16,78 GB en formato Q4_K_M, junto con la matriz de importancia (imatrix) empleada para calibrar la cuantización. El modelo base está publicado por Google bajo licencia Apache 2.0 y se documenta en el informe técnico "Gemma 4 Technical Report" (arXiv:2607.02770).

La relevancia de esta versión radica en que permite ejecutar un modelo MoE de 26B con ventana de contexto de hasta 256K tokens en una única GPU de consumo como la RTX 4090 (24 GB), o incluso en equipos con memoria unificada como un Mac Studio. La model card reporta una divergencia KL de 0,007356 frente a BF16 en WikiText-2, lo que sitúa la pérdida de calidad de la cuantización en un margen muy bajo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en transformer; detalles completos en el informe técnico de Gemma 4 |
| Parámetros totales | 25.233.142.046 (≈25,2B) |
| Parámetros activos | ≈4B por token (según la nomenclatura A4B; cifra exacta no disponible) |
| Longitud de contexto | Hasta 256K tokens (64K en GPU de 24 GB según la tabla de hardware del autor) |
| Tipos de cuantización | Q4_K_M (único archivo publicado); se incluye la imatrix usada para calibrarla |
| Idiomas soportados | Inglés (en) y coreano (ko) declarados; el modelo base podría cubrir más idiomas, no confirmado en esta ficha |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp b8730 o superior) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos: de los aproximadamente 25.200 millones de parámetros totales, solo unos 4.000 millones se activan por token, lo que permite un throughput notablemente superior al de un modelo denso del mismo tamaño. La model card de esta cuantización no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si se aplicaron fases de RLHF o DPO; esa información corresponde al informe técnico de Gemma 4 publicado por Google (arXiv:2607.02770).

La aportación técnica de este repositorio es la cuantización: Xylolabs genera un Q4_K_M calibrado con una matriz de importancia (imatrix) propia, publicada como archivo separado de 55,66 MB. Según las actualizaciones de la model card, la versión de diciembre de 2026 redujo la divergencia KL en WikiText-2 de 0,050081 a 0,007356 y en el conjunto de chat de 0,032554 a 0,003755, lo que indica un proceso de calibración iterativo. No se mencionan innovaciones adicionales como decodificación especulativa o atención lineal en la información disponible.

## Capacidades

- Generación de texto en inglés y coreano, con calidad cercana a BF16 gracias a la baja divergencia KL de la cuantización.
- Razonamiento y conversación multi-turno, con soporte de contexto largo de hasta 256K tokens en hardware adecuado.
- Ejecución local en llama.cpp sobre CUDA, Metal y CPU, sin dependencia de servicios en la nube.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`), lo que facilita su integración en servicios de inferencia.
- Capacidades de código, matemáticas, tool calling o agentes: no confirmadas en la información disponible para esta cuantización; deben verificarse en la documentación del modelo base.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en estación de trabajo: con 16,8 GB de pesos, el modelo cabe en una RTX 4090 o RTX 3090 de 24 GB y permite desplegar un asistente privado sin enviar datos a terceros.
- Procesamiento de documentos largos: la ventana de 256K tokens en GPUs de 32 GB o más permite analizar contratos, informes o bases de código extensas en una sola pasada.
- Despliegue en Mac Studio: con memoria unificada de 128 GB o más, se puede servir el modelo con contexto completo en un equipo de sobremesa, útil para prototipado y demos.
- Atención al cliente automatizada: el contexto largo y el bajo coste por token (solo 4B activos) permiten gestionar conversaciones multi-turno con historial extenso en hardware modesto.
- Generación de texto en coreano: uno de los dos idiomas declarados, adecuado para aplicaciones de contenido o traducción en ese mercado.
- Experimentación e investigación: la imatrix publicada y las métricas KL/top-1 permiten reproducir y auditar el proceso de cuantización, útil para estudiar el impacto de Q4_K_M en modelos MoE.
- Sustitución de modelos densos en pipelines existentes: al integrarse en llama.cpp, puede reemplazar a modelos densos de tamaño similar con menor coste de inferencia gracias a la activación dispersa.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Sí incluye métricas de fidelidad de la cuantización frente a BF16:

| Métrica | WikiText-2 | Chat | Held-out |
|---|---:|---:|---:|
| Divergencia KL | 0,007356 | 0,003755 | 0,009609 |
| Top-1 accuracy | 96,735% | 97,761% | 96,480% |

No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM estimada: 16,8 GB para los pesos en Q4_K_M; el contexto adicional consume memoria según la longitud configurada.
- GPU de consumo: RTX 4090 o RTX 3090 (24 GB) con contexto de 64K; RTX 5090 (32 GB) con contexto de 256K.
- GPU profesionales: RTX 6000 Ada (48 GB), H100 (80 GB), RTX PRO 6000 Blackwell (96 GB), H200 (141 GB), B200 (192 GB) y B300 (288 GB), todas con contexto de 256K.
- Memoria unificada: DGX Spark (128 GB), Mac Studio M5 Max (128 GB) y Mac Studio M5 Ultra (256 GB y 512 GB) con contexto de 256K.
- Opciones de despliegue: llama.cpp b8730 o superior (CUDA, Metal y CPU); la etiqueta `endpoints_compatible` sugiere compatibilidad con servicios de endpoints, aunque no se detallan integraciones con vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base ni de las alternativas en la información proporcionada, por lo que la comparación se limita a características estructurales.

| Modelo | Parámetros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Gemma 4 26B A4B (esta cuantización) | 25,2B totales / ≈4B activos | Hasta 256K | Apache 2.0 | GGUF Q4_K_M |
| Modelo denso de ~25B (referencia genérica) | ~25B | Variable | Variable | Safetensors/GGUF |
| Modelo MoE de mayor tamaño (referencia genérica) | >50B | Variable | Variable | Safetensors/GGUF |

No disponible: comparación con alternativas concretas (por ejemplo, otros MoE de Google o de la competencia) al no haberse proporcionado datos de rendimiento ni especificaciones de modelos comparables.

## Limitaciones y advertencias

- La cuantización Q4_K_M introduce una pérdida de fidelidad medible (KL de 0,007356 en WikiText-2); para tareas sensibles a la precisión numérica puede ser preferible el modelo en BF16.
- Solo se declaran inglés y coreano; el rendimiento en castellano no está confirmado y debe evaluarse antes de usarlo en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de factualidad en la información disponible.
- Sesgos conocidos: no documentados en la model card; se recomienda consultar el informe técnico de Gemma 4.
- La licencia Apache 2.0 permite uso comercial, pero el autor advierte de que el modelo base no incluye un archivo legal raíz y que el LICENSE del repositorio contiene el texto estándar de la Apache Software Foundation.
- Requiere llama.cpp b8730 o superior; versiones anteriores pueden no cargar correctamente el archivo.
- El contexto de 256K solo es alcanzable con suficiente memoria; en GPUs de 24 GB se limita a 64K según la tabla del autor.
- No se detallan capacidades de tool calling ni de agentes; conviene verificar su comportamiento antes de integrarlo en pipelines automatizados.

## Enlaces

- Repositorio de la cuantización: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B
- Informe técnico de Gemma 4: https://arxiv.org/abs/2607.02770
- llama.cpp (release b8730): https://github.com/ggml-org/llama.cpp/releases/tag/b8730
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-GGUF/blob/main/LICENSE
