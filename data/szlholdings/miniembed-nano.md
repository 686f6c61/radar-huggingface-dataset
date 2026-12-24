# SZLHOLDINGS/MiniEmbed-Nano

## Resumen
MiniEmbed-Nano es un artefacto publicado por SZLHOLDINGS (Stephen P. Lutar Jr.) en Hugging Face bajo el identificador `SZLHOLDINGS/MiniEmbed-Nano`. No es un modelo fundacional ni una red neuronal entrenada: es una tabla determinista de 64 filas por 12 dimensiones creada con NumPy que implementa un esquema de embedding basado en hash (SHA-256 del token modulo 64) seguido de mean-pooling y normalizacion L2. Su proposito es servir como fixture de software y referencia reproducible para inspeccionar vectores de tokens y operaciones de pooling simples.

El propio repositorio, auditado el 21 de diciembre de 2026 en el marco de una auditoria organizativa de los 401 repositorios de SZLHOLDINGS, advierte de que no contiene pesos cargables ni codigo ejecutable del kernel: el listado consta de 14 ficheros y 647851 bytes, limitados a model card, licencia, avisos, activos y recibos. La implementacion de carga y forward-pass reside en el paquete canonico `szl_khipu` alojado en GitHub, no en este repositorio.

Su relevancia es acotada y de naturaleza tecnica-debugging: resulta util como caso de prueba para validar contratos de carga de arrays NumPy, reproducibilidad determinista por semilla y consistencia de recibos de entrenamiento sinteticos. No debe confundirse con el artefacto MiniEmbed de 3290 x 128 basado en SVD que vive en `SZLHOLDINGS/szl-kernels`, ni emplearse en pipelines de recuperacion, busqueda semantica o cualquier aplicacion de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tabla NumPy determinista con embedding por hash (SHA-256 modulo 64) y mean-pooling con normalizacion L2; no es una red neuronal |
| Parametros totales | 768 entradas de tabla (64 x 12, float64); no hay parametros entrenados |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de secuencia; el pooling opera sobre el conjunto de tokens de entrada) |
| Tipos de cuantizacion | no disponible (no aplica; la tabla se almacena en float64) |
| Idiomas soportados | no disponibles (el esquema de hash no depende del idioma) |
| Licencia | Apache-2.0 |
| Formato de pesos | `mini_embed.npz` (archivo NumPy comprimido, 6892 bytes segun el recibo histórico); arrays `table` [64, 12] float64, `V` [] int64, `D` [] int64 |

## Arquitectura y entrenamiento
La arquitectura no es un transformer, ni un MoE, ni un modelo hibrido, ni tampoco un modelo neuronal trained: el autor lo describe explicitamente como "hash+table L2". Cada token se mapea a un identificador mediante SHA-256 y reduccion modulo 64; los vectores correspondientes se promedian (mean-pooling) y se normalizan con norma L2. La construccion es determinista dada una semilla, en este caso la semilla `20260721` reportada en `TRAINING_RECEIPT.json`. La tabla se genera en CPU con NumPy puro y no se emplea SGD, word2vec ni ningun proceso de optimizacion.

Segun la model card, no existe evaluacion de calidad: la puntuacion de analogia y la de recuperacion estan marcadas como `UNAVAILABLE`, y no se reivindica varianza SVD (esa afirmacion pertenece al artefacto de 3290 x 128 en `szl-kernels`). El recibo reporta el hash SHA-256 `ae31a3a7214d1f142d8ea3f4f86c35bdedd7c108bc5d04ea00c87e7b674e6e3b` para `mini_embed.npz`, pero la revision de la model card de septiembre de 2026 no descargo, rehasheo ni inspecciono el archivo, ni reprodujo el entrenamiento. La model card tambien indica que el repositorio no incluye `config.json` ni loader de Hub, y que el codigo ilustrativo construye una tabla nueva en lugar de verificar la carga del archivo publicado.

## Capacidades
- Generacion de texto, razonamiento, codigo, matematicas o vision: no disponibles; el artefacto no es un modelo generativo ni multimodal.
- Tool calling / function calling: no disponible; no implementa llamada a herramientas.
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no aplicables; el hash se aplica sobre tokens sin semantica linguistica.
- Capacidades especiales: generacion determinista de vectores de 12 dimensiones a partir de un conjunto de tokens, util para tests de reproducibilidad y para inspeccionar pooling con normalizacion L2.
- Uso como fixture de pruebas: si, explicitamente etiquetado en el repositorio como `test-fixture` y `reference`.

