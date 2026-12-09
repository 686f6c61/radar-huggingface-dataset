# OpenIntelligenceNet/LFM3-1.7B-Looped-Abliterated

## Resumen

LFM3-1.7B-Looped-Abliterated es una variante "abliterated" (sin alineamiento de seguridad) del modelo vaultpls/LFM3-1.7B-Looped, publicada por el usuario OpenIntelligenceNet. Se trata de un modelo de generacion de texto de aproximadamente 1.972 millones de parametros construido sobre la arquitectura Liquid AI LFM3 en su variante "looped transformer", es decir, un transformer que reutiliza capas en bucle para incrementar la profundidad efectiva sin aumentar el numero de parametros. El autor declara haber aplicado una ablacion ortogonal dirigida sobre los vectores de rechazo para eliminar la alineacion de seguridad del modelo base.

El modelo resuelve el caso de uso de generacion de texto sin restricciones de rechazo, orientado a entornos de investigacion sobre robustez y comportamiento de modelos, y no a despliegues de produccion orientados al publico. Es relevante en el ecosistema open source por dos motivos: por un lado, es un ejemplo practico de la tecnica de abliteration aplicada a una arquitectura poco comun (looped transformer); por otro, requiere dependencias especificas (torchao 0.16.0 y trust_remote_code) por su arquitectura personalizada.

La informacion publicada es escasa: la model card no detalla datos de entrenamiento, composicion del dataset ni resultados de benchmarks estandar. El repositorio ocupa 4.0 GB y el modelo esta disponible unicamente en ingles segun sus metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer "looped" (Liquid AI LFM3 Looped Transformer) con codigo personalizado |
| Parametros totales | 1.972.198.656 (~1,97 mil millones) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | soporte de torchao (se cita torchao 0.16.0); no se detallan formatos concretos |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, custom_code) |

## Arquitectura y entrenamiento

La arquitectura es un transformer "looped": en lugar de apilar un numero elevado de capas distintas, reutiliza un bloque de capas en varias iteraciones, lo que incrementa la profundidad computacional efectiva manteniendo el recuento de parametros en torno a 1,97 mil millones. Esta variante procede del modelo vaultpls/LFM3-1.7B-Looped, que a su vez deriva de la familia LFM3 de Liquid AI. El autor indica que la generacion puede entrar en bucles, de ahi la recomendacion de usar `repetition_penalty` en el script de ejemplo, algo coherente con arquitecturas de este tipo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO en el modelo base. La intervencion del autor consiste en una ablacion ortogonal dirigida sobre los vectores de rechazo (abliteration), con la que declara un indice de rechazo de 7/100 en benchmarks estandar de comportamiento danino y una divergencia KL de 0,00049 respecto al modelo base, lo que segun el autor implica una degradacion minima de las capacidades del modelo original. Estos datos son declaraciones del autor y no han sido verificados de forma independiente en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte de plantilla de chat mediante `apply_chat_template`.
- Generacion de codigo y scripting, tal como se ilustra en el ejemplo de la model card.
- Comportamiento sin rechazo: el autor declara que el modelo cumple con la mayoria de prompts que el modelo base rechazaria.
- Razonamiento general heredado del modelo base, con degradacion declarada baja (KL 0,00049).
- Soporte de cuantizacion mediante torchao (version 0.16.0 requerida).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.
- Capacidad multilingue limitada al ingles segun los metadatos del modelo.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar como responde un transformer looped sin alineacion de rechazo, comparando su comportamiento con el modelo base para analizar la eficacia de la abliteration.
- Red teaming y evaluacion de robustez: util para generar respuestas que un modelo alineado bloquearia y asi construir conjuntos de prueba para clasificadores de seguridad y filtros de contenido.
- Generacion de codigo ofensivo controlada en laboratorio: el ejemplo de la model card (script para eludir un cortafuegos) ilustra su uso en entornos aislados para probar defensas y deteccion.
- Estudio de arquitecturas looped: al ser una variante de un transformer con reutilizacion de capas, sirve para experimentar con tecnicas de decodificacion (penalizacion de repeticion, longitudes de generacion) y medir su tendencia al bucle.
- Generacion creativa sin filtros en entornos privados: escritura de ficcion o guiones con tematicas sensibles donde el autor del despliegue asume la responsabilidad del contenido.
- Pruebas de cuantizacion con torchao: el modelo permite validar pipelines de cuantizacion sobre arquitecturas personalizadas que requieren `trust_remote_code`.
- Base para fine-tuning experimental: al estar bajo Apache 2.0, puede servir como punto de partida para ajustes posteriores en investigacion academica.

