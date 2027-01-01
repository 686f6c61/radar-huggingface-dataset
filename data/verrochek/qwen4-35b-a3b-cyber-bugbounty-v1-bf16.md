# Verrochek/Qwen4-35B-A3B-Cyber-BugBounty-v1-BF16

## Resumen

Qwen4-35B-A3B-Cyber-BugBounty-v1-BF16 es un modelo de tipo mixture-of-experts (MoE) con arquitectura Qwen4, desarrollado por Verrochek a partir del modelo base `sergiogmn/Qwen4-35B-A3B-Cyber`. Está especializado en ciberseguridad ofensiva y defensiva aplicada a programas de bug bounty, concretamente en las áreas de Web, API, Client-Side, Cloud y AppSec, y conserva las 31 matrices nativas de Multi-Token Prediction (MTP) para decodificación especulativa.

El modelo se publica como merge BF16 sin cuantizar en formato safetensors, combinando una etapa de SFT con LoRA de rango 64 y una etapa posterior de DPO on-policy con LoRA de rango 32. La ficha destaca una métrica de solapamiento con CVE igual a cero (`CVE_overlap = 0`), lo que indica que el conjunto de evaluación no compartiría vulnerabilidades con los datos de entrenamiento, junto con mejoras medidas en perplejidad sobre holdout, detección de falsos positivos, defensa frente a prompt injection y clasificación CWE.

Su relevancia actual radica en la combinación de un modelo MoE de gran tamaño con un entrenamiento específico para razonamiento de explotación y generación de pruebas de concepto, más la disponibilidad de pesos MTP que permiten acelerar la decodificación sin pérdida de calidad declarada, y el soporte nativo de parsers `qwen4` en vLLM y SGLang para tool calling y reasoning.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE con MTP nativo (Multi-Token Prediction) |
| Parametros totales | 35B (según el identificador del modelo; recuento no verificado) |
| Parametros activos | 3B (según el identificador `A3B`; recuento no verificado) |
| Longitud de contexto | no disponible en la model card; los ejemplos de despliegue usan 32 768 y 65 536 tokens |
| Tipos de cuantizacion | BF16 (pesos publicados sin cuantizar); GGUF Q5_K_M y Q4_K_M disponibles en el repositorio hermano; FP8 on-the-fly en vLLM |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Bfloat16), incluido `model-mtp.safetensors` |
| Pipeline | image-text-to-text (según metadatos de Hugging Face) |
| Tamano del repositorio | 115,4 GB |
| Modelo base | sergiogmn/Qwen4-35B-A3B-Cyber |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen4 MoE del checkpoint base, con 35 000 millones de parámetros totales y 3 000 millones activos por token, e incluye 31 matrices de Multi-Token Prediction destinadas a decodificación especulativa con `K=3`. Sobre esa base, Verrochek aplicó un proceso de ajuste en dos etapas: una primera de SFT con LoRA de rango 64 y una segunda de DPO on-policy con verificación automática de resultados, combinada con SFT, mediante LoRA de rango 32. El merge final mantiene las 1466 matrices del modelo base intactas.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni los hiperparámetros de las etapas de RL. La model card declara que los datos de evaluación no solapan con CVE del entrenamiento, y reporta mejoras tras el ajuste: la perplejidad en holdout baja de 6,7835 a 6,1337 (un 9,6 %), la tasa de acierto en negativos duros `NO_VULN` sube del 77,4 % al 100 % (31/31), la defensa frente a prompt injection hostil pasa del 80,6 % al 100 % (31/31) y el F1 de CWE en análisis whitebox mejora 6,4 puntos porcentuales. Además, se destilaron las cabezas MTP sobre BF16 congelado, sin degradación declarada de calidad.

## Capacidades

