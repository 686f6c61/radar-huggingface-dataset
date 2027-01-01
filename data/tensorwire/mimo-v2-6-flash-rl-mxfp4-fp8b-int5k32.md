# tensorwire/MiMo-V2.6-Flash-RL-mxfp4-fp8b-int5k32

## Resumen

MiMo-V2.6-Flash-RL-mxfp4-fp8b-int5k32 es una version cuantizada del modelo multimodal XiaomiMiMo/MiMo-V2.6-Flash-RL, publicada por el usuario tensorwire en Hugging Face. El modelo original lo desarrolla Xiaomi MiMo y es un modelo de tipo image-text-to-text, es decir, recibe texto e imagenes y genera texto conversacional. Esta variante aplica una cuantizacion hibrida que combina MXFP4, FP8, int5k32 (5,5 bits por peso) e int8b64, conservando sin recuantizar los experts MXFP4 y las matrices FP8 del autor original.

La relevancia de esta version radica en que reduce el peso del modelo a unos 175,83 GB manteniendo el formato original en los componentes mas sensibles (expertos y matrices de atencion), lo que permite ejecutar un modelo de gran tamano en hardware con menos memoria. No obstante, el modelo solo es cargable con el motor propietario Tensorwire: los archivos `.safetensors` son legibles por cualquier lector de safetensors, pero ni transformers ni vLLM pueden cargarlo como modelo, y ninguna version publicada de Tensorwire lo descarga todavia.

