# WithinUsAI/LFM2.5-1.2B-Thinking.CodexReasoning

## Resumen

LFM2.5-1.2B-Thinking.CodexReasoning es un ajuste fino (fine-tune) del modelo LiquidAI/LFM2.5-1.2B-Thinking, desarrollado por WithinUsAI. Se trata de un modelo de generacion de texto de 1.170 millones de parametros orientado a razonamiento y codigo, entrenado mediante LoRA sobre el modelo base con datos sinteticos de destilacion de trazas de razonamiento y resolucion de problemas provenientes de multiples datasets de terceros.

El modelo emplea un modo de pensamiento permanente (thinking siempre activo) con cuatro niveles de esfuerzo seleccionables mediante la variable `reasoning_effort`: `med`, `high` (por defecto), `xhigh` y `xhyper`. El entrenamiento se realizo en tres fases consecutivas sobre un total de mas de 19.000 ejemplos, con una ventana de contexto de 8192 tokens (los ejemplos que la exceden se descartan, nunca se truncan).

Es relevante porque representa un caso de destilacion de razonamiento hacia un modelo pequeno de 1.2B parametros, lo que permite desplegar capacidades de razonamiento y generacion de codigo en hardware modesto. Sin embargo, el autor advierte explicitamente que las puntuaciones de benchmarks de la model card original corresponden al modelo base, no a este ajuste, hasta que se realice una evaluacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2 (familia Liquid Foundation Model 2), transformer con capas de atencion y convolucion; detalles exactos no disponibles en la informacion proporcionada |
| Parametros totales | 1.170.340.608 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (limite de entrenamiento; los ejemplos mayores se descartan) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos publicados en bfloat16; el modelo base admite cuantizacion GGUF, pero no se confirma para este ajuste) |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (lfm1.0); uso comercial condicionado a un umbral de ingresos de 10 millones de dolares |
| Formato de pesos | safetensors (bfloat16, 2340.7 MB, SHA-256 `63f75fdcc659d348441f0262cdcbfe8b474992b5ea13bf129a5d47efed0accfd`) |

## Arquitectura y entrenamiento

El modelo base es LiquidAI/LFM2.5-1.2B-Thinking, de la familia LFM2 de Liquid AI. El ajuste fino se realizo con LoRA (r=64, alpha=128, dropout=0.05) aplicado a las capas lineales de atencion, convolucion y MLP (`q_proj`, `k_proj`, `v_proj`, `out_proj`, `in_proj`, `w1`, `w2`, `w3`), con el modelo base congelado en fp16 y el adaptador en fp32, fusionado en el modelo completo en bfloat16 en cada guardado. El entrenamiento se ejecuto en Kaggle T4 con `chunked_sdpa` y autocast fp16.

El entrenamiento consta de tres fases: la Fase 1 (330 pasos, 7.610.734 tokens de perdida, 5270 ejemplos) uso datasets de trazas de codigo y razonamiento de TeichAI, Roman1111111, empero-ai y techfren; la Fase 2 (802 pasos, 801.475 tokens de perdida, 12830 ejemplos) uso trazas de depuracion de greghavens, trayectorias de Kazuki1450 y AgentInstruct de zai-org; la Fase 3 (67 pasos, 118.185 tokens de perdida, 1068 ejemplos) uso trayectorias de Kazuki1450 (medium), FlaneAI y FVLabs. La perdida se calcula unicamente sobre el turno final del asistente y `<|im_end|>`, con 58.636 tokens de razonamiento supervisados con perdida activada. Se auditaron 1876 objetivos supervisados sin violaciones de sincronizacion de etiquetas think.

## Capacidades

