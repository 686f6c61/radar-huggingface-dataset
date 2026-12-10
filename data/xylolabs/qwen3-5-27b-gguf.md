# Xylolabs/Qwen3.5-27B-GGUF

## Resumen

Qwen3.5-27B-GGUF es la colección de cuantizaciones GGUF publicada por Xylolabs a partir del modelo base Qwen/Qwen3.5-27B (commit `81a287ca`), desarrollado por el equipo Qwen de Alibaba. El repositorio ofrece una escalera de cuantizaciones calibradas con imatrix que va desde Q2_K (10,86 GB) hasta Q8_0 (29,05 GB), además de dos proyectores multimodales (mmproj) en BF16 y Q8_0 que habilitan entrada de imagen y vídeo a través de `llama-mtmd-cli`. El modelo cuenta con 27.320.697.856 parámetros totales según los pesos safetensors del modelo original.

El interés de esta publicación es práctico: permite ejecutar un modelo de 27B en GPUs de consumo con pérdida de calidad medida y documentada. La model card incluye una evaluación de divergencia KL y acuerdo top-1 frente a la referencia BF16 sobre WikiText-2 y prosa reservada, lo que permite elegir el nivel de cuantización con criterio cuantitativo en lugar de por intuición. La licencia Apache 2.0 del modelo base se mantiene en la cuantización.

La relevancia actual reside en que combina tres factores poco frecuentes en un mismo paquete: tamaño medio-grande (27B), soporte multimodal mediante mmproj y un conjunto de cuantizaciones con calibración imatrix verificada. Esto lo sitúa como candidato para despliegues locales en estaciones de trabajo con 24-32 GB de VRAM y para prototipos de agentes con visión que no pueden depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5-27B; la model card de la cuantización no detalla la arquitectura interna) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible |
| Longitud de contexto | 32K segun la tabla de hardware de la model card |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0; mmproj en BF16 y Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La model card de esta cuantización no describe la arquitectura del modelo base ni los datos de entrenamiento; se limita a indicar que se trata de cuantizaciones GGUF calibradas con imatrix del checkpoint `Qwen/Qwen3.5-27B` (commit `81a287ca`) para su uso con `llama.cpp`. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Cualquier afirmación sobre la arquitectura interna (transformer denso, MoE, híbrido) requeriría consultar la model card del modelo base, que no forma parte de la información proporcionada.

La innovación técnica documentada en este repositorio es el proceso de cuantización: calibración con imatrix y evaluación de la degradación mediante divergencia KL y acuerdo top-1 contra una referencia BF16 completa en GPU. La actualización del 9 de diciembre de 2026 re-evaluó todos los niveles con referencias BF16 exactas (KL propio de 0,000000), confirmando una escalera estrictamente monótona. Los proyectores mmproj separados permiten añadir capacidad multimodal sin recuantizar el modelo de lenguaje.

## Capacidades

