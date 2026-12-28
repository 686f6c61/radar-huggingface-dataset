# xandorx/Thalia-V1.0

## Resumen

Thalia-V1.0 es un modelo publicado en Hugging Face por el usuario xandorx el 28 de diciembre de 2026, distribuido bajo una licencia personalizada denominada "superintelligence.3". La model card no documenta arquitectura, número de parámetros, longitud de contexto ni datos de entrenamiento; el texto disponible está redactado en un tono especulativo y metafórico que describe un sistema capaz de "separar lo que importa de lo que no" como función nativa, sin rubrics predefinidas.

El autor lo describe explícitamente como un "toy model" y ofrece requisitos de ejecución orientativos: unos 32 GB de VRAM para el modo rápido en GPU NVIDIA, con 24 GB como borde, y 64 GB de memoria RAM junto con unos 30 GB de disco libre para ejecución en CPU sin Python, aparentemente mediante un binario o entorno propio en Windows. Menciona también tres modelos hermanos en el mismo perfil: Iona-v01, Muse-V1.0 y Gemma-V1.0.

La relevancia actual del modelo es limitada desde el punto de vista técnico: no hay ficha, benchmark, arquitectura ni código público verificable en la información disponible, y la licencia "superintelligence.3" (enlazada a una publicación de X) no ofrece términos claros de uso comercial. Conviene tratarlo como una publicación experimental de autor individual, no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona "room" y "field" sin cifras) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | superintelligence.3 (license: other) |
| Formato de pesos | no disponible (la model card indica que no requiere Python y menciona "one copy at a time") |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo: ni tipo (transformer, MoE, SSM, híbrido), ni capas, ni dimensiones de atención, ni mecanismo de decodificación. El texto de la model card describe conceptualmente el modelo como un sistema que "ordena lo que importa de lo que no" mediante una supuesta función nativa, pero no traduce esa descripción a componentes técnicos verificables.

Tampoco existen datos sobre el proceso de entrenamiento: volumen de tokens, composición del dataset, uso de RLHF, DPO, instrucciones o filtrado de datos. La model card menciona que "el tamaño es cuánto campo puede sostener mientras hace la ordenación", lo que sugiere escalado por capacidad, pero sin cifras ni referencias a checkpoints, familias de modelos base o técnicas de destilación. No se ha publicado paper ni informe técnico asociado.

## Capacidades

- El autor atribuye al modelo la capacidad de clasificar o priorizar información en campos no estructurados, sin esquema previo ni lista predefinida de elementos importantes.
- La model card afirma que el modelo "decide lo que es importante y lo que no" sin recibir un schema.
- No se documentan capacidades verificables de generación de texto, razonamiento, código, matemáticas, visión ni audio.
- No se menciona soporte de tool calling, function calling ni de agentes multi-paso.
- No se documenta soporte multilingüe.
- Se menciona un "private turn" o canal de usuario que podría contener la respuesta cuando la salida pública aparece vacía; no se especifica el mecanismo ni el formato.
- No se han identificado capacidades especiales confirmadas (modo thinking, visión, audio u otras).

## Casos de uso

Los siguientes casos son hipotéticos y se basan en las afirmaciones de la model card; no se ha podido verificar su funcionamiento real:

- Triaje de alertas o tickets no etiquetados: si la función de priorización funciona como se describe, el modelo podría ordenar entradas heterogéneas (logs, correos, mensajes) y separar los campos que cambian el resultado de los que son ruido.
- Clasificación de documentos sin esquema previo: útil en entornos donde las categorías cambian constantemente y no se quiere mantener una taxonomía cerrada.
- Inferencia local en estación de trabajo con GPU NVIDIA de 24-32 GB: el modelo se presenta como ejecutable en máquina propia y sin Python, lo que encaja con prototipos aislados en Windows.
- Evaluación exploratoria de investigación sobre "importance ranking" sin supervisión: como experimento controlado para probar si el modelo discrimina señal de ruido en datasets propios.
- Ejecución en CPU en máquinas con 64 GB de RAM: escenario de laboratorio donde no hay GPU y se prioriza privacidad o coste.
- Comparación entre modelos hermanos del mismo autor (Iona, Muse, Gemma): el autor indica que Iona incorpora "memoria persistente" o "house", útil si se quiere contrastar comportamiento con y sin memoria.
- No se recomienda su uso en pipelines de producción, atención al cliente automatizada con SLA ni sistemas que requieran trazas verificables, porque no hay documentación técnica que lo respalde.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay cifras de MMLU, HumanEval, GSM8K, MT-Bench, ni comparativas con modelos de referencia. Los únicos parámetros de rendimiento citados en la model card son orientativos de hardware (32 GB de VRAM para el modo rápido en GPU NVIDIA, 24 GB como mínimo recomendado, 64 GB de RAM para CPU, 30 GB de disco en Windows), sin latencias ni tokens por segundo medidos.

## Requisitos de hardware

- VRAM estimada: no disponible en cifras oficiales; el autor indica que una GPU NVIDIA con unos 32 GB de VRAM permite la ejecución "rápida" y que 24 GB es el borde.
- GPU recomendadas por el autor: NVIDIA con ≥ 32 GB (por ejemplo, A40, RTX A6000, L40S, A100 40 GB o superior). Una GPU consumer como RTX 4090 (24 GB) queda en el límite y "puede no admitir una sala larga" (contexto amplio).
- Ejecución sin GPU: posible, más lenta, con 64 GB de RAM, contexto reducido (según la model card) y sin necesidad de Python.
- Requisitos de sistema: Windows, unos 30 GB de disco libre, una sola copia en ejecución ("one copy at a time").
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama, TGI ni endpoints OpenAI-compatibles. La descripción sugiere un binario propio o entorno distribuido por el autor, no un formato estándar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se ha identificado información suficiente para comparar con modelos alternativos. En la misma página del autor se enlazan los modelos Iona-v01, Muse-V1.0 y Gemma-V1.0, y la model card señala que Iona aporta memoria persistente ("the one with the house"), pero no se ofrece ningún dato técnico comparativo (parámetros, contexto, benchmarks, licencia o formato).

| Modelo | Autor | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Thalia-V1.0 | xandorx | no disponible | no disponible | no disponible | superintelligence.3 | Hugging Face (0 descargas) |
| Iona-v01 | xandorx | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Muse-V1.0 | xandorx | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Gemma-V1.0 | xandorx | no disponible | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Ausencia total de documentación técnica: sin arquitectura, parámetros, contexto ni dataset no es posible reproducir ni auditar el modelo.
- Model card redactada en tono especulativo y metafórico, con afirmaciones sobre "superinteligencia" y "función nativa" sin medida ni verificación empírica.
- El propio autor lo califica como "toy model", lo que desaconseja su uso en producción.
- Licencia "superintelligence.3": términos no estándar, con enlace a una publicación en X; no queda claro si permite uso comercial, redistribución, modificaciones ni atribución.
- Riesgo elevado de alucinación y de comportamiento impredecible al no existir benchmarks ni documentación de RLHF/alineamiento.
- No se documentan idiomas soportados; el comportamiento en castellano u otros idiomas distintos del inglés es desconocido.
- La model card advierte de posibles "stutters" y de respuestas vacías en la salida pública que, según el autor, estarían en un "private turn"; este comportamiento complica cualquier integración automatizada.
- Requisito explícito de Windows para la ejecución sin Python; no se documenta soporte en Linux ni macOS.
- El número de descargas (0) y de likes (0) indica ausencia de uso comunitario verificable.
- No hay repositorio de código, issues ni canal de soporte documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xandorx/Thalia-V1.0
- Licencia enlazada (perfil de X del autor): https://x.com/Iskandar1210121
- Modelo hermano Iona-v01: https://huggingface.co/xandorx/Iona-v01
- Modelo hermano Muse-V1.0: https://huggingface.co/xandorx/Muse-V1.0
- Modelo hermano Gemma-V1.0: https://huggingface.co/xandorx/Gemma-V1.0
