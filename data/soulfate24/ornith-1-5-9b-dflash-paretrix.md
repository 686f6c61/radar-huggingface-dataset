# Soulfate24/Ornith-1.5-9B-DFlash-Paretrix

## Resumen

Ornith-1.5-9B-DFlash-Paretrix es una colección de cuantizaciones GGUF del modelo base ornith-ai/Ornith-1.5-9B, publicada por el usuario Soulfate24 bajo licencia MIT. No se trata de un modelo entrenado desde cero, sino de un trabajo de compresión empírica: el autor aplica su suite de cuantización Paretrix, que planifica cada nivel de compresión midiendo la respuesta real de cada clase de tensor frente al modelo en BF16, en lugar de aplicar un único ancho de bits uniforme a toda la red. El repositorio incluye además la variante MTP (multi-token prediction) para decodificación especulativa.

El modelo base cuenta con 8.953.803.264 parámetros (aproximadamente 9B), lo que lo sitúa en la gama media de modelos densos aptos para hardware de consumo. El repositorio ocupa 328,2 GB porque contiene múltiples niveles de cuantización simultáneamente, desde Q8_0 (9.086 MiB) hasta Femto-21pc (3.804 MiB), cada uno con métricas de perplejidad (PPL), divergencia KL (KLD) y RMS Δp medidas contra los logits del modelo original.

La relevancia de esta ficha radica en que documenta un enfoque de cuantización no uniforme orientado a la frontera de Pareto: cada nivel busca ser la mejor relación calidad/tamaño en su rango de peso. Para desarrolladores que necesitan desplegar un modelo de 9B en GPUs de consumo o en CPU con llama.cpp, disponer de niveles intermedios medidos con precisión (Fidelity-48pc, Precision-42pc, Nano-27pc) permite elegir el compromiso exacto entre VRAM y degradación de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer denso, inferido por el pipeline text-generation y el uso de llama.cpp) |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (la model card menciona configuración de KV cache para maximizar la ventana, pero no especifica el valor) |
| Tipos de cuantizacion | Q8_0, Fidelity-48pc, Precision-42pc, Q6_K-imx, Quality-36pc, Q5_K_M-imx, Compact-33pc, Mini-30pc, IQ4_XS-imx, Nano-27pc, Pico-24pc, IQ3_M-imx, Femto-21pc |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp); el repositorio declara library_name transformers |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna ni sobre el proceso de entrenamiento del modelo base ornith-ai/Ornith-1.5-9B en la documentación proporcionada. Por el pipeline declarado (text-generation), el tamaño (9B parámetros densos) y la compatibilidad con llama.cpp, se trata de un transformer denso de la familia de modelos de lenguaje, pero no se confirman detalles como número de capas, dimensión oculta, mecanismo de atención ni composición del dataset de entrenamiento.

La innovación técnica documentada corresponde a la cuantización, no al entrenamiento. La suite Paretrix parte de cuatro bases (Q8_0, Q6_K-imx, IQ4_XS-imx y Q4_K-pure) y, para cada clase de tensor, la mueve de forma aislada a cada tipo de cuantización disponible, midiendo la desviación frente a los logits en BF16. Con esas mediciones construye un problema de mochila exacto (knapsack) que planifica cada nivel de compresión, y un duelo en el régimen de veredicto (contexto 4096×8) decide si el plan sustituye al campeón anterior. El repositorio incluye además una versión MTP (multi-token prediction) que funciona de forma autónoma, sin necesidad de un modelo draft DFlash o DSpark simultáneo, y que recomienda KV cache en q5_1 y caché de draft en q8_0 para maximizar la ventana de contexto con velocidad igual o superior bajo carga alta.

## Capacidades

- Generación de texto conversacional: el repositorio está etiquetado como conversational y usa el pipeline text-generation.
- Cuantización híbrida por clases de tensor con niveles medidos de fidelidad (PPL, KLD, RMS Δp) frente al modelo BF16.
- Decodificación especulativa: incluye una variante MTP (multi-token prediction) que actúa como mecanismo de draft integrado.
- Compatibilidad con llama.cpp y el ecosistema GGUF, incluida la etiqueta endpoints_compatible.
- Soporte de visión declarado en las etiquetas del repositorio (vision), aunque no se detalla su alcance en la model card.
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en GPU de consumo: el nivel Nano-27pc (4.793 MiB) o Pico-24pc (4.306 MiB) permite ejecutar un modelo de 9B en tarjetas con 8 GB de VRAM usando llama.cpp, con una KLD de 0,0606 y 0,1213 respectivamente frente al BF16.
- Servicio de chat con máxima fidelidad en hardware de gama alta: Fidelity-48pc (8.212 MiB) reduce el peso un 9,6 % respecto a Q8_0 con un aumento de PPL de solo +0,0585, adecuado para entornos donde la calidad de salida es crítica y hay VRAM de sobra.
- Inferencia en CPU con presupuesto de RAM ajustado: Femto-21pc (3.804 MiB) o Mini-30pc (5.277 MiB) permiten servir el modelo en servidores sin GPU, aceptando una mayor divergencia de distribución (RMS Δp de 10,99 % y 5,45 % respectivamente).
- Aceleración de generación con decodificación especulativa: la variante MTP, configurada con KV cache q5_1 y draft cache q8_0, maximiza la ventana de contexto efectiva y mantiene o mejora la velocidad cuando el contexto está muy cargado.
- Evaluación comparativa de estrategias de cuantización: los datos de PPL, KLD y top-p por nivel sirven para investigar el impacto de la compresión no uniforme frente a cuantización uniforme estándar, replicando el protocolo Paretrix en otros modelos de la misma familia.
- Prototipado de aplicaciones conversacionales con licencia permisiva: al ser MIT, el modelo puede integrarse en productos comerciales sin restricciones de atribución más allá de las habituales, usando el nivel que mejor se ajuste al hardware objetivo.

