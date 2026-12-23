# ScAGI/agi-counts

## Resumen

AGI Counts (repositorio `ScAGI/agi-counts`) es una familia de modelos de lenguaje experimentales de tipo "counting language model": en lugar de pesos neuronales entrenados por descenso de gradiente, el modelo consiste en tablas de recuento de n-gramas con mezcla por backoff, entrenadas en una sola pasada de conteo sobre el corpus. El autor, ScAGI, publica en esta release v1 el modelo original (órdenes 0-8), el modelo escalado (órdenes 0-10), las capas de capacidad construidas alrededor de ambos a lo largo de 16 rondas de investigación, el corpus de entrenamiento y el registro completo de resultados, incluidos los fallos.

La relevancia de esta release es metodológica más que de rendimiento: al no haber pesos neuronales, el modelo es completamente inspeccionable y el "entrenamiento" es instantáneo (una pasada de tallying). El autor separa explícitamente las puntuaciones de *modelo* (lo que hacen las tablas por sí solas, medidas en bits por byte) de las de *sistema* (tablas más estructura en tiempo de inferencia: recuperación, copia de slots, extracción, encadenamiento), sin mezclarlas en ningún caso.

El repositorio ocupa 2,4 GB e incluye checkpoints en formatos no pickle (`.cnt1` y `.npz`), scripts de verificación y el corpus de 54 libros de Project Gutenberg. No es un modelo comparable a un transformer en capacidades generales: el propio autor declara que el núcleo memoriza y copia texto superficial y que no aprende abstracciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje por recuento de n-gramas con mezcla por backoff (sin pesos neuronales) |
| Parametros totales | No aplica (el modelo son sus tablas de conteo) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (depende del orden máximo: 8 en el original, 10 en el escalado) |
| Tipos de cuantizacion | No disponible (no aplica a un modelo de tablas de conteo) |
| Idiomas soportados | No disponibles (corpus de entrenamiento en ingles: 54 libros de Project Gutenberg) |
| Licencia | No disponible |
| Formato de pesos | `.cnt1` (modelo original) y `.npz` (modelo escalado) |

Datos adicionales de los checkpoints:

| Checkpoint | Contenido | Tamano | SHA-256 |
|---|---|---|---|
| `checkpoints/counts-original.cnt1` | Ordenes 0-8, 56.250 contextos, 456.631 pares de conteo | 3.126.913 B | `7ee55881119b970609b5cfc921a602ef5f56e3f74f9d9c5832bc87649b54dcca` |
| `checkpoints/counts-scaled.npz` | Ordenes 0-10, 4.241.779 contextos, entrenado sobre el corpus Gutenberg de 36,85 MB | 45.153.052 B | `3902861c66fe73ab38da7405449a723f08ce167a9c8ca2eb89f49ef30da784fc` |

## Arquitectura y entrenamiento

La arquitectura es un modelo de lenguaje estadístico de n-gramas a nivel de byte, con mezcla por backoff: se almacenan recuentos exactos de contextos de hasta orden 8 (modelo original) u orden 10 (modelo escalado) y se combinan mediante backoff cuando el contexto observado no está en la tabla. No hay red neuronal, ni atención, ni capas transformer: el "modelo" es literalmente el conjunto de tablas de conteo, lo que permite inspeccionarlo por completo.

El entrenamiento es una única pasada de tallying sobre el corpus, sin señal de error ni asignación de crédito (no hay gradiente). El corpus es `corpus/corpus.bin` (36.852.763 B, SHA-256 `2968363a3ded15fe7b298d2054d3dfa31f85b1c2d359a6ac3a2093bd26f3cff0`), compuesto por 54 libros de Project Gutenberg con cabeceras eliminadas y en dominio público; `corpus/corpus_inventory.json` lista cada libro. El control de fuga excluyó por título las cinco obras de evaluación antes de la descarga y una auditoría de shingles de 48 bytes contra los pasajes de evaluación congelados encontró 0 coincidencias.

Las innovaciones del sistema no están en el núcleo de conteo, sino en las capas construidas alrededor: recuperación (retrieval), copia de slots, aprendizaje de alias, copia de plantillas, extracción y encadenamiento. El autor subraya que todas las capacidades por encima de la tabla de BPB provienen de esa estructura añadida, y que el núcleo solo aporta fluidez y selección.

## Capacidades

