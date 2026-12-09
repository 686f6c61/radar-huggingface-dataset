# Zikhoo/LFM3-1.7B-thinkoff-fix

## Resumen

LFM3-1.7B-thinkoff-fix es una modificación no oficial del modelo LiquidAI/LFM3-1.7B, publicada por el usuario Zikhoo en Hugging Face. No se trata de un fine-tuning convencional: el autor ha reescrito manualmente dos neuronas de la capa MLP de la última capa del transformer (concretamente `model.layers.23.feed_forward`) mediante una técnica que denomina "weight-space programming", calculando los nuevos pesos en forma cerrada a partir de las activaciones y escribiéndolos directamente, sin entrenamiento por gradiente. En total se modifican 12.278 de los 1.728.801.536 pesos del modelo, es decir, una fracción ínfima del total.

El objetivo del parche es corregir un comportamiento defectuoso del modelo base: cuando se desactiva el modo de razonamiento (`enable_thinking=False`), el modelo original tiende a razonar en voz alta dentro de la respuesta visible, abriendo con frases como "We need to…" y sin llegar a terminar la respuesta, especialmente en prompts de código. Esta edición busca que las respuestas con thinking desactivado finalicen correctamente y resuelvan más problemas de código dentro de un límite de 1.024 tokens.

El modelo conserva la arquitectura y el tamaño del original (1,7 mil millones de parámetros, contexto no especificado en la información disponible) y mantiene el soporte multilingüe de 16 idiomas. Es relevante para desarrolladores que despliegan LFM3 en entornos de baja latencia donde el modo thinking no es viable, y que necesitan respuestas de código que terminen dentro de un presupuesto de tokens ajustado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura LFM3 de Liquid AI, con código personalizado `custom_code`) |
| Parametros totales | 1.728.801.536 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16/safetensors) |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl |
| Licencia | lfm1.0 (licencia "other" del modelo base) |
| Formato de pesos | safetensors (incluye `wsp_edit.safetensors` con valores antiguos y nuevos de los pesos modificados) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del LFM3-1.7B de Liquid AI, un transformer de 1,7 mil millones de parámetros con 24 capas (la edición afecta a la capa 23). No se ha realizado entrenamiento por gradiente: la modificación consiste en reescribir dos neuronas de la capa MLP de la última capa mediante cálculo en forma cerrada a partir de las activaciones observadas, técnica que el autor llama "weight-space programming". El resto del modelo es idéntico bit a bit al original.

El parche se diseñó específicamente para el formato de prompt de código con tests (estilo MBPP) y se validó sobre 2.130 prompts (1.279 de GSM8K, 470 de MBPP y 381 de IFEval). El autor advierte que en formatos de prompt no vistos durante el ajuste, como HumanEval, la edición se activa en aproximadamente dos tercios de los prompts en riesgo. No se dispone de información sobre el dataset de entrenamiento original de LFM3-1.7B ni sobre procesos de RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto conversacional en 16 idiomas, incluyendo español, inglés, árabe, chino, francés, alemán, italiano, japonés, coreano, portugués, vietnamita, tailandés, indonesio, hindi, ruso y polaco.
- Generación de código con finalización más fiable en modo thinking desactivado: las respuestas a prompts de código terminan dentro de 1.024 tokens en el 70,9% de los casos en MBPP (frente al 27% del original).
- Razonamiento matemático (GSM8K) con precisión del 83,7% en modo thinking off, prácticamente idéntica a la del modelo original.
- Seguimiento de instrucciones (IFEval) con puntuación estricta del 72,7%, sin cambios significativos respecto al original.
- Modo thinking activable mediante `enable_thinking=True` en la plantilla de chat, con razonamiento interno oculto.
- Compatibilidad con `transformers` y `trust_remote_code=True` para cargar el código personalizado.
- Soporte de `suppress_tokens` para bloquear los tokens de las etiquetas think (ids 124901 y 124902) durante la generación.
- No se menciona soporte de tool calling, function calling ni capacidades de agente en la información disponible.

## Casos de uso

- Generación de código en producción con presupuesto de tokens ajustado: el modelo resuelve el 57,9% de los problemas de MBPP dentro de 1.024 tokens (frente al 34,9% del original), lo que lo hace adecuado para pipelines donde cada respuesta debe caber en un límite estricto de tokens y no se puede permitir razonamiento visible prolongado.
- Asistentes de código en entornos de baja latencia: al eliminar el razonamiento en voz alta no deseado, las respuestas son más cortas (709 tokens de media en código frente a 918 del original), reduciendo el tiempo de generación y el coste por consulta.
- Automatización de tests unitarios y revisión de código: el modelo puede generar funciones que pasan los tests incluidos en el prompt con mayor frecuencia que el original en modo thinking off, integrándose en flujos de CI/CD que validan código generado automáticamente.
- Razonamiento matemático en modo rápido: con un 83,7% de precisión en GSM8K y respuestas de 333 tokens de media, es adecuado para aplicaciones de resolución de problemas matemáticos donde se prioriza la velocidad sobre el razonamiento extendido.
- Seguimiento de instrucciones en asistentes conversacionales: la puntuación de IFEval (72,7% estricto) se mantiene estable, permitiendo su uso en tareas de instrucción directa sin degradación respecto al modelo base.
- Despliegue multilingüe en 16 idiomas: suitable para aplicaciones de atención al cliente o generación de contenido en mercados con idiomas como árabe, hindi, tailandés o vietnamita, aunque no se dispone de benchmarks por idioma.
- Investigación sobre edición de pesos: el archivo `wsp_edit.safetensors` y el repositorio de GitHub permiten inspeccionar, reaplicar o revertir la edición, lo que lo convierte en un caso de estudio para técnicas de weight-space programming.

