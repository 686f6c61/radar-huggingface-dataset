# Xylolabs/medgemma-2-26B-A4B-it-MLX-6bit

## Resumen

MedGemma 2 26B-A4B-it es un modelo multimodal de Google, construido sobre la arquitectura Gemma 4 sin modificaciones estructurales de la base, y entrenado específicamente para comprensión de texto e imagen en el ámbito médico. Se distribuye como checkpoint instruction-tuned de tipo Mixture-of-Experts con 26 mil millones de parámetros totales y aproximadamente 4 mil millones activos por token, lo que permite desplegarlo en servidores on-premise hospitalarios o nubes privadas con un coste computacional por token propio de un modelo mucho menor. Soporta una ventana de contexto de hasta 256K tokens.

La ficha que nos ocupa no es el modelo original, sino una cuantización afín de 6 bits en formato MLX realizada por Xylolabs, pensada para ejecución en hardware Apple Silicon mediante las librerías mlx-lm y mlx-vlm. La cuantización preserva en BF16 los codificadores de visión (SigLIP) y audio, y aplica un calibrado con Optimal Brain Surgeon (OBS) de Hessiano completo en dos pasadas más un refit Gauss-Seidel de escalas y sesgos, lo que según el autor reduce la divergencia KL frente a una cuantización RTN estándar del mismo tamaño.

Es relevante ahora porque traslada un modelo médico multimodal de escala servidor a un formato ejecutable localmente en Macs, manteniendo el pipeline image-text-to-text y una licencia restringida de uso en salud (HAI-DEF), lo que condiciona su adopción a desarrolladores que acepten esos términos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (Gemma 4), MoE en el LM de texto + encoder de visión SigLIP |
| Parametros totales | 25.805.936.206 (~25,8B) |
| Parametros activos | ~4B por token (128 expertos enrutados, top-8, más MLP densa) |
| Longitud de contexto | Hasta 256K tokens (modelo base) |
| Tipos de cuantizacion | Afín de 6 bits (MLX affine); existen variantes 3, 4 y 8 bits del mismo autor |
| Idiomas soportados | No disponible |
| Licencia | health-ai-developer-foundations (HAI-DEF Terms of Use) |
| Formato de pesos | safetensors (formato MLX), 21,651 GB de payload |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de Gemma 4 con mezcla de expertos: 30 capas, 128 expertos enrutados con activación top-8 y una MLP densa adicional, lo que da los ~26B totales con ~4B activos. El componente de visión es un encoder SigLIP que, en esta cuantización, se mantiene en BF16 sin cuantizar, igual que el encoder de audio. La model card del autor de la cuantización no detalla la composición del dataset de entrenamiento original ni si hubo RLHF o DPO; esa información corresponde a la model card de Google, que no se incluye completa aquí.

La innovación técnica de esta ficha concreta es el procedimiento de cuantización: calibración con Hessianos de activación por prefijo cuantizado (128 x 2048 tokens de un corpus multilingüe, de código y técnico disjunto de las particiones de evaluación), ordenación de saliencia por grupo e intra-grupo, y un refit acoplado de (escala, sesgo) con Gauss-Seidel de 4 barridos y guarda monotónica por fila frente a RTN. El resultado se empaqueta en el formato estándar de mlx-lm/mlx-vlm sin sobrecoste en tiempo de ejecución.

## Capacidades

- Generación de texto y razonamiento clínico sobre contenido médico.
- Comprensión de imagen médica (image-text-to-text) mediante el encoder SigLIP preservado en BF16.
- Procesamiento de audio, ya que el encoder correspondiente también se mantiene sin cuantizar.
- Respuesta a instrucciones en formato conversacional multi-turno.
- Razonamiento multi-paso orientado a flujos de trabajo clínicos, según la descripción del modelo base.
- Ventana de contexto larga (hasta 256K tokens en el base) para historiales o documentación extensa.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Resumen de informes de imagen: el modelo recibe una radiografía o estudio y genera un resumen de hallazgos; el pipeline image-text-to-text y el encoder SigLIP en BF16 lo hacen adecuado para esta tarea en local.
- Asistencia a la documentación clínica: con 256K tokens de contexto en el base, puede procesar historiales largos y resumir o estructurar notas.
- Despliegue en estación de trabajo Apple Silicon: al estar en formato MLX de 6 bits (21,6 GB), permite prototipar aplicaciones médicas multimodales en un Mac sin GPU dedicada.
- Investigación y evaluación de cuantizaciones: sirve como referencia para medir el impacto de la cuantización 6 bits frente a 3, 4 y 8 bits del mismo autor usando las métricas KL publicadas.
- Triaje preliminar de casos: combinado con revisión humana, puede clasificar y priorizar estudios según hallazgos descritos en texto e imagen.
- Formación y simulación clínica: generación de casos y preguntas de estudio a partir de imágenes y textos médicos de referencia.
- Procesamiento de audio clínico: al conservarse el encoder de audio, puede transcribir o interpretar dictados médicos en entornos locales.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la cuantización frente al checkpoint BF16 sin cuantizar, evaluadas en log-softmax FP32 exacto sobre 80 fragmentos de WikiText-2, 39 de chat y 40 held-out a contexto 512:

