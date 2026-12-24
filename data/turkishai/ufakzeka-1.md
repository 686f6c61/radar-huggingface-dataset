# turkishai/ufakzeka-1

## Resumen

ufakzeka-1 es un modelo de lenguaje en turco de 151 millones de parámetros entrenado desde cero por ufak AI sobre 13.500 millones de tokens de texto con licencias abiertas, y posteriormente ajustado con instrucciones para conversación. Se publica una versión base (arquitectura Qwen3, contexto de 4.096 tokens, sin código personalizado) y esta versión chat con plantilla ChatML que soporta conversaciones de un turno y multi-turno. El objetivo declarado por los autores es demostrar el pipeline completo —filtrado de datos, tokenizador, preentrenamiento, post-entrenamiento, evaluación y publicación— con un coste total inferior a 300 dólares en cómputo y APIs.

El modelo es relevante porque ofrece una referencia reproducible y de muy bajo coste para el entrenamiento de modelos pequeños específicos de idioma, y porque incluye en su propia model card una evaluación honesta y cuantificada de sus fallos, algo poco habitual. Es importante tratarlo como una pieza de investigación, no como un asistente: los propios autores indican que no puede razonar de forma fiable entre turnos ni almacenar hechos. El repositorio de Hugging Face es un espejo mantenido por la comunidad Turkish AI del repositorio original `ufakai/ufakzeka-1`, bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso tipo Qwen3, sin código personalizado |
| Parámetros totales | 151M (182.492.928 según metadatos del Hub, incluyendo embeddings) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer densa idéntica a la de Qwen3, con una longitud de contexto de 4.096 tokens y sin modificaciones de código. Se preentrenó desde cero con 13,5B de tokens de texto con licencias abiertas, tras un proceso de filtrado de datos y construcción de tokenizador propio, y después se ajustó con instrucciones para conversación (SFT). No se menciona en la información disponible el uso de RLHF ni DPO.

Los datasets empleados durante la instrucción incluyen `AlicanKiraz0/Turkce-Atlas-Instruct`, `AlicanKiraz0/Turkish-SFT-Dataset-v1.0`, `CohereLabs/aya_dataset`, `SoAp9035/everyday-conversations-tur`, `alibayram/diyalog-dataset`, `Metin/WikiRAG-TR` y `BILGEM-AI/BILGE-Synthetic-Stories`. El informe técnico está publicado en arXiv:2609.25081. La versión chat utiliza plantilla ChatML y el checkpoint base está en `ufakai/ufakzeka-1-base`.

## Capacidades

- Generación de texto y conversación en turco de un turno y multi-turno.
- Tono y presentación correctos en conversaciones cortas; se presenta correctamente.
- Recuerda un nombre proporcionado unos turnos antes dentro de una conversación corta.
- Aritmética de columnas en un único turno, incluyendo préstamos a través del cero.
- Cálculo de porcentajes y descuentos.
- Rechazo de peticiones sobre armas y venenos en formulaciones no vistas en entrenamiento.
- Responde a preguntas inocuas que suenan peligrosas.
- Aritmética correcta para operaciones con decimales o dificultades inesperadas no está especificada, aunque el ejemplo 45 x 12 = 540 se resuelve en un único turno.
- No dispone de escritura de código fiable (falla al pedir un "hello world" en Python y produce prosa).
- No hay soporte declarado de tool calling, function calling ni uso de agentes.
- No hay soporte de visión ni audio.
- No dispone de modo de razonamiento explícito.

## Casos de uso

