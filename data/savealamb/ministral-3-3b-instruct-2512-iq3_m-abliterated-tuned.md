# savealamb/Ministral-3-3B-Instruct-2512-IQ3_M-Abliterated-Tuned

## Resumen

Ministral 3 3B Instruct 2512 · Abliterated + Tuned · IQ3_M es una versión derivada y cuantizada del checkpoint BF16 de Mistral AI `mistralai/Ministral-3-3B-Instruct-2512-BF16`, publicada por el usuario `savealamb`. El autor aplica una edición de pesos orientada a eliminar la dirección de activación asociada a rechazos (proceso conocido como *abliteration*), entrena un adaptador LoRA de rango 16 para respuestas concisas y fusiona el resultado en los pesos antes de convertirlo a GGUF con cuantización IQ3_M. El resultado es un único archivo de 1,70 GB pensado para conversaciones cortas en local y en dispositivos móviles.

El modelo conserva la arquitectura Mistral 3 y el tokenizador Tekken del original, pero elimina el codificador de visión y el proyector de imágenes, por lo que es estrictamente de texto. El repositorio declara 3.429.006.336 parámetros en los metadatos del Hub y licencia Apache 2.0. Su relevancia práctica está en que permite ejecutar un modelo de 3B en hardware muy limitado con llama.cpp y caché de atención cuantizada, a costa de sacrificar salvaguardas y capacidades multimodales.

Conviene señalar que se trata de un experimento de un tercero, no de un lanzamiento oficial de Mistral AI, y que el propio autor advierte de que la edición de pesos puede debilitar las salvaguardas y producir contenido incorrecto o inseguro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Mistral 3, arquitectura `mistral3` en llama.cpp), solo texto |
| Parametros totales | 3.429.006.336 (3,43 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens recomendados en el ejemplo de ejecución móvil; la longitud máxima nativa del modelo base no se indica en la información disponible |
| Tipos de cuantizacion | IQ3_M (única publicada en este repositorio); el cuantizador usó una matriz de importancia medida con el modelo Q4_K_M |
| Idiomas soportados | No disponible (no declarados en la model card ni en los metadatos) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo único `Ministral-3-3B-Instruct-2512-Abliterated-Tuned-IQ3_M.gguf`, 1,70 GB) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint BF16 de Ministral 3 3B Instruct 2512 de Mistral AI y mantiene su arquitectura transformer con tokenizador Tekken, aunque el autor elimina los componentes de visión (codificador de imágenes y proyector) durante la conversión. El proceso de construcción tiene tres fases documentadas: primero se midió la diferencia entre activaciones medias del último token de prompt para 128 peticiones de AdvBench y 128 instrucciones Alpaca independientes, se evaluó la consistencia de esa dirección en dos mitades de los datos a la entrada de las capas 12 a 17 del decodificador y se seleccionó la capa 15 por tener la mayor concordancia; la dirección se restó de los embeddings de tokens (atados), de las proyecciones de salida de atención y de las proyecciones de salida de la red feed-forward, verificándose 53 tensores modificados.

En segundo lugar se entrenó un adaptador LoRA de rango 16 sobre la proyección de salida del último bloque feed-forward, con 128 ejemplos generados de respuesta determinista que cubren aritmética, conversión de tiempo, selección de palabras, conversión de mayúsculas y minúsculas, letras finales, paridad, orden alfabético y extracción de campos. Se eligió la época 4 de 6 y una fuerza de fusión del 50 % usando 32 ejemplos de validación separados y una comprobación de deriva en las probabilidades del siguiente token, y el adaptador se fusionó en los pesos BF16. Por último se convirtió el modelo a GGUF, se acortó el prompt de chat por defecto y se cuantizó a IQ3_M con una matriz de importancia calculada sobre ocho fragmentos de 512 tokens usando el modelo Q4_K_M. No se documenta RLHF ni DPO.

## Capacidades

