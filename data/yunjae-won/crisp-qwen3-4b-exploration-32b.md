# yunjae-won/CRISP-Qwen3-4B-Exploration-32B

## Resumen

CRISP-Qwen3-4B-Exploration-32B es un ajuste fino del modelo Qwen3-4B de Alibaba, publicado por el usuario yunjae-won como parte del proyecto CRISP (Contrastive Rewards from Instruction-Steered Policies). El modelo se entrena con destilación contrastiva de conocimiento guiada por recompensas: en lugar de imitar directamente a un profesor fuerte, se le pide a Qwen3-32B que explore estrategias alternativas y la recompensa compara sus log-probabilidades por token con las de Qwen3-14B bajo el mismo prompt matemático estándar, de modo que el estudiante aprende a distinguir trayectorias mejores de trayectorias peores.

La relevancia del experimento es metodológica: demuestra que un profesor "peor" (Qwen3-14B) puede usarse como denominador en una recompensa contrastiva para mejorar la destilación de un estudiante pequeño (Qwen3-4B) en tareas de razonamiento matemático. El checkpoint publicado corresponde al paso 50 de entrenamiento y alcanza un 25,01 % de Accuracy@12 de media en cinco benchmarks de competición matemática.

El modelo tiene 4.022.468.096 parámetros (4B), se distribuye en formato safetensors para transformers y está orientado a generación de texto en el dominio matemático. No se especifica licencia ni lista de idiomas en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3-4B; detalles internos no disponibles) |
| Parametros totales | 4.022.468.096 (~4B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-4B, no confirmada) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer denso de 4B parámetros, y se ajusta mediante destilación contrastiva de conocimiento. La recompensa compara, token a token, las log-probabilidades de Qwen3-32B (política numerador) frente a las de Qwen3-14B (política denominador) bajo el prompt matemático estándar. Qwen3-32B explora estrategias alternativas y el estudiante recibe señal de recompensa por preferir las trayectorias del profesor fuerte sobre las del profesor más débil.

El entrenamiento se realizó sobre el split de matemáticas de OpenThoughts (`yunjae-won/openthoughts_math_30k_opsd_split`), con un coeficiente KL β = 5 y 50 pasos de entrenamiento. El checkpoint principal (`main`) apunta a `step-50`; existen tags intermedios cada 10 pasos (`step-10` a `step-50`). El método se describe en el artículo "Let's Fail Step by Step: Better Contrastive Distillation with Reliable Worse Teachers" (arXiv:2612.15491, ICLR 2027).

## Capacidades

- Generación de texto y razonamiento matemático, dominio principal del ajuste.
- Resolución de problemas de competición matemática (AMC, AIME, HMMT) con muestreo múltiple.
- Razonamiento multi-paso implícito en las cadenas matemáticas generadas.
- Modo "thinking" del modelo base: la evaluación del autor se realizó con el pensamiento desactivado, pero no se documenta el comportamiento con etiquetas think activas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Visión, audio u otras modalidades: no disponibles.

## Casos de uso

- Resolución de problemas matemáticos de competición: el modelo está ajustado específicamente para generar soluciones paso a paso en problemas tipo AMC/AIME/HMMT, y su Accuracy@12 de 25,01 % lo hace adecuado como generador de candidatos en pipelines de muestreo múltiple con verificación posterior.
- Generación de datos sintéticos matemáticos: puede producir trayectorias de solución para aumentar datasets de entrenamiento de modelos más pequeños, aprovechando su ajuste sobre OpenThoughts math.
- Investigación en destilación contrastiva: sirve como referencia reproducible para estudiar el efecto de usar profesores "peores" como denominador en recompensas contrastivas, con checkpoints intermedios cada 10 pasos para analizar la evolución del aprendizaje.
- Evaluación comparativa de métodos de destilación: al ser un checkpoint de un método concreto (Exploration 32B), permite comparar frente a otras variantes del proyecto CRISP en el mismo estudiante Qwen3-4B.
- Tutoría matemática interactiva: en entornos conversacionales (el tag `conversational` está presente), puede explicar soluciones paso a paso a estudiantes, aunque sin garantías de corrección verificada.
- Prototipado de razonamiento en entornos con recursos limitados: al ser un modelo de 4B parámetros, puede desplegarse en GPUs de consumo para experimentos de razonamiento matemático sin infraestructura de gran escala.
- Base para ajuste adicional (SFT/RL) en dominios matemáticos específicos: el checkpoint puede servir como inicialización para tareas más restringidas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Accuracy@12 media (AMC23, AIME24, AIME25, HMMT25 Feb, HMMT25 Nov) | 25,01 % (step 50) |
| Configuracion de evaluacion | Thinking desactivado, 12 muestras por problema, temperature 1.0, top-p 1.0, sin top-k, max 16.384 tokens nuevos |

