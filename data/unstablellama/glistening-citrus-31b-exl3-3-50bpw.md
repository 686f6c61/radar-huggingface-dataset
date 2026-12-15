# UnstableLlama/Glistening-Citrus-31B-exl3-3.50bpw

## Resumen

Glistening-Citrus-31B-exl3-3.50bpw es una cuantización EXL3 (exllamav3) a 3,50 bits por peso del modelo base Vortex5/Glistening-Citrus-31B, publicada por el usuario UnstableLlama. El repositorio contiene únicamente los pesos cuantizados en formato safetensors, generados de forma automática con la herramienta ezexl3, y no incluye documentación sobre el entrenamiento, la arquitectura interna ni las capacidades del modelo original.

El interés de esta ficha radica en que la cuantización reduce el peso en disco de 58,25 GiB (bf16) a 15,83 GiB, lo que permite ejecutar un modelo de 31B de nombre y 8.498.352.364 parámetros reales en el Hub en GPUs de consumo con VRAM limitada, a cambio de una degradación medible en perplejidad y divergencia KL. Según los datos del propio repositorio, la revisión de 3,50 bpw registra una perplejidad de 1,3082 frente a 1,3021 del bf16, y una divergencia KL de 0,005321.

La información disponible es escasa: la model card se limita a una tabla comparativa de revisiones y a metadatos de cuantización, sin detalles sobre idiomas, contexto o entrenamiento. Esta ficha refleja esa limitación y marca como "no disponible" todo dato no confirmado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta de modelo: gemma4) |
| Parametros totales | 8.498.352.364 (metadatos del Hub); el nombre del modelo indica 31B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 (exllamav3) a 3,50 bits por peso; el repositorio enlaza además revisiones a 2,50, 5,00 y 6,00 bpw |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (EXL3) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo base Vortex5/Glistening-Citrus-31B en la información disponible. La etiqueta `gemma4` del repositorio sugiere una familia basada en Gemma, pero no hay confirmación en la model card. Tampoco hay datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO.

Lo único documentado es el proceso de cuantización: los pesos bf16 del modelo base se han convertido a EXL3 mediante exllamav3, con un pipeline automatizado (ezexl3). El repositorio publica métricas de calidad de la cuantización por revisión: a 3,50 bpw se obtiene una perplejidad de 1,3082 y una divergencia KL de 0,005321, frente a 1,3021 de perplejidad en bf16. La revisión de 2,50 bpw empeora hasta 1,3452 de perplejidad y 0,028989 de KLD, mientras que 5,00 bpw y 6,00 bpw se acercan al bf16 con 1,3035 y 1,3016 respectivamente.

## Capacidades

- Generación de texto: capacidad presumible por tratarse de un modelo de lenguaje, aunque no está documentada.
- Razonamiento, código y matemáticas: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Inferencia local en GPU de consumo: la revisión de 3,50 bpw ocupa 15,83 GiB, por lo que puede cargarse en GPUs de 24 GB (RTX 3090, RTX 4090) con margen para la caché KV, algo inviable con el bf16 de 58,25 GiB. Es el caso de uso principal de esta cuantización.
- Despliegue en servidores con VRAM ajustada: en una A100 de 40 GB o una L40S de 48 GB permite servir el modelo con contexto largo y lote moderado, reduciendo el coste frente a bf16.
- Evaluación comparativa de cuantizaciones: las métricas de KLD y perplejidad publicadas permiten elegir el punto de equilibrio entre tamaño y fidelidad; 3,50 bpw ofrece un KLD de 0,005321, unas cinco veces menor que 2,50 bpw, con solo 3,41 GiB más de peso.
- Experimentación con exllamav3: el repositorio sirve como referencia para reproducir el pipeline ezexl3 y validar la calidad de cuantizaciones EXL3 en modelos de ~31B.
- Generación de texto offline en estaciones de trabajo: al ser un formato safetensors para exllamav3, encaja en entornos con GPU dedicada que necesiten un modelo grande sin conexión a servicios en la nube.
- Investigación sobre degradación por cuantización: la tabla de revisiones (2,50 a 6,00 bpw frente a bf16) permite estudiar el impacto de la cuantización en perplejidad y divergencia KL en un modelo concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las únicas métricas publicadas son las de calidad de cuantización del repositorio:

