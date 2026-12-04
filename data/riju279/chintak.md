# riju279/chintak

## Resumen

Chintak es un modelo de investigación para edición de código basado en diffs, desarrollado por el usuario independiente riju279 (repositorio público en github.com/hr1juldey/Chintak). No es un modelo de lenguaje convencional: es una "cabeza" (head) de 64 millones de parámetros que predice ediciones de código como secuencias de códigos conceptuales discretos, no como tokens de texto. El sistema completo se compone de tres piezas: esta cabeza entrenada, un códec vectorial cuantizado congelado (codec_v1.pt) que traduce entre códigos y texto con compresión aproximada de 4:1, y un modelo escritor estándar Qwen2.5-Coder-1.5B que se descarga por separado y solo se usa para leer la instrucción en lenguaje natural.

La arquitectura es un transformer de 12 capas con dimensión 640, 8 cabezas de atención y FFN de 2560, con una tabla de embeddings de 4096 códigos compartida entre entrada y salida. La secuencia se organiza en 2416 posiciones: 16 latentes de tarea, 1600 códigos de contexto y 800 códigos objetivo. La cabeza nunca ve texto: solo códigos del códec y latentes del escritor. Esto materializa un diseño deliberado de "dos bocas" en el que la cabeza aprende la habilidad de edición y el modelo padre congelado aporta la comprensión lectora.

El modelo es relevante como artefacto de investigación reproducible: se entrena exclusivamente con historial real de git (pull requests, diffs y tests de repositorios Python maduros previos a la era LLM), sin tareas sintéticas, y documenta públicamente su escalera de fallos (F1–F21). Su rendimiento medido es modesto y así se declara: 47,63% de precisión por código en validación top-1 sobre 217 episodios retenidos, con una tasa de episodios completos exactos del 0,46%. Es, por tanto, una prueba de concepto de cableado, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder de 12 capas, d=640, 8 cabezas, FFN 2560; atención no causal para tarea y contexto, causal estricta para el bloque objetivo |
| Parametros totales | ~64M (cabeza); el sistema completo incluye un códec congelado de 286 MB y el escritor Qwen2.5-Coder-1.5B externo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2416 posiciones de código (16 de tarea + 1600 de contexto + 800 objetivo); el escritor Qwen2.5-Coder-1.5B aporta su propio contexto para la instrucción |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen en fp32 (268 MB la cabeza, 286 MB el códec) y el códec nunca se cuantiza según la model card |
| Idiomas soportados | no disponible; el entrenamiento se realiza sobre código Python y el escritor Qwen2.5-Coder-1.5B soporta instrucciones multilingües, pero no se declaran idiomas |
| Licencia | other (no se especifican términos concretos en la model card) |
| Formato de pesos | .pt (PyTorch): best.pt, final.pt, codec_v1.pt |

## Arquitectura y entrenamiento

La cabeza Chintak es un transformer de 12 capas con dimensión oculta 640, 8 cabezas de atención y FFN de 2560, con una única tabla de embeddings de 4096 códigos × 640 atada entre entrada y salida. La posición se modela con un sesgo aprendido por posición sobre el layout completo de 2416 posiciones. La condicionación de tarea se realiza mediante una proyección lineal 1536 → 640 aplicada a 16 latentes del escritor agrupados por media, sumada a un embedding aprendido task_in de 16 × 640. La ley de atención es híbrida: las posiciones de tarea y contexto son totalmente visibles para todas las posiciones, mientras que el bloque objetivo es estrictamente causal. La decodificación es autorregresiva voraz sobre el bloque objetivo, con una función sample() que añade temperatura y muestreo multinomial.

El entrenamiento usa exclusivamente historial real de git de repositorios Python maduros previos a la era LLM, sin tareas sintéticas. El códec VQVAE congelado, con un codebook de 4096 entradas, se entrenó sobre aproximadamente 2000 millones de tokens de Python real y alcanza una fidelidad medida del 90,55% de ventanas reconstruidas exactamente y del 99,75% de tokens exactos. La cabeza se entrena con el escritor Qwen2.5-Coder-1.5B congelado, que solo se usa para embeber la instrucción y agrupar por media los estados de la última capa en 16 latentes de dimensión 1536. Un detalle crítico documentado (F17) es la ley de desplazamiento: la entrada objetivo en la posición j debe ser el código en j−1 (posición 0 = pad); alimentar el objetivo sin desplazar entrena un mero copiador que puntúa bien pero genera basura, por lo que todo entrenador debe mantener shift_right() y toda evaluación debe incluir una sonda de decodificación libre.

## Capacidades

- Predicción de ediciones de código como secuencias de 800 códigos conceptuales discretos a partir de código de contexto y una instrucción en lenguaje natural.
- Edición basada en diffs sobre código Python, orientada a tareas como corregir errores, modificar funciones o aplicar cambios descritos en la instrucción.
- Comprensión de instrucciones en lenguaje natural delegada al escritor Qwen2.5-Coder-1.5B, que condensa la instrucción en 16 latentes de condicionamiento.
- Decodificación voraz determinista y muestreo con temperatura para generar múltiples candidatos por entrada (aprovechable para selección best-of-K).
- No soporta tool calling ni function calling de forma nativa.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo de pensamiento (thinking mode), visión ni audio.
- Capacidades multilingües: no declaradas; el entrenamiento se centra en Python.