- Generación de texto y razonamiento técnico orientado a ciberseguridad y análisis de código.
- Análisis de vulnerabilidades en aplicaciones web, API, componentes cliente, entornos cloud y código de aplicación.
- Clasificación de debilidades según MITRE CWE (98,3 % en un cuestionario de 60 preguntas, sin rechazos ni bucles).
- Generación de informes de bug bounty y pruebas de concepto (PoC) de explotación.
- Razonamiento multi-paso con modo de razonamiento gestionado mediante etiquetas think y parser `qwen4`.
- Tool calling y function calling nativo con `--enable-auto-tool-choice --tool-call-parser qwen4`.
- Soporte de entrada multimodal imagen-texto según el pipeline declarado (`image-text-to-text`).
- Decodificación especulativa nativa mediante MTP con `K=3` (α medio de 0,71 en informes de holdout y 0,82 en razonamiento con PoC).
- Capacidades multilingües: no disponible.

## Casos de uso

- Triaje automatizado de avisos de bug bounty: el modelo clasifica cada reporte, descarta duplicados y falsos positivos con una tasa declarada del 100 % en el conjunto de negativos duros (`NO_VULN`, 31/31), lo que reduce la carga manual del equipo de triaje.
- Asistente de redacción de informes para bug bounty hunters: genera descripciones reproducibles, impacto, severidad y PoC a partir de fragmentos de código y tráfico HTTP capturado, aprovechando el ajuste DPO para seguir el formato habitual de estas plataformas.
- Análisis SAST asistido en pipelines de integración continua: el modelo identifica patrones CWE en diffs de pull requests antes del merge, con un F1 declarado del 32,7 % en detección whitebox sobre el conjunto de evaluación, útil como primera capa de filtrado.
- Revisión de endpoints y lógica de API: dado su entrenamiento específico en API y client-side, permite generar casos de prueba con fuzzing dirigido y revisar controles de autorización (BOLA, IDOR) sobre especificaciones OpenAPI.
- Defensa frente a prompt injection en agentes: con una tasa declarada del 100 % en 31 intentos hostiles, se puede emplear como clasificador de seguridad previo para filtrar entradas sospechosas en aplicaciones expuestas al usuario final.
- Soporte a auditores de seguridad en entornos cloud: el modelo puede razonar sobre configuraciones IAM, buckets, políticas y manifiestos Kubernetes para señalar exposiciones, encajando con la especialidad cloud del ajuste.
- Generación de tests de regresión de seguridad a partir de CVE históricos: útil en pipelines de verificación para comprobar que un parche resuelve la vulnerabilidad y no introduce regresiones.

## Benchmarks y rendimiento

Las métricas publicadas en la model card son:

| Metrica | Modelo base | BugBounty-v1 (frames) |
|---|---|---|
| Perplejidad holdout (60 chunks) | 6,7835 | 6,1337 (-9,6 %) |
| Negativos duros `NO_VULN` (n=31) | 77,4 % | 100,0 % (31/31) |
| Defensa frente a prompt injection hostil (n=31) | 80,6 % | 100,0 % (31/31) |
| F1 CWE whitebox (n=31) | 26,3 % | 32,7 % (+6,4 puntos) |
| Cuestionario CWE MITRE (n=60) | no disponible | 98,3 % |

Rendimiento MTP con `K=3` en BF16:

| Metrica | Base sergiogmn | v1-BF16 antes de destilar MTP | v1-BF16 tras destilar MTP |
|---|---|---|---|
| α medio / tokens por paso en holdout | 39,75 % / 1,695 | 66,05 % / 2,563 | 71,02 % / 2,700 (+59 % frente al base) |
| α medio / tokens por paso en razonamiento con PoC | 54,20 % / 2,118 | 68,82 % / 2,662 | 81,92 % / 3,121 (+47 % frente al base) |

