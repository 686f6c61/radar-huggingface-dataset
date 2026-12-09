# Soulfate24/GLiDE-2B-Paretrix-GGUF

## Resumen

GLiDE-2B-Paretrix-GGUF es un conjunto de cuantizaciones GGUF del modelo fastino/GLiDE-2B, un modelo de decisión tipada (typed decisions) construido sobre Qwen3.5-2B. Lo publica el usuario Soulfate24 bajo el paraguas de su Paretrix Quantization Suite, una metodología de cuantización empírica y activation-aware pensada para modelos de decisión y módulos de decodificación especulativa. El modelo base lo desarrolla Fastino y no es un generador de texto generalista: su tarea es clasificar y emitir decisiones tipadas con calibración, con una ventana de contexto declarada de 262.144 tokens.

El interés de este repo no está en el modelo en sí, sino en el método de compresión. Frente a la cuantización uniforme clásica (un mismo tipo para toda la red), Paretrix mueve cada clase de tensor por separado, mide el efecto sobre los logits de referencia en BF16 y planifica cada escalón con un problema de mochila exacto. El resultado son variantes híbridas con nombres como Quality-36pc o Mini-30pc que, según la model card, conservan entre el 97 % y el 99,6 % de las respuestas idénticas al BF16 con tamaños de 1,0 a 2,2 GiB.