- Generacion de texto con razonamiento paso a paso mediante modo de pensamiento permanente (etiquetas think siempre presentes, sin modo desactivado).
- Cuatro niveles de esfuerzo de razonamiento seleccionables: `med`, `high` (por defecto), `xhigh` y `xhyper`.
- Generacion de codigo y depuracion, entrenado con trazas de codigo y debugging.
- Resolucion de problemas matematicos con razonamiento numerado y verificacion (datos de FVLabs).
- Soporte de tool calling en formato de herramientas LFM (3383 conjuntos de argumentos JSON procesados durante el entrenamiento).
- Razonamiento agente multi-paso, con trayectorias de agentes (AgentInstruct y trayectorias de Kazuki1450).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Generacion de codigo asistida en entornos con recursos limitados: el modelo puede generar y depurar codigo en una GPU de consumo gracias a sus 1.17B parametros, integrándose en editores o pipelines de revision de codigo.
- Resolucion de problemas matematicos paso a paso: el modo de pensamiento permanente y los datos de destilacion matematica lo hacen adecuado para tareas de razonamiento numerico con verificacion explicita.
- Agentes automatizados de multiples pasos: el soporte de tool calling en formato LFM y las trayectorias de agentes permiten construir flujos donde el modelo invoque herramientas y razone sobre los resultados.
- Destilacion de razonamiento para investigacion: util como punto de partida para estudiar como se transfieren trazas de razonamiento de modelos grandes a modelos pequenos mediante LoRA.
- Prototipado rapido de asistentes conversacionales: el pipeline de text-generation y el formato conversacional permiten desplegar un asistente con contexto de 8192 tokens en hardware modesto.
- Evaluacion comparativa de niveles de esfuerzo: los cuatro modos (`med`, `high`, `xhigh`, `xhyper`) permiten estudiar el compromiso entre latencia y calidad de razonamiento en un mismo modelo.
- Fine-tuning incremental: al ser un ajuste LoRA fusionado sobre un modelo base abierto, sirve como base para nuevos ajustes especificos de dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que las puntuaciones de la model card original describen al modelo base, no a este ajuste fino, hasta que una evaluacion independiente diga lo contrario. Como unico dato de evaluacion se reporta la perdida en un conjunto held-out de 99 ejemplos: 2,3351 antes de la Fase 3 y 1,9925 despues (cambio de -0,3427 nats), y la perdida held-out de la Fase 1 (1,6476 a 1,4406) y de la Fase 2 (2,3226 a 0,6540).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,3 GB en bfloat16 para los pesos; en cuantizacion de 8 bits o 4 bits (si se genera a partir de los pesos bf16) se reduciria a ~1,2 GB y ~0,6 GB respectivamente, aunque no se confirma que existan versiones cuantizadas publicadas.
- GPU recomendadas: el entrenamiento se realizo en Kaggle T4 (16 GB), lo que indica que la inferencia cabe holgadamente en GPUs de consumo.
- Cabe en GPU de consumo: si, en tarjetas con al menos 4 GB de VRAM (por ejemplo, RTX 3050, RTX 4060, GTX 1660) en bfloat16 o fp16.
- Opciones de despliegue: transformers (libreria declarada); el modelo base LFM2 es compatible con llama.cpp y Ollama, pero no se confirma para este ajuste concreto. vLLM y TGI no estan confirmados en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| LFM2.5-1.2B-Thinking.CodexReasoning (este) | 1,17B | 8192 | LFM Open License v1.0 | Ajuste LoRA con thinking permanente y tool calling |
| LiquidAI/LFM2.5-1.2B-Thinking | 1,17B | no disponible | LFM Open License v1.0 | Modelo base; sin el ajuste de razonamiento/codigo |
| Otros modelos de ~1B con razonamiento | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de benchmarks comparativos para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Las puntuaciones de benchmarks de la model card original corresponden al modelo base, no a este ajuste; no hay evaluacion independiente publicada.
- El modo de pensamiento es permanente: no existe modo sin razonamiento, lo que incrementa el coste de tokens en cada generacion.
- Los ejemplos de entrenamiento superiores a 8192 tokens se descartan, no se truncan; el contexto efectivo esta limitado a esa longitud.
- Parte de los datos de entrenamiento son sinteticos (FlaneAI, FVLabs) y la propia dataset card de FlaneAI advierte que puede contener errores de razonamiento no verificados independientemente.
- El dataset FVLabs no declara licencia en su model card, lo que puede afectar a la redistribucion del modelo resultante.
- El dataset FlaneAI tiene licencia GPL-2.0, lo que puede introducir obligaciones de licencia adicionales.
- Licencia LFM Open License v1.0: el uso comercial esta condicionado a un umbral de ingresos de 10 millones de dolares.
- Riesgo de alucinacion inherente a modelos de 1,2B parametros, especialmente en tareas de razonamiento complejo.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; se desconoce el rendimiento fuera del ingles.
- El repositorio ocupa 88,9 GB, lo que sugiere la presencia de archivos adicionales no descritos en la model card (posiblemente checkpoints o datos); el autor indica que solo se conserva el ultimo modelo bf16 completo.

## Enlaces

- Hugging Face: https://huggingface.co/WithinUsAI/LFM2.5-1.2B-Thinking.CodexReasoning
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Thinking
- Paper referenciado (arxiv:2511.23404): https://arxiv.org/abs/2511.23404
- Licencia LFM Open License v1.0: disponible en el archivo LICENSE del repositorio de Hugging Face.