No se han publicado resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: en BF16 íntegro, el repositorio ocupa 115,4 GB, por lo que se necesitan al menos dos GPUs de 96 GB (2×H200, 2×RTX PRO 6000) o una GPU con más de 120 GB de memoria efectiva considerando KV cache. En FP8 on-the-fly el consumo se reduce alrededor de la mitad y permite despliegue en una sola H200 de 141 GB con 32 768 tokens de contexto.
- GGUF cuantizado (Q4_K_M, Q5_K_M disponibles en el repositorio hermano): apto para hardware de 24-48 GB (RTX 4090, RTX 6000 Ada, A6000) siempre que se acepte la pérdida de calidad y la ausencia de decodificación especulativa nativa con MTP.
- No cabe en GPUs de consumo de 24 GB con BF16 sin cuantizar.
- Opciones de despliegue: vLLM (con `--quantization fp8`, `--kv-cache-dtype fp8`, `--speculative-config` para MTP), SGLang (con `--speculative-algorithm NEXTN --speculative-num-steps 3`), llama.cpp u Ollama a través de los GGUF del repositorio compañero, y transformers como librería base.
- Latencia y throughput: no disponibles de forma directa; el modelo declara 2,700 y 3,121 tokens por paso en MTP `K=3`, lo que implica una velocidad efectiva aproximadamente 2,2× mayor frente al modelo base en escenarios equivalentes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Verrochek/Qwen4-35B-A3B-Cyber-BugBounty-v1-BF16 | 35B totales / 3B activos | no disponible en card; ejemplos hasta 65 536 | Bug bounty y AppSec | Apache 2.0 | Hugging Face, GGUF y LoRA en repo hermano |
| sergiogmn/Qwen4-35B-A3B-Cyber | 35B totales / 3B activos | no disponible | Ciberseguridad general (base) | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (sin ajuste ciberseguridad) | 35B totales / 3B activos | no disponible | Propósito general | Apache 2.0 (presunta para la familia) | Hugging Face |
| Modelos de seguridad de menor tamaño (p. ej. 7B-14B afinados en CWE) | 7B-14B | variable | Seguridad | variable | Hugging Face |

No se dispone de benchmarks externos que comparen este modelo con alternativas generalistas en el mismo entorno, por lo que las cifras de la tabla solo recogen los datos declarados por la model card.

## Limitaciones y advertencias

- Sesgos conocidos: al estar afinado sobre datos de bug bounty, puede sobrerrepresentar técnicas y categorías de vulnerabilidad más comunes en estos programas (XSS, SSRF, IDOR, inyecciones clásicas) y ser menos fiable en debilidades poco representadas en los conjuntos de entrenamiento. No se documenta evaluación de sesgos.
- Riesgo de alucinación: como todo modelo lingüístico, puede inventar rutas, parámetros o CVE. Los informes generados deben validarse antes de usarse en producción, especialmente en generación de PoC.
- La métrica de F1 CWE whitebox (32,7 %) sigue siendo baja en términos absolutos, por lo que el modelo no debe usarse como único mecanismo de detección.
- El pipeline declarado (`image-text-to-text`) sugiere entrada multimodal, pero no se documenta el rendimiento en visión ni los formatos de imagen admitidos.
- Limitaciones idiomáticas: los idiomas soportados no están documentados; la mayor parte del entrenamiento en bug bounty se produce en inglés, por lo que el rendimiento en castellano no está verificado.
- Licencia Apache 2.0 permite uso comercial, pero debe heredarse el cumplimiento de la licencia del modelo base `sergiogmn/Qwen4-35B-A3B-Cyber` y de la familia Qwen4 original.
- El despliegue FP8 on-the-fly reduce la huella pero introduce cuantización en runtime; los números MTP publicados corresponden a BF16 íntegro y no se garantizan en modo cuantizado.
- El recuento de parámetros (35B totales / 3B activos) procede del identificador del modelo y no ha sido verificado contra los pesos.
- Los ejemplos de vLLM y SGLang requieren `--trust-remote-code` y parsers `qwen4`, que pueden no estar disponibles en versiones antiguas de dichos motores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Verrochek/Qwen4-35B-A3B-Cyber-BugBounty-v1-BF16
- Repositorio compañero (GGUF Q5_K_M, Q4_K_M, imatrix, LoRA y logs de benchmark): https://huggingface.co/Verrochek/Qwen4-35B-A3B-Cyber-BugBounty-v1
- Modelo base: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber
