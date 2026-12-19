# veeso/usem-lab-embedded-en-shapes

## Resumen

`veeso/usem-lab-embedded-en-shapes` es un conjunto de modelos de embeddings estaticos (sin transformer, sin atencion) desarrollado por el autor `veeso` dentro del estudio interno "µSEM Lab", vinculado a la issue `veeso/esp-agent#87`. No es un lanzamiento oficial, sino un experimento comparativo para decidir que combinacion de tamano de vocabulario (8.000 o 16.000 entradas) y anchura de vector (32, 64 o 128 dimensiones) ofrece mejor compromiso entre calidad de recuperacion y consumo de recursos bajo un presupuesto de 500 KB o 1 MB con cuantizacion INT8 por fila.

El modelo pertenece a la familia de tecnicas model2vec: tablas de embeddings estaticos derivadas por destilacion de un modelo teacher (`BAAI/bge-base-en-v1.5`), empaquetadas en un formato binario propio (`esp-agent-pack`, version 3) pensado para ejecutarse embebido en dispositivos con memoria muy limitada. El repositorio ocupa 0,1 GB e incluye 20 carpetas (cuatro formas por cinco inicializaciones, exportadas en F32 e INT8).

Su relevancia es acotada pero tecnica: documenta con rigor metodologico (limites fijados antes de entrenar, seleccion por validacion, test puntuado una sola vez) como se elige una forma de embedding para un agente embebido, y deja abiertas preguntas concretas de release para la issue #89 del proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Embeddings estaticos (model2vec), sin capas de atencion; tabla de vectores por token |
| Parametros totales | No disponible como cifra unica; por forma: 16.000 x 32, 8.000 x 64, 16.000 x 64 y 8.000 x 128 entradas x dimensiones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no hay contexto: es un modelo de embeddings, no generativo) |
| Tipos de cuantizacion | F32 e INT8 por fila |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `model.safetensors` (libreria `model2vec`) y `packed.bin` en formato version 3 de `esp-agent-pack` |

## Arquitectura y entrenamiento

La arquitectura es una tabla de embeddings estaticos: cada token del vocabulario tiene un vector fijo, sin mecanismo de atencion ni contexto secuencial. Se evaluaron cuatro formas, cada una con dos presupuestos de memoria: `v16k-d32` (16.000 entradas, 32 dimensiones, presupuesto 500K) con inicializaciones `pca` (proyeccion PCA de las filas de 16.000 x 64) y `teacher` (32 columnas destiladas del teacher); `v8k-d64` (8.000 x 64, 500K) copiada de `v8k-f32`; `v16k-d64` (16.000 x 64, 1M) copiada de `v16k-f32`; y `v8k-d128` (8.000 x 128, 1M) inicializada como "widened" (las 64 columnas de `v8k-f32` mas 64 columnas destiladas del teacher). Las columnas del teacher usan el mismo PCA y ponderacion SIF que la destilacion C3, escaladas a la norma media de las filas copiadas, con filas a cero para `[PAD]`, `[UNK]`, `[CLS]`, `[SEP]` y `[MASK]`.

El entrenamiento sigue una receta fija sin busqueda de hiperparametros: `MultipleNegativesRankingLoss`, comandos negativos como hard negatives (`triplet`), learning rate 0,2, 3 epocas, batch 2.048, semilla 42 y ejecucion en CPU. Los datos provienen del split de entrenamiento de `veeso/usem-lab-en-splits` (commit `fe1cb89b...`); el ingles general se informa pero no actua como criterio de seleccion. El teacher es `BAAI/bge-base-en-v1.5` (commit `a5beb1e3...`). Una segunda ejecucion de `shapes-build` reprodujo los 20 ficheros `model.safetensors` byte a byte, lo que indica determinismo completo de la receta.

## Capacidades

- Generacion de embeddings estaticos por token para tareas de recuperacion y similitud semantica.
- Clasificacion de comandos o intenciones (routing) en ingles: la model card reporta metricas de routing frente al control C3.
- Recuperacion de documentos o entradas mediante busqueda vectorial (metrica Hit@3 reportada en validacion y test).
- Ejecucion embebida con presupuestos estrictos de memoria (500 KB y 1 MB empaquetados) y cero asignaciones en busqueda en caliente.
- Cuantizacion INT8 por fila para reducir huella sin reentrenar.
- No soporta generacion de texto, tool calling, razonamiento multi-paso, vision ni audio: al no ser un modelo generativo, esas capacidades no aplican.

## Casos de uso

- Clasificacion de intenciones en un agente embebido: el modelo mapea una frase corta en ingles a un vector y lo compara contra vectores de comandos conocidos; con 16.000 x 64 y 1,3 MB empaquetados cabe en microcontroladores o dispositivos con heap muy limitado.
- Busqueda semantica local en aplicaciones de escritorio o moviles: la tabla de 8.000 x 64 (666.244 bytes empaquetados) permite recuperar entradas relevantes sin GPU ni servicio externo, con latencia de busqueda en caliente dentro de los limites de placa fijados por el proyecto.
- Enrutado de comandos en asistentes de voz o CLI: el modelo decide que accion ejecutar comparando el embedding de la entrada con los vectores de cada comando, sustituyendo a un clasificador neuronal de mayor coste.
- Deduplicacion y agrupamiento de textos cortos en pipelines de datos: los vectores estaticos permiten calcular similitud coseno en lotes sobre CPU con coste minimo.
- Filtrado previo (pre-retrieval) en pipelines RAG: al ser un modelo de 1 MB, puede actuar como primera etapa para descartar documentos irrelevantes antes de invocar un modelo mayor.
- Experimentacion academica sobre destilacion de embeddings: el repositorio documenta receta, semillas y verificacion SHA-256 de entradas, lo que lo hace util como referencia reproducible para estudiar el compromiso vocabulario-anchura-calidad.