## Benchmarks y rendimiento

Resultados publicados por el autor, con thinking desactivado, temperatura 0,1, top_k 50, penalización de repetición 1,1, una muestra por prompt, BF16 en Apple MPS, límite de 1.024 tokens. "Tag blocking" se refiere a `suppress_tokens=[124901, 124902]`.

| Métrica | Original | Original + tag blocking | Este modelo | Este modelo + tag blocking |
|---|---|---|---|---|
| MBPP pass@1 | 34,9% | 44,3% | 57,9% | 58,1% |
| MBPP respuestas que alcanzan el límite | 73,0% | 81,3% | 29,1% | 28,3% |
| MBPP respuestas con etiqueta think | 26,6% | 0% | 2,3% | 0% |
| GSM8K precisión | 83,5% | 85,3% | 83,7% | 84,8% |
| GSM8K respuestas que alcanzan el límite | 9,3% | 11,4% | 8,9% | 10,6% |
| GSM8K respuestas con etiqueta think | 14,2% | 0% | 13,8% | 0% |
| IFEval estricto | 72,7% | 75,1% | 72,7% | 71,7% |
| IFEval laxo | 75,3% | 78,0% | 76,6% | 75,9% |
| Tokens medios de respuesta (matemáticas / código / IFEval) | 340 / 918 / 399 | 338 / 933 / 363 | 333 / 709 / 359 | 329 / 707 / 362 |

Comparaciones pareadas (test de signos bilateral exacto) de este modelo + tag blocking frente a original + tag blocking:

| Métrica | Ganados | Perdidos | p |
|---|---|---|---|
| MBPP pass@1 | 84 | 19 | < 0,001 |
| MBPP respuesta rota (etiqueta o límite) | 252 corregidas | 3 nuevas | < 0,001 |
| GSM8K precisión | 18 | 24 | 0,44 |

El autor indica además que, con límite de 4.096 tokens, el modelo original contiene código funcional en más respuestas (73 de 100 frente a 64 de 100), aunque la mayoría de esas respuestas nunca terminan. Con thinking activado y razonamiento oculto, el modelo base alcanza un 67% en MBPP con 3 a 7 veces más tokens.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 3,5 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, unos 4-5 GB en BF16 para secuencias cortas.
- En cuantización de 8 bits: alrededor de 1,8-2 GB de VRAM; en 4 bits: alrededor de 1-1,2 GB.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para BF16 (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090, A100, H100). Para cuantización 4 bits, cabe en GPUs con 4 GB o menos.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs modernas de gama media y alta, especialmente con cuantización.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (requerido por el código personalizado), y potencialmente llama.cpp u Ollama si se generan pesos GGUF (no se proporcionan en el repositorio). vLLM y TGI no están confirmados como compatibles en la información disponible.
- Latencia y throughput: no disponibles. El autor reporta ejecuciones en Apple MPS con BF16, pero no publica métricas de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MBPP pass@1 (thinking off) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zikhoo/LFM3-1.7B-thinkoff-fix | 1,7 B | No disponible | 57,9% (1.024 tokens) | lfm1.0 | Hugging Face |
| LiquidAI/LFM3-1.7B (original) | 1,7 B | No disponible | 34,9% (1.024 tokens) | lfm1.0 | Hugging Face |
| LiquidAI/LFM3-1.7B (original + tag blocking) | 1,7 B | No disponible | 44,3% (1.024 tokens) | lfm1.0 | Hugging Face |

No se dispone de datos de benchmarks de otros modelos comparables de 1,7 B en la información proporcionada, por lo que la comparativa se limita a las variantes del propio LFM3-1.7B.

## Limitaciones y advertencias

- Modificación no oficial: no está hecha, revisada ni respaldada por Liquid AI. El autor lo declara explícitamente.
- No elimina las etiquetas think sueltas en prompts matemáticos: para ello es necesario bloquear los tokens 124901 y 124902 en tiempo de generación mediante `suppress_tokens` o un logit bias de infinito negativo.
- No supera al original con límites de tokens largos: con 4.096 tokens, el original contiene código funcional en más respuestas (73 frente a 64 de 100), aunque la mayoría no terminan.
- No sustituye al modo thinking: con thinking activado y razonamiento oculto, el modelo base alcanza un 67% en MBPP con 3 a 7 veces más tokens.
- Cobertura incompleta: con tag blocking, el 28% de las respuestas de MBPP y el 39% de las de HumanEval aún superan los 1.024 tokens. En formatos de prompt no vistos durante el ajuste (HumanEval), la edición se activa en aproximadamente dos tercios de los prompts en riesgo.
- `suppress_tokens` solo debe usarse con `enable_thinking=False`: con thinking activado, bloquear el token `` impide que el modelo termine su razonamiento y alcance la respuesta.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de alucinación en la información disponible; se aplican los riesgos habituales de los modelos de 1,7 B.
- Sesgos conocidos: no se han documentado sesgos específicos en la información proporcionada.
- Restricciones de licencia: la licencia lfm1.0 puede imponer condiciones para uso comercial; es necesario consultar el archivo LICENSE del repositorio.
- Requiere `trust_remote_code=True` por el código personalizado (`custom_code`), lo que implica ejecutar código del autor del modelo.
- Sin descargas ni likes en el momento de la consulta (0 descargas, 0 likes), lo que limita la validación comunitaria del parche.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zikhoo/LFM3-1.7B-thinkoff-fix
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Repositorio del autor con código, prompts, salidas y cuaderno de laboratorio: https://github.com/zliwow/lfm3-thinkoff-fix
- Licencia del modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE
