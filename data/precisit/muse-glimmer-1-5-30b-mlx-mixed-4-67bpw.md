# precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-4.67bpw

## Resumen

Muse-Glimmer-1.5-30B-MLX-Mixed-4.67bpw es una cuantización en precisión mixta del modelo multimodal denso meta-models/Muse-Glimmer-1.5-30B (29,78B parámetros en BF16), publicada por precisit para Apple Silicon mediante la librería MLX. Ocupa 16,20 GiB en disco con una media efectiva de 4,67 bits por peso y mantiene la ventana de contexto de 1M tokens del modelo original, además de su torre de visión ViT-G/14 de 50 capas.

El modelo resuelve el problema de ejecutar un modelo multimodal de casi 30B parámetros y contexto de un millón de tokens en Macs de 24 GB de memoria unificada, un escenario inviable con los pesos BF16 (55,46 GiB). Para ello emplea la metodología SegKGB v2.5, que combina escalado AWQ absorbido por canal con asignación de sensibilidad minimax de cuatro ejes y pesos Winsorized-VJP; el resultado es una mezcla de MXFP4 y cuantización afín que protege las capas sensibles (v_proj, atención y torre de visión a 6–8 bits) frente a las proyecciones MLP y de salida con valores atípicos, asignadas a mxfp4@32.

Es relevante ahora porque demuestra que un modelo de razonamiento multimodal con tool calling y contexto de 1M puede correr en hardware de consumo Apple con 100% de compatibilidad con mlx-vlm estándar y bajo licencia Apache 2.0, y porque incluye aceleración por decodificación especulativa (DFlash-2) que eleva el throughput a 72,78 tok/s en un Mac de 24 GB con el asistente complementario de 1,59 GiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (LLM denso + codificador de visión ViT-G/14 de 50 capas) |
| Parametros totales | 29,78B (modelo base en BF16) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | MLX mixed precision 4,67 bpw: MXFP4 (mxfp4@32) + afín de 6–8 bits en capas sensibles, AWQ absorbido, SegKGB v2.5 |
| Idiomas soportados | Inglés y multilingüe (incluye evaluación en sueco: ScaLA-sv, Belebele-sv) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (librería mlx / mlx-vlm) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 29,78B parámetros en BF16 con un codificador de visión ViT-G/14 de 50 capas para entrada image-text-to-text, ventana de contexto de 1M tokens y soporte nativo de razonamiento y tool calling. No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO, ya que la información proporcionada solo describe la cuantización y sus evaluaciones.

La innovación técnica de esta publicación reside en el proceso de cuantización SegKGB v2.5 (actualización del 21 de diciembre de 2026): asignación de precisión conjunta por capa con escalado AWQ absorbido y búsqueda de parámetros ABC, minimax de sensibilidad en cuatro ejes y pesos Winsorized-VJP, manteniendo embed_tokens en formato afín. Según la model card, esta versión reduce la KL media a 16K frente al profesor BF16 un 19,2% (de 0,03846 a 0,03109) y sube el Top-1 del 92,55% al 93,75%, sin incremento de disco, RAM ni tiempo de ejecución. La versión anterior (SegKGB v2.0) queda etiquetada en el tag v2.0 del repositorio. La cuantización es compatible con decodificación especulativa DFlash-2 mediante un modelo asistente de 4 bits de 1,59 GiB.

## Capacidades

- Generación de texto y conversación multi-turno con contexto de hasta 1M tokens.
- Razonamiento (reasoning) con modo de esfuerzo configurable (la evaluación usa reasoning_effort="low"; la model card menciona etiquetas think para el modo de pensamiento).
- Comprensión de imagen y texto (pipeline image-text-to-text) mediante el codificador ViT-G/14.
- Tool calling / function calling con parser unificado Harmony/JSON.
- Uso en agentes y razonamiento en múltiples pasos.
- Capacidad multilingüe (inglés y otros idiomas; hay métricas específicas en sueco).
- Decodificación especulativa DFlash-2 opcional (hasta 2,24× de aceleración con el modelo asistente).
- Ejecución nativa en Apple Silicon mediante mlx-vlm estándar.

## Casos de uso

