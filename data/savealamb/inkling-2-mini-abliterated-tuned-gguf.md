# savealamb/Inkling-2-Mini-abliterated-tuned-GGUF

## Resumen

Inkling-2-Mini-abliterated-tuned-GGUF es una versión modificada y cuantizada del modelo thinkingmachines/Inkling-2-Mini, publicada por el usuario savealamb en Hugging Face. Se distribuye en formato GGUF para su uso con llama.cpp y ha sido sometida a tres procesos: abliteración (eliminación del comportamiento de rechazo), un ajuste fino breve y cuantización a Q4_K_M. El resultado es un modelo de 26.070.385.152 parámetros (aproximadamente 26 GB en precisión completa) orientado a generación de texto y código, con arquitectura MoE y soporte de razonamiento mediante etiquetas think.

La relevancia de esta ficha radica en que se trata de un modelo "uncensored" que elimina las negativas del modelo base, lo que lo hace útil para investigación sobre comportamiento de modelos, red-teaming y uso local privado, pero con implicaciones importantes de seguridad y responsabilidad legal. El repositorio ocupa 35,4 GB e incluye el archivo cuantizado principal de 17,5 GB y un drafter opcional de 0,4 GB para decodificación especulativa. Solo se ha probado en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con arquitectura `inkling2_loop` |
| Parametros totales | 26.070.385.152 |
| Parametros activos | no disponible |
| Longitud de contexto | 16.384 tokens (configurado en los ejemplos de llama-server; 8K en el ejemplo de CPU) |
| Tipos de cuantizacion | Q4_K_M (principal); Q8_0 (drafter opcional) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es thinkingmachines/Inkling-2-Mini, de arquitectura MoE con un mecanismo denominado `inkling2_loop`, que requiere una versión reciente de llama.cpp (probado con el commit `fa9f928` del 26 de noviembre de 2026). El modelo modificado ha pasado por tres etapas: abliteración para eliminar el comportamiento de rechazo, un ajuste fino breve y cuantización a Q4_K_M. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

La cuantización Q4_K_M se eligió como equilibrio entre tamaño y calidad: según la model card, la pérdida de calidad frente al modelo ajustado en precisión completa es pequeña, con una divergencia KL de 0,021 y un 94,0 % de coincidencia en el token superior. El repositorio incluye además un drafter (`Inkling-2-Mini-dspark-drafter-Q8_0.gguf`) que es la cabeza de borrador original del modelo sin modificar, y que permite decodificación especulativa con aproximadamente un 50 % más de tokens por segundo según las pruebas del autor.

## Capacidades

- Generación de texto y razonamiento, con modo de pensamiento separado en `reasoning_content` y respuesta final en `content`.
- Generación y asistencia de código (el repositorio está etiquetado con `code`).
- Razonamiento multi-paso mediante etiquetas think y parámetro `reasoning_effort` (valores como "medium").
- Conversación multi-turno con plantilla de chat Jinja (`--jinja`).
- Decodificación especulativa mediante drafter opcional para acelerar la inferencia.
- Capacidades multilingües limitadas: solo inglés probado.
- No se menciona soporte de tool calling, function calling, visión, audio ni agentes en la información disponible.

## Casos de uso

- Asistencia local de programación: el modelo puede generar funciones y explicar algoritmos (por ejemplo, fusionar listas ordenadas o explicar búsqueda binaria) ejecutándose en local con llama-server y una GPU de 24 GB, lo que permite uso privado sin enviar código a servicios externos.
- Investigación sobre comportamiento de modelos: al haberse eliminado el comportamiento de rechazo, es adecuado para estudiar cómo los modelos gestionan peticiones sensibles y para comparar respuestas frente al modelo base.
- Red-teaming y pruebas de seguridad: permite evaluar la eficacia de capas de seguridad propias al exponer el modelo a entradas adversarias sin las negativas del modelo original.
- Razonamiento con modo de pensamiento: tareas que requieren cadenas de razonamiento explícitas, aprovechando la separación entre `reasoning_content` y `content` y el parámetro `reasoning_effort`.
- Despliegue en estaciones de trabajo con GPU consumer: con 18,6 GB de VRAM a 8K de contexto en Q4_K_M, cabe en GPUs de 24 GB como la RTX 4090, permitiendo inferencia local de un modelo de 26B.
- Ejecución en CPU para entornos sin GPU: con 32 GB de RAM el modelo funciona aunque lentamente, útil para pruebas y prototipado en máquinas sin acelerador.
- Aceleración de inferencia con decodificación especulativa: cargando el drafter Q8_0 junto al modelo se obtiene aproximadamente un 50 % más de velocidad, útil en flujos interactivos de generación de código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks detallados en la información disponible. El repositorio incluye un archivo `results_summary.json` con "todos los números de benchmark, solo agregados", pero los valores concretos no aparecen en la información proporcionada. Los únicos datos de rendimiento disponibles son:

