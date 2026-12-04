# teerthsharma/weddell-v3-307m

## Resumen

Weddell v3 (307M) es un checkpoint de investigación de un modelo de embeddings de texto entrenado desde cero por el autor independiente teerthsharma. Emplea una arquitectura propia que combina una capa densa con diez capas de atención de bloques dispersa y una mezcla de 36 expertos enrutados sobre un toro de 6 x 6, con cuatro flujos residuales mHC. El modelo se entrenó en Rust con el framework Burn y se publica en el paso 10.000 de entrenamiento como el checkpoint con mejor puntuación en el conjunto de práctica de las ejecuciones v3.

El modelo resuelve la tarea de similitud semántica de frases y se distribuye con la etiqueta `sentence-similarity`. Su relevancia es fundamentalmente metodológica: explora una arquitectura alternativa a los transformers densos convencionales, pero el propio autor advierte que los resultados no demuestran que el diseño aporte ventajas. En la partición de validación del STS Benchmark obtiene un Spearman de 0,7763, solo 0,048 por encima de una línea base de recuento de palabras ponderado por rareza (0,7282) y muy por debajo de modelos de embeddings preentrenados pequeños.

Se trata de un checkpoint de investigación, no de un lanzamiento terminado: el código de entrenamiento e inferencia no se publica, por lo que los archivos no se pueden ejecutar por sí solos, y la licencia aún no se ha elegido. Con 307.212.266 parámetros y un repositorio de 4,9 GB, está pensado para inspección y reproducción de la investigación más que para uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con intake disperso y CEQ, una capa densa, 10 capas de atención de bloques dispersa y mezcla de 36 expertos enrutados sobre un toro de 6 x 6; 4 flujos residuales mHC |
| Parametros totales | 307.212.266 |
| Parametros activos | no disponible (36 expertos, sin dato de expertos activos por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | other, con `license_name: not-yet-chosen` (licencia aún no elegida) |
| Formato de pesos | safetensors (516 tensores); incluye `config.json`, `tokenizer.json` (BPE a nivel de byte, 32.000 tokens), `calib.txt`, `calib_mu.f32`, `map_scale.f32` y carpeta `checkpoint/` con estado del optimizador y SHA256SUMS |

## Arquitectura y entrenamiento

La arquitectura se aparta del transformer denso estándar. Según la model card, el modelo incorpora un intake disperso y CEQ, una única capa densa, diez capas de atención de bloques dispersa y una mezcla de 36 expertos cuyo enrutamiento se organiza sobre un toro de 6 x 6, con cuatro flujos residuales mHC. El tokenizador es un BPE a nivel de byte con 32.000 tokens. El entrenamiento se implementó desde cero en Rust con Burn, y el repositorio incluye archivos de calibración de enrutamiento fijo (`calib.txt`, `calib_mu.f32`, `map_scale.f32`).

El entrenamiento cubrió los pasos 0 a 10.000 sobre 6.267.011 pares de texto procedentes de WikiAnswers, Amazon-QA, SPECTER, captions de COCO, captions de Flickr30k, sentence-compression, simple-wiki, altlex y tripletas QQP. La multiplicación de matrices se ejecutó con operandos TF32, lo que, según el autor, produjo gradientes incorrectos en algunos lotes. No se documenta el uso de RLHF ni DPO; la tarea es de embeddings, no de generación. El autor señala explícitamente que no se entrenó un modelo estándar del mismo tamaño como comparación, por lo que el diseño no está demostrado como ventajoso.

## Capacidades

- Generación de embeddings de texto para similitud semántica de frases y pares de texto.
- Puntuación de similitud mediante correlación de Spearman sobre el STS Benchmark (validación).
- Procesamiento de texto en inglés exclusivamente.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades de visión, audio ni modo de razonamiento.
- No se documenta capacidad multilingüe más allá del inglés.

## Casos de uso

- Investigación de arquitecturas alternativas: sirve como referencia reproducible para estudiar atención de bloques dispersa, mezcla de expertos enrutada sobre toro y flujos residuales mHC, dado que el checkpoint incluye estado del optimizador y sumas de verificación.
- Búsqueda semántica experimental: puede emplearse para calcular similitud entre consultas y documentos en inglés dentro de entornos de investigación, siempre que se asuma su rendimiento limitado frente a embeddings preentrenados.
- Deduplicación de pares de texto: útil para experimentar con detección de duplicados semánticos en corpus en inglés, aunque su puntuación en STS sugiere que un modelo preentrenado pequeño sería más fiable.
- Análisis de ablaciones: el autor reporta que desactivar todos los expertos cambia la puntuación en solo 0,0024, lo que permite usar el checkpoint para estudiar la contribución real del enrutamiento.
- Reproducción de pipelines en Rust/Burn: el checkpoint y los archivos de calibración permiten a investigadores que trabajen con Burn validar su propia implementación de inferencia.
- Estudio de calibración de enrutamiento: los archivos `calib.txt`, `calib_mu.f32` y `map_scale.f32` documentan un esquema de calibración fija que puede analizarse en trabajos sobre MoE.
- Evaluación de líneas base: la comparación interna del autor con recuento de palabras ponderado por rareza (0,7282) ofrece un punto de referencia útil para medir cuánto aporta realmente una red en esta tarea.

## Benchmarks y rendimiento

Resultados reportados por el autor en la partición de validación del STS Benchmark (1.500 pares, correlación de Spearman). No se ha puntuado la partición de test.

| Sistema | Spearman (validación STS) |
|---|---|
| Weddell v3 307M (este modelo) | 0,7763 |
| Recuento de palabras ponderado por rareza, sin red | 0,7282 |
| Recuento de palabras sin ponderar, sin red | 0,5759 |
| Weddell v3 con todos los expertos desactivados | 0,7763 − 0,0024 (diferencia reportada) |

El autor advierte que esta partición se usó durante el desarrollo del modelo, por lo que la puntuación debe considerarse optimista, y que los modelos de embeddings preentrenados pequeños obtienen puntuaciones muy superiores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con 307 millones de parámetros, en fp32 los pesos ocuparían aproximadamente 1,2 GB y en fp16 unos 0,6 GB, pero el repositorio ocupa 4,9 GB por incluir el checkpoint completo de entrenamiento.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; por tamaño de parámetros cabría en GPU de consumo, pero el código de inferencia no se publica.
- Opciones de despliegue: no disponible; el autor indica que el código de entrenamiento e inferencia no está publicado y que los archivos no se pueden ejecutar por sí solos, por lo que no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. El autor no entrenó un modelo estándar del mismo tamaño como referencia y solo reporta líneas base internas sin red neuronal. La comparación cuantitativa con alternativas de embeddings preentrenados no está disponible en la información consultada.

| Modelo | Parámetros | Contexto | Spearman STS (validación) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Weddell v3 307M | 307.212.266 | no disponible | 0,7763 | no elegida (`other`) | checkpoint de investigación, sin código de inferencia |
| Alternativas de embeddings preentrenados | no disponible | no disponible | no disponible (el autor solo indica que son «muy superiores») | no disponible | no disponible |

## Limitaciones y advertencias

- Es un checkpoint de investigación en el paso 10.000, no un lanzamiento terminado; el autor lo califica explícitamente como tal.
- El código de entrenamiento e inferencia no se publica, por lo que los archivos no se pueden ejecutar de forma autónoma.
- La licencia no se ha elegido (`not-yet-chosen`), lo que impide determinar si se permite uso comercial.
- Los términos de las fuentes de entrenamiento no se han revisado para esta publicación; algunas pueden restringir el uso a investigación o a fines no comerciales.
- La puntuación de 0,7763 se obtuvo en una partición usada durante el desarrollo, por lo que es optimista; no se ha puntuado la partición de test.
- El modelo apenas supera una línea base de recuento de palabras ponderado por rareza (0,7282) y está muy por debajo de embeddings preentrenados pequeños según el propio autor.
- Desactivar todos los expertos cambia la puntuación solo 0,0024, lo que pone en duda la utilidad del componente MoE.
- El entrenamiento usó operandos TF32 que, según el autor, produjeron gradientes incorrectos en algunos lotes.
- Solo soporta inglés.
- No se documentan sesgos específicos, pero al entrenarse sobre fuentes como Amazon-QA, QQP o captions de COCO puede heredar sesgos de esos corpus.
- Riesgo de alucinación no aplicable directamente (modelo de embeddings, no generativo), pero sí riesgo de similitudes poco fiables dada su baja puntuación.
- Longitud de contexto no documentada, lo que limita su uso en documentos largos.

## Enlaces

- Hugging Face: https://huggingface.co/teerthsharma/weddell-v3-307m
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios o demos.
