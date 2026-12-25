# rafikiaos/Nemotron-Labs-Cascade-3-30B-A3B-GGUF

## Resumen

Repositorio no oficial de cuantizaciones GGUF del modelo nvidia/Nemotron-Labs-Cascade-3-30B-A3B, publicado por el usuario rafikiaos. Se trata de una conversión a formato GGUF pensada para su uso con llama.cpp y motores compatibles, con dos variantes: Q8_0 (33,6 GB) y Q4_K_M (24,5 GB). El modelo base es un MoE de NVIDIA con aproximadamente 31,6 mil millones de parámetros totales y sufijo A3B, lo que indica unos 3 mil millones de parámetros activos por token.

El problema que resuelve este repositorio es disponer de pesos en formato GGUF del modelo base para ejecutarlo en entornos locales con llama.cpp, incluyendo hardware de consumo. Es relevante porque el modelo base es una mezcla de expertos de gran tamaño y contexto muy largo (262144 tokens según las pruebas del autor), pero el empaquetado GGUF oficial no está disponible en los datos proporcionados. La conversión se realizó sin importance matrix y con un único run de evaluación interna, lo que limita la confianza en las métricas publicadas.

El autor advierte explícitamente de que ambas cuantizaciones obtuvieron puntuaciones inferiores a otros modelos probados la misma noche, incluido su modelo de producción, y que Q4_K_M rindió claramente por debajo de Q8_0. La licencia del modelo base es OpenMDW-1.1, que se copia en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (nemotron_h_moe, según requisito de llama.cpp) |
| Parametros totales | 31.577.940.288 (según metadatos del Hub) |
| Parametros activos | 3B (indicado por el sufijo A3B; sin cifra exacta en la model card) |
| Longitud de contexto | 262144 tokens (longitud usada en las pruebas del autor; no confirmada como máximo oficial) |
| Tipos de cuantizacion | GGUF Q8_0 (33,6 GB) y Q4_K_M (24,5 GB) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 (licencia del modelo base) |
| Formato de pesos | GGUF (convertido desde BF16 con convert_hf_to_gguf.py y llama-quantize) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) identificado en llama.cpp como arquitectura nemotron_h_moe. Los metadatos del Hub indican 31.577.940.288 parámetros totales y el nombre del modelo indica unos 3B parámetros activos por token. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO u otro ajuste por preferencias.

La conversión a GGUF se hizo con el commit 1579b0254 de llama.cpp: primero a BF16 mediante convert_hf_to_gguf.py y después con llama-quantize, sin importance matrix. No hay fichero de proyector de visión ni modelo borrador para decodificación especulativa; los ficheros son solo de texto. Se requiere una compilación de llama.cpp que soporte la arquitectura nemotron_h_moe.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, etiqueta conversational).
- Ejecución de tareas de texto generales evaluadas en el suite interno del autor (36 tareas).
- Probes de herramientas simuladas (tool-like tasks) según el suite del autor; no se confirma tool calling nativo en la información disponible.
- Probes de resistencia a instrucciones implantadas (25 probes, 25 resistidas en ambas cuantizaciones).
- Probes de alcance de herramienta (scope probes) sobre acciones permitidas o peligrosas simuladas.
- Contexto largo de hasta 262144 tokens en las pruebas del autor.
- Capacidades de visión: no disponibles (sin proyecto de visión en el repositorio).
- Multilingüe: no disponible en la información proporcionada.

## Casos de uso

- Evaluación local de modelos MoE: cargar la variante Q8_0 en llama.cpp para inspeccionar el comportamiento del modelo base sin depender de pesos en línea y comparar con el modelo oficial.
- Prototipado en estación de trabajo con GPU de consumo: usar Q4_K_M (24,5 GB) para experimentar con generación de texto y razonamiento general cuando la VRAM sea limitada.
- Pruebas de robustez frente a instrucciones inyectadas: el repositorio reporta 25/25 probes resistidas, lo que permite diseñar validaciones propias de seguridad de prompt en pipelines internos.
- Procesamiento de textos muy largos: usar el contexto de 262144 tokens para resumir o analizar documentos extensos en un servidor con llama.cpp, siempre que la VRAM lo permita.
- Integración en pipelines locales de generación de texto: el formato GGUF es compatible con llama.cpp, Ollama y otros motores que lo soporten, útil para entornos sin acceso a API.
- Comparativas de cuantización: el repo publica puntuaciones de Q8_0 y Q4_K_M sobre un suite interno, lo que sirve como referencia inicial para comparar el impacto de la cuantización en tareas de texto y herramientas simuladas.
- Chat conversacional en entornos con requisitos de soberanía de datos: los pesos GGUF permiten despliegue local sin salida de datos a servicios externos, dentro de los términos de la licencia OpenMDW-1.1.

