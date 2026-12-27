# Xylolabs/Maxwell-V1-Flash-GGUF

## Resumen

Maxwell-V1-Flash-GGUF es el paquete de cuantizaciones GGUF de Maxwell-V1-Flash, un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por el Maxwell Team y distribuido en formato GGUF por Xylolabs para su uso con llama.cpp. Tiene 35B de parámetros totales con 3B activos por token (sin contar embeddings), según los metadatos del Hub el total es de 36.810.559.422 parámetros, y soporta ventanas de contexto de hasta 256K tokens.

El modelo está diseñado para razonamiento, uso agéntico y contexto largo con un coste de inferencia contenido gracias a su arquitectura MoE y a innovaciones como Maxwell Block Sparse Attention (MBSA), que limita la atención principal a 4.096 tokens por grupo KV manteniendo disponible el historial completo en caché, y Manifold-Constrained Hyper-Connections para ampliar el flujo de información sin evaluaciones extra de atención o feed-forward.

El paquete GGUF es relevante ahora porque permite ejecutar un MoE de ~36B con 3B activos en GPUs de consumo y profesionales (desde 24 GB con offload hasta 80 GB en Q8_0), incluyendo cuantizaciones calibradas con imatrix, un archivo `.imatrix` de 409,70 MB y medidas de divergencia KL respecto a BF16. La licencia Apache 2.0 declarada por el modelo original y la cantidad de descargas (6.637) lo sitúan como una opción practicable para despliegues locales.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con Maxwell Block Sparse Attention (MBSA) y Manifold-Constrained Hyper-Connections; implementada en llama.cpp (build 12603, PR #32643) |
| Parametros totales | 36.810.559.422 (metadatos del Hub); 35B según el modelo original (excluyendo embeddings) |
| Parametros activos | 3B por token (excluyendo embeddings) |
| Longitud de contexto | Hasta 256K tokens en el modelo original; 32K en los ejemplos de hardware del paquete GGUF |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M, IQ4_XS, Q3_K_M (cuantizaciones Xylolabs con calibración imatrix) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base); archivo auxiliar `.imatrix` |

## Arquitectura y entrenamiento

La arquitectura es una red Mixture-of-Experts de 35B parámetros totales y 3B activos por token (sin embeddings). Dos elementos destacan en la descripción del upstream: Maxwell Block Sparse Attention (MBSA), donde cada grupo KV mantiene cobertura fija de 8 bloques de prefijo y 8 bloques locales de 128 tokens y añade hasta 16 bloques remotos seleccionados por un indexador aprendido, acotando la atención principal en 4.096 tokens por grupo KV mientras la caché KV completa sigue estando disponible (el kernel MBSA es 6,7 veces más rápido que GQA denso a 256K tokens), y Manifold-Constrained Hyper-Connections, con múltiples flujos residuales y agregación aprendida dependiente de la entrada y mezcla restringida, ampliando el flujo de información sin evaluaciones adicionales de atención ni de feed-forward. El backbone es un MoE de grano fino (la descripción se trunca en la model card).

