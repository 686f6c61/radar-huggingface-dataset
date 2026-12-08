# Xylolabs/Qwen3-VL-4B-Instruct-MLX-6bit

## Resumen

Qwen3-VL-4B-Instruct-MLX-6bit es una versión cuantizada a 6 bits del modelo multimodal Qwen3-VL-4B-Instruct desarrollado por el equipo Qwen de Alibaba. La conversión y cuantización la realiza Xylolabs, empleando su pipeline tensix-bfp-gptq, y el resultado se empaqueta en formato MLX para su ejecución nativa en hardware Apple Silicon. El modelo base es un vision-language model denso de 4.022 millones de parámetros que acepta entradas de imagen y texto y produce texto, cubriendo tareas de razonamiento visual, OCR, comprensión de vídeo y generación de código a partir de capturas.

La relevancia de esta ficha concreta radica en que permite ejecutar un VLM de 4B en un Mac con memoria unificada, con un peso de repositorio de 3,4 GB y una pérdida de fidelidad muy contenida frente a la referencia BF16 en GPU completa: KL de 0,003875 en WikiText-2 y 97,84 % de coincidencia top-1. Frente a la variante de 4 bits del mismo autor (2,32 GB, KL 0,056 y 88 % top-1), el salto cualitativo es sustancial, lo que convierte a la versión de 6 bits en el punto de equilibrio recomendado para uso serio en local.

