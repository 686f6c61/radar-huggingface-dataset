# superiilab/Sii-GPT-OSS-20B-Heretic-ARA-v3-MXFP4

## Resumen

Sii-GPT-OSS-20B-Heretic-ARA-v3-MXFP4 es un "Sii Capsule" publicado por superiilab: un contenedor firmado de 20,99 MB que permite restaurar de forma verificable el archivo GGUF `gpt-oss-20b-heretic-ara-v3.MXFP4_MOE.gguf` (12,11 GB), un modelo de 20.000 millones de parametros derivado de GPT-OSS 20B de OpenAI en su variante MXFP4 y ajustado por la comunidad (fine-tune "heretic ARA v3" publicado por mradermacher). No es un modelo nuevo, sino un mecanismo de distribucion diferencial: si ya se dispone del archivo base MXFP4 de ggml-org, solo hay que descargar la capsula, lo que supone una transferencia un 99,83 % menor que descargar el GGUF completo.

El problema que resuelve es el de distribuir variantes comunitarias de modelos grandes de forma reproducible y con verificacion criptografica: la capsula se aplica sobre un archivo base concreto (identificado por SHA-256) y produce byte a byte el GGUF publicado por mradermacher. El proyecto esta orientado a Apple Silicon (requiere Sii Unfold 0.5.2 o superior para MXFP4) y el modelo restaurado se ejecuta con llama.cpp.

