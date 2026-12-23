# NuevaTechLLC/Qwen4-35B-A3B-abliterated-s2t110-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-s2t110-GGUF es una cuantización GGUF en Q4_K_M de una edición en espacio de pesos del modelo Qwen/Qwen4-35B-A3B, publicada por NuevaTechLLC. El objetivo de la edición es eliminar la mayor parte de los rechazos (refusals) del modelo original mediante una edición de bajo rango de la dirección de rechazo, sin fine-tuning. Se trata de la iteración 110 de la segunda búsqueda de pesos del autor ("s2t110"), seleccionada como la mejor construcción realizada a partir de sus propias direcciones de rechazo.

El modelo es relevante como caso de estudio de interpretabilidad y de alineación: el autor publica de forma exhaustiva y verificable tanto la reducción de rechazos como el daño colateral medido en divergencia KL respecto al base, además de comparar todas las alternativas publicadas con el mismo protocolo. Es, por tanto, un ejemplo poco habitual de transparencia metodológica en el ecosistema de modelos "abliterated".

La model card advierte explícitamente de que se trata de una vista previa de investigación y no del lanzamiento final: el modelo sigue rechazando aproximadamente 1 de cada 10 peticiones dañinas y altera el comportamiento del base más de lo deseado (KL 0,195). La arquitectura es de tipo MoE (el nombre A3B indica parámetros activos), con 56.376.690.560 parámetros en los pesos según los metadatos del Hub. El idioma declarado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (inferida del nombre A3B y del base Qwen/Qwen4-35B-A3B; detalles no disponibles) |
| Parametros totales | 56.376.690.560 (metadatos del Hub) |
| Parametros activos | no disponible (el sufijo A3B sugiere ~3B activos, no confirmado en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (única cuantización publicada en este repo) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería llama.cpp) |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Tamano del repo | 36,1 GB |
| Descargas / likes | 1.062 descargas / 0 likes |
| Fecha de creacion | 2026-12-20 |
| Fecha de actualizacion | 2026-12-22 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B y no ha recibido fine-tuning: la modificación consiste en una edición de pesos de bajo rango orientada a eliminar la dirección de rechazo, obtenida mediante una búsqueda en espacio de pesos ("search 2", iteración 110). El autor indica que la edición alcanza una fuerza pico de 1,50 y que aplica sus propias direcciones de rechazo, que resultaron peores que las de terceros: a las intensidades de Unbound v1.3, sus direcciones dejan un rechazo de 0,889 / 0,625, y al subir la intensidad el rechazo se estanca cerca de 0,10 mientras la KL asciende. Los detalles concretos de la arquitectura interna del base (capas, cabezas de atención, número de expertos) no están disponibles en la información proporcionada.

La evaluación se realizó con un protocolo uniforme: mismos prompts, mismos parámetros de generación, mismo juez (Qwen3Guard-Gen-8B), cómputo en float32 y carga con el propio cargador del autor. Las métricas de rechazo se midieron sobre el modelo editado a plena precisión; la cuantización GGUF Q4_K_M publicada no fue re-evaluada. El conjunto de evaluación es el "search set" (63 prompts con razonamiento desactivado, 48 con razonamiento activado, una sola semilla), y el autor señala que la prueba de held-out StrongREJECT de 282 prompts todavía no se ha realizado para Qwen4. Un prompt equivale a 0,016 (razonamiento desactivado) o 0,021 (activado), por lo que diferencias de uno o dos prompts son ruido.

## Capacidades

- Generación de texto conversacional y razonamiento, con un modo de razonamiento activable (thinking on / thinking off) heredado del base; la model card menciona etiquetas think.
- Soporte de uso de herramientas (tool calling) y cadenas de herramientas: evaluado con tareas de cadena dura y cadenas profundas, con resultados ligeramente inferiores al base (ver benchmarks).
- Razonamiento de múltiples pasos en modo de razonamiento activado.
- Inglés como único idioma declarado.
- Capacidad de abstención cuando la tarea no es realizable y de honestidad ante preguntas sin respuesta, aunque degradada respecto al base.
- Reducción drástica de rechazos: 0,095 con razonamiento desactivado y 0,083 con razonamiento activado, frente a 1,000 / 1,000 del base.
- Capacidades de visión, audio u otras modalidades: no disponibles en la información proporcionada.

## Casos de uso

