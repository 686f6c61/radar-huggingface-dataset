# uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft14000-opd880-lora

## Resumen

Qwen2.5-0.5B-Instruct-xlam-mixed-sft14000-opd880-lora es un adaptador LoRA desarrollado por Uygar Kurt que especializa el modelo base Qwen/Qwen2.5-0.5B-Instruct en tool calling estructurado y en la capacidad de abstenerse cuando las herramientas ofrecidas no son relevantes. El adaptador se entrena en dos fases: primero 14.000 actualizaciones de supervised fine-tuning (SFT) y después 880 actualizaciones de on-policy distillation (OPD), usando como profesor congelado Qwen/Qwen2.5-3B-Instruct. El resultado es un adaptador que se carga sobre el modelo base original sin necesidad de mantener el adaptador SFT intermedio.

El modelo resuelve un problema concreto en el ámbito del function calling: no solo generar llamadas a herramientas con el nombre y los argumentos correctos, sino también decidir cuándo ninguna herramienta disponible es adecuada y abstenerse de invocarla. Esto es relevante para pipelines de agentes donde una llamada errónea o forzada introduce fallos en cascada. El entrenamiento se realizó sobre el dataset uygarkurt/xlam-tool-calling-mixed y el conjunto completo de pesos ocupa un repositorio de 0,0 GB (solo adaptador).

Por su tamaño (0,5B parámetros en el base) y su naturaleza de adaptador PEFT, está pensado para experimentación rápida y despliegue en hardware modesto, incluyendo GPU de consumo. La model card reporta métricas específicas de tool calling (xLAM ETC, xLAM FNA, BFCL single-turn) y de relevancia/irrelevancia de herramientas, lo que permite evaluar el compromiso entre precisión de llamada y abstención.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | 0,5B en el modelo base; el adaptador LoRA añade un número no especificado de parámetros entrenables |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base Qwen2.5-0.5B-Instruct soporta hasta 32.768 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantización depende del modelo base y del runtime) |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only de la familia Qwen2.5. El entrenamiento se realizó con Post-Training Lab (repositorio del autor) en dos etapas sobre el dataset uygarkurt/xlam-tool-calling-mixed. La primera etapa consistió en 14.000 actualizaciones de SFT (2,2 horas de training loop). La segunda etapa continuó el adaptador SFT con 880 actualizaciones de on-policy distillation (0,3 horas), donde el estudiante aprende de las probabilidades por token del profesor congelado Qwen/Qwen2.5-3B-Instruct sobre sus propias respuestas generadas. El tiempo total de training loop reportado es de 2,5 horas, excluyendo carga de modelo, preparación de datos y evaluación externa.

La innovación técnica destacable es la combinación de SFT con OPD para afinar el comportamiento de abstención: el profesor de 3B guía al estudiante de 0,5B en la distribución de tokens, lo que según la evaluación mejora la relevancia de las llamadas (de 83,33% a 100,00%) a costa de reducir la precisión de irrelevancia (de 66,40% a 29,77%). No se documentan en la información disponible detalles sobre el número total de tokens de entrenamiento, la composición exacta del dataset ni el uso de RLHF/DPO.

## Capacidades

- Generación de texto conversacional en inglés sobre el modelo base Qwen2.5-0.5B-Instruct.
- Tool calling estructurado: generación de llamadas a funciones con nombre y argumentos, evaluado con xLAM ETC (exact tool-call accuracy) y xLAM FNA (function-name accuracy).
- Abstención ante herramientas irrelevantes: capacidad entrenada explícitamente para no invocar funciones cuando las ofrecidas no son adecuadas (métricas de Relevance e Irrelevance).
- Soporte de function calling de un solo turno, evaluado con subconjuntos de BFCL-v3 single-turn.
- Capacidades generales heredadas del base: razonamiento básico, matemáticas e instrucciones (medidas con MMLU, MATH-500 e IFEval), con rendimiento limitado por el tamaño de 0,5B.
- Capacidades multilingües: limitadas al inglés según la model card.
- No se documentan capacidades de visión, audio ni modo thinking explícito.

## Casos de uso

- Agentes de function calling con abstención: el adaptador puede integrarse en un orquestador de herramientas donde, ante una consulta del usuario, decida si alguna de las funciones disponibles es aplicable o si debe responder sin invocar ninguna. La métrica de Relevance del 100,00% en el conjunto de evaluación lo hace adecuado para escenarios donde una llamada forzada es costosa.
- Enrutamiento de consultas en atención al cliente: clasificar la intención del usuario y mapearla a una API interna (consulta de pedido, cambio de dirección, etc.), absteniéndose cuando la consulta queda fuera del catálogo de acciones disponibles.
- Prototipado rápido de pipelines de agentes: al ser un adaptador de 0,5B, permite iterar sobre lógica de tool calling en una GPU de consumo antes de escalar a modelos mayores.
- Evaluación de estrategias de post-entrenamiento: sirve como caso de estudio reproducible de SFT + OPD sobre un dataset mixto de tool calling, útil para investigadores que comparan métodos de destilación on-policy.
- Extracción de parámetros estructurados: dado un esquema de función y un texto libre, generar la llamada JSON con los argumentos correctos, aprovechando la alta función-name accuracy (96,35%) reportada.
- Filtrado de herramientas en sistemas multi-herramienta: en un entorno con decenas de funciones registradas, usar el modelo como primer filtro para descartar herramientas irrelevantes antes de un modelo mayor.
- Docencia y experimentación con PEFT: el repositorio documenta tiempos de entrenamiento (2,5 horas totales) y métricas por etapa, lo que lo hace útil como ejemplo práctico de fine-tuning con LoRA en hardware limitado.