- Atención al cliente automatizada: conversaciones multi-turno con documentos largos o historial extenso gracias a la ventana de 1M tokens, con tool calling para consultar sistemas internos de pedidos o CRM.
- Análisis de documentos e imágenes en Mac: extracción y razonamiento sobre capturas, diagramas o PDFs escaneados usando la torre de visión, ejecutándose en local en un Mac de 24 GB sin enviar datos a la nube.
- Agentes de código en local: integración con herramientas de desarrollo mediante function calling para editar archivos, ejecutar tests o consultar repositorios, con el asistente DFlash-2 reduciendo la latencia en bucles de varias llamadas.
- Evaluación de modelos y pipelines de IA: uso de la ventana de 1M para tareas de evaluación con prompts de contexto largo, aprovechando la compatibilidad con mlx-vlm y la licencia Apache 2.0 para uso comercial.
- Procesamiento de corpus largos en investigación: resumen y pregunta-respuesta sobre transcripciones, expedientes o libros completos que exceden el contexto típico de 128K tokens.
- Asistente de razonamiento matemático y científico en estación de trabajo: los benchmarks de MATH-500 (90,0%) y GPQA-Diamond (83,3%) indican buen comportamiento en problemas de nivel avanzado, útil como copiloto local de I+D.
- Clasificación y moderación multilingüe en edge: despliegue local en Macs de oficina con privacidad de datos, con soporte multilingüe y métricas verificadas en sueco.

## Benchmarks y rendimiento

Evaluación determinista greedy (temperature=0.0, reasoning_effort="low", max_tokens=2048) con el conjunto precisit_eval_v3:

| Modelo | Disco (GiB) | 16K Mean KLD | P99 KLD | Top-1 | GPQA-Diamond (198) | MATH-500 L4–5 (120) | HumanEval+ (164) | Tool-Call (12) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 (referencia) | 55,46 | 0,00000 | 0,0000 | 100,0% | 82,8% (164/198) | 88,3% (106/120) | 90,2% (148/164) | 11/12 |
| 6.35bpw v2.5 | 22,00 | 0,00336 | 0,0436 | 97,33% | 82,8% | 87,5% | 89,0% | 11/12 |
| 4.67bpw v2.5 (este modelo) | 16,20 | 0,03132 | 0,4042 | 93,63% | 83,3% | 90,0% | 89,6% | 11/12 |
| 3.61bpw v2.5 | 12,50 | 0,10731 | no disponible | 87,63% | 83,3% | 87,5% | 90,2% | no disponible |
| 3.17bpw | 11,00 | 0,22168 | no disponible | 82,73% | 76,8% | 83,3% | 92,7% | no disponible |

Rendimiento en tokens por segundo citado en la model card (contexto 1K, modelo aislado → con DFlash-2):

| Hardware | Aislado | Con DFlash-2 | Aceleración |
|---|---:|---:|---:|
| Mac con M5 Max | 32,50 tok/s | 72,78 tok/s | 2,24× |
| Mac base M6 | 9,85 tok/s | 18,96 tok/s | 1,92× |

Pico de memoria citado: 18,60 GiB en ejecución aislada y 20,42 GiB con DFlash-2 activo. La model card indica que supera a LM Studio MLX-4bit (QAT-INT4 de Meta) y a Unsloth UD-Q4_K_XL en todas las métricas a 16 GiB (KLD media 1,89× menor: 0,03132 frente a 0,05931; P99 KLD 2,10× menor: 0,404 frente a 0,847; GPQA-Diamond 83,3% frente a 82,3%; MATH-500 90,0% frente a 89,2%/88,3%; Tool-Call 11/12 frente a 10/12). En sueco: ScaLA-sv 81,5% y Belebele-sv 95,0%.

## Requisitos de hardware

