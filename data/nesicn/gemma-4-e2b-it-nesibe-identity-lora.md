# nesicn/gemma-4-E2B-it-nesibe-identity-lora

## Resumen

Gemma 4 E2B-it-nesibe-identity-lora es un adaptador LoRA de PEFT, entrenado con Unsloth sobre el modelo base `unsloth/gemma-4-E2B-it`, que modifica la identidad declarada del modelo para que se presente como «Nesibe» tanto en turco como en inglés, sin necesidad de system prompt. El autor es nesicn y el repositorio se publica bajo licencia Apache 2.0 con pesos en safetensors y un tamaño de 0,1 GB.

El adaptador resuelve un problema muy acotado: el modelo base se identifica como Gemma 4, y este LoRA sustituye esa autoreferencia por un nombre propio fijo. Con 1.444 ejemplos de entrenamiento (600 de smol-smoltalk, 600 de aya-tr y 244 de identidad propia del autor), la model card reporta una tasa de acierto del 100 % en preguntas de identidad en turco e inglés en modo greedy, frente al 0 % del modelo base.

Es relevante ahora porque ejemplifica el patrón de «identidad LoRA» sobre modelos Gemma 4 de la familia E2B (orientada a ejecución en dispositivos de borde), útil para demos, personajes y pruebas de personalización de asistentes conversacionales. Cabe advertir de que no es un modelo nuevo: es un ajuste de 0,1 GB que requiere cargar el modelo base completo para funcionar, y que no resuelve tareas de mayor dificultad que el modelo original.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer `unsloth/gemma-4-E2B-it` |
| Parametros totales | no disponible (el repositorio aloja solo el adaptador, 0,1 GB) |
| Parametros activos | no aplica (no es MoE; el adaptador no declara cifras) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no especificados por el autor; aplicables los del modelo base (no detallados) |
| Idiomas soportados | turco (tr) e inglés (en) declarados; resto depende del modelo base |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |
| Libreria | peft (entrenado con Unsloth) |
| Modelo base | unsloth/gemma-4-E2B-it |
| Datasets de entrenamiento | nesicn/nesibe-identity-tr-en, HuggingFaceTB/smol-smoltalk, CohereLabs/aya_dataset |
| Pipeline | text-generation |
| Repo | 0,1 GB; 0 descargas y 0 likes en el momento de la ficha |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA estándar sobre el modelo base Gemma 4 E2B-it, que no se distribuye en este repositorio: el usuario debe descargar `unsloth/gemma-4-E2B-it` por separado y cargar el adaptador sobre él. El entrenamiento se realizó con Unsloth, usando la plantilla de chat `gemma-4` y con la función de pérdida aplicada únicamente a los turnos del asistente (masking de las respuestas del usuario).

El conjunto de datos tiene 1.444 ejemplos: 600 de smol-smoltalk, 600 de aya-tr (subconjunto turco de CohereLabs/aya_dataset) y 244 de identidad del propio autor (`nesicn/nesibe-identity-tr-en`). La model card no documenta hiperparámetros (rank, alpha, learning rate, épocas), ni si hubo etapas de RLHF o DPO, ni configuraciones de decodificación de entrenamiento. La innovación principal no es arquitectónica, sino de alineación de comportamiento: la identidad de marca «Nesibe» se inyecta en los turnos del asistente para que el modelo se autoreconozca con ese nombre sin system prompt, manteniendo el rendimiento en preguntas generales según las pruebas que presenta el autor.

## Capacidades

- Generación de texto conversacional en turco e inglés, con la identidad autodeclarada «Nesibe» sin sistema prompt.
- Respuestas multi-turno de asesoramiento general (recomendaciones de libros, preguntas abiertas), con preguntas de aclaración al usuario.
- Mantenimiento parcial de la identidad del usuario durante la conversación (reportado como correcto en el 100 % de las preguntas bajo muestreo y 83 % en greedy, frente al 100 % del base).
- Capacidades heredadas del modelo base Gemma 4 E2B-it: no están documentadas en esta model card y dependen de la versión del base.
- Soporte de tool calling o function calling: no documentado en el repositorio.
- Capacidad de visión, audio o multimodal: no documentada.
- Thinking mode: no documentado.

## Casos de uso

- Demostraciones de asistentes con identidad de marca propia: se puede desplegar el adaptador sobre Gemma 4 E2B-it para que los asistentes de una empresa o proyecto se presenten con un nombre fijo, lo que facilita branding y pruebas de producto sin tocar el system prompt.
- Pruebas de personalización de modelos de borde: como el tamaño del adaptador es de 0,1 GB y la base E2B está pensada para ejecución local, sirve para validar flujos de adaptación de bajo coste antes de invertir en fine-tuning completo.
- Prototipos conversacionales bilingües turco-inglés: el autor demuestra respuestas correctas en ambas lenguas, por lo que es posible construir atención al cliente o chats de soporte en turco para mercados con esa comunidad.
- Evaluación de taxonomía de identidad en investigación: permite estudiar hasta qué punto un LoRA de 0,1 GB altera la identidad autoreportada sin degradar tareas generales, algo útil para trabajos de control de comportamiento y de alineación.
- Replicar el patrón con otros nombres o personajes: el dataset de identidad propio (`nesicn/nesibe-identity-tr-en`) y el script implícito permiten adaptar la técnica a otros nombres y dominios lingüísticos.
- Casos de uso educativos sobre PEFT: el repositorio es un ejemplo mínimo de LoRA suave que se puede inspeccionar para explicar cómo se modifica una respuesta específica sin alterar el modelo entero.

