# Thox-ai/thox-mini-3b-facts-hard-lora

## Resumen

`thox-mini-3b-facts-hard-lora` es un adaptador LoRA (PEFT) de rango 64 y alpha 128 entrenado por Thox-ai mediante SFT sobre datos propios de "hard facts" para su linea Mini. No es un modelo independiente: se aplica sobre el checkpoint base `meta-llama/Llama-3.2-3B-Instruct` y hereda de este su arquitectura transformer decoder-only de 3.210 millones de parámetros y su ventana de contexto de 128.000 tokens.

El adaptador está pensado para reforzar la fidelidad factual dentro del alcance definido por THOX, no para mejorar capacidades generales: fuera de ese dominio el comportamiento es el del modelo base. La model card lo describe como un artefacto de uso interno y remite al build de publicación `Thox-ai/ThoxMini-3B` como versión de release.

Su relevancia práctica es limitada pero concreta: sirve como ejemplo de adaptación paramétrica eficiente (PEFT) sobre un modelo de 3B para especialización factual, y permite evaluar el coste real de mantener adaptadores separados frente a un fine-tuning completo. Con 5 descargas y 0 likes en el Hub, no hay evidencia pública de adopción ni de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.2 3B Instruct); adaptador LoRA r=64, alpha=128 |
| Parametros totales | 3.210 millones en el modelo base; el adaptador LoRA añade una fracción no especificada (no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada del base Llama 3.2 3B Instruct) |
| Tipos de cuantizacion | No disponible en la model card; el adaptador puede combinarse con cuantizaciones del base (4-bit, 8-bit) vía bitsandbytes, aunque no está documentado por el autor |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); tamaño del repo 33,9 GB |

## Arquitectura y entrenamiento

El adaptador se monta sobre Llama 3.2 3B Instruct, un transformer decoder-only con atención por ventanas deslizantes y RoPE, 3.210 millones de parámetros y contexto nativo de 128.000 tokens. El adaptador es un LoRA de rango 64 con alpha 128, lo que da una escala efectiva de 2 sobre las matrices de bajo rango inyectadas en las capas lineales del base.

El entrenamiento es SFT (supervised fine-tuning) sobre el conjunto de datos "THOX hard-facts" de la línea Mini. La model card no detalla el número de tokens, la composición del dataset, la duración del entrenamiento ni si hubo etapas de preferencia (RLHF/DPO). Tampoco se documenta ninguna innovación técnica adicional (decodificación especulativa, atención lineal, etc.). El resultado es un adaptador de especialización factual, no un modelo nuevo.

## Capacidades

- Generación de texto conversacional en inglés, heredada del base Llama 3.2 3B Instruct.
- Refuerzo de fidelidad factual dentro del alcance de los datos "hard facts" de THOX.
- Razonamiento, matemáticas y generación de código en el nivel del modelo base, no mejorados por el adaptador.
- Soporte de tool calling y function calling según las capacidades del base (Llama 3.2 3B Instruct soporta llamadas a herramientas, aunque el adaptador no lo documenta específicamente).
- Capacidades multilingües limitadas al inglés según la etiqueta `language: en` de la model card.
- No se documentan modos de razonamiento extendido (thinking), visión, audio ni otras capacidades especiales.

## Casos de uso

- **Evaluación de adaptadores PEFT en pipelines de investigación**: cargar el LoRA con `PeftModel.from_pretrained` sobre el base y medir la deriva de respuestas factuales frente al modelo sin adaptador, para cuantificar el efecto del SFT en dominios acotados.
- **Prototipado de asistentes de dominio factual**: usar el adaptador en un asistente interno que responda consultas sobre un conjunto cerrado de hechos, aprovechando el contexto de 128.000 tokens del base para incluir documentación extensa en el prompt.
- **Comparación de estrategias de especialización**: contrastar el coste y el rendimiento de un LoRA r=64 frente a un fine-tuning completo sobre Llama 3.2 3B, usando este adaptador como referencia reproducible.
- **Integración en pipelines de generación con contexto largo**: desplegar el base con el adaptador en tareas de resumen o extracción sobre documentos extensos en inglés, donde el contexto de 128.000 tokens es el factor habilitante.
- **Base para adaptadores derivados**: servir como punto de partida para entrenar LoRAs adicionales sobre el mismo base sin tocar los pesos originales, manteniendo versionado separado de especializaciones.
- **Investigación sobre fidelidad factual y alucinación**: emplear el adaptador como caso de estudio de hasta qué punto el SFT sobre hechos reduce la alucinación fuera del dominio entrenado, dado que la model card advierte que fuera de alcance el comportamiento sigue al base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no hay resultado "THOX GATE49" publicado para este adaptador y no incluye métricas de MMLU, HumanEval, GSM8K ni de fidelidad factual.

