# Sui742950/Aether-634M-Instruct

## Resumen

Aether-634M-Instruct es un modelo híbrido de generación de texto publicado por el usuario Sui742950 (créditos a S.P Devs y S.K.S Devs) el 24 de diciembre de 2026. Combina en un único checkpoint de 634.075.136 parámetros un backbone de instrucciones basado en Qwen/Qwen3-0.6B (596.049.920 parámetros, en float16) con un transformer propio de 38.025.216 parámetros (AetherLLM, en float32) entrenado desde cero.

El objetivo declarado es ofrecer un asistente conversacional y de código compacto que quepa en 2 GB de VRAM, con un especialista ligero integrado para routing local rápido y una capa opcional de herramientas deterministas (evaluador matemático AST y búsqueda de entidades). Es relevante porque muestra un patrón de empaquetado híbrido con `trust_remote_code=True` y porque la licencia Apache 2.0 permite uso comercial y adaptación.

La arquitectura del especialista es un transformer de 12 capas con Grouped Query Attention (8 cabezas de consulta, 2 de clave/valor), SwiGLU, RoPE, RMSNorm y un vocabulario propio de 8.192 tokens; el modelo declara únicamente inglés como idioma soportado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: backbone Qwen3 Causal LM (LoRA-merged) + especialista transformer de 12 capas con GQA (`AetherHybridForCausalLM`, 444 tensores) |
| Parametros totales | 634.075.136 (634,08M): 596.049.920 del backbone y 38.025.216 del especialista |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la model card no indica ventana; el vocabulario del especialista es de 8.192 tokens) |
| Tipos de cuantizacion | no disponible (repo publicado en safetensors mixto float16/float32) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (un único `model.safetensors`, aproximadamente 1,34 GB / 1,25 GiB; repo de 3,8 GB con la demo incluida) |

## Arquitectura y entrenamiento

`AetherHybridForCausalLM` encapsula dos motores dentro de un único `PreTrainedModel` que requiere `trust_remote_code=True`. El backbone de instrucciones (`backbone.*`) procede de Qwen/Qwen3-0.6B, afinado con LoRA (r=8, lora_alpha=16, lora_dropout=0.05, sobre `q_proj` y `v_proj`, 1.146.880 parámetros entrenables, el 0,192 %) y fusionado limpiamente a float16. El especialista (`specialist.*`) es un transformer de 12 capas entrenado desde cero en PyTorch, con hidden_size=512, intermediate_size=1408, 8 cabezas de consulta y 2 de clave/valor (head_dim=64), SwiGLU, RoPE, RMSNorm y vocabulario de 8.192 tokens; se activa con `use_specialist=True`.

El entrenamiento del especialista se realizó mediante destilación de conocimiento y optimización de preferencias ORPO. Los dataset citados son HuggingFaceFW/fineweb-edu (texto educativo), OpenAssistant/oasst1 (diálogos multiturno), roneneldan/TinyStories (modelado de lenguaje y narrativa básica) y yahma/alpaca-cleaned (pares instrucción-respuesta). El currículo del fine-tuning incluye trazas de razonamiento (etiquetas think), tareas de código en Python, preguntas factuales y alineación de identidad de Aether (200 muestras curadas, 2 épocas, lr=2e-4). La pérdida de entrenamiento evolucionó de 4,233 (paso 5) a 1,726 (época 1,0) y 0,8014 (época 2,0), con una media final de 1,913. Incluye además una capa determinista opcional en el host que enruta expresiones aritméticas estrictas a un evaluador matemático Python AST y búsquedas de entidades a APIs externas.

## Capacidades

- Generación de texto conversacional y razonamiento de propósito general mediante el backbone Qwen3.
- Generación de código en Python, HTML y SVG; la model card menciona tablas Markdown estructuradas.
- Modo de razonamiento destilado con etiquetas think (trazas de razonamiento en el currículo de entrenamiento).
- Especialista ligero con routing local rápido (activación mediante `use_specialist=True`).
- Capa de herramientas determinista opcional: evaluación segura de expresiones matemáticas (AST) y búsqueda de entidades contra APIs externas del host.
- Capacidad multilingüe: no disponible; el modelo declara solo inglés.
- Tool calling, function calling nativo y razonamiento multi-paso con agentes: no disponible como capacidades formalmente documentadas (solo la capa determinista descrita).
- Visión y audio: no disponibles.

## Casos de uso

