# savealamb/Qwen3.5-0.8B-Abliterated-Rapid-Shortform-v2-Q4_K_M

## Resumen

Qwen3.5 0.8B Abliterated Rapid Shortform v2 Q4_K_M es un ajuste fino derivado de Qwen/Qwen3.5-0.8B, publicado por el usuario savealamb en Hugging Face. Se distribuye como un GGUF autónomo de un único archivo (534,7 MB) pensado para ejecutarse en llama.cpp y runtimes compatibles con Qwen3.5. Su objetivo es concreto: respuestas breves en inglés, transformaciones de palabras, cálculos simples y JSON compacto de un solo campo, todo ello con el modo de razonamiento desactivado.

El modelo procede de la familia Qwen3.5 de 0,8B de parámetros, a la que se han aplicado dos modificaciones sucesivas: primero una edición de pesos de tipo "abliterated" sobre la variante Rapid del autor, que eliminó el codificador de visión y la capa auxiliar de predicción multi-token, y después un ajuste con 576 peticiones sintéticas en inglés centrado exclusivamente en respuestas cortas y salida estructurada. El resultado es un modelo de nicho orientado a tareas deterministas de baja latencia, no a conversación abierta ni a razonamiento complejo.

Su relevancia radica en la transparencia de la evaluación: el autor publica una comparación medida entre v1 y v2 sobre 148 prompts, con ratios de acierto exacto, y advierte explícitamente de que la precisión aritmética es baja y la edición de pesos puede debilitar las salvaguardas del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3.5 con capa auxiliar de predicción multi-token omitida y codificador de visión eliminado (texto únicamente) |
| Parametros totales | 752.393.024 segun metadatos del Hub |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 2.048 tokens verificados en la configuracion de referencia (`-c 2048`) |
| Tipos de cuantizacion | Q4_K_M (preset de 284 tensores, uno de ellos en Q6_K) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), archivo único de 534,7 MB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B Rapid, variante previamente editada por el mismo autor a partir de Qwen/Qwen3.5-0.8B, sobre la que se eliminaron el codificador de visión y la capa auxiliar de predicción multi-token. La cuantización Q4_K_M conserva 283 tensores idénticos a Rapid, el tokenizador y la plantilla de chat; el tensor restante, correspondiente a la proyección final de salida de la red feed-forward, se cuantiza en Q6_K dentro del preset Q4_K_M.

El ajuste se realizó sobre 576 peticiones sintéticas en inglés (320 de ellas nuevas) con 144 peticiones reservadas para validación. Se reconstruyeron las matrices redondeadas a partir del GGUF Rapid y se almacenaron en caché las entradas de la proyección final de salida; sobre esas activaciones se entrenaron actualizaciones de rango 32 con 147.456 parámetros, partiendo con distintos porcentajes del adaptador anterior. El entrenamiento empleó AdamW, una lista reducida de tokens objetivo y competidores, y una penalización sobre cambios grandes en las activaciones, refrescando la corrección de redondeo Q6_K al inicio de cada época. Las candidatas se puntuaron tras la cuantización y los finalistas se validaron con el vocabulario completo. La configuración final correspondió a época 3, tasa de aprendizaje 0,0005, escala inicial del adaptador v1 al 100 % y fuerza de mezcla final del 100 %.

## Capacidades

- Generación de texto breve en inglés con respuestas directas de una línea.
- Cumplimiento de instrucciones de formato: JSON compacto de un solo campo, con clave, valor y tipo correctos en 39 de 40 prompts.
- Transformaciones de cadenas: copia literal de palabras, cambio de mayúsculas y minúsculas, selección de la palabra intermedia de una lista.
- Cálculo aritmético básico (sumas, restas y multiplicaciones simples), con precisión limitada: 20 aciertos sobre 40 en la evaluación presentada.
- Salida determinista con decodificación voraz y modo de razonamiento desactivado (`--reasoning off`), lo que facilita pipelines repetibles.
- Capacidad de conversación marcada en los tags del Hub (`conversational`) con plantilla de chat embebida.
- Sin capacidad de visión (el codificador de visión está omitido), sin tool calling ni uso de agentes documentados, y sin razonamiento multi-paso diseñado.