- Generación de texto a nivel de byte mediante tablas de n-gramas; la fluidez depende del orden y del corpus.
- Formateo de registros de medicación en el formato real de log MCP de SG: la copia de slots v3 pasa de 0/20 del modelo base a 20/20, con 32/32 en un conjunto fresco no visto y 24/24 con 16/16 alias resueltos en v4.
- Generación de comandos CLI en one-shot: 14/14 exactos y 84/84 slots en la ronda 6, con scripts de entrenamiento generados ejecutados y checkpoints producidos 3/3; el modelo base obtiene 0/14.
- Recuperación de fallos en familias de bugs demostradas: 14/14 sobre superficies de código no vistas; familias de fallos nuevas 0/4 (no improvisa reparaciones no mostradas).
- Capa de generalización (ronda 16): combinación de dos hechos 30/30, extensión de tres saltos 4/4, paráfrasis enseñadas 22/22, inflexiones no enseñadas 9/9, controles 18/18 y cero respuestas erróneas en 88 ítems; vocabulario no enseñado 0/9.
- Lector de prosa (ronda 14): QA extractivo sobre prosa ordinaria con 43/64 en held-out, 3,1 % de alucinación y abstención perfecta ante trampas de presuposición falsa; en un fragmento de SQuAD 2.0 obtiene 3/128 exactos.
- Soporte de tool calling / function calling: no disponible como capacidad nativa; las tareas de agente abierto obtienen 0/8 en todas las configuraciones.
- Capacidades multilingües: no disponibles; el corpus es en inglés.
- Capacidades especiales: no hay modo de razonamiento ni visión ni audio; las etiquetas think no aparecen en la documentación.

## Casos de uso

- Formateo estructurado de registros de medicación: el sistema con copia de slots convierte entradas heterogéneas (unidades, fechas, formulaciones) al formato de log MCP de SG con 32/32 en elementos no vistos; es adecuado porque la tarea es de copia y normalización de superficie, justo lo que las tablas de conteo y las capas de copia hacen bien.
- Normalización de alias y nomenclatura: la capa v4 resuelve 16/16 alias enseñados en contexto y los escribe bajo su nombre canónico sin pares hardcodeados; útil en pipelines donde una abreviatura debe mapearse a un término canónico antes de persistir.
- Generación de comandos CLI reproducibles: con 14/14 exactos y 84/84 slots en one-shot, puede usarse para emitir invocaciones de herramientas con argumentos fijos a partir de una plantilla demostrada, siempre que el comando pertenezca a una familia ya enseñada.
- Reparación de bugs en familias conocidas: con 14/14 en familias demostradas, encaja como corrector de patrones de error acotados en código, no como depurador general (0/4 en familias nuevas).
- Extracción de respuestas sobre prosa corta: con 43/64 y 3,1 % de alucinación en prosa ordinaria y abstención perfecta ante presuposiciones falsas, sirve para QA extractivo de documentos breves donde la abstención correcta importa más que la cobertura.
- Auditoría e inspección de modelos: al ser el modelo sus propias tablas, permite estudiar exactamente qué contextos y recuentos producen cada salida, algo imposible con pesos neuronales; útil en investigación sobre memorización y copia superficial.
- Línea base de referencia en experimentos: el autor lo usa como punto de comparación frente a un transformer de 905B (paso 9428) que obtiene BPB 2,6756 frente a 1,8477 del sistema escalado con recuperación; sirve como baseline barato y determinista.

## Benchmarks y rendimiento

Puntuaciones de modelo (BPB, menor es mejor) sobre conjunto held-out congelado:

| Sistema | BPB | Split authored | Split dominio publico |
|---|---|---|---|
| Transformer 905B paso 9428 (referencia de escala) | 2,6756 | — | — |
| AGI Counts base | 2,1625 | — | — |
| + retrieval (ronda 1) | 2,0851 | — | — |
| v2 / v3 / v4 (retrieval + slot-copy + alias) | 2,0064 | 2,1791 | 1,9443 |
| Escalado base (ronda 4, 75x contextos) | 1,9621 | 2,3977 | 1,8053 |
| Escalado + retrieval v2 | 1,8477 | 2,2767 | 1,6933 |

Referencia externa citada por el autor: GPT-3.5 aproximadamente 0,99 nats/token de log-perplejidad según OpenAI/METR, sobre texto distinto; el autor indica explícitamente que Counts no se acerca a esa cifra.

Verificación de los checkpoints publicados sobre el conjunto held-out congelado (108.892 bytes, 15 pasajes, no incluido en la release):

- NPZ escalado: BPB 1,962101 frente a 1,962101 registrado, desviación máxima por pasaje 0,00e+00 (reproducción bit-exacta).
- CNT1 original con el código v4: BPB 2,0064, coincidente con la referencia de la ronda 5.

Puntuaciones de sistema (estructura alrededor de las tablas):