El modelo hereda del original una ventana de contexto nativa de 256K tokens ampliable a 1M, soporte de 32 idiomas en OCR y capacidades de agente visual sobre interfaces gráficas. La licencia Apache 2.0 se mantiene en la cuantización, lo que facilita su uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso vision-language (ViT + LLM) con Interleaved-MRoPE, DeepStack y Text-Timestamp Alignment |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 256K tokens nativos, ampliable a 1M |
| Tipos de cuantizacion | 6 bits (esta release); el autor publica tambien 4 bits y 8 bits |
| Idiomas soportados | no disponible en la model card de la cuantizacion; el modelo base declara OCR en 32 idiomas y capacidades multilingues generales |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`), repo de 3,4 GB |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-4B-Instruct combina un codificador visual ViT con un LLM denso de 4B parámetros. La model card del original destaca tres innovaciones arquitectónicas: Interleaved-MRoPE, que distribuye frecuencias posicionales sobre tiempo, anchura y altura para mejorar el razonamiento en vídeo de largo horizonte; DeepStack, que fusiona características de múltiples niveles del ViT para alinear con precisión imagen y texto; y Text-Timestamp Alignment, que sustituye a T-RoPE para localizar eventos con marcas temporales precisas en vídeo.

No se detallan en la información proporcionada el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO. La model card del original menciona un pretraining visual "más amplio y de mayor calidad" orientado a reconocimiento general (personajes, productos, landmarks, flora y fauna), pero sin cifras. La cuantización de Xylolabs aplica su pipeline tensix-bfp-gptq y valida la fidelidad contra una referencia BF16 ejecutada en GPU completa, con un control de auto-KL a 0,000000.

## Capacidades

- Generación de texto y razonamiento multimodal: responde preguntas sobre imágenes combinando percepción visual y comprensión lingüística.
- OCR robusto en 32 idiomas, con tolerancia a baja iluminación, desenfoque e inclinación, y mejor manejo de caracteres raros o antiguos y de estructuras de documentos largos.
- Comprensión de vídeo de varias horas con indexación a nivel de segundo y recuperación completa del contenido.
- Percepción espacial avanzada: posición de objetos, puntos de vista, oclusiones, grounding 2D y 3D para razonamiento espacial y embodied AI.
- Agente visual: reconoce elementos de interfaz en PC y móvil, entiende su función e invoca herramientas para completar tareas.
- Generación de código visual: produce Draw.io, HTML, CSS y JavaScript a partir de imágenes o vídeos.
- Razonamiento STEM y matemático con análisis causal y respuestas basadas en evidencia.
- Capacidades de texto equiparables a LLM puros, con fusión texto-visión sin pérdida.
- Soporte de tool calling y flujos de agente multi-paso (heredado del modelo base).

## Casos de uso

- Digitalización de documentos en un Mac: el modelo procesa facturas, contratos y formularios escaneados con OCR multilingüe y parsing de estructura, ejecutándose en local sin enviar datos sensibles a la nube gracias a los 3,4 GB de pesos.
- Automatización de soporte con capturas de pantalla: un agente recibe screenshots de la interfaz del cliente, identifica el elemento problemático mediante grounding 2D y propone o ejecuta la acción correctiva.
- Generación de prototipos de interfaz: a partir de un mockup en imagen, el modelo produce HTML/CSS/JS o diagramas Draw.io, integrándose en un pipeline de diseño a código.
- Análisis de vídeo de vigilancia o formación: con contexto de 256K tokens puede indexar eventos a nivel de segundo en grabaciones de varias horas y responder preguntas temporales concretas.
- Asistencia a investigación en ciencias naturales: identificación de flora, fauna y landmarks en fotografías de campo, con razonamiento STEM sobre las observaciones.
- Procesamiento por lotes en portátiles Apple: al pesar 3,4 GB cabe en Macs con 16 GB de memoria unificada, permitiendo clasificación y extracción de metadatos de imágenes en local sin GPU dedicada.
- Evaluación de accesibilidad de aplicaciones: el agente visual inspecciona pantallas y detecta elementos mal etiquetados o sin descripción textual.

## Benchmarks y rendimiento

La model card de la cuantización reporta métricas de fidelidad frente a la referencia BF16 en GPU completa, no benchmarks de tarea:

| Variante | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 6-bit | 3,44 GB | 0,003875 | 97,84 % | 0,002506 | 97,84 % | 0,002732 | 97,43 % | 6/7 |
| MLX 8-bit | 4,27 GB | 0,002275 | 98,22 % | 0,001722 | 98,20 % | 0,003709 | 97,69 % | no disponible |
| MLX 4-bit | 2,32 GB | 0,056242 | 88,06 % | 0,054782 | 89,84 % | 0,057289 | 88,00 % | no disponible |

El modelo base publica gráficas de rendimiento multimodal y de texto puro para las variantes 4B y 8B Instruct, pero los valores numéricos no están disponibles en la información proporcionada. No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 3,5-4 GB para los pesos en 6 bits más overhead de activaciones y caché KV; con contexto largo la caché crece de forma significativa.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y superiores) mediante MLX; no está pensado para GPUs NVIDIA.
- Cabe en consumer hardware: sí, en cualquier Mac con 16 GB de memoria unificada o superior; en 8 GB es ajustado para contextos largos.
- Despliegue: runtime MLX (librería `mlx`); el modelo base es compatible con transformers (Qwen3VLForConditionalGeneration) y se recomienda flash_attention_2 para aceleración en GPU, aunque esta release concreta está empaquetada para MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-VL-4B-Instruct-MLX-6bit (esta ficha) | 4,02B | 256K-1M | Apache 2.0 | MLX safetensors | 3,44 GB, KL 0,0039 |
| Qwen3-VL-4B-Instruct-MLX-8bit | 4,02B | 256K-1M | Apache 2.0 | MLX safetensors | 4,27 GB, KL 0,0023, mayor fidelidad |
| Qwen3-VL-4B-Instruct-MLX-4bit | 4,02B | 256K-1M | Apache 2.0 | MLX safetensors | 2,32 GB, KL 0,056, pérdida notable |
| Qwen/Qwen3-VL-4B-Instruct (BF16) | 4,02B | 256K-1M | Apache 2.0 | safetensors BF16 | Referencia completa, requiere GPU |

Las tres cuantizaciones proceden del mismo autor y modelo base, por lo que la comparación relevante es de compromiso tamaño/fidelidad. No se dispone de datos de benchmarks de tarea para comparar con alternativas de otros fabricantes en la misma categoría.

## Limitaciones y advertencias

- La cuantización a 6 bits introduce una divergencia medible frente a BF16 (KL 0,0039 en WikiText-2); para tareas de altísima precisión puede ser preferible la variante de 8 bits.
- No se han publicado evaluaciones de sesgo, toxicidad ni alucinación específicas para esta cuantización; los riesgos del modelo base se heredan sin mitigación adicional.
- El contexto de 256K-1M consume memoria de forma proporcional; en Macs con 16 GB el contexto práctico será mucho menor que el nominal.
- La model card de la cuantización no declara la lista de idiomas soportados; la cobertura multilingüe debe validarse empíricamente para cada caso de uso.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene revisar los términos del modelo base y las dependencias de MLX.
- El modelo está empaquetado exclusivamente para MLX; no es directamente desplegable en vLLM, TGI o llama.cpp sin reconversión.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validación por la comunidad es aún inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Variante 8 bits: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-8bit
- Variante 4 bits: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-4bit
- Repositorio del pipeline de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Qwen Chat: https://chat.qwenlm.ai/
- Paper de referencia (arXiv 2505.09388): https://arxiv.org/abs/2505.09388
- Paper de referencia (arXiv 2502.13923): https://arxiv.org/abs/2502.13923
- Paper de referencia (arXiv 2409.12191): https://arxiv.org/abs/2409.12191
- Paper de referencia (arXiv 2308.12966): https://arxiv.org/abs/2308.12966