- Asistente de chat educativo en local: con 634M parámetros y un checkpoint de 1,34 GB puede ejecutarse en portátiles modestos; FineWeb-Edu y Alpaca Cleaned aportan tono explicativo para tutoring de conceptos básicos en inglés.
- Generación de fragmentos de código y prototipos web: la model card documenta soporte de Python, HTML y SVG, y la demo integrada incluye un Code Canvas con vista previa en vivo, adecuado para maquetación rápida de plantillas.
- Cálculos aritméticos verificables: la capa determinista puede redirigir expresiones matemáticas al evaluador AST, evitando que el modelo de 634M intente resolver operaciones complejas con parámetros insuficientes.
- Prototipado docente y experimentos de investigación: el backbone Qwen3 de 0,6B y el especialista de 12 capas permiten estudiar técnicas de fusión LoRA, destilación y ORPO en un entorno de 2 GB de VRAM.
- Aplicaciones embebidas o edge con presupuesto ajustado: el requisito mínimo es una CPU x86_64/ARM64 con 4 GB de RAM o una GPU con 2 GB de VRAM (CUDA/ROCm/MPS), lo que lo hace viable en dispositivos sin acelerador dedicado.
- Estudio de arquitecturas híbridas con `trust_remote_code`: útil para desarrolladores que quieran diseñar checkpoints multi-motor empaquetados en un único safetensors y comparar el routing entre backbone y especialista.
- Generación de texto creativo breve: el especialista se entrenó con TinyStories, lo que lo hace adecuado para relatos cortos y ejercicios narrativos simples en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,34 GB / 1,25 GiB para el safetensors en precisión nativa mixta (float16 backbone, float32 especialista); con cuantización a 8 bits o 4 bits bajaría por debajo de 1 GB, aunque no se han publicado cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU CUDA, ROCm o MPS con 2 GB o más de VRAM según la model card; no se especifican modelos concretos (A100, H100, RTX 4090 no aparecen en la información).
- Compatible con GPU de consumo: sí; con 2 GB de VRAM entra en tarjetas GTX/RTX de gama media y media-baja, integradas Arc y Apple Silicon vía MPS.
- CPU: cualquier x86_64 o ARM64 moderno con al menos 4 GB de RAM libre.
- Opciones de despliegue: transformers con `trust_remote_code=True`; la model card no menciona vLLM, llama.cpp, Ollama ni TGI (el formato safetensors no es directamente compatible con llama.cpp sin conversión).
- Latencia y throughput: no disponibles.
- Demo local incluida: el repositorio contiene una carpeta `DEMO BUILT IN` con interfaz web para streaming, tablas Markdown y vista previa HTML/SVG.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Aether-634M-Instruct | 634.075.136 (híbrido) | no disponible | Apache 2.0 | Qwen3-0.6B + especialista de 38M + capa determinista; solo inglés |
| Qwen/Qwen3-0.6B | 0.6B (596.049.920 en el backbone) | no disponible en la información | Apache 2.0 | Modelo base del que parte; multilingüe y con soporte oficial en transformers |
| Alternativas de 0,5B–1B (p. ej. Llama-3.2-1B, Gemma-3-270M) | no disponible en la información | no disponible | no disponible | No se dispone de datos verificados en la información proporcionada |

El modelo se distingue de Qwen3-0.6B por la fusión de un especialista propio y la capa determinista de herramientas; el resto de comparaciones con alternativas de tamaño similar no puede sustentarse con datos disponibles.

## Limitaciones y advertencias

- Tamaño reducido (634M): la propia model card advierte de inexactitudes en matemáticas multi-paso, trivia especializada y síntesis con contextos largos; recomienda herramientas deterministas (AST y búsqueda) para precisión factual estricta.
- Idiomas: solo inglés; no se declara soporte multilingüe pese a que el backbone de origen sí lo tiene.
- Longitud de contexto: no disponible; el vocabulario del especialista (8.192 tokens) es muy inferior al del backbone, lo que puede limitar la cobertura léxica al activarlo.
- Navegación web en tiempo real y renderizado de imágenes requieren hooks externos en el host.
- Requiere `trust_remote_code=True` y `custom_code`: introduce una superficie de riesgo al ejecutar código no auditado del autor del repositorio.
- Licencia Apache 2.0: permite uso comercial, modificación y distribución, pero exige mantener atribución a S.P Devs, S.K.S Devs y Qwen/Qwen3-0.6B.
- Sin garantía ("as-is"): el autor declara no asumir responsabilidad por salidas o daños derivados del uso.
- Sesgos conocidos: no disponibles; al entrenarse con FineWeb-Edu, OpenAssistant, TinyStories y Alpaca Cleaned puede heredar sesgos de esos datasets no cuantificados.
- Riesgo de alucinación: inherente a口岸 modelos de menos de 1.000M de parámetros; no se proporcionan tasas de alucinación medidas.
- Trazas de razonamiento (etiquetas think) destiladas: pueden aparecer en las respuestas si el prompt no las controla.
- Repositorio recién publicado (24 de diciembre de 2026), con 291 descargas y 1 like; sin evidencia comunitaria de robustez en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sui742950/Aether-634M-Instruct
- Carpeta de demo incluida: https://huggingface.co/Sui742950/Aether-634M-Instruct/tree/main
- Modelo base Qwen/Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset FineWeb-Edu: https://huggingface.co/HuggingFaceFW/fineweb-edu
- Dataset OpenAssistant/oasst1: https://huggingface.co/OpenAssistant/oasst1
- Dataset TinyStories: https://huggingface.co/roneneldan/TinyStories
- Dataset Alpaca Cleaned: https://huggingface.co/yahma/alpaca-cleaned