## Casos de uso
- Pruebas unitarias de cargadores NumPy: sirve como fixture conocido (64 x 12, float64) para validar que un loader lee correctamente los arrays `table`, `V` y `D` con `allow_pickle=False` y comprueba dimensiones.
- Verificacion de reproducibilidad: fijar la semilla `20260721` y comprobar que el array construido coincide bit a bit con el comportamiento documentado, util en pipelines de CI que testean `.npz` deterministas.
- Validacion de contratos de schema: el par `[64, 12]` de `table` y los escalares `V` y `D` permiten construir asserts sobre tipos y formas que luego se extrapolan al artefacto MiniEmbed de 3290 x 128.
- Auditoria de recibos de integridad: comparar el SHA-256 reportado en el recibo con el del archivo permite ejercitar herramientas de verificacion de integridad y de firmas en entornos de auditoria.
- Ejercicio docente sobre embeddings basados en hash: ilustra de forma minima la diferencia entre un esquema hash+tabla y un embedding neuronal entrenado, sin coste de GPU.
- Prototipado de poolings simples: validar implementaciones de mean-pool y normalizacion L2 sobre vectores sinteticos antes de aplicarlas a modelos reales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La propia model card declara explicitamente ausencia de puntuaciones de analogia, recuperacion y varianza SVD para este artefacto.

## Requisitos de hardware
- VRAM: no aplica; la tabla son 768 valores float64 (6144 bytes de datos), ejecutada en CPU.
- GPU: no aplica; CUDA figura como `UNAVAILABLE` en la model card.
- Consumo en GPU de consumo: no aplica, no hay backend GPU.
- Opciones de despliegue: NumPy en CPU; el paquete canonico `szl_khipu` (Python) es quien implementa carga y forward-pass. vLLM, llama.cpp, Ollama y TGI no son aplicables a este artefacto.
- Latencia y throughput: no disponibles como medidas oficiales; se trata de operaciones sobre 64 filas de 12 dimensiones, de coste despreciable frente a cualquier umbral practico.

## Comparativa con modelos similares

| Modelo | Parametros o tamano | Naturaleza | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MiniEmbed-Nano (este repo) | Tabla 64 x 12 float64 | Hash + tabla, no neuronal | no aplica | no disponible; sin puntuaciones declaradas | Apache-2.0 | Solo ficha y recibos; sin pesos cargables en el repo |
| MiniEmbed (SZLHOLDINGS/szl-kernels) | Tabla 3290 x 128 | Estadistico, SVD (varianza 0.3146 reportada por el autor) | no aplica | no disponible | no disponible (consultar repo) | Artefacto distinto; no intercambiable |
| word2vec (referencia general) | Decenas a cientos de dimensiones por token | Embedding neuronal entrenado por SGD | no aplica | Evaluaciones estandar de analogia y similitud | Varía segun implementacion | Amplia disponibilidad en repositorios publicos |

La model card advierte explicitamente de que este artefacto no es word2vec, no es un foundation embedding y no debe mezclarse con el MiniEmbed de 3290 x 128.

## Limitaciones y advertencias
- El repositorio no contiene pesos cargables ni codigo ejecutable del kernel; no puede cargarse como modelo sin el paquete canonico `szl_khipu`, que se distribuye por separado.
- No es una red neuronal ni un embedding entrenado: no debe usarse para busqueda semantica, recuperacion, clustering ni analogias; los propios recuentos de analogia y recuperacion estan declarados como no medidos.
- El recibo y el hash SHA-256 figuran como REPORTED y no han sido rehasheados ni verificados por la revision de la model card; un digest sin firmar no autentica autoría ni medicion.
- Las capacidades declaradas como `UNAVAILABLE` (CUDA, energia) no se han medido; la model card indica que nunca se fabrica un valor de energia.
- Existe riesgo de confusion con el artefacto MiniEmbed de 3290 x 128 en `SZLHOLDINGS/szl-kernels`; la propia model card pide no mezclarlos.
- La unica evidencia publicada corresponde a fixtures sinteticos; no hay evaluacion independiente, despliegue verificado ni garantia de preparacion para produccion.
- El modelo no genera texto ni ofrece capacidades conversacionales, por lo que no aplican evaluaciones de alucinacion clasicas; la limitacion principal es de utilidad practica: no debe emplearse en tareas de produccion.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/MiniEmbed-Nano
- Fuente canonica (codigo `szl_khipu` en GitHub): https://github.com/szl-holdings/szl-khipu
- Evidencia revisada de la model card: https://github.com/szl-holdings/szl-khipu/blob/8d06c9333b636a86a27d88feb49097906833af30/hf/MiniEmbed-Nano/README.md
- Model card hermana: https://huggingface.co/SZLHOLDINGS/szl-khipu
- Artefacto MiniEmbed de 3290 x 128 (distinto): https://huggingface.co/SZLHOLDINGS/szl-kernels
- Space de demostracion: https://huggingface.co/spaces/SZLHOLDINGS/szl-command-lab
- Organizacion en Hugging Face: https://huggingface.co/SZLHOLDINGS
- Registro de auditoria organizativa: https://huggingface.co/SZLHOLDINGS/wave-logs
- ORCID del autor: https://orcid.org/0009-0001-0110-4173