## Requisitos de hardware

- **VRAM para inferencia**: el base Llama 3.2 3B en fp16 requiere aproximadamente 6,5 GB de VRAM para pesos, más overhead de KV cache; en cuantización 4-bit (bitsandbytes) baja a unos 2,5-3 GB. El adaptador LoRA añade una cantidad marginal (del orden de decenas de MB a pocos cientos de MB, no especificada).
- **GPU recomendadas**: cualquier GPU con al menos 8 GB de VRAM para fp16 (RTX 3060 Ti, RTX 4060, RTX 4070); A100, H100 o L40S para despliegues con batch alto y contexto largo.
- **Consumer GPU**: sí, cabe en GPUs de consumo con 8 GB o más en fp16 y desde 4 GB en 4-bit.
- **Opciones de despliegue**: el adaptador se carga con PEFT sobre `transformers`; para serving se puede fusionar con el base (`merge_and_unload`) y desplegar con vLLM, TGI o llama.cpp tras conversión a GGUF. Ollama no soporta adaptadores PEFT directamente, pero sí el base fusionado.
- **Latencia y throughput**: no disponibles; no hay mediciones publicadas para este adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| thox-mini-3b-facts-hard-lora | 3,2B (base) + LoRA r=64 | 128.000 | Adaptador PEFT sobre Llama 3.2 3B Instruct | Llama 3.2 Community | Público en HF, 5 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128.000 | Modelo completo | Llama 3.2 Community | Público en HF, ampliamente adoptado |
| Thox-ai/ThoxMini-3B | No disponible | No disponible | Build de release de THOX Mini | Llama 3.2 Community (según la card del adaptador) | Público en HF |
| Qwen2.5-3B-Instruct | 3,1B | 32.768 | Modelo completo | Apache 2.0 | Público en HF |

La comparativa relevante es frente al propio base: el adaptador no cambia el tamaño ni el contexto, solo especializa el comportamiento en el dominio de hechos de THOX. Frente a alternativas de tamaño similar como Qwen2.5-3B-Instruct, la diferencia principal es la licencia (Apache 2.0 frente a Llama 3.2 Community) y el contexto (32.768 frente a 128.000 tokens).

## Limitaciones y advertencias

- **Alcance restringido**: es un adaptador de hechos, no un modelo general; fuera del dominio de los datos THOX el comportamiento es el del base, sin garantía de mejora.
- **Sin evaluación publicada**: no hay resultados de benchmarks ni de THOX GATE49, por lo que no se puede verificar empíricamente la mejora factual.
- **Idioma único**: solo inglés según la model card; el rendimiento en castellano no está documentado.
- **Riesgo de alucinación**: heredado del base; el SFT sobre hechos no elimina la generación de contenido incorrecto fuera del conjunto entrenado.
- **Licencia**: Llama 3.2 Community License, con las restricciones de uso comercial y atribución ("Built with Llama") que establece dicho texto legal.
- **Estado del repositorio**: la model card original lo describe como adaptador interno y no como artefacto de release; el aviso de visibilidad indica que el repositorio es público desde diciembre de 2026, pero las condiciones de uso y licencia siguen aplicando.
- **Tamaño del repo**: 33,9 GB, inusualmente alto para un adaptador LoRA, lo que sugiere que el repositorio puede contener artefactos adicionales no documentados; conviene revisar el contenido antes de descargarlo.
- **Adopción nula**: 5 descargas y 0 likes; sin comunidad ni soporte documentado.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/Thox-ai/thox-mini-3b-facts-hard-lora
- Build de release de THOX Mini: https://huggingface.co/Thox-ai/ThoxMini-3B
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Librería PEFT: https://github.com/huggingface/peft
