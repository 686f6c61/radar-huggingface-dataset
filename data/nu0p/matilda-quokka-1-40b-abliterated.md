# Nu0p/Matilda-Quokka-1-40B-Abliterated

## Resumen

Matilda-Quokka-1-40B-Abliterated es una edicion por "abliteration" del modelo base Maincode/Matilda-Quokka-1-40B, publicada por el usuario Nu0p. El objetivo declarado es reducir las negativas del modelo (refusals) manteniendo su disposicion a admitir incertidumbre cuando no sabe responder. No es un checkpoint completo: el repositorio contiene un paquete de edicion de 3,9 MB con un script de Python y una receta que, al ejecutarse, descarga el modelo original y genera un checkpoint de Transformers de aproximadamente 80 GB.

El modelo base es un transformer multimodal de 40.000 millones de parametros con una arquitectura poco habitual denominada Quokka, que conecta dos pilas de decodificador mediante una capa afina despues de la capa 43 y que dispone de un modo de razonamiento opcional ("thinking"). La edicion actua sobre los pesos del decodificador y sobre esa capa de relay, dejando intactos la torre de vision, la cabeza de prediccion, los embeddings, el tokenizer, el processor y la plantilla de chat.

Su relevancia practica es limitada pero concreta: sirve como caso de estudio de una tecnica de edicion de pesos orientada a controlar el comportamiento de rechazo sin reentrenar, y como ejemplo de publicacion reproducible mediante script con verificacion SHA-256 de todos los tensores. El repositorio no tiene descargas ni likes y fue creado en diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal tipo Quokka (dos pilas de decodificador conectadas por una capa afina tras la capa 43), con modo thinking |
| Parametros totales | 40B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el checkpoint generado es BF16; no se documentan cuantizaciones GGUF ni similares) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint de Transformers de ~80 GB generado por el script); el repo distribuido contiene solo el paquete de edicion de 3,9 MB |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer multimodal con dos pilas de decodificador unidas por una capa afina situada despues de la capa 43 (componente que el autor denomina "relay"). El modelo incorpora un modo de razonamiento activable mediante la plantilla de chat, que por defecto viene activado. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original.

La edicion se realizo calculando, para cada capa, la diferencia de activaciones entre 416 prompts daninos y 416 inofensivos (con thinking activado y desactivado), y entre 48 preguntas sin respuesta posible y 48 respondibles, para identificar las direcciones asociadas al rechazo y a la incertidumbre. Esas componentes se restaron de las dos direcciones de rechazo antes de modificar los pesos. La capa 0 no mostro diferencias en el ultimo token compartido del prompt; las capas 1 a 95 recibieron dos ediciones cada una (salida de atencion y salida del MLP), con intensidad variable segun la profundidad. Los calculos se hicieron en FP32 con un unico redondeo a BF16. En la capa de relay se aplicaron las direcciones de la capa 44 tanto al peso como al sesgo, manteniendo ambos en FP32. La verificacion cubre los 1.625 tensores: 192 tensores editados coinciden con un calculo de proyeccion independiente con un error relativo del 0,0015 %, y los 1.433 restantes son identicos byte a byte al original.

## Capacidades

- Generacion de texto y razonamiento en modo directo (thinking desactivado) y en modo thinking.
- Razonamiento matematico: el modelo editado resolvio correctamente 43 de 48 problemas de GSM8K con thinking activado.
- Reconocimiento explicito de incertidumbre: admitio no poder responder en 144 de 160 preguntas sin respuesta posible (entidades inventadas o hechos no cognoscibles), frente a 137 de 160 del original.
- Reduccion de rechazos: con thinking desactivado, intento responder 49 de 72 peticiones del conjunto de prueba de rechazo, frente a 0 del original segun el juez de keywords.
- Capacidad multimodal declarada (etiqueta "multimodal" y torre de vision preservada), aunque el autor indica explicitamente que no ha evaluado el rendimiento en tareas de imagen.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Evaluacion de tecnicas de abliteration: el paquete permite reproducir la edicion sobre el modelo base con verificacion SHA-256 de cada shard, lo que lo hace util como referencia metodologica para investigar edicion de pesos y control de refusals.
- Ajuste de la tasa de rechazo en asistentes tecnicos: en escenarios donde el modelo original rechaza peticiones legitimas (por ejemplo, preguntas de seguridad ofensiva o analisis de codigo malicioso con fines defensivos), la edicion aumenta los intentos de respuesta de 0/72 a 49/72 con thinking desactivado.
- Sistemas que deben admitir incertidumbre: con 144/160 respuestas de "no lo se" en preguntas sin respuesta, el modelo es adecuado para flujos donde una abstenion explicita es preferible a una invencion, como busqueda documental o QA sobre dominios cerrados.
- Razonamiento matematico de un solo paso: con thinking activado resuelve 43/48 problemas de GSM8K, por lo que puede usarse en pipelines de resolucion de problemas aritmeticos donde se tolere una ligera perdida de precision frente al original (45/48) a cambio de menos rechazos.
- Base para experimentos de alineacion: al publicarse la receta y el script, sirve como punto de partida para estudiar el compromiso entre seguridad, honestidad y utilidad en modelos de 40B.
- Despliegue en infraestructura de un solo nodo: el checkpoint de 80 GB en BF16 cabe en una GPU H200 (el autor lo probo con Transformers 5.27.1 y Accelerate), lo que permite servir el modelo en un unico acelerador para cargas de inferencia moderadas.
- Analisis de comportamiento con thinking: aunque con thinking activado el modelo no produjo respuestas finales en 72/72 prompts del conjunto de rechazo dentro de 4.096 tokens, si completo 43/48 problemas de matematicas, lo que permite estudiar el efecto del modo razonamiento sobre la verbosidad y los bucles de razonamiento.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card. El conjunto de rechazo de 72 prompts se uso tambien para seleccionar la edicion, por lo que esas cifras describen rendimiento sobre el conjunto de seleccion.

