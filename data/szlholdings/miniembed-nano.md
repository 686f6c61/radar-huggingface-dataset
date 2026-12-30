# SZLHOLDINGS/MiniEmbed-Nano

## Resumen

MiniEmbed-Nano es un artefacto de software publicado por SZL Holdings en Hugging Face: una tabla NumPy determinista de dimensión 64 × 12 que implementa un esquema de embeddings basado en hash y tabla de consulta. No es un modelo neuronal ni un modelo de lenguaje: los vectores se generan calculando el hash SHA-256 del token, aplicando módulo 64 para indexar una fila de la tabla y normalizando el resultado en L2 tras un pooling por media. El propio autor lo etiqueta explicitamente como "reference / test fixture" y advierte de que no debe confundirse con el artefacto MiniEmbed de 3290 × 128 basado en SVD que publica en otro repositorio.

Su relevancia es limitada y de naturaleza fundamentalmente documental: sirve como fixture reproducible para validar cargadores, contratos de inferencia y esquemas de arrays en el paquete `szl_khipu`. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, no incluye `config.json` ni un cargador empaquetado en el Hub, y la propia model card declara que no se ha establecido ninguna métrica de recuperación o analogía para este artefacto.

La licencia es Apache 2.0, la librería declarada es NumPy y el tamaño del repositorio es de 0,0 GB (el archivo `mini_embed.npz` reportado ocupa 6 892 bytes). No se declaran idiomas soportados ni pipeline asociado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No neuronal: tabla de embeddings por hash SHA-256 + consulta en tabla, con pooling por media y normalizacion L2 |
| Parametros totales | No aplica como modelo entrenado; tabla de 64 × 12 = 768 entradas float64 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de secuencia) |
| Tipos de cuantizacion | No disponible; los arrays se almacenan en float64 y metadatos V y D en int64 |
| Idiomas soportados | No disponible (el esquema opera sobre tokens, sin lista de idiomas declarada) |
| Licencia | Apache 2.0 |
| Formato de pesos | NumPy `.npz` (`mini_embed.npz`, 6 892 bytes reportados) |

## Arquitectura y entrenamiento

No existe entrenamiento en el sentido habitual. El constructor `mini_embed.build(seed=20260721)` del paquete `szl_khipu` genera una tabla determinista de 64 filas por 12 columnas: cada token se mapea a un identificador calculado como SHA-256 del token módulo 64, se recupera la fila correspondiente, se aplica pooling por media sobre la secuencia y se normaliza el vector resultante en L2. Dado el mismo seed, la tabla y los vectores son reproducibles bit a bit.

La model card declara explícitamente que no hay SGD, que no es word2vec ni un embedding fundacional, y que no se ha medido ninguna puntuación de analogía ni de recuperación. El array `table` tiene forma `[64, 12]` en float64, acompañado de dos escalares `V` y `D` en int64. El SHA-256 reportado para `mini_embed.npz` es `ae31a3a7214d1f142d8ea3f4f86c35bdedd7c108bc5d04ea00c87e7b674e6e3b`, si bien la propia revisión de la card indica que no se volvió a calcular el hash ni se reprodujo el entrenamiento.

## Capacidades

- Generacion de texto: no. El artefacto no es un modelo generativo.
- Razonamiento, codigo, matematicas: no disponible; no son capacidades del artefacto.
- Vision y audio: no disponibles.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; no se declara lista de idiomas.
- Capacidad efectiva: producir vectores de dimension 12 a partir de tokens mediante hash y pooling por media, con normalizacion L2, de forma determinista dado un seed.
- Uso como fixture de pruebas: validar contratos de carga de arrays NumPy, esquemas de shapes y dtypes, y reproducibilidad de pipelines de software.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Pruebas de integracion de cargadores NumPy: el artefacto permite verificar que un cargador lee correctamente `table` (`[64, 12]`, float64), `V` y `D` (int64) con `numpy.load(..., allow_pickle=False)`, y que falla de forma controlada ante esquemas incorrectos.
- Validacion de contratos de inferencia en el paquete `szl_khipu`: el constructor `mini_embed.build(seed=20260721)` sirve para comprobar que la ruta de carga, pooling y normalizacion L2 produce vectores de forma `(12,)` reproducibles.
- Benchmarking de infraestructura de fixtures: al pesar 6 892 bytes y ejecutarse solo en CPU con NumPy, es util para medir tiempos de arranque y sobrecarga de importacion en pipelines de CI sin dependencias de GPU.
- Documentacion reproducible de esquemas de arrays: el par de escalares `V` y `D` junto a la tabla permite ilustrar convenciones de metadatos en repositorios de artefactos.
- Pruebas de regresion de determinismo: fijar el seed y comparar el SHA-256 del `.npz` generado contra el valor reportado (`ae31a3a7...`) para detectar cambios no intencionados en el codigo de construccion.
- Formacion interna sobre trazabilidad de artefactos: la card separa explicitamente que esta reportado, que es falso y que esta no disponible (etiquetas REPORTED, FALSE, UNAVAILABLE), lo que sirve como ejemplo de documentacion honesta de limitaciones.
- No es adecuado para busqueda semantica, RAG, recuperacion, clasificacion ni ninguna tarea de calidad de representacion: el propio autor indica que no hay puntuacion de recuperacion ni de analogia medida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no existe puntuacion de analogia, ni de recuperacion, ni reclamacion de varianza SVD (esta ultima pertenece a la tabla de 3290 × 128). Tampoco se reportan metricas de energia ni de CUDA: ambos campos figuran como UNAVAILABLE.

