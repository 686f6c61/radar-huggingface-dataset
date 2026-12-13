# shakku-2007/adaption_ad_dark_pattern_eval_augment

## Resumen

`adaption_ad_dark_pattern_eval_augment` es un adaptador LoRA (PEFT) entrenado sobre el modelo base `Qwen/Qwen3.5-2B`. Lo publica el usuario `shakku-2007` y ha sido generado con AutoScientist, la herramienta de ajuste supervisado (SFT) de Adaption Labs. Su propósito declarado es el ajuste sobre el conjunto de datos `ad_dark_pattern_eval` en su variante aumentada, orientado a la evaluación y el tratamiento de patrones oscuros ("dark patterns") en contextos publicitarios y de marketing.

El adaptador no es un modelo autónomo: requiere cargar el modelo base Qwen3.5-2B y aplicar los pesos LoRA encima (o fusionarlos con `merge_and_unload`). El repositorio ocupa 0,2 GB y contiene únicamente los pesos del adaptador en formato safetensors, con la configuración PEFT correspondiente.

Por su naturaleza (adaptador de 2B parámetros base, entrenado sobre 33.684 filas y con una tasa de victoria del 44% frente al modelo base en el dominio general), se trata de un artefacto experimental de nicho, no de un modelo de propósito general. Es relevante únicamente para quien quiera reproducir o continuar el ajuste sobre esa tarea concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3.5-2B |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 2B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-2B, no especificada en la informacion) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | en |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena mediante SFT con LoRA sobre el modelo base Qwen/Qwen3.5-2B. La configuración de AutoScientist indica rango LoRA `r=64`, `alpha=128`, dropout 0, y módulos entrenables `k_proj, up_proj, o_proj, q_proj, down_proj, v_proj, gate_proj` (es decir, las proyecciones de atención y del MLP). Se usan 4 épocas, batch size 8, learning rate 3e-4 con scheduler coseno (0,5 ciclos), warmup ratio 0,1, weight decay 0,01 y `max_grad_norm` 1. El formato de datos es de chat (`data_format: chat`) y `train_on_inputs` está desactivado, por lo que la pérdida se calcula solo sobre las respuestas.

El conjunto de entrenamiento consta de 33.684 filas de datos adaptados, con una distribución de dominios muy sesgada hacia marketing (13%), product-advice (10%), writing-editing-communication (10%) y governance (7%), seguidas de news, data-analysis-visualization, fashion-beauty, corporate-business, architecture-design y academic-education (4-5% cada uno). El resto de dominios (code, science, math, legal, medical, etc.) aparecen con proporciones del 3% o inferiores. No se especifica el número de tokens totales ni la composición exacta del dataset original más allá de esa distribución.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Qwen3.5-2B.
- Ajuste específico sobre la tarea `ad_dark_pattern_eval` (evaluación de patrones oscuros en publicidad), en su variante aumentada.
- Formato de chat multi-turno (el ejemplo de uso emplea `messages` con roles `user`/`assistant`).
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think) en la información disponible.
- Capacidad multilingüe limitada: el autor declara únicamente `en`.

## Casos de uso

- Evaluación de patrones oscuros en anuncios: el adaptador puede usarse para clasificar o describir anuncios que contengan dark patterns (urgencia falsa, escasez artificial, confirmación engañosa), aprovechando el ajuste sobre el dataset específico.
- Auditoría de creatividades publicitarias: integrar el adaptador en un pipeline que revise textos de anuncios y señale prácticas potencialmente engañosas antes de su publicación.
- Investigación académica sobre dark patterns: servir como baseline ajustado para comparar contra modelos base en experimentos de detección de patrones oscuros.
- Generación de datos sintéticos etiquetados: usar el adaptador para producir ejemplos anotados de anuncios con y sin dark patterns que alimenten otros entrenamientos.
- Filtrado en plataformas de marketing: desplegar el modelo como clasificador auxiliar en herramientas de gestión de campañas para marcar creatividades que requieran revisión humana.
- Reproducción de experimentos de Adaption Labs: validar el pipeline de AutoScientist y el dataset `ad_dark_pattern_eval` en un entorno controlado con Qwen3.5-2B.

## Benchmarks y rendimiento

La model card solo publica una métrica de win rate frente al modelo base:

| Dominio | Win rate vs. modelo base |
|---|---|
| general | 44% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El win rate del 44% en el dominio general indica que el adaptador no supera al modelo base en esa métrica agregada.

## Requisitos de hardware

- VRAM estimada: el adaptador LoRA en safetensors ocupa 0,2 GB; el modelo base Qwen3.5-2B requiere aproximadamente 4-5 GB en fp16 y unos 1,5-2 GB en cuantización de 4 bits (estimación orientativa, no confirmada en la información).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para el modelo base en fp16; una RTX 3060/4060 o superior es suficiente.
- Cabe en GPU de consumo: sí, con el modelo base en cuantización de 4 u 8 bits.
- Opciones de despliegue: transformers + peft (según el ejemplo de la model card), con posibilidad de fusionar los pesos (`merge_and_unload`) y servir con vLLM, TGI o llama.cpp tras convertir el modelo fusionado a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| adaption_ad_dark_pattern_eval_augment | LoRA sobre 2B | no disponible | other | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | según Qwen | Hugging Face |
| Adaptadores LoRA equivalentes de Adaption Labs | variable | no disponible | other | Hugging Face |

No se dispone de datos de rendimiento comparables con otros adaptadores de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El adaptador está entrenado exclusivamente en inglés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- El win rate del 44% frente al modelo base en el dominio general sugiere que el ajuste puede degradar el rendimiento fuera de la tarea objetivo.
- Riesgo de alucinación heredado del modelo base de 2B parámetros, agravado por el ajuste sobre un dataset de nicho.
- La licencia es "other": es imprescindible revisar los términos exactos antes de cualquier uso comercial, tanto del adaptador como del modelo base Qwen3.5-2B.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de validación externa ni de mantenimiento.
- No se documentan sesgos específicos, pero la distribución del dataset (sesgada hacia marketing y product-advice) puede introducir sesgos de dominio.
- No se especifican la longitud de contexto efectiva ni el comportamiento en conversaciones largas.
- El adaptador no es utilizable sin el modelo base Qwen3.5-2B.

## Enlaces

- Hugging Face: https://huggingface.co/shakku-2007/adaption_ad_dark_pattern_eval_augment
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Adaption Labs: https://adaptionlabs.ai