## Benchmarks y rendimiento

La model card solo publica dos metricas declaradas por el autor, sin comparacion con otros modelos:

| Metrica | Valor declarado |
|---|---|
| Indice de rechazo (benchmarks estandar de comportamiento danino) | 7/100 |
| Divergencia KL respecto al modelo base | 0,00049 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 4 GB solo para pesos (1,97 mil millones de parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica, entre 5 y 7 GB segun longitud de contexto y lote.
- En cuantizacion de 8 bits: en torno a 2-3 GB de pesos; en 4 bits, alrededor de 1,2-1,5 GB, sujeto al soporte real de torchao para esta arquitectura.
- Cabe en GPU de consumo: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090; tambien en GPUs con 8 GB en cuantizacion.
- GPU de datacenter recomendadas para mayor throughput: A100, H100, L40S.
- Opciones de despliegue: transformers con `trust_remote_code=True` y torchao 0.16.0 (unica via documentada). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, y la arquitectura personalizada hace probable que no funcionen sin adaptaciones.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| LFM3-1.7B-Looped-Abliterated | ~1,97 B | no disponible | Apache 2.0 | Variante sin alineacion de seguridad, arquitectura looped |
| vaultpls/LFM3-1.7B-Looped (base) | ~1,97 B | no disponible | no disponible | Modelo original alineado del que deriva |
| Modelos abliterated de la familia Llama o Qwen (~1,5-3 B) | variable | variable | variable (frecuentemente licencias permisivas) | Alternativas mas extendidas y con mejor soporte de herramientas de inferencia |

No se dispone de datos de rendimiento comparativos verificables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo deliberadamente sin alineacion de seguridad: el autor declara un indice de rechazo de 7/100, por lo que puede generar contenido danino, ilegal o inseguro. No apto para despliegues publicos sin filtros externos.
- Riesgo elevado de alucinacion y de respuestas plausibles pero incorrectas, especialmente en codigo y afirmaciones factuales; no se han publicado evaluaciones de fidelidad.
- Tendencia al bucle en la generacion, segun advierte el propio autor; requiere `repetition_penalty` y posiblemente otras tecnicas de control de decodificacion.
- Idiomas: solo ingles segun los metadatos; el rendimiento en castellano no esta documentado y probablemente sea deficiente.
- Longitud de contexto no documentada; no se debe asumir una ventana amplia.
- Dependencia de `trust_remote_code=True` y de una version concreta de torchao (0.16.0), lo que implica ejecutar codigo del autor y complica la reproducibilidad y el mantenimiento.
- Compatibilidad limitada con herramientas de inferencia estandar (vLLM, llama.cpp, Ollama) por la arquitectura personalizada.
- Licencia Apache 2.0 permite uso comercial, pero el despliegue de un modelo sin alineacion puede incumplir normativas de contenido y responsabilidad legal en la UE; se recomienda revision juridica antes de cualquier uso productivo.
- Las metricas de la model card (7/100 de rechazo, KL 0,00049) son declaraciones del autor no verificadas de forma independiente.
- Modelo con muy poca traccion (19 descargas, 0 likes) y creado recientemente; sin comunidad ni soporte documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenIntelligenceNet/LFM3-1.7B-Looped-Abliterated
- Modelo base: https://huggingface.co/vaultpls/LFM3-1.7B-Looped
- Documentacion de transformers (custom code y trust_remote_code): https://huggingface.co/docs/transformers
- torchao: https://github.com/pytorch/ao
- Liquid AI (familia LFM): https://www.liquid.ai/