| Revision | Tamano (GiB) | KLD | PPL |
|---|---|---|---|
| 2.50bpw | 12,42 | 0,028989 | 1,3452 |
| 3.50bpw (esta) | 15,83 | 0,005321 | 1,3082 |
| 5.00bpw | 20,94 | 0,001063 | 1,3035 |
| 6.00bpw | 24,52 | 0,000387 | 1,3016 |
| bf16 (base) | 58,25 | — | 1,3021 |

## Requisitos de hardware

- VRAM estimada para inferencia: unos 15,83 GiB solo para pesos en la revisión de 3,50 bpw; hay que sumar la caché KV, cuyo tamaño depende de la longitud de contexto (no disponible).
- GPU recomendadas: RTX 3090 o RTX 4090 (24 GB) para contexto moderado; A100 40 GB, L40S 48 GB o H100 para contexto largo y mayor lote.
- Cabe en GPU de consumo: sí, en GPUs de 24 GB o superiores; en GPUs de 16 GB no cabe con holgura.
- Opciones de despliegue: exclusivamente exllamav3 (formato EXL3); no es compatible con llama.cpp, Ollama ni vLLM en su formato nativo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Glistening-Citrus-31B-exl3-3.50bpw | 8.498.352.364 (metadatos); nombre 31B | no disponible | PPL 1,3082; KLD 0,005321 | apache-2.0 | Hugging Face (0 descargas, 1 like) |
| Glistening-Citrus-31B-exl3-2.50bpw | ídem | no disponible | PPL 1,3452; KLD 0,028989 | apache-2.0 | Hugging Face |
| Glistening-Citrus-31B-exl3-5.00bpw | ídem | no disponible | PPL 1,3035; KLD 0,001063 | apache-2.0 | Hugging Face |
| Vortex5/Glistening-Citrus-31B (bf16) | ídem | no disponible | PPL 1,3021 | no disponible | Hugging Face |

No se dispone de datos de modelos externos comparables en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 3,50 bpw introduce una degradación medible: la perplejidad sube de 1,3021 (bf16) a 1,3082 y la divergencia KL es de 0,005321, no nula.
- La model card no documenta sesgos, idiomas, contexto ni capacidades; cualquier uso en producción exige evaluar el modelo base por separado.
- Existe una discrepancia entre el nombre del modelo (31B) y los parámetros reales en los metadatos del Hub (8.498.352.364); conviene verificar el modelo base antes de dimensionar el despliegue.
- El formato EXL3 solo es ejecutable con exllamav3, lo que limita las opciones de despliegue y descarta ecosistemas como llama.cpp, Ollama o vLLM.
- El repositorio tiene 0 descargas y 1 like, sin señales de validación comunitaria; la fiabilidad en producción no está contrastada.
- La licencia apache-2.0 se declara en el repositorio de la cuantización, pero no se ha confirmado la licencia del modelo base Vortex5/Glistening-Citrus-31B.
- Riesgo de alucinación: no disponible.

## Enlaces

- Repositorio de la cuantización: https://huggingface.co/UnstableLlama/Glistening-Citrus-31B-exl3-3.50bpw
- Modelo base: https://huggingface.co/Vortex5/Glistening-Citrus-31B
- Perfil del autor del modelo base: https://huggingface.co/Vortex5
- Revisión 2.50bpw: https://huggingface.co/UnstableLlama/Glistening-Citrus-31B-exl3-2.50bpw
- Revisión 5.00bpw: https://huggingface.co/UnstableLlama/Glistening-Citrus-31B-exl3-5.00bpw
- Revisión 6.00bpw: https://huggingface.co/UnstableLlama/Glistening-Citrus-31B-exl3-6.00bpw
- exllamav3: https://github.com/turboderp-org/exllamav3
- ezexl3: https://github.com/UnstableLlama/ezexl3