## Benchmarks y rendimiento

Los datos publicados corresponden a métricas de cuantización medidas contra el modelo BF16, no a benchmarks de tareas (MMLU, HumanEval, GSM8K). No se han publicado resultados de benchmarks de tareas en la información disponible.

| Modelo | MiB | PPL | ΔPPL | KLD | RMS Δp | top-p |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 (stock) | 9086 | 8,9612 | +0,0426 | 0,0109 | 2,77 % | 97,8 % |
| Fidelity-48pc | 8212 | 8,9772 | +0,0585 | 0,0115 | 2,67 % | 97,4 % |
| Precision-42pc | 7224 | 9,0196 | +0,1010 | 0,0151 | 3,23 % | 96,4 % |
| Q6_K-imx (stock) | 7018 | 8,6603 | −0,2584 | 0,0271 | 4,02 % | 95,6 % |
| Quality-36pc | 6255 | 8,8420 | −0,0766 | 0,0252 | 3,76 % | 95,0 % |
| Q5_K_M-imx (stock) | 6194 | 8,7361 | −0,1825 | 0,0308 | 4,00 % | 94,7 % |
| Compact-33pc | 5766 | 8,7798 | −0,1389 | 0,0348 | 4,85 % | 93,5 % |
| Mini-30pc | 5277 | 8,8869 | −0,0318 | 0,0464 | 5,45 % | 92,1 % |
| IQ4_XS-imx (stock) | 5016 | 9,2510 | +0,3324 | 0,0705 | 6,74 % | 91,0 % |
| Nano-27pc | 4793 | 8,9736 | +0,0549 | 0,0606 | 6,47 % | 90,6 % |
| Pico-24pc | 4306 | 8,6405 | −0,2782 | 0,1213 | 8,76 % | 86,9 % |
| IQ3_M-imx (stock) | 4262 | 8,9775 | +0,0588 | 0,1724 | 10,73 % | 84,9 % |
| Femto-21pc | 3804 | 9,1593 | +0,2406 | 0,1809 | 10,99 % | 82,9 % |

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~3,8 GB (Femto-21pc) y ~8,9 GB (Q8_0), sin contar la caché KV. Con contexto largo, la caché KV añade memoria adicional; la model card recomienda q5_1 para KV cache en la variante MTP.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 para los niveles altos con contexto amplio; RTX 4070/4060 Ti (12-16 GB) para Fidelity-48pc o Precision-42pc con margen; GPUs de 8 GB para Nano-27pc y Pico-24pc; A100/H100 solo necesarias para servir varias instancias o contextos muy largos.
- Cabe en GPU de consumo: sí, todos los niveles caben en GPUs de 8 GB o más; Femto-21pc y Pico-24pc pueden caber en 6 GB según la caché KV.
- Opciones de despliegue: llama.cpp (motor de referencia de la suite), GGUF con gguf-py; compatible con el ecosistema transformers según library_name, y con endpoints_compatible para servicios HTTP.
- Latencia y throughput: no disponibles. La model card solo indica que la configuración MTP con KV cache q5_1 y draft cache q8_0 ofrece velocidad igual o mejor bajo carga alta de contexto, sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Ornith-1.5-9B-DFlash-Paretrix | 8,95B | no disponible | GGUF (13 niveles) | MIT | Cuantización no uniforme medida con Paretrix; incluye MTP |
| ornith-ai/Ornith-1.5-9B (base) | 8,95B | no disponible | safetensors | MIT | Modelo original sin cuantizar |
| ornith-ai/Ornith-1.5-9B-DFlash | no disponible | no disponible | no disponible | MIT | Modelo draft para decodificación especulativa |
| Cuantizaciones GGUF uniformes (Q4_K_M, Q5_K_M, Q8_0) | 8,95B | no disponible | GGUF | MIT | Referencia estándar; la suite reporta dominancia Pareto frente a IQ4_XS-imx e IQ3_M-imx |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento funcional con alternativas de otros autores; la comparación disponible se limita a métricas de fidelidad de cuantización.

## Limitaciones y advertencias

- No hay información sobre sesgos del modelo base; al ser una cuantización, hereda los sesgos del original sin mitigación adicional.
- Riesgo de alucinación: no evaluado en la documentación; la cuantización agresiva (Femto-21pc, KLD 0,1809) puede ampliar la degradación de la distribución de salida.
- Los niveles por debajo de Nano-27pc muestran un aumento notable de la divergencia (RMS Δp superior al 8 %), lo que puede afectar a tareas sensibles a la fidelidad de los logits.
- La variante MTP no debe ejecutarse junto con un modelo draft DFlash o DSpark simultáneamente; la model card lo advierte explícitamente.
- No se especifican idiomas soportados ni longitud de contexto; conviene verificar ambos en el modelo base antes de usarlo en producción.
- Licencia MIT: permite uso comercial, pero el enlace de licencia apunta al repositorio del modelo base, por lo que conviene revisar los términos del original.
- El repositorio ocupa 328,2 GB por contener todos los niveles; la descarga selectiva de un único archivo GGUF es imprescindible en la práctica.
- Solo 1 like y 14.733 descargas en el momento de la consulta: es un artefacto de cuantización de un autor individual, no una publicación oficial del equipo ornith-ai.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Soulfate24/Ornith-1.5-9B-DFlash-Paretrix
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Modelo draft DFlash: https://huggingface.co/ornith-ai/Ornith-1.5-9B-DFlash
- Licencia del modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B/blob/main/LICENSE
- Suite de cuantización Paretrix: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- Motor llama.cpp: https://github.com/ggml-org/llama.cpp