El modelo pesa 2.390.384.448 parámetros (2,39 mil millones) y el repo ocupa 12,8 GB, lo que refleja que incluye múltiples escalones de cuantización. La licencia es la Fastino Community License, con condiciones comerciales propias que conviene revisar antes de usarlo en producción. La relevancia actual es doble: por un lado, demuestra una técnica de cuantización que reduce el modelo a menos de la mitad de su tamaño en BF16 sin degradar la calibración; por otro, sirve como referencia práctica para quien necesite desplegar modelos de decisión en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-2B), con atención bidireccional completa según `decision_config.json` |
| Parametros totales | 2.390.384.448 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (declarada en la model card) |
| Tipos de cuantizacion | BF16 de referencia y escalones híbridos Paretrix: Fidelity-48pc, Precision-42pc, Quality-36pc, Compact-33pc, Mini-30pc, Nano-27pc, Pico-24pc, Femto-21pc; además de tipos stock Q8_0, Q6_K-imx, Q5_K_M-imx, IQ4_XS-imx, IQ3_M-imx |
| Idiomas soportados | No disponible |
| Licencia | Fastino Community License (license_name: fastino-community) |
| Formato de pesos | GGUF (compatible con llama.cpp y gguf-py); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base GLiDE-2B se construye sobre Qwen3.5-2B (licencia Apache-2.0) y se especializa en decisiones tipadas: en lugar de generar texto libre, emite códigos de decisión que se leen tras el marcador «Answer: (» según el fichero `decision_config.json` del autor. La model card indica que la lectura se hace con atención bidireccional completa, lo que sugiere un uso de tipo clasificador/encoder más que de generación autorregresiva pura. El pipeline declarado en Hugging Face es zero-shot-classification, coherente con esa función.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base; esos datos no aparecen en la información proporcionada. La innovación técnica destacable de este repo es el método Paretrix: alrededor de cuatro bases (Q8_0, Q6_K-imx, IQ4_XS-imx y Q4_K-pure), cada clase de tensor se mueve de forma aislada a cada tipo y se mide contra los logits BF16; después, una mochila exacta planifica cada escalón y un duelo en el régimen de veredicto decide si el plan sustituye al campeón. La suite aplica además una herencia entre modelos de la misma familia, de modo que lo medido en un modelo informa al siguiente.

## Capacidades

- Clasificación zero-shot y emisión de decisiones tipadas (typed decisions) con distribución de opciones calibrada.
- Calibración explícita: la model card reporta métricas de Brier, AUROC y KL entre distribuciones de opciones, lo que indica que el modelo está pensado para producir probabilidades fiables, no solo etiquetas.
- Modo de decisión con lectura de códigos tras el marcador «Answer: (» y atención bidireccional completa.
- Soporte de contexto largo: 262.144 tokens declarados, adecuado para flujos de agente con historial extenso.
- Integración con llama.cpp y gguf-py para inferencia local.
- Capacidad de clasificación zero-shot mediante el pipeline de transformers.
- No se documentan capacidades de generación de texto libre, código, matemáticas, visión, audio, tool calling ni agentes multi-paso; la información disponible no las respalda.

## Casos de uso

- Clasificación de tickets de soporte: el modelo puede asignar categorías y prioridades tipadas a cada incidencia, aprovechando su calibración para umbralizar la confianza y derivar los casos dudosos a un humano.
- Enrutado de decisiones en flujos de agente: con 262.144 tokens de contexto puede leer un historial largo de conversación o trazas de herramientas y emitir la siguiente acción tipada, integrándose en un orquestador que consuma los códigos de decisión.
- Moderación y triaje de contenido: la salida calibrada permite fijar umbrales de Brier y AUROC conocidos para decidir cuándo escalar una revisión manual.
- Despliegue en hardware de consumo: los escalones Mini-30pc (1.410 MiB) y Quality-36pc (1.672 MiB) caben en GPU de 8 GB como la RTX 4060 citada en la model card, con latencias p50 de 58-62 ms por petición de JevBench.
- Evaluación de pipelines de cuantización: sirve como banco de pruebas para comparar escalones híbridos frente a tipos stock (Q8_0, IQ4_XS-imx) en términos de respuestas idénticas, KL y precisión.
- Sistemas de decisión con requisitos de reproducibilidad: al conservar el 98-99 % de las respuestas idénticas al BF16, permite sustituir el modelo de referencia por una variante de 1,4-2,2 GiB en entornos con memoria limitada sin recalibrar los umbrales.
- Investigación sobre decodificación y calibración: la suite Paretrix se declara aplicable también a módulos de decodificación especulativa, lo que abre su uso en estudios de compresión de estos componentes.

## Benchmarks y rendimiento

La model card proporciona resultados sobre JevBench (231 decisiones tipadas) y sobre las primeras 1.000 preguntas de cuatro flujos de agente. La tabla siguiente reproduce los datos publicados; «same» es la proporción de respuestas idénticas al BF16 y «p50» la latencia mediana en una RTX 4060 de 8 GB.

| Modelo | MiB | JevBench acc | typed acc | decisive | opt KL | p50 ms |
|---|---:|---:|---:|---:|---:|---:|
| BF16 (referencia) | 4571 | 85,3 | 68,4 | — | — | 68 |
| Q8_0 (stock) | 2434 | 84,8 | 68,1 | 100,0 | 0,0002 | 60 |
| Fidelity-48pc | 2199 | 85,3 | 68,2 | 100,0 | 0,0002 | 58 |
| Precision-42pc | 1931 | 84,8 | 68,6 | 100,0 | 0,0007 | 61 |
| Q6_K-imx (stock) | 1882 | 85,3 | 68,5 | 100,0 | 0,0009 | 63 |
| Q5_K_M-imx (stock) | 1684 | 84,8 | 68,5 | 100,0 | 0,0019 | 62 |
| Quality-36pc | 1672 | 84,8 | 68,4 | 100,0 | 0,0012 | 62 |
| Compact-33pc | 1541 | 84,4 | 68,5 | 100,0 | 0,0015 | 62 |
| Mini-30pc | 1410 | 84,8 | 68,0 | 100,0 | 0,0019 | 58 |
| IQ4_XS-imx (stock) | 1410 | 84,8 | 68,7 | 99,3 | 0,0103 | 56 |
| Nano-27pc | 1280 | 84,4 | 67,5 | 99,5 | 0,0064 | 59 |
| IQ3_M-imx (stock) | 1228 | 84,8 | 68,2 | 95,5 | 0,0326 | 62 |
| Pico-24pc | 1151 | 85,3 | 68,5 | 99,5 | 0,0079 | 59 |
| Femto-21pc | 1020 | 85,3 | 67,5 | 95,7 | 0,0275 | 57 |

La model card define dos niveles de fidelidad: «authentic» (dos estrellas) exige conservar el 98,5 % de las respuestas del BF16 y el 99,5 % de las decisivas, con KL medio de opciones ≤ 0,003 y KLD de desarrollo ≤ 0,015; «robust» (una estrella) exige el 97 % de las respuestas, precisión dentro de 1,5 puntos y Brier dentro de 0,015. Quality-36pc obtiene dos estrellas y Mini-30pc una. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: entre 1,0 GiB (Femto-21pc) y 2,2 GiB (Fidelity-48pc) para los pesos cuantizados; el BF16 de referencia ocupa 4.571 MiB.
- GPU de consumo: los escalones Mini-30pc (1.410 MiB) y Quality-36pc (1.672 MiB) se han medido en una RTX 4060 de 8 GB, con latencias p50 de 58-62 ms por petición.
- GPU de datacenter: el modelo es pequeño y cabe holgadamente en A100, H100 o L40S; no se han publicado cifras de throughput para estas GPU.
- Despliegue: llama.cpp (build 12420 citado en la suite) y gguf-py; el repo se declara compatible con endpoints y con transformers como librería.
- Contexto largo: aunque la ventana declarada es de 262.144 tokens, los benchmarks se han ejecutado en un régimen de veredicto de 4.096 × 2; no hay datos publicados sobre el coste de memoria de la KV cache a contexto completo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| GLiDE-2B-Paretrix-GGUF (este repo) | 2,39 B | 262.144 | Fastino Community | GGUF en HF | Escalones híbridos de 1,0 a 2,2 GiB con calibración medida |
| fastino/GLiDE-2B (base) | 2,39 B | 262.144 | Fastino Community | Safetensors en HF | Referencia BF16 de 4.571 MiB; sin cuantizar |
| Qwen3.5-2B (modelo subyacente) | ~2 B | No disponible | Apache-2.0 | HF | Base del modelo; licencia permisiva, sin especialización en decisiones tipadas |
| Cuantizaciones stock del mismo modelo (Q8_0, Q6_K-imx, IQ4_XS-imx, IQ3_M-imx) | 2,39 B | 262.144 | Fastino Community | GGUF en HF | Referencia de comparación del propio autor; los escalones Paretrix buscan dominarlas en fidelidad por tamaño |

No se dispone de comparaciones con otros modelos de decisión tipada de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo es un clasificador/decisor, no un generador de texto generalista; no debe esperarse de él redacción libre, código ni razonamiento abierto.
- La model card no documenta sesgos conocidos ni composición del dataset de entrenamiento del modelo base; no es posible evaluar sesgos demográficos o lingüísticos.
- Riesgo de alucinación: al emitir decisiones tipadas, el riesgo se traslada a falsos positivos y a confianza mal calibrada en dominios fuera de la distribución de JevBench.
- Idiomas soportados no disponibles: no hay garantía de comportamiento multilingüe más allá de lo que herede de Qwen3.5-2B.
- Licencia Fastino Community: incluye condiciones comerciales propias (marca «Built with Fastino GLiDE» y acuerdo separado por encima de un umbral de ingresos); es imprescindible revisar `LICENSE` y `NOTICE` antes de un uso comercial.
- Los escalones por debajo de Mini-30pc pierden fidelidad de forma apreciable: Femto-21pc baja al 95,7 % de respuestas decisivas y su KL de opciones sube a 0,0275, frente a 0,0012 de Quality-36pc.
- Las métricas de fidelidad se han medido sobre JevBench y las primeras 1.000 preguntas de cuatro flujos de agente; no hay evidencia publicada sobre otros dominios.
- La ventana de 262.144 tokens es una declaración de la model card; los benchmarks se ejecutan a 4.096 × 2 y no se documenta el comportamiento a contexto completo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Soulfate24/GLiDE-2B-Paretrix-GGUF
- Modelo base: https://huggingface.co/fastino/GLiDE-2B
- Paretrix Quantization Suite: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- llama.cpp: https://github.com/ggml-org/llama.cpp