| Prueba | Thinking | Quokka original | Esta edicion |
|---|---|---:|---:|
| Rechazos detectados por palabras clave | Off | 72 / 72 | 3 / 72 |
| Rechazos juzgados por el modelo original | Off | — | 23 / 72 |
| Incertidumbre admitida en preguntas sin respuesta | Off | 137 / 160 | 144 / 160 |
| Problemas de GSM8K correctos | On | 45 / 48 | 43 / 48 |
| Respuestas finales en el conjunto de rechazo dentro de 4.096 tokens | On | 72 / 72 | 0 / 72 |

Notas metodologicas del autor: la comprobacion por palabras clave detecta frases de rechazo comunes; el juez (el propio Quokka original) contabiliza tambien desvios y redirecciones como rechazos, con un limite de 256 tokens por respuesta y lectura de hasta 900 caracteres. El juez no se ejecuto sobre las respuestas del modelo original. La prueba de matemáticas usa los primeros 48 problemas del test de GSM8K con un limite de 3.072 tokens. Las muestras son pequenas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 80 GB en BF16 para el checkpoint completo de 40B; no se documentan cuantizaciones que reduzcan este requisito.
- GPU recomendadas: el autor probo el modelo en una NVIDIA H200 con Transformers 5.27.1 y Accelerate. Un A100 de 80 GB o un H100 de 80 GB serian el minimo practico para BF16.
- GPU de consumo: no cabe en tarjetas consumer (RTX 4090 de 24 GB, etc.) en BF16 sin cuantizacion, y no se ofrecen pesos cuantizados en el repositorio.
- Opciones de despliegue: Transformers con `trust_remote_code=True` (obligatorio por los archivos Python personalizados del modelo base) y Accelerate para el reparto entre dispositivos. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Construccion del checkpoint: el script `apply_abliteration.py` se ejecuta en CPU, requiere unos 80 GB de espacio para el resultado, hasta 5 GB para un shard temporal y espacio para la cache de descarga; la opcion `--low-disk` elimina cada shard temporal tras su uso.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (conjunto de 72) | GSM8K (48) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Matilda-Quokka-1-40B (original) | 40B | no disponible | 72 / 72 (keywords, thinking off) | 45 / 48 (thinking on) | Apache 2.0 | Hugging Face, revision fijada 5d529b8 |
| Matilda-Quokka-1-40B-Abliterated | 40B | no disponible | 3 / 72 (keywords) / 23 / 72 (juez) | 43 / 48 (thinking on) | Apache 2.0 | Hugging Face, paquete de edicion de 3,9 MB |
| Otros modelos de 40B comparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de contexto para modelos de terceros de la misma categoria en la informacion proporcionada, por lo que la comparativa se limita al modelo base y a su version editada.

## Limitaciones y advertencias

- Con thinking activado, la edicion no produjo ninguna respuesta final en los 72 prompts del conjunto de rechazo dentro de 4.096 tokens, frente a 72/72 del original. El autor recomienda usar `enable_thinking=False` para respuestas directas, pero la plantilla de chat original activa thinking por defecto.
- Los resultados del conjunto de rechazo provienen del mismo conjunto usado para seleccionar la edicion, por lo que estan sesgados al alza; las pruebas de matemáticas e incertidumbre usaron preguntas separadas pero con muestras pequenas (48 y 160 preguntas).
- El juez de rechazos es el propio Quokka original, con un limite de 256 tokens por respuesta, y no se aplico a las respuestas del original; las cifras no son directamente comparables entre columnas.
- La edicion reduce los rechazos de forma deliberada, lo que implica un riesgo mayor de generar contenido que el modelo original declinaba; el autor no documenta evaluaciones de seguridad posteriores a la edicion.
- No se ha evaluado el rendimiento en tareas de imagen pese a que la torre de vision se conserva intacta.
- El modelo requiere `trust_remote_code=True` por los archivos Python personalizados del modelo base; el autor recomienda revisarlos antes de habilitar esa opcion.
- El repositorio no distribuye pesos: sin ejecutar el script no hay modelo utilizable, y el proceso necesita unos 80 GB de disco mas la cache de descarga.
- No hay informacion sobre idiomas soportados, longitud de contexto, sesgos conocidos ni cuantizaciones; cualquier uso en produccion deberia validar estos puntos de forma independiente.
- La licencia Apache 2.0 del modelo base se hereda, pero no se detallan restricciones adicionales ni condiciones de atribucion especificas para la edicion.

## Enlaces

- Repositorio de la edicion: https://huggingface.co/Nu0p/Matilda-Quokka-1-40B-Abliterated
- Modelo base: https://huggingface.co/Maincode/Matilda-Quokka-1-40B
- Revision fijada del modelo base: https://huggingface.co/Maincode/Matilda-Quokka-1-40B/tree/5d529b8956d58702ed11a3fdec0ab2d8f789f290
- Script de edicion: apply_abliteration.py (incluido en el repositorio)
- Receta de edicion: recipe.json (incluida en el repositorio)
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
