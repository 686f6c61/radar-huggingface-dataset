# precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-6.35bpw

## Resumen

Muse-Glimmer-1.5-30B-MLX-Mixed-6.35bpw es una cuantización de precisión mixta del modelo multimodal denso Muse-Glimmer-1.5-30B de Meta, publicada por el usuario precisit. El modelo original es un transformer denso de 29,78B parámetros en BF16 con una ventana de contexto de 1M tokens y un codificador visual ViT-G/14 de 50 capas. Esta versión lo comprime a 6,35 bits por peso efectivos (22 GiB en disco frente a los 55,46 GiB del BF16) para ejecutarse en Macs con Apple Silicon de 32 GB o más mediante MLX.

La cuantización emplea la técnica SegKGB v2.5, que combina escalado de canales AWQ absorbido con asignación de sensibilidad minimax de 4 ejes (Winsorized-VJP). El autor reporta una divergencia KL media a 16K de 0,00336 frente al profesor BF16, lo que se traduce en un rendimiento casi idéntico en GPQA-Diamond (82,8%), MATH-500 nivel 4-5 (87,5%) y HumanEval+ (89,0%), y una aceleración de hasta 2,3 veces con decodificación especulativa DFlash-2.

Es relevante porque permite ejecutar un modelo de 30B con contexto de 1M tokens y capacidades de visión y tool calling en hardware de consumo Apple Silicon, sin parches privados sobre mlx-vlm y con licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (LLM + codificador visual ViT-G/14 de 50 capas) |
| Parámetros totales | 29,78B (modelo base) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantización | Precisión mixta 6,35 bpw (SegKGB v2.5: AWQ absorbido + minimax de 4 ejes); visión en 8@64; KV cache Q8 |
| Idiomas soportados | Inglés y multilingüe (capacidad sueca verificada: ScaLA-sv 80,0%, Belebele-sv 94,5%) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, cuantizado) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 29,78B parámetros en BF16 con una ventana de contexto de hasta 1M tokens. Incluye un codificador visual ViT-G/14 de 50 capas para entrada de imágenes. Esta versión cuantizada no modifica la arquitectura: redistribuye la precisión de los pesos mediante SegKGB v2.5, una combinación de escalado AWQ absorbido y asignación de sensibilidad minimax de 4 ejes. Las 303 capas lineales de la visión se cuantizan de forma conservadora con el esquema 8@64.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en el modelo base. El proceso de cuantización se validó frente al profesor BF16 con una divergencia KL media a 16K de 0,00336 (P99 de 0,0436, P99.9 de 0,1506) y un Top-1 del 97,33%, con identidad exacta 20/20 en el tokenizador cruzado.

## Capacidades

- Generación de texto multilingüe (inglés y varios idiomas, con capacidad sueca verificada).
- Razonamiento de múltiples pasos, con ajuste de esfuerzo de razonamiento (reasoning_effort).
- Comprensión de imágenes mediante el codificador ViT-G/14 (pipeline image-text-to-text).
- Tool calling y function calling con parser Harmony/JSON (11/12 en la batería Tool-Call).
- Capacidades de agente y razonamiento iterativo.
- Manejo de contexto largo de hasta 1M tokens, con recuperación de aguja verificada a 64K con KV Q8.
- Razonamiento matemático y generación de código.
- Modo conversacional multi-turno.

## Casos de uso

- Asistente de programación local en Mac: con HumanEval+ de 89,0% y tool calling, puede integrarse en un flujo de edición de código en local sin GPU dedicada, ejecutándose en MLX con 24,76 GiB de pico a 1K de contexto.
- Análisis de documentos extensos con imágenes: la ventana de 1M tokens y la visión permiten procesar informes largos con figuras y tablas en una sola pasada, algo útil para auditoría documental.
- Automatización de atención al cliente con contexto largo: mantiene conversaciones multi-turno con historial extenso gracias al contexto de 1M y al soporte multilingüe, con latencia de hasta 50,50 tok/s en M5 Max con DFlash-2.
- Razonamiento matemático y científico asistido: con MATH-500 L4-5 de 87,5% y GPQA-Diamond de 82,8%, es adecuado para resolución de problemas técnicos y preguntas de dominio científico en local.
- Pipelines de agentes en investigación: el soporte de tool calling y razonamiento de múltiples pasos permite orquestar tareas automatizadas como recuperación de información o ejecución de código.
- Evaluación de modelos y experimentos de cuantización: al ser una referencia de precisión mixta casi sin pérdida (KL de 0,00336 frente a BF16), sirve como base para comparar métodos de cuantización en Apple Silicon.
- Procesamiento de capturas y documentos escaneados en local: la visión cuantizada a 8@64 aprueba 4/4 sondas deterministas, útil para extracción de información de imágenes sin salida a la nube.

## Benchmarks y rendimiento

Resultados del conjunto precisit_eval_v3 (greedy, temperature=0.0, reasoning_effort low, max_tokens 2048):

