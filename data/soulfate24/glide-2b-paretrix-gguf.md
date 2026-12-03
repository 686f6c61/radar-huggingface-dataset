# Soulfate24/GLiDE-2B-Paretrix-GGUF

## Resumen

GLiDE-2B-Paretrix-GGUF es una familia de cuantizaciones GGUF del modelo base fastino/GLiDE-2B, publicada por el usuario Soulfate24 dentro de su suite experimental Paretrix. El modelo original es un modelo de decisión y clasificación zero-shot de 2.390.384.448 parámetros (unos 2,39 mil millones), construido sobre Qwen3.5-2B (Apache-2.0) y distribuido bajo la licencia Fastino Community. Esta variante no añade capacidades nuevas: su propósito es ofrecer múltiples niveles de compresión que preserven fielmente el comportamiento del BF16 de referencia en tareas de decisión tipada.

El interés técnico reside en el método de cuantización. Paretrix es una suite empírica y activation-aware que planifica cada nivel mediante un knapsack exacto sobre mediciones por clase de tensor, en lugar de aplicar una única familia de bitwidth a toda la red. El repositorio documenta 13 niveles (desde Q8_0 hasta Femto-21pc) evaluados con un benchmark propio, JevBench, de 231 decisiones tipadas derivadas de cuatro flujos de agentes.