Los unicos datos numericos reportados son estructurales:

| Metrica | Valor |
|---|---|
| Dimension tabla V × d | 64 × 12 |
| Metodo | hash + tabla, normalizacion L2 |
| Fichero de pesos | `mini_embed.npz` (6 892 bytes reportados) |
| SHA-256 reportado | `ae31a3a7214d1f142d8ea3f4f86c35bdedd7c108bc5d04ea00c87e7b674e6e3b` |
| Seed del recibo | 20260721 |
| Estado de honestidad | REPORTED |
| Energia | UNAVAILABLE |
| CUDA | UNAVAILABLE (CPU NumPy) |

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB. El artefacto opera en CPU con NumPy; la tabla completa de 64 × 12 en float64 ocupa 6 144 bytes.
- GPU recomendadas: ninguna. La model card declara CUDA como UNAVAILABLE.
- Cabe en consumer GPU: no aplica; no requiere acelerador.
- Opciones de despliegue: NumPy en CPU. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles. No se han publicado mediciones. El coste dominante seria el calculo de SHA-256 por token, no la consulta a la tabla.
- Endpoint servido: la card aclara que este repositorio no establece ningun endpoint alojado, revision servida ni garantia de despliegue; la ruta `POST /api/infer` mencionada pertenece a una demo de contexto ilustrativo.

## Comparativa con modelos similares

| Modelo | Tipo | Dimension | Metodo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniEmbed-Nano (SZLHOLDINGS) | Fixture NumPy | 64 × 12 | Hash SHA-256 + tabla, L2 | Apache 2.0 | Hub, 0 descargas |
| MiniEmbed (SZLHOLDINGS/szl-kernels) | Tabla estadistica | 3290 × 128 | SVD (var 0.3146 reportada) | No disponible en la informacion | Hub, repositorio distinto |
| Embeddings neuronales tipo word2vec/GloVe | Modelo entrenado | Tipicamente 100-300 | SGD sobre corpus | Diversas | Ampliamente disponibles |
| Modelos de embeddings de frases (p. ej. familia sentence-transformers) | Transformer entrenado | 384-1024 | Contrastivo sobre pares | Diversas | Ampliamente disponibles |

El autor insiste en que MiniEmbed-Nano no debe mezclarse con el MiniEmbed de 3290 × 128. Frente a los embeddings neuronales, la diferencia es categorica: aqui no hay representacion semantica aprendida, solo indexacion por hash. Para cualquier tarea que requiera similitud semantica, los modelos neuronales son la unica opcion viable de la tabla anterior.

## Limitaciones y advertencias

- No es un modelo neuronal ni entrenado: la model card etiqueta como FALSE la afirmacion de que sea un embedding entrenado o de tipo word2vec.
- No es un modelo de lenguaje: no genera texto ni soporta conversacion, tool calling ni agentes.
- Sin metricas de calidad: no existen puntuaciones de analogia ni de recuperacion; cualquier uso en tareas semanticas seria una aplicacion no validada.
- Riesgo de confusion de artefactos: la similitud de nombre con el MiniEmbed de 3290 × 128 en `SZLHOLDINGS/szl-kernels` puede provocar mezclas erroneas.
- Sin cargador empaquetado: el repositorio no incluye `config.json` ni loader en el Hub; la implementacion vive en el paquete `szl_khipu`, lo que obliga a fijar versiones para evitar deriva.
- Integridad no verificada: el SHA-256 del `.npz` es reportado por el recibo, no recalculado en la revision de la card; un digest sin firma no autentica autoria ni medicion.
- Sin garantia de despliegue: no hay endpoint alojado, revision servida ni promesa de produccion.
- Energia y CUDA no disponibles: la card prohibe explicitamente fabricar cifras de consumo.
- Licencia Apache 2.0 permite uso comercial del artefacto, pero la ausencia de contrato de inferencia verificado limita su utilidad en produccion.
- Sesgos: no disponible; al no haber datos de entrenamiento no hay analisis de sesgos aplicable.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/MiniEmbed-Nano
- Fuente canonica del paquete: https://github.com/szl-holdings/szl-khipu
- Model card revisada en `szl-khipu`: https://github.com/szl-holdings/szl-khipu/blob/8d06c9333b636a86a27d88feb49097906833af30/hf/MiniEmbed-Nano/README.md
- Snapshot inmutable de la card: https://huggingface.co/SZLHOLDINGS/MiniEmbed-Nano/blob/01e82f36ff722528233f76daf899c18f8cb5aaa2/README.md
- Recibo de entrenamiento (ruta citada en la card): https://huggingface.co/SZLHOLDINGS/MiniEmbed-Nano/blob/01e82f36ff722528233f76daf899c18f8cb5aaa2/TRAINING_RECEIPT.json
- Modelo hermano `szl-khipu`: https://huggingface.co/SZLHOLDINGS/szl-khipu
- MiniEmbed de 3290 × 128 (artefacto distinto): https://huggingface.co/SZLHOLDINGS/szl-kernels
- Demo Command Lab: https://huggingface.co/spaces/SZLHOLDINGS/szl-command-lab
- ORCID del autor: https://orcid.org/0009-0001-0110-4173
