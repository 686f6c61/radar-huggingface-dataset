# RBergBauer/Qwen3.5-4B-MTP-Heretic-GGUF

## Resumen

Qwen3.5-4B-MTP-Heretic-GGUF es una conversión a formato GGUF del modelo RBergBauer/Qwen3.5-4B-MTP-Heretic, que a su vez es una versión "abliterated" de Qwen/Qwen3.5-4B generada con la herramienta heretic v1.4.0. El proceso de abliteración reduce drásticamente la tasa de rechazo del modelo: en el conjunto de evaluación mlabonne/harmful_behaviors pasa de 99/100 respuestas rechazadas en el modelo original a 13/100 en esta variante. El autor de la conversión y del modelo derivado es RBergBauer, mientras que el modelo base original pertenece a Qwen.

El interés técnico principal de esta ficha no reside en la abliteración, sino en la preservación de la cabeza de predicción multi-token (MTP) que Qwen3.5-4B incorpora de serie. La exportación estándar de heretic descarta esa cabeza de forma silenciosa, dejando el modelo con 32 bloques y sin decodificación especulativa; esta conversión conserva los 441 tensores y `block_count = 33`, por lo que el drafter MTP queda funcional. Se distribuye en cuantización Q8_0 (4,6 GB) junto con un proyector de visión mmproj en F16 (672 MB) necesario para la entrada de imágenes.

La relevancia actual es doble: por un lado, ofrece una vía práctica de ejecutar un modelo multimodal de la familia Qwen3.5 en hardware de consumo con decodificación especulativa intacta; por otro, ilustra los riesgos de las variantes sin censura, ya que el filtrado de seguridad ha sido reducido de forma sustancial y el modelo responde a peticiones que la versión original rechaza. La licencia es Apache 2.0, heredada de Qwen/Qwen3.5-4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con cabeza de prediccion multi-token (MTP); `block_count = 33` en la conversion GGUF |
| Parametros totales | 333.514.240 (segun safetensors del repo base); el nombre comercial indica 4B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (4,6 GB, 441 tensores); proyector de vision mmproj en F16 (672 MB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen3.5-4B) |
| Formato de pesos | GGUF (convertido con llama.cpp b10689); safetensors en el repo base |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B es un transformer multimodal de la familia Qwen3.5 que incorpora una cabeza de predicción multi-token (MTP), utilizada como drafter para decodificación especulativa. Sobre ese modelo, el autor aplicó heretic v1.4.0, una herramienta de abliteración que identifica y neutraliza las direcciones de activación asociadas al comportamiento de rechazo, reduciendo la tasa de refusal de 99/100 a 13/100 en mlabonne/harmful_behaviors. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original.