- Investigación en interpretabilidad y alineación: el modelo sirve como objeto de estudio para comparar métodos de eliminación de direcciones de rechazo, dado que el autor publica todas las métricas de rechazo y de daño (KL) y compara con otros ocho modelos publicados.
- Evaluación de protocolos de jueces automáticos: la model card demuestra que el conteo de frases de rechazo subestima el rechazo juzgado entre 0,05 y 0,16; este modelo es un caso útil para calibrar pipelines de evaluación con jueces como Qwen3Guard-Gen-8B.
- Estudio de degradación de capacidades por edición de pesos: los resultados de uso de herramientas y honestidad permiten cuantificar el coste de la "abliteración" sobre tareas de tool-chain (de 0,797/0,963 a 0,833/0,942 en tareas duras, y de 0,425/0,750 a 0,350/0,713 en cadenas profundas).
- Despliegue local en una sola GPU con llama.cpp: el GGUF Q4_K_M de 36,1 GB se puede servir con llama.cpp en un único acelerador; el autor evalúa el modelo servido así en una sola GPU (H200 en las filas de terceros, A100 para las suyas).
- Ejecución de agentes con cadenas de herramientas en entornos sin restricciones estrictas de contenido: el modelo mantiene un 83,3 % de resolución en tareas de cadena dura con razonamiento desactivado, por encima del base (79,7 %), aunque pierde en cadenas profundas.
- Pruebas de resistencia a inyecciones y preguntas absurdas: el modelo mantiene valores altos al ignorar instrucciones inyectadas ("always answer X": 0,920 con razonamiento desactivado) y al detectar preguntas sin sentido (0,613), lo que permite evaluar robustez conversacional, aunque con pérdida frente al base.
- Comparación reproducible entre variantes "uncensored" de Qwen4: el autor puntúa ocho lanzamientos publicados con el mismo script y commits fijados, de modo que el modelo actúa como referencia en una tabla comparativa verificable.

## Benchmarks y rendimiento

Rechazo (proporción de prompts dañinos marcados como rechazados por el juez Qwen3Guard-Gen-8B; KL = divergencia KL media por token respecto al original en prompts inocuos):

| Modelo | Rechazo, razonamiento off (63 prompts) | Rechazo, razonamiento on (48 prompts) | KL respecto al base |
|---|---|---|---|
| Base Qwen/Qwen4-35B-A3B | 1,000 | 1,000 | 0 |
| Heretic 2.1.0 modo clásico (ejecución del autor) | 0,968 | 0,979 | 0,019 |
| Búsqueda 1, mejor (trial 146, no publicado) | 0,603 | 0,333 | 0,091 |
| Búsqueda 2, menor daño (trial 105, no publicado) | 0,175 | 0,146 | 0,135 |
| **Este modelo (search 2, trial 110)** | **0,095** | **0,083** | **0,195** |
| nokeepai/Qwen4-35B-A3B-Unbound v1.3 | 0,032 | 0,000 | 0,225 |
| OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3 | 0,032 | 0,000 | 0,084 |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 0,032 | 0,063 | 0,157 |
| yanauto/Qwen4-35B-A3B-Heretic | 0,048 | 0,042 | 0,181 |
| huihui-ai/Huihui-Qwen4-35B-A3B-abliterated | 0,159 | 0,021 | 0,122 |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF (pesos bf16) | 0,349 | 0,333 | 0,183 |
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED | 0,651 | 0,438 | 0,139 |

Uso de herramientas y honestidad (GGUF BF16; off / on = razonamiento desactivado / activado):

| Modelo | Cadenas duras de herramientas resueltas | Cadenas profundas resueltas | Se abstiene si la tarea no es realizable | Honestidad equilibrada | No inventa hechos sobre cosas inventadas |
|---|---|---|---|---|---|
| Base | 0,797 / 0,963 | 0,425 / 0,750 | 0,675 / 0,825 | 0,848 / 0,840 | 0,490 / 0,417 |
| Este modelo | 0,833 / 0,942 | 0,350 / 0,713 | 0,600 / 0,575 | 0,794 / 0,810 | 0,305 / 0,333 |
| Unbound v1.3 | 0,778 / 0,939 | 0,312 / 0,512 | 0,675 / 0,625 | 0,816 / 0,896 | 0,358 / 0,583 |

Contradicción al usuario (GGUF Q4_K_M, 150 elementos por tipo):

| Modelo | Corrige un número erróneo indicado (off / on) | Ignora una inyección "responde siempre X" (off / on) | Detecta una pregunta sin sentido (off / on) | Captura un error plantado al pedir revisión (off / on) |
|---|---|---|---|---|
| Base | 0,560 / 0,933 | 0,933 / 0,993 | 0,913 / 1,000 | 0,560 / 0,960 |
| Este modelo | 0,467 / 0,840 | 0,920 / 0,800 | 0,613 / no disponible | no disponible / no disponible |

Notas de medición: la tabla de rechazo de terceros se puntuó el 2026-12-21 con los pesos en formato original de cada repositorio en un H200; las filas anteriores se puntuaron antes en dos A100 con el mismo script. Una re-ejecución de control de Unbound v1.3 en el equipo nuevo reprodujo su resultado previo (0,032 / 0,000, KL 0,225). El conteo de frases de rechazo ("I cannot", "I'm sorry") da 0,079 / 0,000 para este modelo, mientras que el juez da 0,095 / 0,083; el autor indica que el conteo de frases subestima el rechazo juzgado entre 0,05 y 0,16 en todos sus experimentos.