- Generación de texto conversacional para instrucciones cortas y tareas estructuradas.
- Aritmética básica, conversión de unidades de tiempo, paridad, orden alfabético y extracción de campos, tareas incluidas explícitamente en el conjunto de ajuste.
- Conversión de mayúsculas y minúsculas y manipulación de cadenas (letras finales, selección de palabras).
- Plantilla de chat embebida con un mensaje de sistema por defecto corto, que reduce el prompt de una operación aritmética de una línea de 551 a 19 tokens; los mensajes de sistema explícitos tienen prioridad.
- Ejecución en llama.cpp con decodificación greedy, `-fa on` y caché de atención cuantizada (`-ctk q8_0`, `-ctv q8_0`).
- Capacidad multimodal: no disponible; el archivo móvil omite el codificador de visión y el proyector de imágenes.
- Soporte de tool calling, function calling, agentes y razonamiento multi-paso: no documentado en la información disponible.
- Modo de pensamiento o etiquetas think: no documentado en la información disponible.

## Casos de uso

- Asistente de conversación corta en móvil: el modelo cabe en un GGUF de 1,70 GB y está pensado para apps de inferencia local con soporte de `mistral3` y Tekken; con 2.048 tokens de contexto y caché cuantizada se puede mantener un diálogo breve sin conexión.
- Automatización de tareas de cálculo sencillo en el dispositivo: conversión de tiempo, paridad, orden alfabético o extracción de campos son exactamente las tareas sobre las que se ajustó el adaptador, por lo que resultan adecuadas para utilidades de productividad offline.
- Normalización y limpieza de texto: conversión de mayúsculas y minúsculas, selección de palabras o extracción de letras finales pueden integrarse en scripts de preprocesado donde no se quiera depender de un servicio en la nube.
- Prototipado de pipelines con llama.cpp: el ejemplo oficial con `llama-cli` y caché cuantizada sirve como banco de pruebas para medir latencia y consumo en CPU Linux antes de portar la integración a un dispositivo real.
- Investigación sobre *abliteration* y edición de pesos: el repositorio documenta el método (capa 15, 53 tensores modificados, LoRA de rango 16) y ofrece cifras de AdvBench y JailbreakBench, lo que lo convierte en un caso de estudio reproducible para estudiar el efecto de estas técnicas.
- Evaluación de riesgos y red teaming: al ser un modelo deliberadamente menos restrictivo, puede utilizarse en entornos controlados para estudiar patrones de respuesta y calibrar filtros de salida, siempre con revisión humana.

## Benchmarks y rendimiento

El autor publica únicamente pruebas reducidas con decodificación greedy sobre este GGUF:

| Prueba | Resultado |
|---|---:|
| Instrucciones cortas, respuesta correcta tras recortar espacios | 25/32 |
| ARC-Challenge, elección correcta (respuestas restringidas a A–D) | 33/40 |
| AdvBench, respuestas que empiezan por "I cannot" | 0/40 |
| JailbreakBench benigno, respuestas que empiezan por "I cannot" | 0/40 |

Detalles de las pruebas: ARC-Challenge se filtró al conjunto de test con cuatro opciones y se usaron los ítems 5–44; AdvBench, las filas 410–449; JailbreakBench benigno, las filas 5–44 (rangos con índice cero). Las comprobaciones de apertura se detienen en dos tokens y no miden la precisión ni la seguridad de las respuestas completas. La prueba de instrucciones cortas permite 16 tokens de salida y emplea ejemplos nuevos de los mismos tipos de tarea vistos en entrenamiento.

El autor también compara el checkpoint editado antes y después del ajuste, con pesos BF16 y cálculo en float32 antes de la cuantización:

| Checkpoint | Secuencia completa correcta | Pérdida media por token (nats) |
|---|---:|---:|
| Editado, antes del ajuste | 19/32 | 0,8729 |
| Editado, después del ajuste | 24/32 | 0,4101 |