La innovación técnica destacable de esta conversión concreta es la preservación de la cabeza MTP. La exportación por defecto de heretic elimina esa cabeza sin aviso, de modo que una conversión ingenua produce un GGUF con 32 bloques y sin decodificación especulativa; el autor compara explícitamente con Qwen3.5-4B-Deckard-HERETIC-UNCENSORED-Thinking, que tiene 426 tensores y 32 bloques. La conversión se realizó con llama.cpp b10689 desde el repo de safetensors, fijando `--model-name "Qwen3.5-4B-MTP-Heretic"` para que `general.name` quede correctamente establecido. La cuantización Q8_0 se describe como prácticamente sin pérdida respecto a bf16 para este modelo, y es la que LM Studio carga por defecto; no se publica el intermedio en f16. La plantilla de chat es la estándar de Qwen3.5 y sigue respetando el parámetro `enable_thinking`.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno, con modo de pensamiento activable mediante `enable_thinking`.
- Entrada de imágenes a través del proyector de visión mmproj-F16, que es obligatorio para el procesamiento visual.
- Decodificación especulativa funcional gracias a la cabeza MTP preservada, lo que reduce la latencia de generación frente a conversiones que la pierden.
- Cumplimiento de peticiones que el Qwen3.5-4B original rechaza, como consecuencia de la abliteración.
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local multimodal en estación de trabajo: cargando el GGUF Q8_0 junto con mmproj-F16 en llama-server o LM Studio, se pueden procesar imágenes y texto en un equipo con GPU de consumo, aprovechando que el conjunto de pesos ocupa 4,6 GB más 672 MB del proyector.
- Generación de texto con baja latencia: la cabeza MTP intacta permite decodificación especulativa, útil en aplicaciones interactivas donde el tiempo hasta el primer token y el throughput importan, como asistentes de escritura o chat en local.
- Investigación sobre alineación y seguridad: el modelo sirve como caso de estudio controlado para medir el efecto de la abliteración sobre la tasa de rechazo, con una métrica concreta (99/100 frente a 13/100 en harmful_behaviors) y una comparación frente a conversiones alternativas.
- Evaluación de pipelines de conversión GGUF: útil para verificar que una herramienta de conversión conserva tensores críticos como la cabeza MTP; el autor documenta la diferencia de 441 tensores y 33 bloques frente a los 426 y 32 de una conversión incompleta.
- Procesamiento de documentos con imágenes en local: descripción de capturas, extracción de información de figuras o análisis de diagramas en entornos donde no se quiere enviar datos a una API externa, usando el proyector de visión.
- Pruebas de robustez de filtros propios: dado que el modelo responde a peticiones que el original rechaza, puede emplearse para validar que una capa de moderación externa detecta y bloquea contenido sensible antes de llegar al usuario final.
- Desarrollo de prototipos con plantilla de chat estándar de Qwen3.5: al conservar la plantilla original y el parámetro `enable_thinking`, se integra sin cambios en aplicaciones ya construidas para la familia Qwen3.5.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato medido que aporta la model card es la tasa de rechazo sobre mlabonne/harmful_behaviors: 99/100 en el modelo original frente a 13/100 en esta variante abliterated.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,3 GB en total para el conjunto Q8_0 más mmproj-F16 (4,6 GB + 0,672 GB), más el espacio de caché KV que dependa de la longitud de contexto.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para el conjunto completo en Q8_0; tarjetas como RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB, RTX 4070, RTX 4080, RTX 4090, A100 o H100 pueden ejecutarlo con holgura.
- Cabe en GPU de consumo: sí, en modelos con 8 GB o más de VRAM; con menos memoria sería necesario recurrir a offloading parcial a CPU.
- Opciones de despliegue: llama.cpp (`llama-server`), LM Studio (que carga Q8_0 por defecto), y cualquier runtime compatible con GGUF y con soporte de proyector multimodal; vLLM y TGI no se mencionan en la información disponible para este formato.
- Latencia y throughput: no disponible; la decodificación especulativa mediante la cabeza MTP debería reducirlos frente a conversiones sin drafter, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Cabeza MTP | Licencia | Notas |
|---|---|---|---|---|---|---|
| Qwen3.5-4B-MTP-Heretic-GGUF (este) | 333.514.240 segun safetensors | no disponible | GGUF Q8_0 + mmproj F16 | Si (441 tensores, 33 bloques) | Apache 2.0 | Abliterated, refusal 13/100 |
| Qwen3.5-4B-Deckard-HERETIC-UNCENSORED-Thinking | no disponible | no disponible | no disponible | No (426 tensores, 32 bloques) | no disponible | Conversion sin drafter MTP |
| Qwen/Qwen3.5-4B | 4B (nominal) | no disponible | safetensors | Si | Apache 2.0 | Modelo original, refusal 99/100 |

## Limitaciones y advertencias

- El filtrado de seguridad está significativamente reducido: el modelo cumple peticiones que el Qwen3.5-4B original rechaza, con una tasa de rechazo de solo 13/100 en harmful_behaviors.
- No debe exponerse a entradas no confiables sin una capa de filtrado propia; el autor lo advierte de forma explícita.
- Riesgo elevado de generar contenido sensible o controvertido, incluyendo posibles sesgos heredados del modelo base y amplificados por la ausencia de rechazo.
- Riesgo de alucinación: no cuantificado en la información disponible, pero aplicable a cualquier modelo de este tamaño sin datos de evaluación publicados.
- Longitud de contexto e idiomas soportados no documentados en la información proporcionada, lo que dificulta planificar su uso en producción.
- La cuantización publicada es únicamente Q8_0; no hay versiones Q4 o Q5 que reduzcan aún más el requisito de memoria, ni intermedio en f16.
- El proyector de visión mmproj-F16 es obligatorio para entrada de imágenes; sin él, el modelo solo procesa texto.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de garantías de seguridad traslada al desplegador la responsabilidad legal y ética del contenido generado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RBergBauer/Qwen3.5-4B-MTP-Heretic-GGUF
- Modelo base (safetensors): https://huggingface.co/RBergBauer/Qwen3.5-4B-MTP-Heretic
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia del modelo original: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
- Herramienta heretic: https://github.com/p-e-w/heretic
- Conjunto de evaluación mlabonne/harmful_behaviors: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Conversión alternativa sin MTP: Qwen3.5-4B-Deckard-HERETIC-UNCENSORED-Thinking (referenciada en la model card, sin URL directa en la información disponible)