No se han proporcionado en la información disponible datos sobre volumen de tokens de entrenamiento, composición del dataset, ni sobre fases de RLHF, DPO o ajuste por instrucciones. Tampoco hay detalles publicados del proceso de cuantización más allá de que Xylolabs convirtió los pesos a GGUF y los cuantizó con imatrix, dejando constancia de la fuente en el archivo `NOTICE`.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational` y soporte de plantilla Jinja vía `--jinja`).
- Razonamiento y flujos de razonamiento multi-paso orientados a tareas agénticas, según la descripción del upstream.
- Procesamiento de contexto largo, con ventana de hasta 256K tokens en el modelo base y 32K en los ejemplos de despliegue del paquete GGUF.
- Capacidades agénticas y de integración con agentes de programación (la model card propone un prompt de arranque rápido para agentes de código).
- Salida en formato texto para `llama-server` y compatible con endpoints.
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible explícitamente en la información proporcionada.
- Visión, audio u otras modalidades: no disponibles.

## Casos de uso

- Asistente local de contexto largo: con 32K tokens activados en `llama-server` y un MoE de 3B activos, el modelo mantiene conversaciones multi-turno sobre documentos extensos sin reenviar el prompt completo a cada paso.
- Agente de programación en local: el paquete GGUF está pensado para integrarse en agentes de código vía llama.cpp y la model card ofrece un prompt de arranque rápido para el agente; el coste por token activo (3B) hace viable su uso en estaciones de trabajo.
- Resumen y análisis de documentación técnica extensa: la ventana nativa de 256K tokens del modelo base, acotada a 32K en los ejemplos de hardware del GGUF, permite ingerir informes, contratos o documentación de proyecto en una sola pasada.
- Atención al cliente automatizada: la etiqueta `conversational`, la plantilla Jinja y la ventana de contexto larga permiten mantener hilos con historial; la cuantización IQ4_XS o Q4_K_M encaja en GPUs de 24–32 GB.
- Despliegue en hardware de consumo con offload: los ejemplos de la model card indican que con 24 GB de memoria se puede usar offload con contexto 32K, útil para prototipado y pruebas en RTX 4090.
- Procesamiento por lotes y pipelines internos: el formato GGUF y la compatibilidad con llama.cpp permiten empaquetar el modelo en servicios `llama-server` con parámetros reproductibles (`-ngl 99 -c 32768`), útil para resúmenes, clasificación o extracción de información sobre corpus internos.
- Evaluación de calidad frente a BF16 en desarrollo: el paquete incluye KL y top-1 por cuantización en WikiText-2, chat y conjunto held-out, lo que permite elegir la cuantización más pequeña que respete el umbral de calidad requerido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clásicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí incluye una tabla de fidelidad de cuantización frente a BF16 (KL y top-1):

| Cuant | Tamaño | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs Q8_0 | 39,26 GB | 0,063726 | 91,14% | 0,028775 | 94,28% | 0,055147 | 89,94% |
| Xylolabs Q6_K | 30,37 GB | 0,109851 | 88,08% | 0,053008 | 91,80% | 0,093705 | 86,72% |
| Xylolabs Q4_K_M | 22,35 GB | 0,419570 | 77,00% | 0,229617 | 83,10% | 0,400551 | 74,33% |
| Xylolabs IQ4_XS | 19,88 GB | 0,518119 | 74,70% | 0,268583 | 81,61% | 0,464970 | 71,35% |
| Xylolabs Q3_K_M | 17,80 GB | 0,770046 | 70,12% | 0,465470 | 77,63% | 0,815610 | 64,75% |

Según la model card, el kernel MBSA es 6,7 veces más rápido que GQA denso a 256K tokens. No se proporcionan cifras de throughput (tokens/s) ni de latencia en la información disponible.

## Requisitos de hardware

- VRAM mínima por cuantización (según la tabla de la model card):
  - 24 GB de memoria: offload, contexto 32K.
  - 32 GB de memoria: `Maxwell-V1-Flash-Q4_K_M.gguf` (22,4 GB), contexto 32K.
  - 48 GB de memoria: `Maxwell-V1-Flash-Q6_K.gguf` (30,4 GB), contexto 32K.
  - 80 GB de memoria: `Maxwell-V1-Flash-Q8_0.gguf` (39,3 GB), contexto 32K.
- Cabe en GPUs de consumo de gama alta con offload (RTX 4090 de 24 GB, por ejemplo, con contexto 32K según la tabla) y en GPUs profesionales de 32–80 GB (A100 80 GB, H100 80 GB, etc.).
- Opciones de despliegue: `llama-server` de llama.cpp (build 12603, commit `d890413af`, PR #32643, que añade la arquitectura Maxwell), con parámetros `--jinja -ngl 99 -c 32768`; descarga del archivo con `hf download`. La etiqueta `endpoints_compatible` indica compatibilidad con endpoints gestionados.
- Latencia y throughput: no disponibles; solo se conoce la afirmación de que MBSA es 6,7 veces más rápido que GQA denso a 256K.
- El repositorio completo ocupa 130,1 GB, pero solo es necesario descargar el archivo GGUF elegido y el archivo `Maxwell-V1-Flash.imatrix` (409,70 MB).

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de modelos comparables de la misma categoría (MoE de ~35B totales / ~3B activos) para una comparativa cuantitativa. La comparativa puede hacerse entre las propias cuantizaciones, según la tabla de fidelidad ya presentada, y entre el paquete GGUF y los pesos BF16 del modelo base `maxwell-model/Maxwell-V1-Flash` (referencia de fidelidad en las métricas KL/top-1).

## Limitaciones y advertencias

- La model card del paquete GGUF se basa en la descripción upstream, y parte de la información de arquitectura está truncada; no se detallan datos de entrenamiento, sesgos ni evaluación de seguridad.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad ni de robustez frente a alucinación.
- Las métricas de fidelidad de cuantización muestran pérdida apreciable en Q3_K_M (KL de 0,77 en WikiText-2, top-1 del 70,12%) y en IQ4_XS (KL de 0,52); para producción conviene usar Q6_K o Q8_0 si el hardware lo permite.
- Los ejemplos de despliegue del paquete GGUF usan contexto de 32K, muy por debajo de los 256K que soporta el modelo base; no hay datos de rendimiento y memoria para ventanas mayores en GGUF.
- Requiere una versión concreta de llama.cpp (build 12603, commit `d890413af`, PR #32643); versiones anteriores no reconocen la arquitectura Maxwell.
- No hay información sobre idiomas soportados, por lo que no se puede garantizar el comportamiento en castellano.
- Aunque la licencia es Apache 2.0, el paquete GGUF es una conversión y cuantización de Xylolabs sobre el modelo original; conviene revisar el archivo `NOTICE` para atribución y condiciones de redistribución.
- No se dispone de datos sobre function calling, agentes multi-paso verificados ni capacidades multimodales.

## Enlaces

- Paquete GGUF en Hugging Face: https://huggingface.co/Xylolabs/Maxwell-V1-Flash-GGUF
- Modelo base en Hugging Face: https://huggingface.co/maxwell-model/Maxwell-V1-Flash
- Guía de ejecución del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/maxwell-v1-flash-gguf/
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Pull request #32643 de llama.cpp (arquitectura Maxwell): https://github.com/ggml-org/llama.cpp/pull/32643
- Repositorio del proyecto Maxwell en GitHub: https://github.com/maxwell-model/Maxwell-V1-Flash
- Informe técnico de Maxwell-V1-Flash: https://github.com/maxwell-model/Maxwell-V1-Flash/blob/main/Maxwell_v1_flash_tech_report.pdf
- Página oficial del proyecto Maxwell: https://maxwell-llm.ai/
- Playground de Maxwell: https://maxwell-llm.ai/playground
- Repositorio tensix-bfp-gptq de Xylolabs (recursos de marca y herramientas): https://github.com/XylolabsInc/tensix-bfp-gptq