No se han publicado resultados desglosados por benchmark ni comparativas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 8-9 GB solo para pesos, más memoria de contexto (con 16.384 tokens de salida la KV cache añade varios GB adicionales).
- VRAM estimada en cuantización de 8 bits: ~4-5 GB; en 4 bits: ~2,5-3 GB (no se publican cuantizaciones oficiales, pero el modelo base Qwen3-4B es compatible con herramientas estándar).
- GPU recomendadas: A100, H100 o L40S para despliegue en producción; RTX 4090, RTX 3090 o RTX 4080 para inferencia en fp16 con contexto moderado.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más en fp16 para contextos cortos, y en tarjetas de 8 GB con cuantización de 8 bits.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; vLLM, llama.cpp u Ollama no están confirmados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CRISP-Qwen3-4B-Exploration-32B | 4B | No disponible | 25,01 % Accuracy@12 media en 5 benchmarks | No disponible | Hugging Face (yunjae-won) |
| Qwen3-4B (base) | 4B | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion | Hugging Face (Qwen) |
| Qwen3-14B | 14B | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion | Hugging Face (Qwen) |
| Qwen3-32B | 32B | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion | Hugging Face (Qwen) |

Los modelos Qwen3-14B y Qwen3-32B se incluyen porque son las políticas profesor usadas en el entrenamiento; no se dispone de sus resultados en los mismos benchmarks dentro de la información proporcionada.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar si el uso comercial está permitido; conviene consultar la licencia del modelo base Qwen3-4B y contactar con el autor.
- Idioma no documentado: no se garantiza un rendimiento multilingüe más allá de lo heredado de Qwen3-4B.
- Riesgo de alucinación en matemáticas: el modelo está ajustado con recompensas contrastivas sobre un dataset de 30k problemas; puede generar soluciones plausibles pero incorrectas, especialmente fuera de la distribución de competición.
- Evaluación limitada: solo se reporta Accuracy@12 con 12 muestras y thinking desactivado; no hay datos de precisión con una sola muestra ni con modo thinking activo.
- Checkpoint de investigación: 50 pasos de entrenamiento y 0 descargas en el Hub; no hay evidencia de uso en producción ni de validación independiente.
- Contexto de salida: la evaluación usó hasta 16.384 tokens nuevos, lo que implica requisitos de memoria considerables en despliegue.
- Sesgos: no se documentan análisis de sesgos en la información disponible.
- Repositorio de 40,2 GB: el tamaño del repo es muy superior al de los pesos (4B parámetros), probablemente por checkpoints intermedios; hay que tenerlo en cuenta al descargar.

## Enlaces

- Hugging Face: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-Exploration-32B
- Checkpoint step-50: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-Exploration-32B/tree/step-50
- Colección CRISP: https://huggingface.co/collections/yunjae-won/crisp-contrastive-rewards-from-instruction-steered-policies
- Artículo: https://arxiv.org/abs/2612.15491
- Dataset: https://huggingface.co/datasets/yunjae-won/openthoughts_math_30k_opsd_split
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
