# Xylolabs/Qwen2.5-7B-Instruct-GGUF

## Resumen

Xylolabs/Qwen2.5-7B-Instruct-GGUF es una conversión a formato GGUF y cuantización del modelo Qwen2.5-7B-Instruct de Alibaba Qwen, publicada por Xylolabs para su uso con llama.cpp. Se trata de un modelo de generación de texto de 7.615.616.512 parámetros, orientado a instrucciones y conversación, pensado para ejecutarse en hardware de consumo mediante cuantización.

El valor principal de esta ficha está en que ofrece pesos cuantizados listos para llama.cpp con métricas de degradación publicadas (divergencia KL y precisión top-1 frente a los pesos de referencia en BF16). Según la model card, la variante Q4_K_M ocupa 4,683 GB y mantiene una precisión top-1 del 92,353 % en el conjunto held-out, lo que permite ejecutar el modelo en GPUs de 8 GB o superiores y en Macs con Apple Silicon con contextos de hasta 32K.

La relevancia práctica es directa: permite desplegar un modelo de 7B instruido en entornos locales o de borde sin GPU de datacenter, con licencia Apache 2.0 y compatibilidad con el ecosistema llama.cpp. El repositorio tiene un tamaño total de 68,6 GB, lo que indica que incluye múltiples variantes de cuantización además de la Q4_K_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen2.5-7B-Instruct; familia Qwen2) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | hasta 32K segun la model card (con Q4_K_M) |
| Tipos de cuantizacion | GGUF cuantizado; la model card detalla Q4_K_M (4,683 GB); el resto de variantes figura en BENCHMARKS.md |
| Idiomas soportados | en, ko (segun metadatos y model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors de referencia en el modelo base) |

## Arquitectura y entrenamiento

Esta ficha no aporta detalles propios sobre la arquitectura interna ni sobre el proceso de entrenamiento: la model card remite al informe técnico de Qwen2.5 y a la model card original de Qwen/Qwen2.5-7B-Instruct para esa información. Lo que sí se documenta es el proceso de conversión y cuantización realizado por Xylolabs: los pesos de referencia estaban en BF16 y fueron convertidos a GGUF y cuantizados para su ejecución con llama.cpp.

La innovación técnica destacable de esta publicación es la evaluación de la degradación por cuantización. La model card publica métricas de divergencia KL y precisión top-1 sobre WikiText-2 y sobre un conjunto held-out, comparando cada archivo cuantizado frente a los pesos BF16 de referencia. Para Q4_K_M se reportan: WikiText-2 KL de 0,034830 con top-1 del 91,402 %, y held-out KL de 0,027718 con top-1 del 92,353 %. El repositorio incluye además gráficas de KL medio y top-1 frente al tamaño del archivo, y un BENCHMARKS.md con todas las variantes y sus rivales.

## Capacidades

- Generación de texto conversacional e instrucciones, según el pipeline text-generation y el tag conversational.
- Razonamiento y matemáticas: capacidades heredadas del modelo base Qwen2.5-7B-Instruct (no detalladas en esta ficha).
- Generación de código: heredada del modelo base (no detallada en esta ficha).
- Soporte de plantilla de chat mediante la opción --jinja de llama.cpp, necesaria para aplicar correctamente el formato de conversación del modelo base.
- Capacidades multilingües limitadas según los metadatos a inglés (en) y coreano (ko).
- Ejecución local en llama.cpp con cuantización GGUF.
- No se documentan en esta ficha capacidades de visión, audio, tool calling ni modo de razonamiento explícito; deben consultarse en la model card del modelo base.

## Casos de uso

- Asistente conversacional local: ejecutar el modelo con llama-cli o llama-server usando Q4_K_M (4,7 GB) para mantener conversaciones multi-turno en equipos con GPU de 8 GB o Macs Apple Silicon, aplicando la plantilla de chat con --jinja.
- Despliegue en estaciones de trabajo sin GPU de datacenter: al caber en 8 GB de VRAM, es adecuado para prototipos y demos internas en portátiles y equipos de sobremesa con RTX 4060/4070 o superiores.
- Procesamiento de documentos largos en local: con hasta 32K de contexto según la model card, permite resumir o analizar documentos extensos sin enviar datos a servicios externos.
- Evaluación de cuantizaciones: el repositorio publica métricas KL y top-1 por variante, lo que lo convierte en una referencia útil para equipos que necesitan elegir el equilibrio entre tamaño y precisión antes de desplegar.
- Integración en pipelines de inferencia con llama.cpp: al ser GGUF compatible con llama.cpp, puede incrustarse en aplicaciones C/C++ o servirse mediante llama-server para consumo por API local.
- Escenarios con requisitos de licencia permisiva: la licencia Apache 2.0 facilita su uso comercial e integración en productos, sujeto a las condiciones de la licencia.
- Experimentación académica reproducible: las métricas de degradación publicadas permiten reproducir y comparar el impacto de la cuantización en un modelo de 7B instruido.

## Benchmarks y rendimiento

La model card solo publica métricas de fidelidad de cuantización frente a los pesos BF16 de referencia, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs Q4_K_M | 4,683 GB | 0,034830 | 91,402 % | 0,027718 | 92,353 % |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 4,7 GB para los pesos Q4_K_M, más overhead de contexto KV; la model card indica que cabe en GPUs de 8 GB o superiores.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM; la model card menciona explícitamente GPUs de 8 GB+ y Macs con Apple Silicon.
- Cabe en GPU de consumo: sí, en modelos con 8 GB o más (por ejemplo, gama RTX 4060/4070 y superiores), según la model card.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server) con la build enlazada en la model card o posterior; el repositorio está etiquetado como endpoints_compatible.
- Contexto: hasta 32K según la model card usando Q4_K_M.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---:|---|---|---|---|
| Xylolabs/Qwen2.5-7B-Instruct-GGUF | 7,62B | hasta 32K (Q4_K_M) | GGUF | Apache 2.0 | Cuantización de Qwen2.5-7B-Instruct con métricas KL/top-1 publicadas |
| Qwen/Qwen2.5-7B-Instruct | 7,62B | no disponible en esta ficha | safetensors (BF16) | Apache 2.0 | Modelo base de referencia; requiere conversión para llama.cpp |
| Otras cuantizaciones GGUF de Qwen2.5-7B-Instruct | 7,62B | no disponible en esta ficha | GGUF | Apache 2.0 | La model card menciona "rivals" comparados en BENCHMARKS.md, sin detallarlos aquí |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en esta ficha; deben consultarse en la model card del modelo base Qwen2.5-7B-Instruct.
- Riesgo de alucinación: inherente a los modelos de lenguaje de 7B; no se aportan evaluaciones específicas en esta ficha.
- Idiomas: los metadatos limitan el soporte a inglés y coreano; el rendimiento en castellano no está documentado en esta ficha.
- Licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de la licencia y las del modelo base.
- Cuantización: la variante Q4_K_M introduce una degradación medible (KL de 0,034830 en WikiText-2); para tareas sensibles a la precisión conviene evaluar variantes de mayor tamaño incluidas en el repositorio.
- Contexto: el límite de 32K se indica para Q4_K_M; no se detalla el comportamiento en otras variantes.
- Compatibilidad: requiere una build de llama.cpp igual o posterior a la enlazada en la model card; versiones antiguas pueden no soportar la plantilla de chat con --jinja.
- Tamaño del repositorio: 68,6 GB, lo que implica descargar múltiples variantes si se clona completo; conviene descargar solo el archivo necesario.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/qwen2.5-7b-instruct-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Build de llama.cpp referenciada: https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-GGUF/blob/main/BENCHMARKS.md