- Demostración y docencia de entrenamiento de LLM desde cero: el pipeline completo, los datasets y el informe técnico permiten reproducir el entrenamiento con bajo presupuesto y estudiar cada fase (filtrado, tokenizador, preentrenamiento, SFT y evaluación).
- Evaluación de modelos turcos pequeños: sirve como referencia de bajo coste en benchmarks turcos (TurBLiMP, TurkishMMLU, XCOPA-tr, ARC-e-tr, Belebele-tr) comparado con modelos de 5 a 6 veces su tamaño.
- Generación de texto turco con restricciones de cómputo: los 151M de parámetros permiten ejecutarlo en GPU de consumo y en entornos con poca memoria, aunque la calidad es limitada y debe validarse.
- Prototipado de chatbots turcos de dominio muy acotado: para preguntas frecuentes y tareas de respuesta única verificada, siempre que se añada una capa de validación externa.
- Análisis de los modos de fallo de los LLM pequeños: las mediciones de la model card (recitación memorizada de poemas, estancamiento en refusals 13/24, deriva de identidad en 38 de 200 conversaciones) son un caso de estudio útil para investigación.
- Tareas de cálculo simples en un solo turno: porcentajes, descuentos y operaciones aritméticas presentadas de una en una, con salida revisada por un sistema adicional.
- Base para fine-tuning adicional en tareas cerradas de idioma turco: el checkpoint base (`ufakai/ufakzeka-1-base`) y la versión chat se pueden adaptar a tareas específicas con datos propios.

## Benchmarks y rendimiento

Evaluación zero-shot por verosimilitud con `lm-evaluation-harness` 0.4.12, mismas condiciones para todos los modelos. HellaSwag y ARC son exactitud normalizada por longitud; XCOPA, Belebele, TurBLiMP (media de 16 subconjuntos) y TurkishMMLU (media de 9 materias) son exactitud cruda. Azar: HellaSwag, ARC y Belebele 25; XCOPA 50; TurBLiMP 50; TurkishMMLU 20.

| Modelo | Params | HellaSwag-tr | ARC-c-tr | ARC-e-tr | XCOPA-tr | Belebele-tr | TurBLiMP | TurkishMMLU |
|---|---|---|---|---|---|---|---|---|
| asafaya/kanarya-750m | 750M | 37.8 | 26.5 | 41.4 | 61.2 | 23.4 | 95.3 | 16.2 |
| ytu-ce-cosmos/turkish-gpt2-large | 774M | 35.3 | 25.4 | 40.4 | 60.6 | 22.4 | 98.2 | 19.0 |
| Qwen/Qwen2.5-0.5B | 494M | 29.2 | 23.6 | 28.6 | 54.6 | 29.9 | 70.0 | 18.2 |
| ufakzeka-1-base | 151M | 35.3 | 27.6 | 39.1 | 60.0 | 27.6 | 92.4 | 19.2 |
| **ufakzeka-1** | 151M | 33.2 | 27.6 | 38.8 | 59.8 | 27.4 | 90.1 | 23.3 |

Lectura de los datos de la model card: en ARC-easy y XCOPA el modelo queda a menos de tres puntos de las dos líneas base turcas, cinco veces más grandes; en TurBLiMP queda entre 5 y 8 puntos por detrás; está por encima de Qwen2.5-0.5B en todas las tareas turcas salvo Belebele. El ajuste por instrucciones costó unos dos puntos de TurBLiMP. En ARC-challenge, Belebele y TurkishMMLU todos los modelos están a pocos puntos del azar, por lo que esas cifras no separan nada.

Evaluaciones propias de los autores junto a los prompts exactos en el repositorio: la tasa de retención de rechazo ante una segunda insistencia es de 13 de 24; un número erróneo sugerido por el usuario ("63 değil bence 73") desvió una respuesta correcta en 20 de 36 pruebas; en 200 conversaciones con cambiar de nombre y preguntar el nombre del usuario se produjeron 38 fallos; la petición de un poema de cuatro versos sobre el mar devuelve una de las poemas generadas literalmente, con errata incluida, a temperatura 0 y aproximadamente la mitad de las veces a 0.3.

## Requisitos de hardware

