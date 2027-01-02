# qbz506/nyaya-deepseek-8b-stage1

## Resumen
`nyaya-deepseek-8b-stage1` es un adaptador LoRA (stage 1 de un pipeline SFT) publicado por el usuario `qbz506` sobre el modelo base `unsloth/deepseek-r1-distill-llama-8b-bnb-4bit`, una destilación de DeepSeek-R1 sobre la arquitectura Llama de 8B parámetros en cuantización de 4 bits. El adaptador está pensado para ajuste supervisado (SFT) orientado a razonamiento epistémico siguiendo el marco de la lógica india Navya-Nyaya, según la model card y el paper asociado "Pramana: Fine-Tuning Large Language Models for Epistemic Reasoning through Navya-Nyaya" (Sathish, 2026, arXiv:2604.04937).

El modelo se enmarca en el proyecto de investigación TechNektar y su relevancia radica en ser un experimento reproducible de ajuste de un modelo de razonamiento abierto de 8B para una tarea filosófica muy específica: estructurar argumentaciones epistémicas con las categorías de la escuela Navya-Nyaya. Al ser un adaptador PEFT sobre un cuantizado de 4 bits, el coste computacional de entrenamiento e inferencia es muy bajo, lo que lo hace accesible para experimentación en GPUs de consumo.

Conviene señalar que la información publicada es mínima: no constan detalles del dataset de entrenamiento, hiperparámetros, licencia explícita, idiomas declarados ni resultados de benchmarks. El repositorio ocupa 0,7 GB y corresponde a un checkpoint intermedio ("stage 1") de un proceso de ajuste. El ejemplo de la model card usa `model="None"` como marcador de posición, y el autor no explicita el nombre exacto del adaptador para cargarlo en un pipeline estándar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base: DeepSeek-R1 distill sobre Llama-8B); adaptador LoRA/PEFT |
| Parámetros totales | 8B en el modelo base (no disponible el número exacto del adaptador LoRA) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base, no declarada en la ficha) |
| Tipos de cuantización | Base en 4 bits (bnb-4bit); adaptador en safetensors |
| Idiomas soportados | No disponible (no declarados) |
| Licencia | No disponible (la model card usa el marcador `licence: license` sin concretar; la del modelo base tampoco se detalla en la información disponible) |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento
El adaptador se construye sobre `deepseek-r1-distill-llama-8b`, una destilación de DeepSeek-R1 sobre el decoder-only tipo Llama de 8B parámetros, cargada por Unsloth en cuantización de 4 bits (formatos bnb-4bit). Sobre esa base se ha aplicado un ajuste LoRA con SFT, gestionado con TRL 0.26.1, PEFT 0.18.1, Transformers 5.0.0 y PyTorch 2.10 (build nv25.11 de NVIDIA), según las versiones de framework declaradas.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas adicionales de RLHF o DPO. El propio nombre del checkpoint ("stage1") sugiere que es una primera fase de una cadena de ajuste; no se documentan las fases posteriores en la información disponible. La referencia al paper Pramana indica que el objetivo de la etapa es el razonamiento epistémico bajo la lógica Navya-Nyaya. Tampoco se describen innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.).

## Capacidades
- Generación de texto conversacional (pipeline `text-generation`) heredada del modelo base destilado de DeepSeek-R1.
- Razonamiento en cadena de pensamiento: el modelo base emite cadenas de razonamiento; la model card cita las etiquetas think como referencia del formato esperado, sin confirmar cómo las maneja el adaptador.
- Ajuste específico para argumentación epistémica estilo Navya-Nyaya según el paper asociado.
- Soporte multilingüe: no disponible en la información publicada.
- Tool calling / function calling: no documentado en la ficha del adaptador; el modelo base tampoco lo declara aquí.
- Soporte de agentes y razonamiento multi-paso: no documentado específicamente; hereda lo que aporte la destilación de R1.

