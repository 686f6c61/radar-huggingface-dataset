# veeso/usem-lab-embedded-en-vocab-size

## Resumen

usem-lab-embedded-en-vocab-size es un estudio experimental del autor veeso sobre vocabularios ingleses embebidos de 4.000, 8.000 y 16.000 entradas, construidos a partir de los embeddings estáticos del modelo base veeso/usem-lab-potion-2m-embedded-en. No es un lanzamiento de modelo: es un banco de pruebas para medir hasta qué punto se puede reducir un vocabulario embebido y qué palabras, identificadores y nombres se pierden por el camino. Se enmarca en el issue veeso/esp-agent#86.

Técnicamente se trata de embeddings estáticos (arquitectura model2vec, sin capas transformer ni mecanismo de atención) con anchura fija de 64 dimensiones. El vocabulario se selecciona únicamente sobre el split de entrenamiento del dataset veeso/usem-lab-en-splits y las filas se copian del modelo base sin reentrenamiento: cada token toma su fila por cadena de token, nunca por id, porque los ids cambian al reducir el vocabulario.

Su relevancia es acotada pero clara para quien trabaja en despliegues embebidos: documenta el compromiso entre tamaño de vocabulario y calidad en tareas de enrutamiento y recuperación léxica, con métricas concretas de Hit@3 y de acciones erróneas en los splits de validación y test.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Embeddings estáticos (model2vec), sin capas transformer; anchura 64 |
| Parametros totales | Hasta 16.000 filas × 64 dimensiones (vocabulario reducible a 4.000 u 8.000 entradas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (los embeddings estáticos no tienen ventana de contexto en el sentido habitual) |
| Tipos de cuantizacion | F32 e INT8 con una escala por fila |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors; imágenes empaquetadas packed.bin en versión 3 (formato de esp-agent-pack) |

## Arquitectura y entrenamiento

El modelo no entrena una red neuronal nueva. Las filas proceden de la carpeta c3-embedded-adapted de veeso/usem-lab-potion-2m-embedded-en en el commit 24153ed1a280396342271b3163d1174b1764e4cb (16.000 × 64, "C3"), y los tokens de minishlab/potion-base-2M en el commit 389b9f64be5aa4ae7a6bc6fe95ef20ce485ae5da. La selección del vocabulario se hace solo sobre el split de entrenamiento de veeso/usem-lab-en-splits (commit fe1cb89b2a2ae34fc2c6e22122ed3fd32f2cfdcd) mediante el método build_vocab del estudio C3: caracteres obligatorios y sus formas con prefijo ##, hasta 1.000 palabras completas nuevas del texto de entrenamiento (con al menos 20 apariciones y divididas en dos o más piezas de Potion; 517 cumplen), y después las piezas de Potion más usadas por el texto de entrenamiento.

La novedad es una regla para el relleno (filler), los huecos que ningún texto de entrenamiento usa, ordenados por cercanía de significado. Una pieza de relleno debe ser producible por texto inglés: todos sus caracteres, tras un ## inicial, deben pertenecer al alfabeto conservado (ASCII 33 a 126 y todo carácter visto al menos cinco veces en el texto de entrenamiento). Con 16.000 entradas, 9.827 las usa el texto de entrenamiento y 6.124 son relleno; frente a C3, la regla sustituye 1.564 entradas con caracteres no ASCII (1.546 de ellas caracteres sueltos como ##§ y ##½) por 1.564 piezas ASCII como ##33 y ##6th. El alfabeto conservado tiene 119 caracteres, incluye °, µ, ® y las letras griegas usadas por el texto de entrenamiento, y no incluye π.

Cada token toma su fila por cadena de token: la fila de C3 si C3 tiene el token, si no la de Potion, y si no la media de sus piezas de Potion (ningún token necesitó esta última regla). Las filas de Potion usadas son 29 en v4k, 32 en v8k y 1.564 en v16k. Los tokens de referencia que el entrenamiento nunca vio conservan la fila de Potion (unused_rows_changed es 0 en todos los recipe.json). Cada tamaño se almacena en F32 y en INT8 con una escala por fila; F32 es la comparación y solo INT8 por fila pasó al tablero de evaluación. Las imágenes packed.bin se reempaquetaron con esp-agent-pack (commit 577171a57bcde60c40228ac17c1ec14d73007c4b) en versión 3, que añade una huella del modelo en la cabecera: 8 bytes más por imagen empaquetada, sin cambios en vocabulario, escalas ni bytes de la tabla.

## Capacidades

- Representación de texto mediante embeddings estáticos de 64 dimensiones por token, sin generación autoregresiva.
- Recuperación y comparación semántica por similitud entre vectores de tokens.
- Enrutamiento de acciones y selección de candidatos (el estudio mide acciones erróneas y Hit@3).
- Manejo de texto en inglés y de identificadores técnicos, con subconjuntos separados para nombres no vistos e identificadores técnicos.
- Tokenización con piezas subpalabra (prefijo ##) y tokens especiales [PAD], [UNK], [CLS], [SEP] y [MASK] fijados en los ids 0 a 4 en vocabulario, added_tokens y postprocesador.
- No dispone de tool calling, modo de razonamiento, visión, audio ni capacidades de agente: es un modelo de embeddings, no un modelo generativo.

## Casos de uso

- Enrutamiento de intenciones en un asistente embebido: el modelo sirve para puntuar candidatos de acción comparando el embedding del texto de entrada con los de las acciones disponibles; el estudio mide precisamente acciones erróneas y Hit@3 en validación y test.
- Búsqueda léxica y semántica en dispositivo: con 64 dimensiones por token y cuantización INT8 por fila, la tabla completa cabe en memoria muy reducida, lo que permite indexar y comparar textos en microcontroladores o entornos sin GPU.
- Clasificación de texto corta en inglés: comparar el vector medio de una frase contra prototipos de clase, útil para filtros de spam, etiquetado de tickets o detección de idioma dentro de un pipeline en inglés.
- Selección de vocabulario para otros modelos embebidos: los manifiestos y recipe.json documentan qué entradas se conservan, cuáles son relleno y cuántas filas provienen de C3 o de Potion, lo que sirve como referencia para diseñar vocabularios reducidos propios.
- Evaluación de compromisos de tamaño en producción: permite reproducir el análisis de que 16.000 entradas mantienen la calidad del candidato, 8.000 la mantienen en validación pero pierden una acción y unos dos puntos de Hit@3 manual en test, y 4.000 incumplen los límites de Hit@3 y acciones erróneas en ambos splits y el enrutamiento en test.
- Verificación de integridad de empaquetado: las comprobaciones documentadas (ids 0 a n−1, tabla de n filas igual a las puntuadas, decodificación de packed.bin idéntica a model.safetensors con diferencia vectorial por debajo de 1e-7) sirven como test de regresión para herramientas de empaquetado como esp-agent-pack.
- Detección de degradación con nombres e identificadores no vistos: los subconjuntos separados de nombres no vistos e identificadores técnicos permiten medir cuánto pierde un vocabulario reducido en entidades fuera del dominio de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo describe resultados cualitativos y relativos del estudio: con 16.000 entradas se mantiene la calidad del candidato de 16.000 entradas; con 8.000 se mantiene en validación, pero en test produce una acción errónea más que el candidato y pierde aproximadamente dos puntos de Hit@3 manual; con 4.000 se incumplen los límites de Hit@3 y de acciones erróneas en ambos splits, además del enrutamiento en test. No se proporcionan cifras absolutas de MMLU, HumanEval, GSM8K ni de ningún otro benchmark estándar.

## Requisitos de hardware

- VRAM estimada para inferencia: mínima. La tabla mayor es de 16.000 × 64 en F32 (aproximadamente 4 MB de pesos) o en INT8 con una escala por fila (aproximadamente 1 MB más escalas); los tamaños de 8.000 y 4.000 entradas ocupan la mitad y la cuarta parte.
- GPU recomendadas: no se requiere GPU; el modelo cabe en CPU y en cualquier GPU consumer, incluida una RTX 4090, y también en hardware embebido.
- Cabe en consumer GPU: sí, con margen amplio en cualquier tarjeta.
- Opciones de despliegue: la librería model2vec para cargar los safetensors; las imágenes packed.bin se decodifican con esp-agent-pack (el host en Rust verifica la decodificación). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a embeddings estáticos.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros / vocabulario | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| veeso/usem-lab-embedded-en-vocab-size (v16k) | 16.000 entradas × 64 | No aplica | Mantiene la calidad del candidato de 16.000 entradas según la model card | MIT | Hugging Face, estudio no publicado como release |
| veeso/usem-lab-potion-2m-embedded-en (C3) | 16.000 entradas × 64 | No aplica | Candidato de referencia del estudio | No disponible en la información | Hugging Face |
| minishlab/potion-base-2M | 29.528 entradas | No aplica | Según la model card, el vocabulario de 16.000 entradas ya supera a Potion en texto embebido | No disponible en la información | Hugging Face |

## Limitaciones y advertencias

- Es un estudio para el issue veeso/esp-agent#86, no un lanzamiento: el autor lo declara explícitamente y no debe tratarse como modelo de producción.
- Los subconjuntos de nombres no vistos e identificadores técnicos son pequeños, por lo que sus métricas tienen poca potencia estadística.
- Con 4.000 entradas se incumplen los límites de Hit@3 y de acciones erróneas en validación y test, y falla el enrutamiento en test; con 8.000 se pierde una acción y unos dos puntos de Hit@3 manual en test.
- Solo soporta inglés; no hay capacidades multilingües.
- Al ser embeddings estáticos, no genera texto ni razona: no sirve para tareas generativas, tool calling ni agentes.
- El vocabulario reducido pierde palabras, identificadores y nombres que no aparecen en el texto de entrenamiento; el relleno ASCII sustituye caracteres no ASCII de C3, lo que puede afectar a texto con símbolos especiales.
- No se documentan sesgos conocidos ni tasas de alucinación (no aplica a un modelo no generativo), pero tampoco hay evaluación de sesgos en la información disponible.
- Licencia MIT: permite uso comercial sin restricciones documentadas, aunque la naturaleza experimental del artefacto desaconseja su uso directo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/veeso/usem-lab-embedded-en-vocab-size
- Modelo base: https://huggingface.co/veeso/usem-lab-potion-2m-embedded-en
- Modelo de tokens Potion: https://huggingface.co/minishlab/potion-base-2M
- Dataset de splits: https://huggingface.co/datasets/veeso/usem-lab-en-splits
- Issue del estudio: https://github.com/veeso/esp-agent/issues/86