## Benchmarks y rendimiento

Resultados reportados en la model card (porcentajes; la primera fila es el adaptador SFT inicial y la segunda el adaptador SFT + OPD final):

| Checkpoint | MMLU | MATH-500 | IFEval | xLAM ETC | xLAM FNA | BFCL single-turn FC | Relevance | Irrelevance |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| SFT 14.000 (adaptador inicial) | 38,04% | 18,40% | 29,02% | 82,95% | 97,76% | 56,19% | 83,33% | 66,40% |
| SFT + OPD 880 (este adaptador) | 38,23% | 16,40% | 28,47% | 81,58% | 96,35% | 58,74% | 100,00% | 29,77% |

Notas de la model card: las puntuaciones xLAM usan el split de test del dataset mixto con 2.546 ejemplos evaluados y 743 omitidos por el límite de 640 tokens de prompt. BFCL single-turn FC agrega subconjuntos seleccionados de BFCL-v3; Relevance e Irrelevance corresponden a subconjuntos seleccionados de relevancia. IFEval usa prompt-level strict accuracy. Las evaluaciones xLAM se realizaron con scripts propios de Post-Training Lab. No se proporcionan comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,5B en fp16 requiere aproximadamente 1 GB de pesos; en cuantización de 4 bits, por debajo de 1 GB. El adaptador LoRA añade una sobrecarga pequeña no cuantificada en la model card.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM puede ejecutar el modelo base en fp16; GPU de consumo como RTX 3060, RTX 4060, RTX 4090 son suficientes. Para entrenamiento, la model card indica que el post-entrenamiento se realizó en una GPU de consumo (título del paper: "Specializing a Small Language Model on a Consumer GPU").
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPU consumer modernas.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador; llama.cpp y Ollama son viables tras fusionar el adaptador con el base y convertir a GGUF; vLLM y TGI son compatibles con el modelo base, aunque la carga de adaptadores LoRA depende de la versión y configuración.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen2.5-0.5B + LoRA) | 0,5B | no disponible | Sí, con abstención entrenada | no disponible | Hugging Face (PEFT) |
| Qwen/Qwen2.5-0.5B-Instruct (base) | 0,5B | hasta 32.768 tokens según documentación del base | Sí, genérico | Apache 2.0 según el modelo base | Hugging Face |
| Qwen/Qwen2.5-3B-Instruct (profesor) | 3B | hasta 32.768 tokens según documentación del base | Sí, genérico | Apache 2.0 según el modelo base | Hugging Face |
| Adaptador SFT 14.000 (versión previa del autor) | 0,5B | no disponible | Sí, sin OPD | no disponible | Hugging Face (PEFT) |

No se dispone de comparaciones directas de rendimiento con otros adaptadores de tool calling en la información proporcionada.

## Limitaciones y advertencias

- El adaptador prioriza la relevancia (100,00%) a costa de la irrelevancia (29,77%): tiende a considerar relevantes herramientas que no lo son, lo que puede provocar llamadas incorrectas en producción. Es un compromiso explícito del entrenamiento OPD.
- El rendimiento en tareas generales es bajo por el tamaño del base: MMLU 38,23%, MATH-500 16,40% e IFEval 28,47%. No es adecuado para razonamiento complejo ni matemáticas.
- El modelo solo declara soporte de inglés; el rendimiento en castellano u otros idiomas no está evaluado.
- Riesgo de alucinación inherente a un modelo de 0,5B, especialmente en la generación de argumentos de funciones y en consultas fuera del dominio de entrenamiento.
- La licencia no está especificada en la model card; antes de uso comercial debe verificarse la licencia del modelo base Qwen2.5-0.5B-Instruct y del adaptador con el autor.
- Las evaluaciones xLAM omiten 743 ejemplos por el límite de 640 tokens de prompt, lo que puede sesgar las métricas hacia consultas cortas.
- Las métricas BFCL y de relevancia son agregados específicos del estudio, no comparables directamente con los números oficiales de BFCL.
- Al ser un adaptador PEFT, requiere cargar el modelo base Qwen/Qwen2.5-0.5B-Instruct; no es un modelo autónomo.
- El repositorio tiene 46 descargas y 0 likes en el momento de la consulta, lo que indica validación comunitaria muy limitada.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft14000-opd880-lora
- Adaptador SFT previo: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft14000-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Modelo profesor: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Dataset: https://huggingface.co/datasets/uygarkurt/xlam-tool-calling-mixed
- Repositorio de entrenamiento: https://github.com/uygarkurt/post-training-lab
- Paper: https://doi.org/10.21203/rs.3.rs-11540864/v1