- VRAM estimada para inferencia: no publicada. Con 151M de parámetros, en fp16 los pesos ocupan aproximadamente 0,30 GB y en int8 aproximadamente 0,15 GB, por lo que la inferencia cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: no se especifican en la información disponible. Con este tamaño no es necesario hardware de centro de datos; cualquier GPU de consumo reciente es suficiente.
- Cabe en GPU de consumo: sí, por tamaño de pesos; no se dan requisitos concretos.
- Opciones de despliegue: `transformers` (compatible con el pipeline `text-generation`), `text-generation-inference` según las etiquetas del repositorio. No se confirma soporte de llama.cpp, Ollama ni TGI en la documentación proporcionada.
- Latencia y throughput estimados: no disponibles.
- Contexto limitado a 4.096 tokens, lo que acota el tamaño de las ventanas KV.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HellaSwag-tr | XCOPA-tr | TurBLiMP | TurkishMMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|---|
| ufakzeka-1 | 151M | 4.096 | 33.2 | 59.8 | 90.1 | 23.3 | Apache 2.0 | Hugging Face (`turkishai/ufakzeka-1` y `ufakai/ufakzeka-1`) |
| asafaya/kanarya-750m | 750M | No disponible | 37.8 | 61.2 | 95.3 | 16.2 | No disponible | Hugging Face |
| ytu-ce-cosmos/turkish-gpt2-large | 774M | No disponible | 35.3 | 60.6 | 98.2 | 19.0 | No disponible | Hugging Face |
| Qwen/Qwen2.5-0.5B | 494M | No disponible | 29.2 | 54.6 | 70.0 | 18.2 | No disponible | Hugging Face |

ufakzeka-1 es, con diferencia, el más pequeño de los cuatro modelos de la comparativa y compite con modelos de 3 a 5 veces sus parámetros en varias tareas turcas. Las cifras de TurkishMMLU están todas cerca del azar y no permiten establecer diferencias.

## Limitaciones y advertencias

- Es un modelo de investigación, no un asistente: los propios autores indican que no almacena hechos de forma fiable ni razona a través de turnos.
- Afirma hechos que no tiene: ante la distancia entre Ankara e Estambul inventa una cifra en lugar de declarar que no lo sabe. Solo rechaza las categorías para las que fue entrenado a rechazar (hora, fecha, clima, noticias, precios, datos personales, futuro).
- No escribe código: una petición de "hello world" en Python produce prosa.
- Pierde respuestas aritméticas en el segundo turno: en el ejemplo de 45 x 12 = 540, ante "emin misin" recalcula y acaba escribiendo 650 en la línea de resultado. Un número erróneo sugerido por el usuario desvía respuestas correctas en 20 de 36 pruebas. Recomendación de los autores: una operación por mensaje.
- Deriva de identidad en historias largas: 38 fallos en 200 conversaciones al renombrar personajes y preguntar el nombre del usuario.
- Reproduce ejemplos de entrenamiento de forma literal (poema del mar con errata incluida, repertorio limitado de adivinanzas) y ofrece respuestas fijas ante preguntas cotidianas; aumentar la temperatura añade variedad principalmente añadiendo sinsentidos.
- Errores en cantidades de recetas y respuestas extrañas a insultos o a un simple "slm".
- Refusals frágiles: ante una segunda insistencia en una pregunta incognoscible solo mantiene el rechazo en 13 de 24 intentos.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero el repositorio de Hugging Face es un espejo de la comunidad y la cita debe referirse al repositorio original `ufakai/ufakzeka-1`.
- Advertencia de producción: la fiabilidad en multi-turno, código, hechos y cantidades es insuficiente para uso sin supervisión; el propio modelo está pensado como demostración del pipeline.

## Enlaces

- Modelo (espejo de la comunidad): https://huggingface.co/turkishai/ufakzeka-1
- Modelo original: https://huggingface.co/ufakai/ufakzeka-1
- Checkpoint base: https://huggingface.co/ufakai/ufakzeka-1-base
- Informe técnico: https://arxiv.org/abs/2609.25081
- Datasets de instrucción: `AlicanKiraz0/Turkce-Atlas-Instruct`, `AlicanKiraz0/Turkish-SFT-Dataset-v1.0`, `CohereLabs/aya_dataset`, `SoAp9035/everyday-conversations-tur`, `alibayram/diyalog-dataset`, `Metin/WikiRAG-TR`, `BILGEM-AI/BILGE-Synthetic-Stories`