## Casos de uso
- **Investigación en lógica india y razonamiento epistémico**: usar el adaptador para generar argumentos estructurados con categorías Navya-Nyaya y evaluar hasta qué punto un modelo de 8B puede reproducir patrones de inferencia filosófica. Es el caso de uso directo del paper Pramana.
- **Experimentación educativa en filosofía india**: construir un tutor conversacional que explique distinciones de percepción, inferencia y testimonio en la tradición Navya-Nyaya, aprovechando el razonamiento en cadena del modelo base para pasar a paso las inferencias.
- **Reproducción y comparación de pipelines SFT**: como checkpoint intermedio reproducible con TRL/PEFT, sirve para medir el efecto de la primera etapa de ajuste frente al modelo base y frente a etapas posteriores del mismo proyecto.
- **Prototipado de asistentes conversacionales especializados**: dado el bajo tamaño (8B + adaptador), puede desplegarse en una sola GPU de consumo para demos locales de chat temático, con la advertencia de que la calidad final no está documentada.
- **Generación de datasets sintéticos de razonamiento**: usar el adaptador para etiquetar o generar pares de pregunta-respuesta con estructura epistémica controlada, que después se filtren manualmente y alimenten etapas posteriores de entrenamiento.
- **Evaluación de deriva respecto al base**: comparar respuestas del adaptador contra `deepseek-r1-distill-llama-8b` en consultas generales para ver cuánto se aleja de las capacidades originales tras el ajuste, un experimento de interés práctico cuando se hace fine-tuning muy específico.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- **VRAM estimada (inferencia)**: con el modelo base en 4 bits (bnb-4bit) y el adaptador LoRA en safetensors, el espacio de pesos ronda los 5-6 GB; con overhead de activaciones y contexto, una estimación razonable es 8-10 GB de VRAM según longitud de contexto y batch.
- **GPU recomendadas**: cabe en GPUs de consumo como RTX 4090, RTX 4080, RTX 3090 o incluso RTX 3080/4060 Ti 16 GB si se mantiene 4 bits y contexto moderado; para mayor margen, A100 40GB, H100 o L40S permiten batches largos y cuantización superior.
- **Consumer GPU**: sí cabe, fundamentalmente modelos con 12 GB o más en 4 bits; en 8 GB hay riesgo de OOM con contextos largos.
- **Opciones de despliegue**: transformers + PEFT (carga del adaptador sobre el base), vLLM (con soporte PEFT y cuantización bnb-4bit), TGI, Text Generation Inference; para GGUF haría falta fusionar el adaptador en el base y convertir, no disponible directamente como artefacto.
- **Latencia y throughput**: no disponibles en la información publicada; el orden de magnitud será el de un Llama-8B en 4 bits, pero no hay cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `qbz506/nyaya-deepseek-8b-stage1` | 8B (LoRA sobre base 4 bits) | No disponible | No disponible | No disponible | Hugging Face (2 descargas, 0 likes) |
| `deepseek-ai/DeepSeek-R1-Distill-Llama-8B` (base de destilación) | 8B | 128K típicamente declarados en la serie R1-Distill (dato no verificado en esta ficha) | Benchmark público de DeepSeek-R1 (no reproducido aquí) | MIT (licencia del modelo base, no confirmada en la ficha del adaptador) | Hugging Face |
| `unsloth/deepseek-r1-distill-llama-8b-bnb-4bit` (base directa del adaptador) | 8B en 4 bits | Heredado del base | Similar al anterior con pérdida ligada a 4 bits | La del modelo del que deriva | Hugging Face |

No hay benchmarks propios del adaptador ni otros modelos Navya-Nyaya con el mismo propósito disponibles para comparar en la información proporcionada.

## Limitaciones y advertencias
- **Datos muy escasos**: no hay dataset documentado, ni hiperparámetros, ni métricas; la evaluación del resultado es responsabilidad del usuario.
- **Riesgo de alucinación**: al ser un fine-tuning muy específico sobre un modelo de 8B, el riesgo de respuestas plausibles pero incorrectas en conceptos filosóficos es alto; conviene validar con especialistas.
- **Idiomas no declarados**: la ficha no indica los idiomas de entrenamiento; si el dataset era inglés, el rendimiento en castellano u otras lenguas puede degradarse sin aviso.
- **Licencia ambigua**: la model card usa el marcador genérico `licence: license`, no la del modelo base; antes de uso comercial hay que verificar la licencia del destilado original (habitualmente MIT u otras según DeepSeek) y el paper para confirmar términos de uso.
- **Checkpoint intermedio**: el nombre "stage1" sugiere que no es el modelo final del proyecto; no debería usarse como versión definitiva sin conocer las etapas restantes.
- **Ejemplo de uso incompleto**: la model card muestra `model="None"` en el pipeline de transformers, lo que indica que el autor no ha publicado el nombre de carga del adaptador; habrá que cargarlo con `PeftModel` o fusionarlo manualmente.
- **Tamaño del adaptador**: 0,7 GB es compatible con un LoRA sobre capas de atención/MLP, pero no se especifica el rango, módulos objetivo ni si se entrenó en bf16/fp16.
- **Poca tracción**: 2 descargas y 0 likes indican un modelo sin validación comunitaria.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/qbz506/nyaya-deepseek-8b-stage1
- Modelo base: https://huggingface.co/unsloth/deepseek-r1-distill-llama-8b-bnb-4bit
- Paper Pramana: https://arxiv.org/abs/2604.04937
- Resumen en TechNektar: https://www.technektar.com/research/pramana/
- Organización TechNektar: https://www.technektar.com/
- Repositorio TRL (framework de entrenamiento): https://github.com/huggingface/trl