La relevancia práctica es doble: por un lado, demuestra que es posible reducir el modelo hasta 3,2 veces (de 4.571 MiB a 1.410 MiB) manteniendo más del 97 % de respuestas idénticas al BF16; por otro, ofrece alternativas que caben holgadamente en GPUs de consumo. El contexto declarado es de 262.144 tokens y la latencia medida en una RTX 4060 de 8 GB ronda los 56-68 ms por petición.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.5-2B, con atención bidireccional completa y lectura de decisiones vía `decision_config.json` (códigos leídos tras «Answer: (») |
| Parametros totales | 2.390.384.448 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q8_0, Fidelity-48pc, Precision-42pc, Q6_K-imx, Q5_K_M-imx, Quality-36pc, Compact-33pc, Mini-30pc, IQ4_XS-imx, Nano-27pc, IQ3_M-imx, Pico-24pc, Femto-21pc |
| Idiomas soportados | no disponible |
| Licencia | fastino-community (Fastino Community License, con componentes Apache-2.0 de Qwen3.5) |
| Formato de pesos | GGUF (repo de 12,8 GB con todos los niveles); el base en transformers/safetensors |
| Tamano del repo | 12,8 GB |
| Pipeline | zero-shot-classification |
| Libreria | transformers, llama.cpp |
| Fecha de publicacion | 2026-11-29 |

## Arquitectura y entrenamiento

El modelo base GLiDE-2B se apoya en Qwen3.5-2B, un transformer denso de 2,39 mil millones de parámetros con atención bidireccional completa en el régimen de lectura de decisiones. La innovación específica del modelo es su formato de salida tipada: las decisiones se emiten como códigos leídos tras el prefijo «Answer: (», lo que permite extraer distribuciones de opciones y calibrar la confianza. El archivo `decision_config.json` del modelo original define esta convención.

Sobre el entrenamiento del base no se proporciona información en la documentación disponible (número de tokens, composición del dataset, uso de RLHF o DPO). Lo que sí está documentado es el proceso de cuantización: Paretrix parte de cuatro bases (Q8_0, Q6_K-imx, IQ4_XS-imx y Q4_K-pure), mueve cada clase de tensor individualmente a cada tipo y mide la divergencia frente a los logits del BF16. Con esas mediciones, un knapsack exacto planifica cada nivel y un duelo en el régimen de veredicto (contexto 4.096 × 8) decide si el plan sustituye al campeón. El resultado son 25 dominaciones estrictas de Pareto declaradas y una herencia de mediciones entre modelos de la misma familia.

## Capacidades

- Clasificación zero-shot y decisión tipada: el modelo está diseñado para emitir decisiones entre opciones predefinidas con distribución calibrada.
- Calibración de confianza: el formato de salida permite calcular KL entre distribuciones de opciones, Brier score y AUROC.
- Razonamiento de un solo paso con lectura «quick-think»: el readout de decisión se realiza tras el prefijo «Answer: (».
- Soporte conversacional según los tags del repositorio (etiqueta `conversational`).
- Integración con llama.cpp y endpoints compatibles (`endpoints_compatible`).
- No se documentan capacidades de generación libre extensa, código, matemáticas, visión, audio, tool calling ni agentes multi-paso.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Clasificación de tickets de soporte: el modelo puede asignar categorías tipadas a incidencias entrantes con una distribución de probabilidad explícita, lo que permite enrutar automáticamente y derivar a revisión humana los casos con baja confianza.
- Enrutamiento en flujos de agentes: los cuatro flujos de agentes usados en JevBench sugieren su uso para decidir la siguiente acción de un pipeline (herramienta, rama o respuesta) en milisegundos por paso, con latencia p50 de 56-68 ms en una RTX 4060.
- Moderación de contenido con umbral calibrado: gracias a las métricas de calibración (Brier, AUROC), puede integrarse en un sistema de moderación que ajuste el umbral de decisión según el coste de falsos positivos y negativos.
- Despliegue en el borde o en portátiles: los niveles Mini-30pc (1.410 MiB) y Femto-21pc (1.020 MiB) permiten ejecutar el modelo en GPUs de consumo modestas o incluso en CPU con llama.cpp, manteniendo más del 95 % de coincidencia con el BF16.
- Evaluación de calidad de cuantizaciones: el repositorio sirve como referencia reproducible para comparar técnicas de cuantización sobre un modelo de decisión, con métricas de fidelidad y latencia por nivel.
- Servicio de clasificación de alto rendimiento: con Q8_0 (2.434 MiB) o Quality-36pc (1.672 MiB) se puede servir un endpoint de clasificación zero-shot con contexto largo (262.144 tokens) sin necesidad de GPUs de datacenter.
- Selección de variantes según presupuesto de VRAM: un equipo con 4 GB puede usar Quality-36pc; con 2 GB, Mini-30pc; con 1,5 GB, Nano-27pc, manteniendo en todos los casos más del 95 % de respuestas idénticas al BF16 en el conjunto de decisiones tipadas.

## Benchmarks y rendimiento

Resultados de JevBench (231 decisiones tipadas, primeras 1.000 preguntas de cuatro flujos de agentes). La columna «same» indica el porcentaje de respuestas idénticas al BF16; «decisive» el mínimo de respuestas decisivas conservadas; «opt KL» la máxima KL media entre distribuciones de opciones; «p50» la latencia mediana en RTX 4060 8 GB.

| Modelo | MiB | JevBench acc | same | typed acc | same | decisive | opt KL | p50 ms |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 (referencia) | 4571 | 85,3 | ref | 68,4 | ref | — | — | 68 |
| Q8_0 (stock) | 2434 | 84,8 | 99,6 | 68,1 | 99,4 | 100,0 | 0,0002 | 60 |
| Fidelity-48pc | 2199 | 85,3 | 99,6 | 68,2 | 99,5 | 100,0 | 0,0002 | 58 |
| Precision-42pc | 1931 | 84,8 | 99,6 | 68,6 | 98,7 | 100,0 | 0,0007 | 61 |
| Q6_K-imx (stock) | 1882 | 85,3 | 98,7 | 68,5 | 98,5 | 100,0 | 0,0009 | 63 |
| Q5_K_M-imx (stock) | 1684 | 84,8 | 98,3 | 68,5 | 97,7 | 100,0 | 0,0019 | 62 |
| Quality-36pc | 1672 | 84,8 | 99,6 | 68,4 | 98,3 | 100,0 | 0,0012 | 62 |
| Compact-33pc | 1541 | 84,4 | 99,1 | 68,5 | 98,0 | 100,0 | 0,0015 | 62 |
| Mini-30pc | 1410 | 84,8 | 97,8 | 68,0 | 98,5 | 100,0 | 0,0019 | 58 |
| IQ4_XS-imx (stock) | 1410 | 84,8 | 97,8 | 68,7 | 94,3 | 99,3 | 0,0103 | 56 |
| Nano-27pc | 1280 | 84,4 | 98,3 | 67,5 | 95,1 | 99,5 | 0,0064 | 59 |
| IQ3_M-imx (stock) | 1228 | 84,8 | 94,4 | 68,2 | 90,1 | 95,5 | 0,0326 | 62 |
| Pico-24pc | 1151 | 85,3 | 97,4 | 68,5 | 94,6 | 99,5 | 0,0079 | 59 |
| Femto-21pc | 1020 | 85,3 | 95,7 | 67,5 | 89,2 | 95,7 | 0,0275 | 57 |

Criterios de estrellas: ⭐⭐ authentic exige 98,5 % de respuestas idénticas y 99,5 % de decisivas en cada pasada, KL media ≤ 0,003 (p95 ≤ 0,015), KLD de desarrollo ≤ 0,015 y Brier/AUROC dentro de 0,005. ⭐ robust exige 97 % de respuestas y 99 % de decisivas, precisión dentro de 1,5 puntos, Brier dentro de 0,015, AUROC dentro de 0,015 y KL p95 ≤ 0,045.

## Requisitos de hardware

- VRAM estimada: entre 1.020 MiB (Femto-21pc) y 2.434 MiB (Q8_0) para los pesos; el BF16 de referencia ocupa 4.571 MiB. Añadir margen para el contexto (hasta 262.144 tokens) y el estado de la KV cache.
- GPU recomendadas: RTX 4060 8 GB es la referencia medida por el autor (p50 de 56-68 ms). Cualquier GPU con 4 GB o más puede ejecutar los niveles medios; A100/H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, todos los niveles. Quality-36pc (1.672 MiB) y Mini-30pc (1.410 MiB) son los recomendados por el autor por su relación fidelidad/tamaño.
- Opciones de despliegue: llama.cpp (build 12420 citado en la suite), gguf-py, endpoints compatibles con la API de Hugging Face; transformers para el base en safetensors.
- Latencia y throughput: p50 de 56-68 ms por petición JevBench (una pregunta, dos slots) en RTX 4060 8 GB. No se documenta throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | JevBench acc | same vs BF16 | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| GLiDE-2B-Paretrix Quality-36pc | 2,39 B | 262.144 | 84,8 | 99,6 | fastino-community | GGUF, 1.672 MiB |
| GLiDE-2B-Paretrix Mini-30pc | 2,39 B | 262.144 | 84,8 | 97,8 | fastino-community | GGUF, 1.410 MiB |
| GLiDE-2B-Paretrix Femto-21pc | 2,39 B | 262.144 | 85,3 | 95,7 | fastino-community | GGUF, 1.020 MiB |
| GLiDE-2B BF16 (referencia) | 2,39 B | 262.144 | 85,3 | ref | fastino-community | safetensors, 4.571 MiB |

No se dispone de datos de benchmarks frente a modelos de decisión de otros fabricantes (por ejemplo, clasificadores zero-shot dedicados), por lo que la comparativa se limita a los niveles del propio repositorio.

## Limitaciones y advertencias

- El modelo es una cuantización, no un modelo nuevo: hereda los sesgos y limitaciones del base fastino/GLiDE-2B, sobre el que no se documentan detalles de entrenamiento ni evaluación de sesgos.
- Riesgo de alucinación en la distribución de opciones: aunque el formato tipado reduce la generación libre, la calibración puede degradarse fuera del dominio de JevBench.
- Los benchmarks proceden de un conjunto propio del autor (231 decisiones tipadas, 1.000 preguntas de cuatro flujos de agentes); no hay validación independiente.
- La licencia Fastino Community impone la atribución «Built with Fastino GLiDE» y un acuerdo comercial separado por encima de un umbral de ingresos; el uso comercial requiere revisar `LICENSE` y `NOTICE`.
- El repositorio incluye la licencia Apache-2.0 de Qwen3.5-2B como componente; la combinación de licencias debe verificarse antes de redistribuir.
- Idiomas soportados no documentados: no se garantiza un rendimiento multilingüe.
- El contexto declarado de 262.144 tokens no está validado en los benchmarks, que usan un régimen de 4.096 × 8; el rendimiento con contextos muy largos puede diferir.
- La latencia medida corresponde a una RTX 4060 8 GB con llama.cpp build 12420; otros backends o hardware pueden variar.
- El repositorio tiene 2.025 descargas y 1 like en el momento de la consulta: es un proyecto de autor individual, sin mantenimiento corporativo garantizado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Soulfate24/GLiDE-2B-Paretrix-GGUF
- Modelo base: https://huggingface.co/fastino/GLiDE-2B
- Suite de cuantización Paretrix: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia Fastino Community: https://huggingface.co/fastino/GLiDE-2B (archivo LICENSE del repo base)
- Licencia Qwen3.5-2B (Apache-2.0): incluida en `licenses/Qwen3.5-2B-LICENSE` del repositorio