| Build | Tamano | WikiText-2 KL (Top-1) | Chat KL (Top-1) | Held-out KL (Top-1) |
|---|---:|---:|---:|---:|
| Xylolabs 6bit | 21,651 GB | 0,133846 (86,24%) | 0,101730 (90,50%) | 0,110569 (88,30%) |
| Xylolabs MLX 3-bit | 12,953 GB | 0,262191 (79,31%) | 0,318644 (82,16%) | 0,223417 (82,44%) |
| Xylolabs MLX 4-bit | 15,346 GB | 0,239316 (80,50%) | 0,286998 (83,30%) | 0,212312 (83,40%) |
| Xylolabs MLX 8-bit | 27,957 GB | 0,113084 (87,44%) | 0,071283 (92,26%) | 0,097301 (89,24%) |

Frente a la cuantización RTN de la comunidad (nativ-community/medgemma-2-26B-A4B-it-6bit, mismo tamaño de 21,651 GB), el autor reporta una reducción del 20,3% en KL de WikiText-2 (0,133846 frente a 0,167966) y del 17,8% en KL held-out (0,110569 frente a 0,134481). No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: al menos ~22 GB para los pesos de 6 bits más overhead de contexto y activaciones; en la práctica, 24 GB o más de memoria unificada.
- Hardware objetivo: Apple Silicon (MLX); no está pensado para CUDA.
- GPU recomendadas: no aplica en el sentido tradicional; chips Apple M-series con memoria unificada amplia (M2/M3/M4 Pro, Max o Ultra).
- ¿Cabe en consumer GPU? No en el formato MLX; para GPUs NVIDIA habría que buscar otras cuantizaciones (GGUF, AWQ) del modelo base.
- Opciones de despliegue: mlx-vlm y mlx-lm (`python -m mlx_vlm.generate`); vLLM, llama.cpp, Ollama o TGI no están indicados para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs medgemma-2-26B-A4B-it-MLX-6bit | ~25,8B (MoE, ~4B activos) | 256K (base) | MLX safetensors | HAI-DEF | Cuantización 6 bits con OBS |
| Xylolabs medgemma-2-26B-A4B-it-MLX-8bit | ~25,8B (MoE) | 256K (base) | MLX safetensors | HAI-DEF | Mayor fidelidad, 27,957 GB |
| Xylolabs medgemma-2-26B-A4B-it-MLX-4bit | ~25,8B (MoE) | 256K (base) | MLX safetensors | HAI-DEF | Menor tamaño, 15,346 GB, más pérdida |
| nativ-community medgemma-2-26B-A4B-it-6bit | ~25,8B (MoE) | 256K (base) | MLX safetensors | HAI-DEF | Cuantización RTN, 21,651 GB |

## Limitaciones y advertencias

- Licencia HAI-DEF: uso comercial restringido y sujeto a los términos de Google para desarrolladores de salud; revisar antes de producción.
- Modelo médico: no sustituye el juicio clínico; requiere validación y supervisión humana.
- Riesgo de alucinación inherente a modelos generativos, especialmente en contextos clínicos.
- La cuantización introduce pérdida de fidelidad (KL de 0,13 en WikiText-2); el 8 bits es más fiel a mayor coste de memoria.
- Idiomas soportados no documentados en esta ficha; verificar en la model card de Google.
- Formato MLX limita el despliegue a hardware Apple Silicon.
- No hay benchmarks de tareas publicados para esta cuantización; solo métricas de divergencia KL.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-6bit
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Variante 3 bits: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-3bit
- Variante 4 bits: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-4bit
- Variante 8 bits: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-8bit
- Colección MedGemma 2 en Hugging Face: https://huggingface.co/collections/google/medgemma-2
- GitHub de Google Health: https://github.com/google-health/medgemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Blog de investigación: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Documentación HAI-DEF: https://developers.google.com/health-ai-developer-foundations/medgemma
- Términos de licencia: https://developers.google.com/health-ai-developer-foundations/terms
