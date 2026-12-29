# Xylolabs/Hy-MT3-30B-A3B-GGUF

## Resumen

Hy-MT3-30B-A3B-GGUF es la versión cuantizada en formato GGUF del modelo de traducción tencent/Hy-MT3-30B-A3B, publicada por Xylolabs para su uso con llama.cpp sobre CUDA, Metal o CPU. Se trata de un modelo de arquitectura MoE (Mixture of Experts) con 30.064.725.888 parámetros totales, orientado a la tarea de traducción automática entre más de 100 idiomas, según los metadatos del repositorio.

El modelo es relevante porque permite ejecutar una tarea de traducción multilingüe de alta cobertura idiomática en infraestructura local, incluyendo GPU de consumo de 24 GB, gracias a las diferentes cuantizaciones disponibles (desde Q2_K de 12,10 GB hasta Q8_0 de 29,50 GB). La model card incluye métricas de fidelidad de cuantización (WikiText-2 KL, Chat KL, Held-out KL y chrF++) para cada archivo, lo que facilita elegir el compromiso entre tamaño y calidad.

El repositorio se actualizó el 28 de diciembre de 2026 y acumula 17.961 descargas. Los pesos se distribuyen como archivos GGUF individuales con sidecar de imatrix, e incluyen la plantilla Jinja necesaria para su uso con `llama-server`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer; detalles internos no disponibles |
| Parametros totales | 30.064.725.888 |
| Parametros activos | 3B (por el sufijo A3B del nombre; no confirmado en metadatos) |
| Longitud de contexto | Configurado en el ejemplo: 8.192; hasta 32K con 24-32 GB de memoria y 128K con 48 GB o más (recomendaciones del cuantizador) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K |
| Idiomas soportados | Más de 100 idiomas, entre ellos es, en, zh, ar, hi, ja, ko, ru, fr, de, pt, it, tr, vi, th, nl, uk, gl, eu, ca, etc. |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) con imatrix sidecar |

## Arquitectura y entrenamiento

El modelo base tencent/Hy-MT3-30B-A3B emplea una arquitectura de tipo Mixture of Experts con 30.064.725.888 parámetros totales. Los metadatos del Hub indican una relación de cuantización respecto al modelo original, pero no se dispone de información sobre el número de capas, dimensiones ocultas, número de expertos ni tokens de entrenamiento en la información proporcionada.

La model card no describe el proceso de entrenamiento del modelo base (datos, composición del dataset, RLHF/DPO). El repositorio de Xylolabs se limita a documentar el proceso de cuantización: las cuantizaciones se han generado con llama.cpp y acompañadas de un archivo imatrix (`Hy-MT3-30B-A3B.imatrix`, 240,99 MB) para optimizar la fidelidad. Se indica que el token de fin de turno es 120025 y que se requiere llama.cpp `5a09582d80600fb5b0a8966e870061bddc8a3732` o posterior.

## Capacidades

- Traducción automática multilingüe entre más de 100 idiomas, incluyendo lenguajes de bajos recursos (cebuano, waray, yidis, tibetano, mongol, uigur, etc.).
- Instrucciones de traducción en lenguaje natural: el ejemplo oficial pide traducir al coreano y especifica que la salida debe contener solo el texto traducido.
- Generación de texto conversacional (el tag `conversational` está presente en la metadata y se reporta fidelidad "Chat KL").
- Uso mediante plantilla Jinja y `llama-server`, compatible con servidores tipo OpenAI y endpoints (tag `endpoints_compatible`).
- Decodificación determinista disponible con `--temp 0` y muestreo libre según configuración.
- No se documentan capacidades de visión, audio, tool calling ni modo de razonamiento extendido.

## Casos de uso