- Generación de texto conversacional en formato GGUF para `llama.cpp` y ecosistemas compatibles.
- Entrada multimodal (imagen y vídeo) mediante los proyectores `mmproj-Qwen3.5-27B-BF16.gguf` o `mmproj-Qwen3.5-27B-Q8_0.gguf` con `llama-mtmd-cli`.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del repositorio).
- Etiquetas think del modelo base: no confirmadas explícitamente en esta model card.
- Tool calling y function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la información disponible.
- Capacidades multilingües: no documentadas; el campo de idiomas figura como no disponible.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Despliegue local en estación de trabajo con RTX 4090 o 3090: cargar `Q4_K_M` (16,81 GB) con 32K de contexto según la tabla del autor, dejando margen de VRAM para el contexto KV y el proyector multimodal.
- Asistente multimodal offline: usar `llama-mtmd-cli` con `mmproj-Qwen3.5-27B-Q8_0.gguf` (0,629 GB) para describir imágenes, extraer texto de capturas o responder preguntas sobre documentos escaneados sin salida a Internet.
- Prototipado de agentes con visión en Mac Studio: el autor indica que `Q8_0` (29,05 GB) cabe en un Mac Studio M5 Max de 128 GB con 32K de contexto, lo que permite ejecutar la versión de mayor fidelidad en hardware Apple Silicon.
- Evaluación de calidad frente a coste: la tabla de KL y top-1 permite seleccionar el nivel de cuantización según el presupuesto de memoria; por ejemplo, `IQ4_XS` (15,31 GB) alcanza 94,79% de top-1 en WikiText-2 frente al 95,31% de `Q4_K_M`, con 1,5 GB menos.
- Servicio de generación de texto en servidor con H100: `Q8_0` (29,05 GB) ocupa una fracción de los 80 GB y deja espacio para lotes grandes y contexto extendido.
- Integración en pipelines de CI para pruebas de regresión de prompts: la naturaleza determinista del GGUF y la disponibilidad de múltiples niveles permiten fijar una cuantización concreta y comparar salidas entre versiones.
- Distribución de un asistente de escritorio: `Q2_K` (10,86 GB) reduce el requisito de VRAM por debajo de 12 GB, a costa de un top-1 de 85,60% en WikiText-2, adecuado para tareas de baja exigencia.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). Sí incluye métricas de fidelidad de la cuantización frente a la referencia BF16:

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out |
|---|---:|---:|---:|---:|---:|
| Q2_K | 10,86 GB | 0,121507 | 85,60% | 0,167804 | 83,68% |
| Q3_K_M | 13,50 GB | 0,045981 | 90,92% | 0,055551 | 91,36% |
| IQ4_XS | 15,31 GB | 0,018787 | 94,79% | 0,018536 | 94,35% |
| Q4_K_S | 15,83 GB | 0,017846 | 94,71% | 0,016620 | 95,23% |
| Q4_K_M | 16,81 GB | 0,015911 | 95,31% | 0,013811 | 95,47% |
| Q5_K_M | 19,54 GB | 0,007358 | 97,25% | 0,004141 | 97,19% |
| Q6_K | 22,43 GB | 0,006059 | 97,96% | 0,001944 | 98,06% |
| Q8_0 | 29,05 GB | 0,003278 | 98,80% | 0,000659 | 98,72% |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 10,86 GB (Q2_K) y 29,05 GB (Q8_0) solo para pesos; hay que sumar el contexto KV y, si se usa visión, 0,629-0,931 GB del mmproj.
- GPU recomendadas según el autor: RTX 4090/3090 (24 GB) con `Q4_K_M` y 32K de contexto; RTX 5090 (32 GB) con `Q6_K`; RTX 6000 Ada (48 GB), H100 (80 GB) y RTX PRO 6000 (96 GB) con `Q8_0`.
- Cabe en GPU de consumo: sí, desde `Q2_K` en GPUs de 12 GB hasta `Q4_K_M` en 24 GB; `Q8_0` requiere 32 GB o más.
- Apple Silicon: Mac Studio M5 Max de 128 GB ejecuta `Q8_0` con 32K de contexto según el autor.
- Opciones de despliegue: `llama.cpp` (`llama-cli`, `llama-mtmd-cli` para multimodal), y por extensión cualquier frontend compatible con GGUF; el tag `endpoints_compatible` sugiere uso en servicios de endpoints, aunque no se detalla cuáles.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de tarea para comparar rendimiento con alternativas. La comparación se limita a características del paquete de cuantización:

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-27B-GGUF | 27,3B | 32K | GGUF (Q2_K-Q8_0 + mmproj) | Apache 2.0 | Calibración imatrix con KL verificado |
| Qwen/Qwen3.5-27B (base) | 27,3B | no disponible | safetensors | Apache 2.0 | Modelo original sin cuantizar |
| Alternativas GGUF de otros cuantizadores para el mismo base | 27,3B | 32K (heredado) | GGUF | Apache 2.0 | No se dispone de datos de calidad comparables en la información proporcionada |

## Limitaciones y advertencias

- La cuantización introduce degradación medible: Q2_K baja al 85,60% de top-1 en WikiText-2, lo que puede afectar tareas sensibles a la fidelidad del token.
- Las métricas KL y top-1 se calculan sobre WikiText-2 y prosa reservada; no garantizan el mismo comportamiento en código, matemáticas o razonamiento multi-paso.
- La model card no documenta sesgos, riesgos de alucinación ni limitaciones idiomáticas del modelo base; deben consultarse en la ficha de Qwen/Qwen3.5-27B.
- No se confirma soporte de tool calling ni de agentes; no asumir su disponibilidad sin verificar en el modelo base.
- El contexto de 32K indicado en la tabla de hardware puede requerir ajustes de configuración KV en `llama.cpp`; no se especifica si es el máximo del modelo o solo el valor probado.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar los términos del modelo base por si hubiera condiciones adicionales no reflejadas en esta cuantización.
- El repositorio ocupa 144,9 GB; descargar solo el archivo GGUF necesario, no el repo completo.
- La fecha de creación (2026-12-04) y la actualización (2026-12-09) son recientes; el ecosistema de herramientas puede requerir versiones actualizadas de `llama.cpp` para los proyectores mmproj.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-27B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Repositorio de herramientas del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- `llama.cpp`: no se proporciona enlace en la información disponible.