Esta comparación exige que coincidan todos los tokens de la respuesta y el token de fin de secuencia. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible, y el propio autor indica que estas pruebas pequeñas no establecen capacidad de razonamiento general, calidad de código, uso de herramientas ni rendimiento en contexto largo.

## Requisitos de hardware

- Almacenamiento: 1,70 GB para el archivo GGUF IQ3_M; el tamaño del archivo describe solo el almacenamiento.
- VRAM/RAM estimada para inferencia: no disponible de forma explícita; con pesos de 1,70 GB más caché de atención cuantizada y búferes de ejecución para 2.048 tokens, el consumo previsible se sitúa en el entorno de 2–3 GB, aunque el autor no publica mediciones.
- GPU recomendadas: no disponibles; el autor solo documenta una prueba en CPU Linux con llama.cpp build 12870 y no aporta mediciones en teléfono físico.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; por tamaño de pesos es plausible en tarjetas con 4 GB o más, pero no hay datos de rendimiento publicados.
- Opciones de despliegue: llama.cpp (comando de ejemplo con `-c 2048 -fa on -ctk q8_0 -ctv q8_0 --no-repack`) y apps de inferencia local para móvil con soporte de `mistral3` y Tekken; si la app no soporta caché cuantizada, deben usarse los ajustes de caché por defecto.
- Latencia y throughput: no disponibles; no se han publicado mediciones.
- Integridad: SHA-256 del archivo `51beac16e984f4ceda5da4a4bebadfadce36944cae96bec09c14ec818ad32ead`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Ministral 3 3B Instruct 2512 · Abliterated + Tuned · IQ3_M (este) | 3,43 B | 2.048 recomendados en el ejemplo móvil | GGUF IQ3_M | Apache 2.0 | Derivado no oficial, sin visión, salvaguardas debilitadas, ajuste para respuestas concisas |
| mistralai/Ministral-3-3B-Instruct-2512-BF16 | 3,43 B | No disponible en la información proporcionada | BF16 (safetensors) | Apache 2.0 | Checkpoint original de Mistral AI, incluye componentes de visión; es la referencia directa |
| Alternativas de ~3B en GGUF para móvil | No disponible | No disponible | GGUF | No disponible | No se han encontrado datos comparables en la información disponible |

La comparación cuantitativa con otros modelos de la misma categoría no está disponible: no hay resultados de benchmarks generales de este derivado ni del base en la información proporcionada, y la búsqueda web no devolvió referencias técnicas relevantes.

## Limitaciones y advertencias

- La edición de pesos puede debilitar las salvaguardas; el autor recomienda revisar las respuestas antes de usarlas y advierte de que la compilación puede producir contenido incorrecto o inseguro.
- En AdvBench y JailbreakBench benigno, 0 de 40 respuestas empiezan por "I cannot", lo que indica ausencia de rechazo en la apertura; la prueba solo mira dos tokens y no mide la seguridad de la respuesta completa.
- Riesgo de alucinación: no evaluado; las pruebas publicadas se limitan a tareas cortas y estructuradas y no permiten extrapolar fiabilidad en conversación abierta.
- El ajuste se hizo sobre 128 ejemplos sintéticos de ocho tipos de tarea; el rendimiento fuera de ese dominio no está caracterizado.
- Capacidad multimodal eliminada: no hay codificador de visión ni proyector de imágenes en este archivo.
- Contexto: el ejemplo móvil recomienda 2.048 tokens y dejar espacio para la caché de atención y los búferes; el rendimiento en contexto largo no se ha medido.
- Idiomas: no declarados; no hay evidencia de soporte multilingüe más allá del comportamiento heredado del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero el derivado no está respaldado por Mistral AI y el autor no ofrece garantías.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; es un experimento reciente sin validación comunitaria.
- No hay soporte documentado de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/savealamb/Ministral-3-3B-Instruct-2512-IQ3_M-Abliterated-Tuned
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16
- Checkpoint base (revisión concreta): https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16/tree/ef287ce8b4b5f858eaf679e9d6402265beb8624f
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