| Prueba | Resultado |
|---|---|
| Formateo de log de medicación, base | 0/20 |
| Formateo de log de medicación, v3 slot-copy | 20/20 (held-out fresco 32/32) |
| Alias v4 en held-out | 24/24, 16/16 alias resueltos |
| Generación de comandos CLI one-shot | 14/14 exactos, 84/84 slots |
| Recuperación de fallos, familias demostradas | 14/14 |
| Recuperación de fallos, familias nuevas | 0/4 |
| Tareas de agente abierto | 0/8 en todas las configuraciones |
| Generalización, combinación de dos hechos | 30/30 (3 saltos 4/4) |
| Generalización, vocabulario no enseñado | 0/9 |
| Lector de prosa, held-out | 43/64, 3,1 % alucinación |
| SQuAD 2.0 slice | 3/128 exactos (referencia par: 9/128) |
| Batería de graduación: abstracción | 0/40 |
| Batería de graduación: sustitución | 0/16 |
| Batería de graduación: combinación | 0/30 |
| Batería de graduación: controles de integridad | meds 76/76, BPB 2,0064 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo no usa GPU para almacenar pesos neuronales, y los checkpoints ocupan 3,1 MB (original) y 45,2 MB (escalado) en disco.
- GPU recomendadas: no aplica; la inferencia es de tablas de conteo y puede ejecutarse en CPU.
- Cabe en cualquier equipo: los ficheros de checkpoint son de 3,1 MB y 45,2 MB, muy por debajo de cualquier GPU consumer.
- Opciones de despliegue: no disponible; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo sin pesos neuronales. Los scripts incluidos son `tools/verify_*.py` y `tools/export_scaled_npz.py`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AGI Counts (escalado + retrieval v2) | No aplica (tablas de conteo, 45,2 MB) | Orden 10 de n-gramas | BPB 1,8477 en held-out congelado | No disponible | Hugging Face, repo `ScAGI/agi-counts` |
| AGI Counts (base) | No aplica (tablas de conteo, 3,1 MB) | Orden 8 de n-gramas | BPB 2,1625 | No disponible | Hugging Face |
| Transformer 905B paso 9428 (referencia del autor) | 905B | No disponible | BPB 2,6756 | No disponible | No disponible (referencia interna) |
| GPT-3.5 (referencia externa citada) | No disponible | No disponible | Aprox. 0,99 nats/token de log-perplejidad | Propietaria | API de OpenAI |

No hay modelos de la misma categoría (counting language models con backoff) identificados en la información disponible para una comparación directa; la tabla anterior usa las referencias que el propio autor incluye en la model card.

## Limitaciones y advertencias

- El núcleo de conteo memoriza y copia texto superficial: no aprende abstracciones, las palabras de forma no relacionada no le resultan relacionadas y los valores no son variables para él.
- La escala compra fluidez, no recall ni razonamiento: en la ronda 4, multiplicar por 75 los contextos mejoró el BPB pero no el recall de largo alcance.
- Todas las capacidades por encima de la tabla de BPB provienen de estructura añadida (retrieval, slot-copy, copia de plantillas, extracción, encadenamiento); el núcleo solo aporta fluidez y selección.
- El entrenamiento es una sola pasada de tallying sin señal de error ni asignación de crédito.
- Tareas de agente abierto: 0/8 en todas las configuraciones; el modelo reejecuta el ejemplo resuelto más cercano en lugar de apuntar al prompt, el fallo medido más claro de la familia.
- Muro léxico: vocabulario no enseñado 0/9; una relación expresada con un verbo nunca demostrado es invisible para el modelo (la inducción de sinónimos anclada en corpus es la ronda 20, en curso y no incluida en esta release).
- Prosa de nivel Wikipedia: 3/128 exactos en un fragmento de SQuAD 2.0, por debajo de los 9/128 de la implementación par; la prosa corta funciona, la de enciclopedia todavía no.
- Batería de graduación: abstracción 0/40, sustitución 0/16, combinación 0/30; solo pasan los controles de integridad que el sistema posee de verdad (meds 76/76, BPB 2,0064).
- Reparación de fallos: 0/4 en familias nuevas; no improvisa reparaciones que no se le hayan mostrado.
- Licencia no disponible: no se puede confirmar el uso comercial del modelo, los checkpoints ni el corpus empaquetado.
- Corpus y evaluación en inglés; no hay datos de soporte multilingüe.
- Los conjuntos de evaluación congelados y los ítems de la batería de graduación están excluidos de la release para preservar su estado held-out, por lo que no se pueden reproducir las puntuaciones completas solo con los ficheros publicados.
- La sección de privacidad de la model card aparece truncada en la información disponible; no se puede evaluar su contenido.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ScAGI/agi-counts
- No se han encontrado otros enlaces (papers, blogs, repositorios de código o demos) en la información proporcionada.