- Traducción de documentación técnica a decenas de idiomas: el modelo admite más de 100 lenguas con una única carga, útil para equipos que localizan manuales o guías sin depender de APIs externas.
- Atención al cliente multilingüe: se puede integrar en `llama-server` como endpoint compatible con la API de OpenAI y traducir conversaciones multi-turno con hasta 8.192 tokens de contexto en el ejemplo oficial.
- Traducción de subtítulos y contenido audiovisual: con `--temp 0` y una instrucción de "solo salida traducida" se obtienen salidas limpias, adecuadas para pipelines de postproducción.
- Localización de software en CI/CD: al ejecutarse en llama.cpp sobre CPU o GPU, puede desplegarse dentro de un contenedor para traducir cadenas recursivamente sin salida a red.
- Traducción de bajo recurso para ONG o proyectos de documentación: la cobertura de idiomas como khmer, birmano, gujarati, oriya o tigriña es difícil de obtener en traductores comerciales.
- Investigación sobre cuantización: el repositorio publica tablas KL y chrF++ por cuantización, útil para estudiar cómo degrada la calidad en un MoE grande y elegir cuantización en función de VRAM.

## Benchmarks y rendimiento

La model card solo publica métricas de fidelidad de cuantización y chrF++ (no benchmarks generales de MMLU, HumanEval, etc.):

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | chrF++ |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 29,50 GB | 0,042717 | 0,030018 | 0,066924 | 43,83 |
| Q6_K | 25,11 GB | 0,043942 | 0,032400 | 0,068222 | 44,00 |
| Q5_K_M | 21,96 GB | 0,048884 | 0,035770 | 0,099190 | 43,71 |
| Q4_K_M | 18,98 GB | 0,064053 | 0,044697 | 0,105201 | 43,81 |
| Q4_K_S | 17,25 GB | 0,074510 | 0,045868 | 0,111486 | 43,77 |
| IQ4_XS | 16,91 GB | 0,081084 | 0,048743 | 0,122981 | 43,80 |
| Q3_K_M | 15,33 GB | 0,130692 | 0,076324 | 0,168438 | 43,83 |
| Q2_K | 12,10 GB | 0,302520 | 0,177591 | 0,344441 | 43,33 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: entre 12,10 GB (Q2_K) y 29,50 GB (Q8_0) solo para pesos, más la caché KV del contexto elegido y alrededor de 1 GB de buffers según la guía del repositorio.
- Recomendaciones del cuantizador: 24 GB → Q4_K_M (19,0 GB) con contexto 32K; 32 GB → Q6_K (25,1 GB) con 32K; 48 GB o más → Q8_0 (29,5 GB) con 128K.
- GPU: cabe en GPUs de consumo de 24 GB (RTX 3090, 4090) con Q4_K_M. Para Q8_0 y contexto 128K se necesitan GPUs de 48 GB o más, tipo A6000, A100 80 GB o H100.
- Despliegue: llama.cpp (`llama-server`, `llama-completion`) con soporte CUDA o Metal, o CPU aunque no se reportan cifras de latencia en información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de modelos comparables con datos en la información proporcionada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Hy-MT3-30B-A3B-GGUF | 30,06B | hasta 128K (recomendado por memoria) | Apache 2.0 | Hugging Face / llama.cpp |
| Alternativas de traducción comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Riesgo de alucinación y de salida espuria: la model card instructa pedir explícitamente "solo salida traducida" sin explicaciones adicionales, lo que sugiere que sin esa restricción en el prompt el modelo puede añadir comentarios.
- La cuantización Q2_K sube el KL manifold a 0,3025 y reduce chrF++ a 43,33; no se recomienda su uso en producción frente a Q4_K_M o superior.
- Se han actualizado Q4_K_S, Q4_K_M y Q8_0 el 8 de diciembre de 2026: verificar el hash y volver a descargar si se tiene una copia anterior.
- Requiere llama.cpp `5a09582d80600fb5b0a8966e870061bddc8a3732` o posterior y el token de fin de turno 120025; versiones antiguas pueden producir salidas incorrectas.
- La model card no documenta sesgos, cobertura real por idioma ni calidad diferencial entre idiomas; la lista de idiomas es la declarada en metadatos, sin métricas por par.
- Licencia Apache 2.0: permite uso comercial y modificaciones con atribución y sin garantías; se debe incluir `LICENSE.txt` y `NOTICE`.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso: usarlo fuera de la tarea de traducción puede ser inestable.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Hy-MT3-30B-A3B-GGUF
- Modelo base: https://huggingface.co/tencent/Hy-MT3-30B-A3B
- Guía del modelo en Model Zoo: https://modelzoo.xylolabs.com/m/hy-mt3-30b-a3b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de herramientas de Xylolabs: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/