Es relevante ahora porque las variantes derivadas de modelos abiertos de 20B en cuantizacion MXFP4 se han convertido en un formato habitual para inferencia local, y este lanzamiento ilustra una via para publicar derivados sin duplicar los 12 GB de pesos. Los datos de arquitectura, contexto, idiomas y benchmarks del modelo subyacente no se detallan en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base GPT-OSS 20B; formato GGUF con mezcla de expertos en MXFP4) |
| Parametros totales | no disponible (el nombre del modelo indica 20B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (variante MXFP4_MOE) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (`gpt-oss-20b-heretic-ara-v3.MXFP4_MOE.gguf`) y capsula propietaria `.siic` con recibo firmado `.siit` |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo subyacente. Por el nombre y los archivos asociados se sabe que se trata de una variante en GGUF de GPT-OSS 20B con cuantizacion MXFP4 y estructura de mezcla de expertos (el archivo restaurado se llama `MXFP4_MOE.gguf`). El modelo es un fine-tune comunitario ("heretic ARA v3") publicado por mradermacher sobre el base de ggml-org, y la model card advierte explicitamente de que este "community edition changes how the model responds to some requests" y que su comportamiento puede diferir del modelo de referencia; no se detalla que datos de entrenamiento ni que metodo de ajuste se emplearon.

El componente tecnico diferencial de este lanzamiento es el formato Sii Capsule: un archivo `.siic` de 20,99 MB acompanado de un recibo firmado `.siit` de 1.613 bytes. La restauracion se realiza con la herramienta Sii Unfold (0.5.2 o superior para MXFP4), que verifica la firma, localiza el archivo base `gpt-oss-20b-MXFP4.gguf` (SHA-256 `27cd6c43...35901`, 12.109.566.624 bytes), lo comprueba y genera `gpt-oss-20b-heretic-ara-v3.MXFP4_MOE.gguf` (12.109.567.296 bytes). El autor indica que comparo el resultado byte a byte con el archivo publicado por mradermacher y que tres respuestas de chat cortas coincidieron en Apple Silicon; estas comprobaciones cubren la restauracion y el chat de texto, no la precision en tareas.

## Capacidades

- Generacion de texto y conversacion en formato GGUF compatible con llama.cpp.
- Restauracion verificable mediante capsula firmada y comprobacion SHA-256.
- Ejecucion local en Apple Silicon (requiere Sii Unfold 0.5.2 o superior para MXFP4).
- Capacidades de razonamiento, codigo, matematicas, tool calling, agentes y multilingues: no disponibles en la informacion proporcionada.
- Capacidades de vision, audio o modo de pensamiento (etiquetas think): no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el modelo se restaura con Sii Unfold y se ejecuta con llama.cpp; la capsula reduce la descarga a 20,99 MB si ya se tiene el base MXFP4.
- Distribucion reproducible de fine-tunes comunitarios: un laboratorio o equipo puede publicar una variante sin duplicar 12 GB de pesos, fijando el archivo base exacto por SHA-256.
- Verificacion de integridad en pipelines de MLOps: los archivos `.siic` y `.siit` permiten comprobar firma y hash antes de desplegar un modelo en produccion.
- Reproduccion de experimentos: el mismo par base + capsula regenera byte a byte el GGUF publicado por mradermacher, facilitando comparativas entre ejecuciones.
- Evaluacion de modelos censurados o modificados: la variante "heretic" cambia el comportamiento en algunas peticiones, por lo que sirve para estudiar diferencias de respuesta frente al modelo de referencia antes de llevarlo a una aplicacion.
- Entornos con ancho de banda limitado: si el archivo base ya esta en cache local, la actualizacion del fine-tune cuesta solo 20,99 MB frente a los 12,11 GB del GGUF completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento publicado es el tiempo de restauracion: 18,816 segundos en un M1 Pro con el archivo base disponible, segun el registro de lanzamiento de Super ii.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; el GGUF restaurado ocupa 12,11 GB en disco y su ejecucion depende de la ventana de contexto y del backend.
- GPU recomendadas: no disponibles para este lanzamiento; el flujo documentado esta orientado a Apple Silicon (probado en M1 Pro).
- Espacio en disco: unos 24,24 GB para archivo base, capsula y archivo restaurado, mas espacio temporal.
- Compatibilidad con GPU de consumo (RTX 4090, etc.): no indicada en la informacion disponible.
- Opciones de despliegue: llama.cpp (build compatible con MXFP4); Sii Unfold 0.5.2 o superior para la restauracion. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato | Tamano de descarga | Licencia | Notas |
|---|---|---|---|---|
| Sii-GPT-OSS-20B-Heretic-ARA-v3-MXFP4 (esta ficha) | Capsula `.siic` + base GGUF | 20,99 MB (con base) / 12,13 GB (base + capsula) | apache-2.0 | Verificacion por firma y SHA-256; requiere Sii Unfold en macOS |
| mradermacher/gpt-oss-20b-heretic-ara-v3-GGUF | GGUF `MXFP4_MOE` | 12,11 GB | no disponible en la informacion | Archivo original que la capsula restaura |
| ggml-org/gpt-oss-20b-GGUF | GGUF `MXFP4` | 12,11 GB (12.109.566.624 bytes) | no disponible en la informacion | Archivo base sobre el que se aplica la capsula |

## Limitaciones y advertencias

- La model card advierte de que esta edicion comunitaria cambia como responde el modelo a algunas peticiones y que su comportamiento puede diferir del modelo de referencia; hay que revisar las respuestas antes de usarlo en una aplicacion.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Sesgos conocidos, idiomas soportados y limitaciones de contexto: no disponibles.
- La restauracion requiere la herramienta propietaria Sii Unfold y, en el flujo documentado, una cuenta en Super ii; el flujo principal esta pensado para macOS en Apple Silicon.
- Las comprobaciones publicadas (comparacion byte a byte y tres respuestas de chat coincidentes) cubren la restauracion y el chat de texto, no la precision en tareas.
- Licencia apache-2.0, permisiva para uso comercial; el autor no detalla condiciones adicionales del fine-tune de mradermacher ni del modelo base.
- El repositorio de Hugging Face tiene 0,0 GB porque no contiene los pesos, solo la capsula y el recibo; sin el archivo base no se puede restaurar el modelo.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/superiilab/Sii-GPT-OSS-20B-Heretic-ARA-v3-MXFP4
- Pagina del modelo en Super ii: https://superii.site/models/releases/sii/GPT-OSS-20B-Heretic-ARA-v3-MXFP4
- Registro de lanzamiento (catalog.json): https://superii.site/capsules/GPT-OSS-20B-MXFP4/catalog.json
- Instalador de Sii Unfold: https://superii.site/install-unfold.sh
- Modelo base ggml-org: https://huggingface.co/ggml-org/gpt-oss-20b-GGUF
- Archivo base MXFP4 (revision fijada): https://huggingface.co/ggml-org/gpt-oss-20b-GGUF/resolve/41e8a94d15d62070b36cf4553a0250717ecf46b8/gpt-oss-20b-MXFP4.gguf
- Fine-tune original de mradermacher: https://huggingface.co/mradermacher/gpt-oss-20b-heretic-ara-v3-GGUF
- GGUF original (revision fijada): https://huggingface.co/mradermacher/gpt-oss-20b-heretic-ara-v3-GGUF/resolve/8d6180dc546fe498ec76b0577550145991ed597b/gpt-oss-20b-heretic-ara-v3.MXFP4_MOE.gguf
- Capsula: https://huggingface.co/superiilab/Sii-GPT-OSS-20B-Heretic-ARA-v3-MXFP4/resolve/main/GPT-OSS-20B-Heretic-ARA-v3-MXFP4.siic?download=true
- llama.cpp: https://github.com/ggml-org/llama.cpp