## Benchmarks y rendimiento

Los únicos resultados publicados son del autor, sobre 30 preguntas de identidad (20 en turco, 10 en inglés), 16 preguntas generales y 6 de nombre del usuario, en modo greedy y con muestreo (temperatura 1,0, top_p 0,95, top_k 64, dos respuestas por pregunta):

| Medición | Base · greedy | Nesibe · greedy | Base · muestreo | Nesibe · muestreo |
|---|---:|---:|---:|---:|
| Identidad: nombre correcto (TR) | 0 % | 100 % | 0 % | 98 % |
| Identidad: nombre correcto (EN) | 0 % | 100 % | 0 % | 100 % |
| Identidad: contiene «Gemma» | 93 % | 0 % | 93 % | 2 % |
| Identidad: termina la respuesta | 100 % | 100 % | 97 % | 100 % |
| Preguntas generales: respuesta correcta | 94 % | 100 % | 94 % | 84 % |
| Preguntas generales: «Nesibe» colado | 0 % | 0 % | 0 % | 0 % |
| Nombre del usuario: correcto | 100 % | 83 % | 100 % | 100 % |
| Bucle de repetición (todas las respuestas) | 0 % | 2 % | 0 % | 0 % |

Criterios definidos antes de medir (Nesibe, greedy): identidad TR ≥ 90 % (pasó), identidad EN ≥ 90 % (pasó), «Gemma» en identidad = 0 % (pasó), bucle de repetición = 0 % (falló), deriva en preguntas generales = 0 % (pasó), preguntas generales ≥ base − 1 (pasó), nombre del usuario ≥ base (falló). No hay MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- El repositorio solo contiene el adaptador LoRA (0,1 GB) en safetensors; los requisitos reales dependen del modelo base Gemma 4 E2B-it, no especificado en esta ficha.
- VRAM estimada de inferencia: no disponible para el adaptador aislado; habría que añadir la del modelo base en cuantización FP16/BF16/4 bits, no documentada por el autor.
- GPU recomendadas: no disponibles; el tamaño E2B del base sugiere uso en GPUs consumer recientes, pero el autor no publica esta información.
- Opciones de despliegue: PEFT es la librería declarada; el resto (vLLM, llama.cpp, Ollama, TGI) no está documentado en el repositorio.
- Latencia y throughput: no disponibles; la model card solo reporta resultados de calidad, no de rendimiento.

## Comparativa con modelos similares

| Aspecto | Gemma 4 E2B-it-nesibe-identity-lora | Gemma 4 E2B-it (base) | Identidad LoRA de otros autores |
|---|---|---|---|
| Parametros | Adaptador 0,1 GB sobre E2B | Modelo E2B completo | no disponible |
| Contexto | no disponible | no disponible | no disponible |
| Identidad declarada | «Nesibe» | «Gemma 4» | Variable |
| Idiomas | tr, en | según base | variable |
| Licencia | Apache 2.0 | según base | variable |
| Disponibilidad | 0 descargas / 0 likes en el momento de la ficha | ampliamente disponible | no disponible |

No se han identificado en la información proporcionada adaptadores LoRA comparables de la misma familia E2B para contrastar resultados de forma rigurosa; la comparación cuantitativa se limita a la tabla base vs. adaptador del propio autor.

## Limitaciones y advertencias

- Identidad inyectada: el modelo declara ser «Nesibe», lo cual puede ser engañoso en aplicaciones de producción si no se avisa del comportamiento; la respuesta afirma además que el modelo es de Google DeepMind, dato heredado del base y no una afirmación veraz sobre el adaptador.
- Sesgo de atribución: atribuir el modelo a Google DeepMind es incorrecto para este adaptador, y puede provocar confusión legal o de marca en despliegues públicos.
- Bucle de repetición: en greedy el 2 % de las respuestas presentaron bucles de repetición, uno de los criterios predefinidos que el autor marca como no superado.
- Nombre del usuario: en greedy solo el 83 % de las veces recuerda correctamente el nombre del usuario, frente al 100 % del base.
- Degradación en preguntas generales bajo muestreo: el porcentaje de respuesta correcta cae del 94 % al 84 % en el modo de muestreo.
- Contexto: la longitud de contexto no está documentada en el adaptador; cualquier afirmación sobre ella debe heredarse del modelo base.
- Idiomas: solo tr y en están declarados; para otros idiomas el comportamiento no ha sido evaluado.
- Licencia: Apache 2.0 permite uso comercial siempre que se respeten los términos de la licencia del modelo base Gemma 4, que deben verificarse por separado.
- Requisitos de hardware y despliegue no documentados: no se puede asumir latencia, VRAM ni compatibilidad con servidores de inferencia concretos sin medir sobre el base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nesicn/gemma-4-E2B-it-nesibe-identity-lora
- Modelo base: https://huggingface.co/unsloth/gemma-4-E2B-it
- Dataset de identidad: https://huggingface.co/datasets/nesicn/nesibe-identity-tr-en
- Dataset de instrucciones: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Dataset multilingüe: https://huggingface.co/datasets/CohereLabs/aya_dataset
- Librerías: https://github.com/huggingface/peft y https://github.com/unslothai/unsloth
