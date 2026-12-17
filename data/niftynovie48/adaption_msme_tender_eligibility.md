# niftynovie48/adaption_msme_tender_eligibility

## Resumen

`adaption_msme_tender_eligibility` es un adaptador LoRA (PEFT) entrenado mediante ajuste fino supervisado (SFT) sobre el modelo base `Qwen/Qwen3.5-4B`. Lo publica el usuario `niftynovie48` y ha sido generado con AutoScientist, la plataforma de entrenamiento automatizado de Adaption Labs. El adaptador está especializado en un dominio muy concreto: elegibilidad de licitaciones para pymes (MSME, micro, small and medium enterprises), con datos de entrenamiento repartidos entre material legal (70%) y corporativo-empresarial (30%).

El problema que aborda es el de adaptar un modelo generalista de 4.000 millones de parámetros a una tarea de clasificación y razonamiento jurídico-administrativo muy específica, sin necesidad de reentrenar el modelo completo. Al ser un adaptador de rango bajo (r=16, alpha=32) sobre las proyecciones de atención y MLP, el coste de almacenamiento es mínimo (el repositorio ocupa 0,1 GB) y puede fusionarse con los pesos base para inferencia estándar.

Su relevancia es limitada pero clara: es un ejemplo de adaptación vertical con AutoScientist, útil para quien quiera evaluar el flujo de trabajo de adaptadores LoRA especializados en dominios legales o para reproducir el pipeline sobre datos propios de licitaciones públicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-4B) con adaptador LoRA PEFT |
| Parametros totales | 4B (modelo base); el adaptador LoRA añade un subconjunto reducido de pesos entrenables |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se guarda en FP32; el base admite las cuantizaciones habituales de Qwen3.5-4B) |
| Idiomas soportados | en |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3.5-4B`, un transformer denso de 4.000 millones de parámetros. El entrenamiento emplea LoRA con rango 16, alpha 32, dropout 0 y módulos entrenables `k_proj`, `up_proj`, `o_proj`, `q_proj`, `down_proj`, `v_proj` y `gate_proj`, es decir, las proyecciones de atención y de la MLP. El proceso es SFT en formato de chat, con `train_on_inputs=false`, una época, batch size máximo, learning rate 5e-5, scheduler coseno con 0,5 ciclos, warmup ratio 0,03, weight decay 0 y max_grad_norm 1.

La precisión de entrenamiento fue BF16 en modo mixto, manteniendo los pesos LoRA entrenables como master weights en FP32; el adaptador se guarda directamente desde esos master weights en FP32, sin cuantización. El conjunto de datos consta de 831 filas adaptadas con distribución de dominio legal (70%) y corporativo-empresarial (30%). Se realizaron 5 evaluaciones durante el entrenamiento (`n_evals: 5`). No se documenta uso de RLHF, DPO ni decodificación especulativa.

## Capacidades

- Generación de texto en inglés orientada a consultas sobre elegibilidad de licitaciones para pymes.
- Razonamiento jurídico-administrativo limitado al dominio de contratación pública y cumplimiento normativo empresarial.
- Clasificación y respuesta sobre requisitos de elegibilidad MSME.
- Formato de chat (el adaptador se entrenó con `data_format: chat`).
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.
- No se documenta capacidad multilingüe más allá del inglés declarado en la model card.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Filtrado previo de licitaciones: el adaptador puede evaluar si una pyme cumple los requisitos de elegibilidad de una convocatoria concreta, reduciendo el trabajo manual de revisión de pliegos en inglés.
- Asistencia a consultoras de contratación pública: integrado en un asistente que responde preguntas sobre requisitos legales de licitaciones, aprovechando el 70% de datos legales del entrenamiento.
- Clasificación de documentación corporativa: el 30% de datos empresariales permite tareas de extracción de información societaria relevante para la elegibilidad (tamaño de empresa, sector, certificaciones).
- Prototipado de flujos AutoScientist: sirve como referencia reproducible para equipos que quieran entrenar adaptadores LoRA verticales sobre Qwen3.5-4B con su propia documentación.
- Base para ajuste adicional: al ser un adaptador PEFT fusionable, puede servir de punto de partida para fine-tuning posterior en dominios legales adyacentes.
- Evaluación comparativa de adaptadores: útil como caso de estudio de win rate frente al modelo base en tareas de dominio legal.

## Benchmarks y rendimiento

La model card reporta una única métrica de evaluación: win rate frente al modelo base en el dominio legal.

| Dominio | Win rate vs. modelo base |
|---|---|
| legal | 35% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El win rate del 35% en el dominio legal indica que el adaptador no supera al modelo base en la mayoría de las comparaciones, lo que sugiere una mejora marginal o incluso un posible retroceso en generalización fuera del conjunto de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo base Qwen3.5-4B: aproximadamente 8-9 GB en FP16/BF16, 4-5 GB en cuantización de 4 bits (estimación estándar para un modelo de 4B; no confirmada en la model card).
- El adaptador LoRA añade un coste despreciable (repositorio de 0,1 GB); puede fusionarse con `merge_and_unload()` para eliminar el overhead de PEFT.
- GPU recomendadas: RTX 4090, RTX 3090, A100, H100; cabe en GPUs de consumo con 8 GB o más en cuantización de 4 bits.
- Opciones de despliegue: transformers + peft (según el ejemplo de la model card), vLLM, llama.cpp u Ollama tras fusionar y convertir el modelo base adaptado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adaption_msme_tender_eligibility | 4B (base) + LoRA | no disponible | win rate 35% vs base en legal | other | Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | referencia base | no disponible | Hugging Face |
| Otros adaptadores LoRA sobre Qwen3.5-4B | 4B (base) + LoRA | no disponible | no disponible | variable | Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría; la información proporcionada no incluye benchmarks de modelos comparables.

## Limitaciones y advertencias

- El win rate del 35% frente al modelo base en el dominio legal indica que el adaptador no mejora de forma consistente al modelo base; conviene validar antes de usarlo en producción.
- Entrenado con solo 831 filas, lo que limita la generalización y aumenta el riesgo de sobreajuste al conjunto de datos.
- Idioma limitado al inglés; no se garantiza rendimiento en castellano ni en otros idiomas.
- Licencia "other": no se especifican términos de uso comercial; es necesario consultar los términos del autor y del modelo base Qwen3.5-4B antes de desplegarlo.
- Riesgo de alucinación en respuestas legales: el modelo puede generar requisitos o normativa inexistente; requiere verificación humana en contextos de contratación pública.
- Es un adaptador, no un modelo autónomo: necesita cargarse sobre `Qwen/Qwen3.5-4B` y la librería `peft`.
- No se documentan capacidades de tool calling ni de agentes, lo que limita su integración en pipelines automatizados complejos.
- Sin datos de longitud de contexto ni de cuantizaciones soportadas en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/niftynovie48/adaption_msme_tender_eligibility
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Adaption Labs: https://adaptionlabs.ai