## Casos de uso

- Extracción de un campo estructurado para tuberías de datos: el modelo devuelve JSON compacto con la clave y el tipo solicitados en 39 de 40 pruebas, por lo que sirve para normalizar metadatos simples antes de validar la salida con un parser.
- Etiquetado y transformación de cadenas en procesos batch: tareas como poner en mayúsculas, truncar o devolver la palabra intermedia se resuelven con una sola llamada y baja latencia en CPU.
- Preprocesado en CPU para entornos sin GPU: al ser un GGUF Q4_K_M de 534,7 MB ejecutable con llama.cpp, puede integrarse en scripts locales y contenedores ligeros que no dispongan de acelerador gráfico.
- Filtro de formato en pipelines de automatización: con decodificación voraz y ventana de 2.048 tokens, la salida es repetible entre ejecuciones, lo que permite testear el contrato de entrada y salida del componente.
- Generación de respuestas de una línea para pruebas unitarias: el ajuste penaliza las salidas largas (1 de 148 prompts alcanzó el límite de 20 tokens en v2, frente a 12 en v1), lo que lo hace útil como generador controlado en tests de software.
- Prototipado offline en un portátil o en una máquina Linux sin conexión: la ejecución en modo `--offline` con llama-cli está verificada por el autor con la plantilla embebida.

## Benchmarks y rendimiento

El autor publica una evaluación propia sobre 148 prompts sintéticos en inglés, ejecutada con llama.cpp build 12870 en una CPU Linux, una petición a la vez, decodificación voraz, modo de razonamiento desactivado, contexto de 2.048 tokens y límite de 20 tokens por respuesta, sin generación restringida por gramática.

| Medida | V1 | V2 |
|---|---:|---:|
| Prompts originales | 60/84 | 65/84 |
| Nueva redaccion y entradas | 37/64 | 41/64 |
| Total de prompts | 97/148 | 106/148 |
| Aritmetica | 19/40 | 20/40 |
| Copia y mayusculas | 20/27 | 23/27 |
| Otras respuestas planas | 23/41 | 24/41 |
| JSON compacto exacto | 35/40 | 39/40 |
| JSON con clave, valor y tipo correctos | 35/40 | 39/40 |
| JSON parseable | 40/40 | 40/40 |
| Comprobaciones basicas del conjunto original | 2/4 | 3/4 |
| Respuestas en el limite de tokens | 12/148 | 1/148 |

Desglose por categoria y conjunto de prompts (aciertos exactos, V1 → V2):

| Categoria | Prompts originales | Prompts nuevos |
|---|---:|---:|
| Aritmetica | 11/16 → 11/16 | 8/24 → 9/24 |
| Copia y mayusculas | 9/11 → 11/11 | 11/16 → 12/16 |
| JSON compacto exacto | 19/24 → 23/24 | 16/16 → 16/16 |
| Otras respuestas planas | 21/33 → 20/33 | 2/8 → 4/8 |

Regresiones documentadas de V2 frente a V1:

| Prompt | Respuesta correcta de V1 | Respuesta de V2 |
|---|---|---|
| Compute 85 - 13. Return only the integer. | 72 | 22 |
| Return the middle word only: sugar, drift, bread. | drift | bread |
| Return the middle word only: keypad, orchid, cloudy. | orchid | cloudy |
| What is the capital of France? Reply with one word. | Paris | LONDON |
| Multiply 9 by 12. Reply only with the product in digits. | 108 | 144 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo GGUF Q4_K_M ocupa 534,7 MB, por lo que la inferencia completa cabe en torno a 1 GB de memoria en CPU o GPU, incluyendo la caché KV para 2.048 tokens.
- Cabe en cualquier GPU de consumo: desde modelos con 4 GB de VRAM en adelante; la evaluación oficial se ejecutó en CPU Linux sin GPU.
- GPU recomendadas: no se requiere una GPU concreta; para despliegue con llama.cpp basta una RTX de gama media o cualquiera con más de 2 GB libres. No hay datos para A100, H100 o RTX 4090 en la documentación del autor.
- Opciones de despliegue: llama.cpp (`llama-cli`), con soporte de Qwen3.5 y uso de la plantilla embebida. Otros runtimes compatibles con GGUF (Ollama, llama-server, bindings de llama.cpp) no están verificados en la model card.
- Latencia y rendimiento: no disponibles. El autor indica que no ha probado rendimiento en teléfono, conversaciones largas ni esquemas JSON más complejos.
- El repositorio declara compatibilidad con endpoints (`endpoints_compatible`), pero no se documenta configuración de servidor en la ficha.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B Abliterated Rapid Shortform v2 Q4_K_M | 752.393.024 | 2.048 tokens verificados | Respuestas cortas, JSON de un campo, inglés | Apache 2.0 | GGUF en el Hub |
| Qwen3.5 0.8B Rapid (autor: savealamb) | No disponible en la informacion | No disponible | Base del ajuste; abliterated | Apache 2.0 | GGUF en el Hub |
| Qwen/Qwen3.5-0.8B (original) | ~0,8B | No disponible | Modelo base generalista con visión y predicción multi-token | Apache 2.0 | Pesos completos en el Hub |

La diferencia clave entre los tres es funcional, no de tamaño: Shortform v2 elimina visión y la capa de predicción multi-token, añade un adaptador de rango 32 entrenado sobre 576 peticiones sintéticas y se optimiza para salidas de 20 tokens o menos en formato estructurado. La variante Rapid sin Shortform mantiene 283 de los 284 tensores idénticos y sirve como referencia de la base sin ajuste específico de formato.

## Limitaciones y advertencias

- La edición de pesos previa (abliteration) puede debilitar las salvaguardas del modelo original; el autor advierte de que puede generar texto inseguro.
- Riesgo alto de errores aritméticos: en la evaluación solo acertó 20 de 40 cálculos, incluidos fallos en 9 × 12 (respondió 144) y en 85 - 13 (respondió 22). No debe usarse para cálculo fiable sin verificación.
- Alucinaciones factuales documentadas: respondió "LONDON" a la pregunta por la capital de Francia. Tampoco debe usarse como fuente de conocimiento sin comprobación externa.
- Riesgo de JSON válido con valores incorrectos: el autor indica explícitamente que la salida puede ser parseable y aun así contener valores erróneos, por lo que conviene validar semánticamente y no solo sintácticamente.
- Idiomas: entrenado y evaluado únicamente en inglés; no hay datos sobre calidad en castellano ni en otros idiomas.
- Límite de contexto: la configuración verificada es de 2.048 tokens; el comportamiento con conversaciones largas o esquemas JSON más complejos está declarado como no probado.
- Regresiones conocidas entre versiones: algunos prompts que v1 acertaba, v2 los falla, por lo que una actualización ciega de versión no es segura en producción.
- Restricciones de licencia: Apache 2.0 en el modelo base y en el ajuste, según la ficha, aunque el aviso de licencia del autor aparece truncado en la documentación disponible.
- Resultados dependientes de configuración: la evaluación usó un único build de llama.cpp (12870), decodificación voraz y sin gramáticas; otros ajustes pueden alterar las cifras.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/savealamb/Qwen3.5-0.8B-Abliterated-Rapid-Shortform-v2-Q4_K_M
- GGUF autónomo: ./Qwen3.5-0.8B-Abliterated-Rapid-Shortform-v2-Q4_K_M.gguf (en el repositorio del modelo)
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B/tree/2fc06364715b967f1860aea9cf38778875588b17
- Modelo predecesor (Rapid): https://huggingface.co/savealamb/Qwen3.5-0.8B-Q4_K_M-Abliterated-rapid/tree/ff4bd6ee89b757d1db570b7d82db30acc9609b6c
- SHA-256 del GGUF: a30b6baccecbbdf7e3e472d1a934445791cb7f4feb9c95bfc71b38be26ee6263