## Casos de uso

- Investigación sobre representaciones discretas de código: el modelo permite estudiar si una habilidad de edición puede aprenderse en un espacio de conceptos cuantizados separado del texto, comparando la precisión por código frente a la decodificación libre.
- Reproducción de experimentos de edición basada en diffs: con el repositorio, el códec y el escritor, un investigador puede replicar el pipeline completo de entrenamiento y evaluación descrito en la model card y en FAILURE_LOG.md.
- Generación de candidatos de edición para revisión humana: mediante sample() con temperatura se generan varias propuestas de edición por instrucción, y la métrica val_top5 del 55,54% indica que la respuesta correcta aparece en el top-5 con esa frecuencia, lo que sirve como margen de cosecha best-of-K.
- Estudio de compresión código-texto: el códec logra reconstrucción exacta del 90,55% de ventanas y del 99,75% de tokens, lo que lo hace útil para investigar cuantización vectorial aplicada a código Python.
- Docencia y divulgación sobre arquitecturas híbridas de condicionamiento: el diseño de "dos bocas" con atención no causal para contexto y causal para objetivo es un caso didáctico concreto de leyes de atención mixtas.
- Análisis de fallos y límites de datos: la documentación pública de F1–F21 y del resultado pre-registrado "Branch B" permite estudiar cómo el tamaño del corpus (2178 episodios) limita la generalización de un modelo pequeño.

## Benchmarks y rendimiento

Datos medidos por el autor en la evaluación final de leg3 sobre 217 episodios retenidos:

| Metrica | Valor | Interpretacion |
|---|---|---|
| val_top1 | 47,63% | precision por codigo en problemas no vistos |
| val_top5 | 55,54% | la respuesta esta en el top-5 con esta frecuencia |
| val_ce | 4,843 | entropia cruzada; estancada por el techo de datos pequenos |
| free_decode_top1 | 43,97% | precision por codigo generando desde cero sin respuesta dorada |
| decode_exact | 0,46% | episodios de 800 codigos exactos (indice de perfeccion p^800) |
| free_decode_exact | 0,0% | mismo indice en generacion libre |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: la cabeza ocupa 268 MB en fp32 y el códec 286 MB en fp32; el escritor Qwen2.5-Coder-1.5B añade su propio peso (aproximadamente 3 GB en fp16, no confirmado en la informacion disponible).
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM libre; no se especifican modelos concretos en la model card.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 6-8 GB o más, dado el tamaño reducido de la cabeza y el códec, aunque el escritor de 1,5B es el componente dominante.
- Opciones de despliegue: el modelo usa una librería custom (library_name: custom) y requiere clonar el repositorio, sincronizar el entorno con uv (Python 3.12, torch cu132) e importar las clases Nib y VQVAE. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card solo indica que en CPU la decodificación es más lenta.

## Comparativa con modelos similares

No disponible. La model card no incluye comparaciones con otros modelos de edición de código ni con modelos de tamaño similar, y no se dispone de datos externos en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento limitado: 47,63% de precisión por código en validación top-1 y 0,46% de episodios completos exactos; no es apto para uso en producción como editor automático.
- Generalización acotada por el corpus: el autor atribuye el estancamiento de la entropía cruzada (4,843) al techo de datos pequeños (2178 episodios), no a un error de implementación.
- Riesgo de copiado silencioso: si se alimenta el objetivo sin desplazar (sin shift_right()), el modelo se convierte en un copiador que puntúa bien pero genera basura; es un fallo documentado (F17) que cualquier integrador debe evitar.
- Dependencia de tres artefactos: la cabeza, el códec congelado y el escritor Qwen2.5-Coder-1.5B deben descargarse y verificarse por separado (hashes sha256 indicados en la model card); el escritor no se realoja en el repositorio.
- Restricciones de licencia: la licencia es "other" sin términos concretos publicados, por lo que el uso comercial no está claro y requiere consulta al autor.
- Idiomas no declarados: el entrenamiento se centra en Python y no se documenta soporte para otros lenguajes de programación o idiomas naturales.
- Sin soporte de tool calling, agentes ni modo de pensamiento; no es un modelo conversacional general.
- El códec está congelado y nunca debe cuantizarse según la model card; alterar esa restricción invalida la fidelidad medida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/riju279/chintak
- Repositorio del proyecto: https://github.com/hr1juldey/Chintak
- Registro de fallos (F1–F21): https://github.com/hr1juldey/Chintak/blob/main/docs/research/FAILURE_LOG.md
- Crónica del proyecto: https://github.com/hr1juldey/Chintak/tree/main/docs/chronicle
- Glosario en lenguaje llano: https://github.com/hr1juldey/Chintak/blob/main/docs/PLAIN_WORDS.md
- Escritor Qwen2.5-Coder-1.5B: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B