| Metrica | Valor |
|---|---|
| Divergencia KL (Q4_K_M vs. precisión completa) | 0,021 |
| Coincidencia de token superior | 94,0 % |
| Aceleración con drafter | ~50 % más tokens por segundo |
| VRAM a 8K de contexto (Q4_K_M) | 18,6 GB |

## Requisitos de hardware

- VRAM estimada: 18,6 GB para el archivo Q4_K_M a 8K de contexto; se recomienda una GPU de 24 GB para el ejemplo con `-ngl 99 -c 16384`.
- GPU recomendadas: RTX 4090 u otras GPUs de 24 GB; no se especifican A100 ni H100 en la información disponible.
- Cabe en GPU consumer de 24 GB; en CPU requiere 32 GB de RAM y funciona lentamente.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli) con soporte para la arquitectura `inkling2_loop` (commit `fa9f928` o posterior); LM Studio y otras apps basadas en llama.cpp si su runtime está actualizado; compilación con `-DGGML_CUDA=ON` para CUDA o Metal por defecto en Apple Silicon.
- Latencia y throughput: no se proporcionan valores absolutos; solo la mejora relativa del ~50 % con el drafter.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. La única referencia disponible es el modelo base:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-abliterated-tuned-GGUF | 26.070.385.152 | 16.384 (configurado) | apache-2.0 | GGUF | Abliterado, ajustado y cuantizado a Q4_K_M |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | apache-2.0 | no disponible | Modelo original con comportamiento de rechazo intacto |

No se conocen otras alternativas comparables en la información disponible.

## Limitaciones y advertencias

- El modelo ha eliminado su comportamiento de rechazo: producirá contenido que el modelo original declinaría, incluido contenido potencialmente dañino, ofensivo, inexacto o ilegal según la jurisdicción.
- No incluye capa de seguridad; si se despliega de forma accesible a terceros, es responsabilidad del operador añadir salvaguardas.
- No está destinado a productos públicos sin capa de seguridad propia, ni a menores de 18 años, ni a usos ilegales.
- Solo se ha probado en inglés; el rendimiento en otros idiomas no está verificado.
- Riesgo de alucinación inherente a los modelos de lenguaje; la model card declara el modelo "as is" sin garantía de exactitud.
- La licencia Apache 2.0 del modelo base incluye una política de uso aceptable propia (enlace en la model card) que debe consultarse; la modificación es independiente y no está respaldada por Thinking Machines Lab.
- Requiere una versión reciente de llama.cpp con soporte para la arquitectura `inkling2_loop`; las apps con runtimes antiguos pueden no cargarlo.
- El autor declina toda responsabilidad por daños, pérdidas o consecuencias legales derivadas del uso.
- La cuantización Q4_K_M introduce una pérdida de calidad pequeña pero no nula (KL 0,021).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/savealamb/Inkling-2-Mini-abliterated-tuned-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Política de uso aceptable del modelo base: https://thinkingmachines.ai/model-acceptable-use-policy/
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Descarga directa del Q4_K_M: https://huggingface.co/savealamb/Inkling-2-Mini-abliterated-tuned-GGUF/resolve/main/Inkling-2-Mini-abliterated-tuned-Q4_K_M.gguf
- Versión anterior del Q4_K_M: https://huggingface.co/savealamb/Inkling-2-Mini-abliterated-tuned-GGUF/tree/0c310b81bf173032834a44a5f308fab9a46ac481