- VRAM/memoria unificada: 16,20 GiB en disco; pico de 18,60 GiB en inferencia aislada y 20,42 GiB con DFlash-2 activo, encajando en Macs de 24 GB.
- Hardware objetivo: Apple Silicon (MLX); verificado en Mac base M6 y M5 Max según la model card.
- GPU consumer: no aplica a este formato; no está pensado para NVIDIA. La model card señala que la variante NVFP4 oficial de Meta no carga en mlx-vlm estándar.
- Despliegue: mlx-vlm estándar (PR #3022), sin parches privados; el modo DFlash-2 requiere el modelo asistente de 1,59 GiB.
- Latencia/throughput: 32,50 tok/s aislado y 72,78 tok/s con DFlash-2 en M5 Max a contexto 1K; 9,85 y 18,96 tok/s respectivamente en Mac base M6.
- Otras opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponibles para este formato MLX; la model card menciona una variante GGUF de Unsloth como comparativa.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Disco | 16K Mean KLD | GPQA-D | Licencia | Plataforma |
|---|---|---|---|---|---|---|---|
| Este modelo (4.67bpw v2.5) | 29,78B denso | 1M | 16,20 GiB | 0,03132 | 83,3% | Apache 2.0 | Apple Silicon (MLX) |
| precisit 6.35bpw v2.5 | 29,78B denso | 1M | 22,00 GiB | 0,00336 | 82,8% | Apache 2.0 | Apple Silicon (MLX) |
| precisit 3.61bpw v2.5 | 29,78B denso | 1M | 12,50 GiB | 0,10731 | 83,3% | Apache 2.0 | Apple Silicon (MLX) |
| LM Studio MLX-4bit (QAT-INT4 de Meta) | 29,78B denso | 1M | ~16 GiB (según model card) | 0,05931 (16K) | 82,3% | Apache 2.0 | Apple Silicon (MLX) |
| Unsloth UD-Q4_K_XL | 29,78B denso | 1M | ~16 GiB (según model card) | no disponible | 82,3% | Apache 2.0 | GGUF (llama.cpp) |

Los datos de KLD, GPQA-D y Tool-Call de las alternativas provienen de la model card del autor; el contexto de 1M se asume por ser el mismo modelo base. No se dispone de otras comparativas independientes en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 4,67 bpw introduce degradación medible: P99 KLD de 0,4042 y Top-1 del 93,63% frente al 100% de BF16; puede afectar a tareas sensibles a tokens raros o de baja frecuencia.
- El recuento de parámetros está marcado como no verificado en la información de Hugging Face; los datos de tamaño de pesos y memoria son los declarados por el autor, no auditados de forma independiente.
- Los benchmarks son una evaluación propia del autor (precisit_eval_v3) con 120–198 muestras por tarea, sujetas a varianza y a la configuración concreta de reasoning_effort="low".
- El modelo solo se ejecuta en Apple Silicon mediante MLX; no hay soporte nativo documentado para CUDA, vLLM, TGI ni Ollama con estos pesos.
- Las cifras de throughput dependen del chip (9,85 tok/s en Mac base M6 frente a 32,50 tok/s en M5 Max) y del contexto; a 1M tokens el rendimiento en memoria será muy superior.
- Riesgo de alucinación inherente a los LLM; el modo de razonamiento con etiquetas think no está activado en la configuración evaluada, por lo que el rendimiento con modo de pensamiento prolongado no está medido.
- La evaluación multilingüe solo incluye métricas en inglés y sueco; el rendimiento en otros idiomas no está verificado.
- Licencia Apache 2.0 con USAGE_POLICY.md del modelo base incluido; conviene revisar esa política antes de usos comerciales concretos.
- La variante con DFlash-2 requiere descargar el modelo asistente de 1,59 GiB y una configuración adicional; sin él, el throughput cae a menos de la mitad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-4.67bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo asistente DFlash-2: https://huggingface.co/precisit/Muse-Glimmer-1.5-30B-assistant-MLX-4bit
- Variante 6.35bpw: https://huggingface.co/precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-6.35bpw
- Variante 3.61bpw: https://huggingface.co/precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-3.61bpw
- Variante 3.17bpw (glimmer-air): https://huggingface.co/precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-3.17bpw
- Tag v2.0 de esta versión: https://huggingface.co/precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-4.67bpw/tree/v2.0
- Visualización de asignación de bits: https://tensorlens.dev/precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-4.67bpw
- Paper referenciado (arXiv:2504.13181): https://arxiv.org/abs/2504.13181
- Paper referenciado (arXiv:2609.19969): https://arxiv.org/abs/2609.19969
