# roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v2

## Resumen
halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v2 es un adaptador LoRA de ajuste fino supervisado (SFT) sobre el modelo base openai/gpt-oss-20b, desarrollado por el usuario roger33303 en el contexto de la White Circle Halo Competition (pista ft-gpt-oss). El modelo está especializado en una tarea muy concreta: leer la documentación de un sistema de IA, razonar sobre el Reglamento (UE) 2024/1689 (EU AI Act) y devolver un informe JSON estricto de brechas de cumplimiento, con un estado por requisito (met, gap, insufficient_information, not_applicable o not_assessable).

La relevancia del modelo es doble. Por un lado, demuestra la aplicación de la etapa SFT de Deliberative Alignment (aprender a razonar sobre las reglas antes de responder) a un dominio legal regulado. Por otro, es un ejemplo de adaptación de un modelo de 20B parámetros mediante LoRA de rango 64, entrenado con la herramienta Halo 1.3.0 en 2x H200.

Conviene señalar que la propia model card lo describe como un experimento superado: aprendió bien la tarea específica, pero olvidó habilidades generales (entra en bucles con otras peticiones). El modelo presentado finalmente a la competición fue v5 Charlie. Se trata, por tanto, de una ficha de interés técnico y de reproducibilidad, no de un modelo para producción general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) heredada de gpt-oss-20b; adaptador LoRA (PEFT) sobre atención y expertos |
| Parámetros totales | 20B (modelo base); el adaptador LoRA añade un conjunto reducido de parámetros entrenables |
| Parámetros activos | No disponible (el modelo base gpt-oss-20b es MoE; el número de activos no se indica en la información proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (el adaptador se distribuye en safetensors; el base admite las cuantizaciones habituales de gpt-oss-20b) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base openai/gpt-oss-20b |

## Arquitectura y entrenamiento
El modelo es un adaptador LoRA sobre openai/gpt-oss-20b, un transformer con mezcla de expertos. El adaptador usa rango 64 y alpha 128 aplicado a las capas de atención y a los expertos; además, se entrenan por completo embed_tokens, lm_head y el router. El entrenamiento se realizó con Halo 1.3.0 sobre 2x H200 (job de HF Jobs 6b132ed9), con learning rate 1e-4 y el checkpoint-75 seleccionado por menor pérdida de evaluación (0.3105).

El método sigue la etapa SFT de Deliberative Alignment (arXiv 2412.16339): el modelo aprende a razonar sobre las reglas del EU AI Act en su canal de análisis (etiquetas think) antes de emitir el informe JSON. Los datos de entrenamiento provienen del dataset charlie-halo/halo-eu-ai-act-gap-dataset-sft (tag v1.0.0). Esta v2 corrige la plantilla respecto a v1, de modo que el canal de análisis queda efectivamente entrenado, lo que mejora la tarea pero provoca olvido catastrófico de habilidades generales.

## Capacidades
- Evaluación de brechas de cumplimiento del EU AI Act: determina si un sistema es de alto riesgo bajo el artículo 6 y qué requisitos le aplican.
- Razonamiento legal estructurado en el canal de análisis (etiquetas think) antes de responder.
- Generación de informes JSON estrictos con un estado por requisito: met, gap, insufficient_information, not_applicable o not_assessable.
- Procesamiento de documentación de sistemas de IA como entrada.
- Capacidad multilingüe: limitada al inglés según la model card.
- Tool calling, function calling y comportamiento agéntico: no disponible en la información proporcionada.
- Habilidades generales (conversación abierta, MMLU, otras tareas): degradadas; el modelo entra en bucles con peticiones fuera de dominio.

## Casos de uso
- Auditoría interna de cumplimiento del EU AI Act: el modelo recibe la documentación de un sistema de IA y devuelve un informe de brechas con estado por requisito, útil como primera pasada antes de la revisión humana.
- Clasificación de riesgo regulatorio: evalúa si un sistema cae en la categoría de alto riesgo del artículo 6 y qué obligaciones le vinculan, agilizando el triaje legal.
- Generación de checklists de cumplimiento: produce listas estructuradas de requisitos con estado met/gap para equipos de compliance.
- Investigación sobre Deliberative Alignment: sirve como referencia reproducible de la etapa SFT aplicada a dominios legales regulados.
- Reproducción de experimentos: al documentar hiperparámetros, checkpoint y dataset, permite replicar el pipeline con Halo.
- Docencia y formación en regulación de IA: ilustra cómo un modelo razona sobre un reglamento y estructura su evaluación.
- Base para ajustes posteriores: sus pesos pueden servir de punto de partida para variantes que recuperen habilidades generales (como las v4 o v5 del mismo autor).

## Benchmarks y rendimiento
Resultados declarados por el autor (no verificados):

| Tarea | Dataset / split | Métrica | Valor |
|---|---|---|---|
| EU AI Act gap assessment | EU AI Act Gap Cases, test | Task score | 0.857 |
| EU AI Act gap assessment | EU AI Act Gap Cases, eval | Task score | 0.871 |

Contexto comparativo de la tabla de runs del autor (misma metodología): el modelo base gpt-oss-20b obtiene 0.411 en test; v5 Charlie, 0.887; v6 Alpha, 0.891. En MMLU, la v2 no pudo medirse de forma fiable por los bucles; en AIReg-Bench solo se parsearon 3 de 120 respuestas (kappa -0.286). El propio autor advierte que las puntuaciones de test son algo optimistas porque el split se usó durante la selección.

## Requisitos de hardware
- El adaptador LoRA es ligero, pero requiere cargar el modelo base gpt-oss-20b completo para inferencia.
- VRAM estimada: no disponible de forma explícita; depende de la cuantización del base (un 20B en BF16 ronda los 40 GB de pesos, y en cuantizaciones de 4-8 bits baja sustancialmente).
- GPU de referencia usadas por el autor: 2x H200 para el entrenamiento; 1x H200 para la evaluación con vLLM.
- GPU consumer: no confirmado en la información proporcionada; dependerá de la cuantización del base.
- Despliegue: vLLM (usado por el autor, con temperature 0.3, reasoning_effort low y max_tokens 16000); otras opciones no confirmadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Task score (test) | MMLU test | Licencia |
|---|---|---|---|---|---|
| halo-...-v2 (este) | 20B (LoRA) | No disponible | 0.857 | no fiable (bucles) | Apache 2.0 |
| gpt-oss-20b (base) | 20B | No disponible | 0.411 | 0.840 | Apache 2.0 |
| halo-...-v5 Charlie | 20B (LoRA) | No disponible | 0.887 | 0.794 | Apache 2.0 |
| halo-...-v6 Alpha | 20B (LoRA) | No disponible | 0.891 | 0.670 | Apache 2.0 |

La comparativa más pertinente es con las otras variantes del mismo autor: v5 Charlie y v6 Alpha superan a v2 en la tarea y conservan mejor las habilidades generales, por lo que v2 queda como experimento intermedio.

## Limitaciones y advertencias
- Olvido catastrófico: el modelo entra en bucles con peticiones fuera de dominio; MMLU no medible de forma fiable y solo 3 de 120 respuestas parseables en AIReg-Bench.
- Modelo superado: el autor indica explícitamente que la versión presentada es v5 Charlie, no esta v2.
- Puntuaciones de test optimistas: el split de test se usó durante la selección de variantes y del prompt profesor.
- Riesgo de alucinación legal: las evaluaciones de cumplimiento deben validarse por revisión humana; el modelo no sustituye asesoramiento jurídico.
- Idioma limitado al inglés, lo que restringe su uso en contextos en castellano.
- Sesgos: no documentados en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero la calidad fuera de la tarea específica es insuficiente para producción general.
- Requiere el modelo base openai/gpt-oss-20b y su licencia correspondiente.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v2
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Dataset SFT: https://huggingface.co/datasets/charlie-halo/halo-eu-ai-act-gap-dataset-sft
- Dataset de casos: https://huggingface.co/datasets/charlie-halo/halo-eu-ai-act-gap-cases
- Paper Deliberative Alignment: https://arxiv.org/abs/2412.16339
- Repositorio Halo: https://github.com/whitecircle/halo
- Writeup (Space): https://huggingface.co/spaces/charlie-halo/charlie-eu-ai-act-gap-auditor
- Modelo presentado (v5 Charlie): https://huggingface.co/charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5c