| Modelo | Disco (GiB) | KLD 16K | Top-1 | GPQA-Diamond (198) | MATH-500 L4-5 (120) | HumanEval+ (164) | Tool-Call (12) |
|---|---:|---:|---:|---:|---:|---:|---:|
| BF16 (referencia) | 55,46 | 0,00000 | 100,0% | 82,8% | 88,3% | 90,2% | 11/12 |
| 6.35bpw v2.5 (este modelo) | 22,00 | 0,00336 | 97,33% | 82,8% | 87,5% | 89,0% | 11/12 |
| 4.67bpw v2.5 | 16,20 | 0,03132 | 93,63% | 83,3% | 90,0% | 89,6% | 11/12 |
| LM Studio MLX-4bit (QAT-INT4) | 16,18 | 0,05931 | 91,41% | 82,3% | 89,2% | 89,6% | 10/12 |

Velocidad de decodificación: 24,13 tok/s en M5 Max (1K) y 50,50 tok/s con DFlash-2 (2,09×); 6,64 tok/s en M6 base y 15,30 tok/s con DFlash-2 (2,30×).

## Requisitos de hardware

- VRAM estimada: 24,76 GiB de pico a 1K de contexto; 26,55 GiB de pico con decodificación especulativa DFlash-2 activa. El peso en disco ocupa 22,00 GiB.
- Hardware objetivo: Macs con Apple Silicon de 32 GB o más (nivel de referencia para 32 GB Mac).
- Cabe en hardware de consumo: sí, en Apple Silicon; los modelos más comprimidos de la familia (4.67bpw y 3.61bpw) apuntan a Macs de 24 GB, y el de 3.17bpw a Macs de 16 GB.
- Despliegue: MLX y mlx-vlm en stock (PR #3022), sin parches privados; compatible con el modelo auxiliar assistant-MLX-4bit para DFlash-2.
- Rendimiento observado: hasta 50,50 tok/s en M5 Max y 15,30 tok/s en M6 base con DFlash-2.
- No hay información sobre GPU NVIDIA ni despliegue en vLLM o llama.cpp para esta versión MLX.

## Comparativa con modelos similares

| Modelo | Base de parámetros | Contexto | KLD 16K vs BF16 | Top-1 | GPQA-D | Licencia | Despliegue |
|---|---|---|---|---|---|---|---|
| Este modelo (6.35bpw) | 29,78B denso | 1M | 0,00336 | 97,33% | 82,8% | Apache 2.0 | MLX (Apple Silicon) |
| Muse-Glimmer 4.67bpw | 29,78B denso | 1M | 0,03132 | 93,63% | 83,3% | Apache 2.0 | MLX (24 GB) |
| Muse-Glimmer 3.17bpw | 29,78B denso | 1M | 0,22168 | 82,73% | 76,8% | Apache 2.0 | MLX (16 GB) |
| LM Studio MLX-4bit | 29,78B denso | 1M | 0,05931 | 91,41% | 82,3% | No disponible | MLX |
| BF16 (base) | 29,78B denso | 1M | 0,00000 | 100,0% | 82,8% | Apache 2.0 | MLX (96-128 GB) |

La versión NVFP4 oficial de Meta no se puede cargar en mlx-vlm estándar según la información disponible, por lo que no se incluye en la comparativa directa.

## Limitaciones y advertencias

- Al ser una cuantización, introduce pérdida frente al BF16: KLD media de 0,00336 y Top-1 del 97,33%, con colas de error (P99.9 de 0,1506).
- Riesgo de alucinación inherente al modelo base; no se han publicado datos específicos sobre sesgos.
- En la tabla de la model card coexisten dos cifras de KLD para esta versión (0,00336 y 0,00312 tras la actualización a SegKGB v2.5); conviene verificar cuál aplica a la revisión descargada.
- Licencia Apache 2.0, sin restricciones adicionales reportadas; se incluyen los ficheros LICENSE y USAGE_POLICY.md originales.
- Orientado exclusivamente a Apple Silicon MLX; no está pensado para NVIDIA ni para servidores convencionales.
- El recuento de parámetros figure como no verificado en los metadatos de Hugging Face, por lo que no debe inferirse el tamaño de pesos del número de parámetros por defecto.
- El codificador de visión se cuantiza a 8@64 y 303 capas lineales pasan por cuantización; puede haber degradación en tareas visuales muy exigentes no cubiertas por las 4 sondas de referencia.
- Las métricas de velocidad dependen del chip concreto (M5 Max, M6 base) y del contexto; a 1M tokens la memoria crece de forma significativa.

## Enlaces

- Hugging Face: https://huggingface.co/precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-6.35bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Versión anterior v2.0: https://huggingface.co/precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-6.35bpw/tree/v2.0
- Variante 4.67bpw: https://huggingface.co/precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-4.67bpw
- Variante 3.61bpw: https://huggingface.co/precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-3.61bpw
- Variante 3.17bpw: https://huggingface.co/precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-3.17bpw
- Modelo auxiliar DFlash-2: https://huggingface.co/precisit/Muse-Glimmer-1.5-30B-assistant-MLX-4bit
- Guía visual de asignación de bits: https://tensorlens.dev/precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-6.35bpw
- Referencias arXiv citadas en los tags: arxiv:2504.13181 y arxiv:2609.19969