## Benchmarks y rendimiento

La model card incluye una tabla de validacion contra el control C3 que aparece truncada en la informacion disponible. Los datos concretos que si se recogen en el texto son los siguientes:

| Metrica | Valor reportado |
|---|---|
| Hit@3 en validacion (8.000 x 128, entrenado) | 68,71 % |
| Acciones erroneas en test (8.000 x 64) | 11 frente a 10 de la referencia C3 (16.000 entradas) |
| Tamano empaquetado (8.000 x 64) | 666.244 bytes |
| Tamano empaquetado (16.000 x 64) | 1.336.616 bytes (techo de 1.500.000 bytes) |
| Reproducibilidad | 20 ficheros `model.safetensors` identicos byte a byte en dos ejecuciones |

Resultados de seleccion segun la model card: para el presupuesto de 500K se elige 8.000 x 64 (`v8k-d64-copied-start`), sin deficits en validacion ni incumplimientos de placa; la forma 16.000 x 32 queda bloqueada porque ninguno de sus cuatro candidatos supera validacion (el mejor falla routing y Hit@3). Para el presupuesto de 1M se elige 16.000 x 64 (`v16k-d64-copied-start`), sin deficits en validacion ni test; 8.000 x 128 obtiene la mejor recuperacion en validacion pero incumple dos limites de placa (latencia de busqueda en caliente y heap pico). No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, que no aplican a un modelo de embeddings.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo esta disenado para ejecucion en CPU y en dispositivos embebidos.
- Memoria: entre 666.244 bytes (8.000 x 64, INT8 empaquetado) y 1.336.616 bytes (16.000 x 64, INT8 empaquetado); las variantes F32 ocupan aproximadamente el cuarto del repositorio de 0,1 GB.
- GPU recomendadas: no aplica; cualquier CPU sirve. No se han publicado requisitos de GPU.
- Cabe en cualquier GPU consumer y en microcontroladores con heap de unos pocos megabytes; los limites de placa del estudio restringen el heap pico a 1.024 bytes mas que la primera ejecucion de referencia `usem-d64-f32`.
- Opciones de despliegue: libreria `model2vec` para cargar los `model.safetensors`; `esp-agent-pack` (formato version 3) para el binario `packed.bin` embebido; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no se publican cifras absolutas; la model card indica que la forma 8.000 x 128 incumple el limite de latencia media de busqueda en caliente (1,25 veces la referencia) y que la busqueda en caliente debe realizar cero asignaciones.

## Comparativa con modelos similares

| Modelo | Tipo | Entradas x dimension | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `veeso/usem-lab-embedded-en-shapes` | Embeddings estaticos destilados | 8.000 x 64 a 16.000 x 64 (formas seleccionadas) | No aplica | MIT | Hugging Face, 0 descargas, 0 likes |
| `veeso/usem-lab-embedded-en-vocab-size` | Embeddings estaticos (modelo base) | 16.000 x 64 y 8.000 x 64 en F32 | No aplica | No disponible en la informacion | Hugging Face |
| `veeso/usem-lab-potion-2m-embedded-en` | Embeddings estaticos (control C3) | No disponible | No aplica | No disponible en la informacion | Hugging Face |
| `BAAI/bge-base-en-v1.5` | Transformer encoder (teacher) | No disponible | No disponible | No disponible en la informacion | Hugging Face |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de rendimiento de alternativas externas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un lanzamiento: la model card lo describe explicitamente como un estudio interno de µSEM Lab para la issue #87, con preguntas de release abiertas para la issue #89.
- Solo ingles: el entrenamiento y la evaluacion se limitan al split en ingles; no hay soporte multilingue.
- Sin contexto: al ser embeddings estaticos, no modela orden de palabras ni dependencias largas; la calidad depende del vocabulario y de la destilacion del teacher.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de recuperacion erronea: la forma 8.000 x 64 produce 11 acciones erroneas en test frente a 10 de la referencia C3.
- La forma 16.000 x 32 esta bloqueada por no superar validacion, y la 8.000 x 128 incumple limites de latencia y heap; no deben usarse en produccion sin revisar esas restricciones.
- Licencia MIT, permisiva para uso comercial, pero el autor no garantiza soporte ni mantenimiento al tratarse de un experimento.
- El formato `packed.bin` version 3 anade una huella de modelo en la cabecera (8 bytes mas que la version medida en el Lab), por lo que los totales empaquetados citados en la model card no coinciden exactamente con los de las mediciones originales.
- El repositorio registra 0 descargas y 0 likes, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/veeso/usem-lab-embedded-en-shapes
- Modelo base: https://huggingface.co/veeso/usem-lab-embedded-en-vocab-size
- Control C3: https://huggingface.co/veeso/usem-lab-potion-2m-embedded-en
- Dataset de splits: https://huggingface.co/datasets/veeso/usem-lab-en-splits
- Teacher: https://huggingface.co/BAAI/bge-base-en-v1.5
- Issue del estudio: https://github.com/veeso/esp-agent/issues/87