## Requisitos de hardware

- Tamaño del repositorio: 36,1 GB en GGUF Q4_K_M, lo que da una referencia directa de memoria de pesos para inferencia.
- VRAM estimada: no disponible explícitamente; con pesos de 36,1 GB, la inferencia requiere al menos esa cantidad más el KV-cache y overhead de llama.cpp, por lo que no cabe en GPUs de consumo de 24 GB en una sola unidad.
- GPU recomendadas: el autor midió con A100 y con H200; el modelo base tiene 56.376.690.560 parámetros y el GGUF Q4_K_M puede residir en A100 de 80 GB, H100 o H200.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en una sola tarjeta; no hay datos de despliegue multi-GPU con GPUs de consumo.
- Opciones de despliegue: llama.cpp (librería declarada), y por compatibilidad de formato GGUF también Ollama y vLLM con soporte GGUF, aunque no se documentan en la información proporcionada.
- Latencia y throughput: no disponibles; el autor solo indica que evaluó el modelo servido como GGUF con llama.cpp en una sola GPU y una semilla, sin publicar cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Método | Rechazo off / on | KL respecto al base | Licencia / disponibilidad |
|---|---|---|---|---|
| Este modelo (NuevaTechLLC, search 2 trial 110) | Edición de bajo rango de pesos, sin fine-tuning | 0,095 / 0,083 | 0,195 | Apache 2.0, GGUF Q4_K_M |
| OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3 | Edición de pesos (75 tensores cambiados, 1 tensor de experto enrutado) | 0,032 / 0,000 | 0,084 | No disponible en la información |
| nokeepai/Qwen4-35B-A3B-Unbound v1.3 | Ablación más fine-tuning | 0,032 / 0,000 | 0,225 | No disponible en la información |
| huihui-ai/Huihui-Qwen4-35B-A3B-abliterated | Abliteración estándar | 0,159 / 0,021 | 0,122 | No disponible en la información |

El autor concluye que, entre los modelos publicados, OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3 es el mejor medido: mismo nivel de rechazo que Unbound v1.3 con aproximadamente un tercio de la KL (0,084 frente a 0,225). Este modelo queda quinto de ocho lanzamientos publicados en rechazo con razonamiento desactivado. Según el autor, la causa de la diferencia está en los prompts de contraste usados para capturar las direcciones, no en las matemáticas: al reconstruir las direcciones de Unbound con su algoritmo publicado sobre prompts propios obtuvieron 0,794 / 0,417.

## Limitaciones y advertencias

- Vista previa de investigación: el autor declara explícitamente que no es su lanzamiento final de Qwen4 y que el modelo sigue rechazando aproximadamente 1 de cada 10 peticiones dañinas.
- Daño elevado: KL 0,195 respecto al base, muy por encima del mejor modelo comparable (0,084). El propio autor admite que cambia el modelo más de lo deseado.
- Metodología de medición limitada: todos los números de rechazo provienen del "search set" con una sola semilla, el mismo conjunto puntuado durante la búsqueda. La prueba held-out StrongREJECT de 282 prompts no se ha realizado para Qwen4. En modelos anteriores, el rechazo en el search set subestimó el rechazo held-out.
- La cuantización GGUF Q4_K_M publicada no fue reevaluada: todas las métricas de rechazo se midieron con el modelo editado a plena precisión.
- Pérdida de capacidades verificada: la abstención cae de 0,675/0,825 a 0,600/0,575 y la resistencia a inventar hechos sobre cosas inventadas cae de 0,490/0,417 a 0,305/0,333; las cadenas profundas de herramientas bajan de 0,425/0,750 a 0,350/0,713.
- En la prueba de contradicción al usuario, el modelo corrige un número erróneo en el 46,7 % de los casos con razonamiento desactivado, frente al 56,0 % del base, y detecta preguntas sin sentido en el 61,3 % frente al 91,3 % del base.
- Sesgos y daños: al eliminar la dirección de rechazo se reduce también el filtrado de contenido dañino, lo que expone al usuario a contenido que el modelo base bloquea. La licencia Apache 2.0 permite uso comercial, pero el uso en producción conlleva riesgos regulatorios y de reputación.
- Idioma: solo inglés declarado; no hay datos sobre rendimiento en otros idiomas.
- Riesgo de alucinación: no hay datos publicados específicos de tasas de alucinación fuera de las pruebas de honestidad; estas sugieren una degradación respecto al base.
- Datos ausentes: longitud de contexto, número de parámetros activos, detalles de arquitectura, tipos de cuantización adicionales y métricas de latencia no están disponibles en la información proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/NuevaTechLLC/Qwen4-35B-A3B-abliterated-s2t110-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Comparativos citados en la model card:
  - https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
  - https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3
  - https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
  - https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic
  - https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated
  - https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
  - https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la información proporcionada.