El repositorio tiene 172,9 GB, incluye 48 capas en archivos individuales, la torre de vision, la ruta de audio, un draft head MTP para decodificacion especulativa y el tokenizador de audio. La licencia es MIT, igual que el modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (imagen, texto y audio) con 48 capas, experts en formato MXFP4 y draft head MTP (Multi-Token Prediction) para decodificacion especulativa |
| Parametros totales | no disponible (el recuento de parametros del repositorio no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (4 bits E2M1 con escala por grupo de 32, en los experts), FP8 E4M3 con escala FP32 por bloque de 128x128, int5k32 (5,5 bits por peso en las matrices de salida de atencion, router y output head), int8b64 (8 bits con escala FP16 por bloque de 64 en el tokenizador de audio); matrices de vision y audio en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors en layout propio de Tensorwire (no compatible con llama.cpp, transformers ni vLLM); incluye `chain-freeze.json`, `model.safetensors.index.json` y `MANIFEST.md5` |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de 48 capas con atencion y componentes de tipo Mixture-of-Experts en formato MXFP4. Incorpora ademas una torre de vision (picture tower) y una ruta de audio con su propio tokenizador, lo que habilita entrada de imagen, texto y audio. El repositorio incluye tambien un draft head MTP que el motor usa para proponer tokens y acelerar la generacion mediante decodificacion especulativa. El autor menciona que en el modelo original existe un segundo drafter (DFlash) que esta version ha omitido.

La cuantizacion realizada por Tensorwire conserva las codificaciones y escalas originales de los experts MXFP4 y de las matrices FP8 (query, key y value y la parte feed-forward de la primera capa). Las capas lineales en BF16, el router y el output head se cuantizan a int5k32, y las capas lineales del tokenizador de audio a int8b64. El autor fusiono los experts de cada capa por matriz, dividio `qkv_proj` en `q_proj`, `k_proj` y `v_proj`, anadio 64 filas de ceros a `v_proj` por cabeza de atencion y 64 columnas de ceros a `o_proj`, y multiplico `o_proj` por el `attention_value_scale` original (0,707) de forma offline. No hay informacion disponibile sobre datos de entrenamiento, numero de tokens ni procesos de RLHF o DPO del modelo original.

El autor indica que el 16 de noviembre de 2026 estas pesas se ejecutaron en un solo equipo, respondiendo a prompts de texto, describiendo un diagrama y transcribiendo las palabras de un clip de audio corto.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Comprension de imagenes (entrada image-text-to-text).
- Procesamiento de audio mediante el tokenizador incluido.
- Capacidades de razonamiento y conversacion, inferidas de la nomenclatura "Flash-RL" del modelo base.
- Decodificacion especulativa mediante el draft head MTP propio del repositorio.
- No hay informacion disponible sobre soporte de tool calling, function calling, agentes o modo de razonamiento explicito.

## Casos de uso

- Descripcion y analisis de imagenes en aplicaciones de documentacion tecnica: el modelo acepta entrada de imagen y texto, por lo que puede procesar diagramas (el autor lo probo con uno) y generar descripciones textuales.
- Transcripcion y analisis de audio corto: la ruta de audio con su tokenizador permite convertir clips de sonido en texto (validado con un clip de prueba por el autor).
- Asistentes conversacionales multimodales que combinen texto e imagen en la misma sesion: el pipeline image-text-to-text y el chat template incluido permiten gestionar dialogos con imagenes adjuntas.
- Aceleracion de inferencia en entornos de investigacion: el draft head MTP integrado permite probar decodificacion especulativa sobre un modelo de gran tamano.
- Evaluacion comparativa de esquemas de cuantizacion: el repositorio expone en `chain-freeze.json` el formato, origen y forma de cada tensor, lo que facilita estudios sobre el impacto de MXFP4, FP8 e int5k32 en la calidad de salida.
- Auditoria de integridad de artefactos: el `MANIFEST.md5` permite verificar la integridad de los 172,9 GB de pesos en pipelines de distribucion interna.
- Experimentacion con vision y audio integrados en un mismo modelo para prototipos de investigacion sobre modelos multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor advierte explicitamente de que las puntuaciones de la model card original corresponden a las pesas originales y al software del autor, no a esta version cuantizada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. El repositorio ocupa 172,9 GB (suma de pesos mas ficheros auxiliares). No debe inferirse el tamano de pesos ni la VRAM a partir del recuento de parametros, que no esta verificado.
- La vista previa de ejecucion publicada por el autor se realizo en "un solo equipo", sin especificar GPU ni VRAM.
- GPUs recomendadas: no disponible.
- No consta que quepa en GPUs de consumo; no hay datos para confirmarlo.
- Opciones de despliegue: exclusivamente el motor Tensorwire, que aun no tiene ninguna version publicada que descargue este conjunto. No es compatible con llama.cpp, transformers ni vLLM; para esos programas debe usarse el repositorio original XiaomiMiMo/MiMo-V2.6-Flash-RL.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modo de carga | Licencia | Notas |
|---|---|---|---|---|---|
| MiMo-V2.6-Flash-RL-mxfp4-fp8b-int5k32 (este) | no disponible | no disponible | Solo motor Tensorwire (sin version publicada que lo descargue) | MIT | Cuantizacion hibrida MXFP4/FP8/int5k32, 172,9 GB de repositorio |
| XiaomiMiMo/MiMo-V2.6-Flash-RL (original) | no disponible | no disponible | transformers, vLLM | MIT (con seccion "Use Restrictions" en la card) | Modelo base del que deriva este repositorio; incluye segundo drafter DFlash |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los pesos int5 e int8 se aproximan a los originales pero no son iguales: las respuestas pueden diferir de las del modelo base.
- No es compatible con llama.cpp, transformers ni vLLM; solo funciona con el motor Tensorwire, y no hay ninguna version publicada que descargue el conjunto.
- El fichero `preprocessor_config.json` del autor original no esta incluido; el motor Tensorwire aplica su propia configuracion de imagen.
- Los benchmarks de la model card original no se aplican a esta version.
- Las limitaciones, riesgos y recomendaciones de uso del modelo original siguen siendo aplicables.
- La model card original incluye una seccion "Use Restrictions" que el autor de la cuantizacion describe como recordatorio sin condiciones adicionales de licencia, pero conviene leerla antes de uso comercial.
- La licencia MIT del repositorio no incluye fichero LICENSE con titular de copyright y no ha sido revisada por Xiaomi MiMo.
- Sesgos conocidos, riesgo de alucinacion, cobertura de idiomas y limitaciones de contexto no estan documentados en la informacion disponible.
- pgp de cuantizacion: respecto a las modificaciones, `q_proj`, `k_proj` y `v_proj` se separaron de `qkv_proj` con 64 filas/columnas de ceros anadidas, y `o_proj` se escalo por 0,707; esto altera la disposicion de las matrices respecto al original.
- Las modificaciones realizadas en `v_proj` (64 filas de ceros por cabeza) y `o_proj` (64 columnas de ceros) anaden tensores nulos que hay que tener presentes al auditar los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/tensorwire/MiMo-V2.6-Flash-RL-mxfp4-fp8b-int5k32
- Modelo base: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Flash-RL
- Licencia del modelo base: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Flash-RL/blob/9ab15d2b55a7c40b0886b26ca22ef3b52f1d9f92/README.md