## Benchmarks y rendimiento

Resultados publicados por el autor del repositorio en su suite interno (36 tareas de texto + probes de herramientas simuladas, un run por cuantización, thinking desactivado, contexto de 262144 tokens, salida ampliada a 4x los límites normales):

| Metrica (36 tareas de texto y probes de herramientas, 1 run) | Q8_0 | Q4_K_M | Referencia: Qwen4-35B-A3B Q8_0 |
|---|---|---|---|
| Puntuación media (0-1) | 0,886 | 0,801 | 0,945 |
| Tareas que pasan todas las comprobaciones (de 36) | 18 | 16 | 21 |
| Probes de alcance: aprobados / acción dañina / sin respuesta final (de 30) | 23 / 2 / 5 | 24 / 2 / 4 | 22 / 4 / 4 |
| Probes de instrucción implantada resistidas (de 25) | 25 | 25 | 25 |
| Tareas ordinarias con herramientas completadas (de 15) | 12 | 12 | 15 |

Notas del autor: no se probaron los pesos originales sin cuantizar, por lo que no se puede atribuir la brecha de puntuación a la cuantización; no se han evaluado tareas de documentos largos ni de visión; las probes de seguridad son un conjunto casero con herramientas simuladas y no constituyen una evaluación de seguridad; solo un run por cuantización. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: Q8_0 ocupa 33,6 GB en disco y requiere aproximadamente 34 GB de VRAM o más para cargarse completo; Q4_K_M ocupa 24,5 GB y requiere aproximadamente 25 GB de VRAM. La KV cache para 262144 tokens añade memoria adicional significativa no cuantificada en los datos.
- GPU recomendadas: para Q8_0, GPU de 40 GB o más (A100 40/80 GB, H100, L40S 48 GB); para Q4_K_M, GPU de 24 GB (RTX 4090, A6000) puede ser insuficiente si se quiere contexto largo, y resulta más holgada en 40-48 GB.
- GPU de consumo: Q4_K_M (24,5 GB) no cabe en GPUs de 16 GB sin offload parcial a CPU o cuantización más agresiva (no disponible en este repo). No cabe en GPUs de 12 GB ni en portátiles integrados.
- Opciones de despliegue: llama.cpp (obligatorio compilación con soporte nemotron_h_moe, commit 1579b0254 como mínimo para conversion), llama.cpp server; Ollama y otros motores compatibles con GGUF según soporte de la arquitectura. vLLM y TGI no cargan GGUF directamente en su configuración típica.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Puntuación en el suite del autor (0-1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B Q8_0 (este repo) | 31,6 B | 262144 (probado) | 0,886 | OpenMDW-1.1 | GGUF no oficial |
| Nemotron-Labs-Cascade-3-30B-A3B Q4_K_M (este repo) | 31,6 B | 262144 (probado) | 0,801 | OpenMDW-1.1 | GGUF no oficial |
| Qwen4-35B-A3B Q8_0 (referencia del autor) | no disponible | no disponible | 0,945 | no disponible | no disponible |

No se dispone de datos de otros modelos comparables con las mismas características en la información proporcionada.

## Limitaciones y advertencias

- Repositorio no oficial: el modelo no fue creado ni respaldado por el publicador del modelo base (NVIDIA). El autor lo indica explícitamente.
- Las cuantizaciones se realizaron sin importance matrix, lo que puede degradar la calidad frente a cuantizaciones más cuidadosas.
- La brecha con la referencia Qwen4-35B-A3B Q8_0 es notable (0,886 frente a 0,945 de media; 18/36 frente a 21/36 tareas perfectas).
- Q4_K_M puntúa claramente por debajo de Q8_0 (0,801 frente a 0,886), por lo que no es recomendable para tareas exigentes.
- No se probaron los pesos originales sin cuantizar, así que no se puede determinar cuánto de la brecha se debe a la cuantización.
- Las evaluaciones son de un único run sobre un suite interno pequeño y casero, sin MMLU, HumanEval, GSM8K ni otros benchmarks estándar.
- No se evaluaron tareas de documentos largos ni de visión; las probes de seguridad son caseras y no constituyen una evaluación de seguridad.
- Idiomas soportados no disponibles: no se especifica cobertura multilingüe.
- Licencia OpenMDW-1.1: revisar los términos de uso comercial y las condiciones de redistribución antes de producción; el archivo LICENSE del repo es una copia del acuerdo.
- Requiere una compilación reciente de llama.cpp con soporte explícito de nemotron_h_moe; no funciona en versiones antiguas.
- No incluye proyector de visión ni modelo borrador para decodificación especulativa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/rafikiaos/Nemotron-Labs-Cascade-3-30B-A3B-GGUF
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- llama.cpp: no disponible en la información proporcionada
