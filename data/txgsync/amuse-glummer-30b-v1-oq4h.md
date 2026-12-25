# txgsync/Amuse-Glummer-30B-v1-oQ4h

## Resumen

Amuse-Glummer-30B-v1-oQ4h es una conversión cuantizada en precisión mixta con formato trellis (oQh v2) del modelo TheDrummer/Amuse-Glummer-30B-v1, un ajuste fino orientado a escritura creativa, prosa, narración y consistencia de personajes sobre el modelo base Muse Glimmer 1.5 30B de Meta. La conversión la publica el usuario txgsync y no añade ningún entrenamiento nuevo: únicamente cambia el formato de almacenamiento de los pesos para reducir el tamaño y acelerar la inferencia en hardware Apple Silicon mediante oMLX.

El checkpoint está pensado para ejecutarse con el motor de visión-lenguaje nativo de oMLX, que requiere soporte para la arquitectura `muse_glimmer` y para pesos trellis oQh v2. Los cargadores afines estándar de MLX y Splash 1.9.1 no pueden cargar estos pesos. El repositorio pesa 20,6 GB y contiene cinco shards de pesos que suman 19,14 GiB (20 548 648 623 bytes), con pesos de visión incluidos.

Su relevancia actual reside en que demuestra una ruta práctica para servir un modelo multimodal de 30B en un Apple M4 Max con 128 GiB de memoria unificada a 19,15 tokens por segundo, frente a los 8,00 tokens por segundo de la versión BF16 en el mismo motor, lo que supone 2,39 veces más velocidad y una reducción del 65 % del tamaño de los archivos de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Muse Glimmer (`muse_glimmer`), transformer multimodal con 52 capas de decodificador; pesos de visión incluidos |
| Parametros totales | 30B (según el nombre del modelo; recuento de parámetros no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cuantización mixta trellis oQh v2 de 4 bits con presets `t4`, `t5` y `t6`; formato oQ4h (preset de precisión mixta). En la comparativa del autor se menciona también oQ6e con pesos afines de grupo 64 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 heredada de la publicación base de Meta, con política de uso (`USAGE_POLICY.md`) adjunta; TheDrummer pide a los usuarios comerciales que contacten con él por el ajuste fino |
| Formato de pesos | safetensors en formato trellis oQh v2 (compatible con oMLX, no con cargadores afines estándar de MLX ni Splash 1.9.1) |

## Arquitectura y entrenamiento

El modelo deriva de Muse Glimmer 1.5 30B de Meta Superintelligence Labs, una arquitectura de tipo transformer con capacidades de imagen-texto a texto (`image-text-to-text`). Sobre esa base, TheDrummer realizó un ajuste fino especializado en prosa, narración de historias y consistencia de personajes. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La contribución específica de esta publicación es puramente de conversión y compresión. El convertidor codificó 416 proyecciones repartidas en las 52 capas del decodificador mediante oQh v2: 71 asignadas al preset `t4`, 325 a `t5` y 20 a `t6`, sin capas omitidas. Se verificaron los hashes SHA-256 de los cinco shards y las 2 688 claves de tensor contra el manifiesto e índice de conversión, y oMLX cargó correctamente los 416 módulos trellis. La conversión se ejecutó sobre la revisión BF16 original con una NVIDIA RTX PRO 6000 en Hugging Face Jobs, combinando el soporte de Muse Glimmer de oMLX con cambios CUDA seleccionados de un convertidor independiente, y empleó calibración en streaming junto con operaciones de referencia de MLX para la normalización y la atención de Muse Glimmer en CUDA.

## Capacidades

- Generación de texto multimodal imagen-texto a texto: el pipeline declarado es `image-text-to-text` y los pesos de visión están incluidos en el checkpoint.
- Escritura creativa: prosa, narración de historias y consistencia de personajes, según la especialización del ajuste fino de TheDrummer.
- Modo de razonamiento configurable: la plantilla de chat incluida admite los niveles `low`, `medium` (por defecto), `high` y `xhigh`; la ficha del modelo fuente advierte de posibles problemas con `xhigh`.
- Generación de código y tareas técnicas básicas: el conjunto de pruebas del autor incluye un prompt de analizador de CSV en Python, aunque no se han publicado métricas de corrección de código.
- Razonamiento matemático y de sentido común elemental: el conjunto de pruebas incluye preguntas sobre distancias galácticas, sin datos de precisión.
- Conversación de un solo turno y multi-turno mediante plantilla de chat incluida en el repositorio.
- No se indica soporte explícito de tool calling, function calling ni agentes en la información disponible.

## Casos de uso

- Escritura creativa asistida en local: el modelo está ajustado específicamente para prosa, narración y consistencia de personajes, y la cuantización oQ4h reduce los pesos a 19,14 GiB, lo que permite ejecutarlo en un equipo Apple Silicon de memoria unificada alta sin depender de la nube.
- Generación de diálogos y ficción interactiva con razonamiento ajustable: la plantilla de chat permite elegir `low` para respuestas rápidas de conversación o `medium`/`high` cuando se necesita coherencia en tramas largas, a costa de más tokens de razonamiento.
- Análisis de imágenes con descripción narrativa: al tratarse de un modelo `image-text-to-text` con pesos de visión incluidos, puede generar descripciones, guiones o textos a partir de una imagen en flujos editoriales o de documentación visual.
- Prototipado de chat de un solo turno en estaciones de trabajo macOS: el motor oMLX con decodificación en nativo entrega la primera respuesta en 34,0 s y completa la petición en 152,4 s de mediana en el conjunto de pruebas del autor, lo que lo hace viable para herramientas de línea de comandos o servidores locales.
- Evaluación comparativa de cuantizaciones: el repositorio documenta un protocolo completo de medición (siete prompts, `temperature=0`, `max_tokens=8192`, sin tokens de prompt en caché) que sirve como referencia reproducible para estudiar el impacto de la cuantización trellis en velocidad y degeneración de texto.
- Uso como base para experimentos de descubrimiento: el conjunto de pruebas del autor incluyó un prompt de analizador CSV en Python y preguntas de distancias galácticas, aunque estas tareas son de evaluación de velocidad, no de calidad, por lo que no se recomienda como modelo de referencia para código en producción sin mediciones adicionales.
- Inferencia privada sin salida de datos a la nube: al ejecutarse localmente en Apple Silicon con pesos safetensors de 20,6 GB, encaja en flujos editoriales con material sensible que no puede enviarse a APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor sí publica una medición orientada a velocidad, ejecutada en un Apple M4 Max de 40 núcleos GPU, 128 GiB de memoria unificada y macOS 27.4, con oMLX en la revisión 4941309f y MLX 0.32.5, o con Splash 1.9.1 y el modelo borrador Muse-Glimmer-1.5-30B-assistant:

| Pesos | Motor | Archivos de pesos (GiB) | Mediana tok/s | Primer texto en stream (s) | Primera respuesta (s) | Petición completa (s) | Paradas naturales |
|---|---|---:|---:|---:|---:|---:|---:|
| BF16 | oMLX | 55,46 | 8,00 | 2,02 | 100,7 | 311,8 | 7/7 |
| oQ4h | oMLX | 19,14 | 19,15 | 1,85 | 34,0 | 152,4 | 7/7 |
| BF16 | Splash | 55,46 | 20,63 | 2,17 | 38,3 | 138,0 | 7/7 |
| oQ6e | Splash | 25,31 | 28,56 | 1,79 | 21,7 | 100,1 | 6/7 |

Desglose de velocidad por prompt (tokens por segundo; el asterisco marca una respuesta que alcanzó el límite de 8 192 tokens):

| Prompt | BF16 oMLX | oQ4h oMLX | BF16 Splash | oQ6e Splash |
|---|---:|---:|---:|---:|
| Misterio del faro | 7,21 | 21,79 | 14,16 | 23,98 |
| Analizador CSV en Python | 7,44 | 19,61 | 33,31 | 47,62 |
| Distancias galácticas | 8,36 | 17,37 | 20,43 | 27,85 |
| Diálogo en tren nocturno | 8,37 | 18,24 | 16,80 | 52,48* |
| Itinerario en bicicleta | 7,93 | 19,68 | 20,63 | 28,49 |
| Informe del puerto | 8,00 | 19,15 | 22,86 | 28,56 |
| Informe del valle | 8,15 | 17,74 | 21,14 | 31,05 |

Advertencias del propio autor sobre estas cifras: el primer texto en stream puede ser razonamiento; las mediciones son medianas del lado del cliente; las tasas usan los recuentos de tokens y tiempos de decodificación del servidor, incluyendo razonamiento; las longitudes de salida variaron; y los tamaños de pesos excluyen el modelo borrador, las cachés y la memoria del entorno de ejecución. La prueba es un conjunto de siete prompts de texto de un solo turno, tras un calentamiento excluido, con una petición en streaming cada vez, `temperature=0`, `reasoning_effort=low`, `max_tokens=8192` y cero tokens de prompt en caché; cinco prompts tenían 184-188 tokens de entrada y los dos informes meteorológicos, 3 935. El autor advierte explícitamente de que esta prueba no mide calidad de escritura, exactitud factual, corrección de código ni rendimiento de visión. En el caso de oQ6e con el prompt del tren nocturno, el texto se volvió repetitivo, por lo que solo se registraron 6 de 7 paradas naturales.

## Requisitos de hardware

- Tamaño de pesos: 19,14 GiB en cinco shards (20 548 648 623 bytes). Esta cifra es la medida en el repositorio; el tamaño nominal de parámetros (30B) no está verificado y no debe usarse para estimar VRAM.
- Hardware probado: Apple M4 Max con 40 núcleos GPU, 128 GiB de memoria unificada y macOS 27.4. No se ha publicado prueba en GPU NVIDIA o AMD para este checkpoint concreto.
- La conversión se generó con una NVIDIA RTX PRO 6000 en Hugging Face Jobs, pero esa cifra corresponde al proceso de conversión, no a una medición de inferencia.
- No cabe en una GPU de consumo con 24 GB de VRAM: 19,14 GiB de pesos más cachés de KV, activaciones, modelo borrador (si se usa decodificación especulativa) y memoria del entorno de ejecución superan ese presupuesto. No hay datos publicados para estimarlo con precisión.
- Opciones de despliegue: únicamente oMLX con soporte de la arquitectura `muse_glimmer` y cargador oQh v2 (revisión probada: 4941309f del PR n.º 6999 de jundot/omlx). Los cargadores afines estándar de MLX y Splash 1.9.1 no pueden cargar estos pesos trellis.
- Descarga: `hf download txgsync/Amuse-Glummer-30B-v1-oQ4h --local-dir ~/models/Amuse-Glummer-30B-v1-oQ4h`. Se debe apuntar el servidor oMLX compatible a la carpeta superior y usar la plantilla de chat incluida.
- Verificación de integridad: `shasum -a 256 -c SHA256SUMS` desde el directorio del modelo.
- Latencia y rendimiento conocidos: en el M4 Max con oMLX nativo, mediana de 19,15 tok/s, primer texto en stream a los 1,85 s, primera respuesta a los 34,0 s y petición completa a los 152,4 s, sobre las siete peticiones de un solo turno descritas en la sección anterior. El primer token puede ser razonamiento y la longitud de salida fue variable.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| txgsync/Amuse-Glummer-30B-v1-oQ4h (este) | 30B (no verificado); pesos 19,14 GiB | no disponible | 19,15 tok/s en M4 Max con oMLX; 2,39 veces BF16 en el mismo motor | Apache 2.0 heredada de Meta con política de uso; contacto comercial con TheDrummer por el ajuste fino | Repositorio de 20,6 GB; requiere oMLX con oQh v2 y `muse_glimmer` |
| TheDrummer/Amuse-Glummer-30B-v1 (BF16, modelo fuente) | 30B | no disponible | 8,00 tok/s con oMLX y 20,63 tok/s con Splash en M4 Max; pesos 55,46 GiB | Apache 2.0 de Meta más contacto comercial con TheDrummer | Pesos BF16 originales disponibles; revisión usada para la conversión: 87351e68960c2f0c47ee14df277b868c0cd5c784 |
| Versión oQ6e (pesos afines de grupo 64 en Splash) | 30B | no disponible | 28,56 tok/s, pero 6/7 paradas naturales y texto repetitivo en uno de los prompts | Igual que el modelo fuente | Referida solo en la ficha; no se proporciona enlace |
| Muse Glimmer 1.5 30B de Meta (modelo base) | 30B | no disponible | no disponible | Apache 2.0 más política de uso | Repositorio citado en la ficha: meta-models/Muse-Glimmer-1.5-30B |

## Limitaciones y advertencias

- La cuantización mixta trellis introduce riesgo de degeneración del texto: en la propia medición del autor, la variante oQ6e produjo repetición en el prompt del tren nocturno y solo alcanzó 6 de 7 paradas naturales, mientras que oQ4h mantuvo 7 de 7 en este conjunto reducido.
- La prueba de velocidad no evalúa calidad de escritura, exactitud factual, corrección de código ni rendimiento de visión; no hay datos de precisión, coherencia narrativa a largo plazo ni fiabilidad multimodal.
- Requisito estricto de software: sin oMLX con cargador oQh v2 y soporte de `muse_glimmer` el modelo no se puede cargar. Los cargadores afines estándar de MLX y Splash 1.9.1 fallan.
- Riesgo de alucinación: no evaluado en la información disponible. El modelo tiene razonamiento activado por defecto en nivel `medium`, lo que incrementa el consumo de tokens y el tiempo de primera respuesta.
- La ficha del modelo fuente advierte de posibles problemas con el nivel de razonamiento `xhigh`.
- Licencia: la Apache 2.0 y la política de uso proceden de la publicación base de Meta; TheDrummer pide a los usuarios comerciales que contacten con él por el ajuste fino. Conviene revisar ambos documentos antes de un despliegue comercial.
- Riesgo de sesgos y cobertura de idiomas: no disponible. Los idiomas soportados no se documentan en el repositorio.
- La longitud de contexto no está documentada; no se debe asumir una ventana concreta sin verificarla en la ficha del modelo base.
- El recuento de parámetros no está verificado y el tamaño nominal (30B) no debe usarse para estimar VRAM.
- La comunidad y el respaldo son mínimos: 0 descargas y 0 me gusta en el momento de la consulta, con fecha de publicación de diciembre de 2026.
- El tamaño del conjunto de pruebas (siete prompts) y la ausencia de mediciones en GPU NVIDIA limitan la extrapolación de las cifras de rendimiento a otros entornos.

## Enlaces

- Repositorio de este modelo: https://huggingface.co/txgsync/Amuse-Glummer-30B-v1-oQ4h
- Modelo fuente (ajuste fino de TheDrummer): https://huggingface.co/TheDrummer/Amuse-Glummer-30B-v1
- Revisión BF16 usada para la conversión: https://huggingface.co/TheDrummer/Amuse-Glummer-30B-v1/tree/87351e68960c2f0c47ee14df277b868c0cd5c784
- Modelo base de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Soporte de Muse Glimmer en oMLX (revisión probada): https://github.com/bleugreen/omlx/tree/4941309ff5bf7b35f05af001b1e04086ee5ed397
- Pull request de oMLX con la revisión probada: https://github.com/jundot/omlx/pull/6999
- Convertidor independiente con cambios CUDA seleccionados: https://github.com/robrrrrt/omlx/tree/bc7abb359d236a4d0da322d7efa0f76add514165
