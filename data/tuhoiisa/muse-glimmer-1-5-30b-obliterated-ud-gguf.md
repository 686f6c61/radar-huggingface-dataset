# tuhoiisa/Muse-Glimmer-1.5-30B-OBLITERATED-UD-GGUF

## Resumen

Muse-Glimmer-1.5-30B-OBLITERATED-UD-GGUF es una familia de cuantizaciones GGUF en precision mixta (perfiles Unsloth Dynamic v3.5 con calibracion imatrix) del modelo OBLITERATUS/Muse-Glimmer-1.5-30B-OBLITERATED, una variante "abliterated" (sin las capas de rechazo habituales) del modelo multimodal meta-models/Muse-Glimmer-1.5-30B. Lo publica el usuario tuhoiisa en Hugging Face y esta pensado para su uso en llama.cpp, LM Studio, Ollama y otros runtimes compatibles con GGUF, tanto en modo solo texto como con el proyector de vision opcional (mmproj BF16 de 3.59 GiB).

El modelo tiene 27.854.794.240 parametros (unos 27,9 mil millones) y una ventana de contexto que el autor ejemplifica con `--ctx-size 32768`, es decir, 32.768 tokens. La relevancia practica de esta publicacion es que pone un modelo de vision-lenguaje de casi 28.000 millones de parametros al alcance de tarjetas de consumo: el perfil UD-Q4_K_XL ocupa 14,61 GiB (15,7 GB) y el UD-IQ2_XXS solo 10,00 GiB (10,7 GB), cinco perfiles de cuantizacion que cubren desde 12-16 GB de VRAM hasta 26,2 GB.

Se distribuye bajo licencia Apache 2.0, con `LICENSE` y `USAGE_POLICY.md` del modelo original incluidos literalmente en el repositorio. El repositorio completo ocupa 105,5 GB y el modelo lleva 83 descargas y 2 likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base multimodal de tipo vision-lenguaje; la model card no detalla el bloque de atencion ni el tipo de transformer) |
| Parametros totales | 27.854.794.240 (metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (valor de ejemplo en la guia de uso con `--ctx-size 32768`) |
| Tipos de cuantizacion | GGUF dynamic mixed precision Unsloth Dynamic v3.5 con imatrix: UD-IQ2_XXS, UD-IQ3_XXS, UD-Q3_K_XL, UD-Q4_K_XL, UD-Q5_K_XL, UD-Q6_K_XL; proyector de vision en BF16 |
| Idiomas soportados | Ingles y multilingue (etiquetas del Hub `en`, `multilingual`) |
| Licencia | Apache 2.0 (`LICENSE` y `USAGE_POLICY.md` del upstream incluidos) |
| Formato de pesos | GGUF (llama.cpp); `mmproj` GGUF BF16 para la parte de vision |
| Pipeline | image-text-to-text (multimodal, vision) |
| Libreria | gguf |
| Tamano del repositorio | 105,5 GB |

Tabla de ficheros disponibles:

| Fichero | Tamano | Notas |
|---|---|---|
| `Muse-Glimmer-1.5-30B-OBLITERATED-UD-IQ2_XXS.gguf` | 10,00 GiB (10,7 GB) | 2 bits dinamico ultracompacto, cabe en 12-16 GB de VRAM |
| `Muse-Glimmer-1.5-30B-OBLITERATED-UD-IQ3_XXS.gguf` | 12,22 GiB (13,1 GB) | 3 bits dinamico compacto, cabe en 16 GB de VRAM |
| `Muse-Glimmer-1.5-30B-OBLITERATED-UD-Q3_K_XL.gguf` | 13,15 GiB (14,1 GB) | K-quant de 3 bits dinamico equilibrado |
| `Muse-Glimmer-1.5-30B-OBLITERATED-UD-Q4_K_XL.gguf` | 14,61 GiB (15,7 GB) | 4 bits recomendado para uso diario |
| `Muse-Glimmer-1.5-30B-OBLITERATED-UD-Q5_K_XL.gguf` | 20,28 GiB (21,8 GB) | 5 bits de alta precision dinamico |
| `Muse-Glimmer-1.5-30B-OBLITERATED-UD-Q6_K_XL.gguf` | 24,44 GiB (26,2 GB) | Cuantizacion dinamica de mayor calidad |
| `mmproj-Muse-Glimmer-1.5-30B-OBLITERATED-BF16.gguf` | 3,59 GiB (3,9 GB) | Proyector de vision multimodal opcional |

## Arquitectura y entrenamiento

La model card de esta publicacion no documenta la arquitectura interna del modelo base: no indica numero de capas, dimension de atencion, mecanismo de atencion (MHA/GQA/MLA) ni policos de positional encoding. Tampoco hay informacion sobre el entrenamiento: no consta el numero de tokens, la composicion del dataset ni si se aplico RLHF, DPO o alguna fase de alineamiento posterior. El unico detalle tecnico deducible del pipeline (`image-text-to-text`) y de la existencia de un fichero `mmproj` es que se trata de un modelo multimodal con un proyector de vision separado que se carga en llama.cpp mediante `--mmproj`.

Lo que si documenta esta publicacion es el proceso de cuantizacion: los perfiles Unsloth Dynamic v3.5 (`UD-*`), que asignan precision distinta por capa segun su sensibilidad, calibrados con matrices de importancia (imatrix). El sufijo OBLITERATED indica que el modelo deriva de una version abliterated, es decir, con las direcciones de rechazo eliminadas del modelo de base, lo que explicaria la ausencia habitual de negativas del modelo a peticiones. El autor indica que los ficheros `LICENSE` y `USAGE_POLICY.md` del modelo de origen se incluyen literalmente.

El autor facilita un comando de `llama-server` funcional con dos pasos: descarga con `hf download` de los dos ficheros necesarios (pesos y, opcionalmente, `mmproj`) y arranque con `--jinja --ctx-size 32768`. El flag `--jinja` indica que la plantilla de chat se procesa con el motor de templates Jinja de llama.cpp.

## Capacidades

- Generacion de texto conversacional y razonamiento en un modelo de ~27,9B de parametros, con ventana de 32.768 tokens.
- Procesamiento de imagen junto a texto (pipeline `image-text-to-text`), activable o desactivable cargando o no el fichero `mmproj` BF16.
- Dialogo multiturno: la etiqueta `conversational` del Hub confirma el uso como modelo de chat.
- Multilingue anunciado (etiquetas `en` y `multilingual`), si bien la model card detalla solo el ingles.
- Integracion con runtimes: llama.cpp, LM Studio, Ollama y otros motores GGUF; el Hub marca `endpoints_compatible`.
- Uso sin filtros de rechazo al derivar de una variante abliterated: el autor la etiqueta como `uncensored`.
- Tool calling, function calling y comportamiento de agente: no documentados en la informacion disponible.

## Casos de uso

- Servidor local multimodal con llama.cpp: el modelo se carga con `llama-server` y `--mmproj` para atender peticiones de imagen y texto en red local, con 32.768 tokens de contexto y un coste de memoria de 15,7 GB en Q4_K_XL.
- Analisis de capturas de interfaz de usuario y errores de software: al aceptar imagen y texto y disponer de contexto largo, se le puede pasar una captura de pantalla, el registro de error y el fragmento de codigo relevantes en una sola consulta.
- Prototipos de asistencia en escritorio con LM Studio: el perfil UD-Q4_K_XL de 14,61 GiB cabe en una GPU de 16 GB, lo que permite ejecutar el modelo desde un cliente grafico con carga de imagenes.
- Extraccion de informacion de documentos escaneados o fotos de formularios: entrada imagen mas instrucciones de texto para devolver texto estructurado, ejecutable sin conexion y sin enviar datos a terceros.
- Evaluacion de investigacion sobre modelos abliterated: comparar el comportamiento del modelo con y sin las capas de rechazo frente a la version de base en tareas de clasificacion o generacion, usando los cinco perfiles de cuantizacion para estudiar el efecto de la precision en la salida.
- Despliegue en entornos air-gapped: al ser ficheros GGUF autocontenidos y Apache 2.0, se puede copiar el repositorio a una maquina aislada y operar sin dependencias de API externas; la variante "uncensored" tambien ayuda en casos donde el modelo de base rechaza peticiones legitimas por falsos positivos.
- Ajuste de intervalo calidad-memoria en hardware limitado: reducir a UD-IQ2_XXS (10,00 GiB) para caber en una GPU de 12 GB y usar el proyector BF16 (3,59 GiB) si la VRAM lo permite, o prescindir de la vision si hay que priorizar el texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para los pesos (sin contar el proyector de vision ni las caches de contexto):
  - UD-IQ2_XXS: 10,00 GiB (10,7 GB); el autor indica que cabe en GPUs de 12-16 GB.
  - UD-IQ3_XXS: 12,22 GiB (13,1 GB); cabe en 16 GB de VRAM.
  - UD-Q3_K_XL: 13,15 GiB (14,1 GB).
  - UD-Q4_K_XL: 14,61 GiB (15,7 GB), recomendado para uso diario.
  - UD-Q5_K_XL: 20,28 GiB (21,8 GB).
  - UD-Q6_K_XL: 24,44 GiB (26,2 GB).
  - Proyector de vision BF16: 3,59 GiB (3,9 GB) adicional al fichero de pesos.
- Para contexto de 32.768 tokens hay que sumar la cache KV, cuyo tamano no se detalla en la informacion disponible; en un 30B es un componente significativo y condiciona la eleccion de 24 GB o mas.
- GPU recomendadas: no disponibles como lista del autor. Por tamano de memoria, los perfiles 2 y 3 bits caben en tarjetas de 12-16 GB; el perfil Q4_K_XL en tarjetas de 16 GB; los perfiles Q5 y Q6 en tarjetas de 24-32 GB o en configuraciones multi-GPU.
- Opciones de despliegue rotuladas por el autor: llama.cpp (`llama-server` con `--jinja --ctx-size 32768`, descarga con `hf download`), LM Studio, Ollama y otros runtimes GGUF; el Hub marca compatibilidad con endpoints.
- Latencia y throughput estimados: no disponibles. No se publican cifras de tokens por segundo ni de tiempos de prefill.
- Aunque el modelo sea multimodal, la vision es opcional: si se omite `--mmproj`, funciona en modo solo texto, lo que reduce la memoria necesaria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo: Muse-Glimmer-1.5-30B-OBLITERATED-UD-GGUF | 27,85B | 32.768 tokens (ejemplo) | GGUF (perfiles UD 2-6 bits + mmproj BF16) | Apache 2.0 | Hugging Face, 83 descargas, 2 likes |
| OBLITERATUS/Muse-Glimmer-1.5-30B-OBLITERATED | 30B nominales (valor exacto no disponible) | No disponible | Pesos del modelo original | Apache 2.0 segun el Hub de la cuantizacion | Hugging Face (modelo origen) |
| meta-models/Muse-Glimmer-1.5-30B | 30B nominales (valor exacto no disponible) | No disponible | No disponible | No disponible | Hugging Face (modelo base) |
| Otros modelos GGUF de ~20-32B | No disponible | No disponible | GGUF | No disponible | No disponible |

La comparativa con alternativas de la misma categoria (otros GGUF multimodales de ~20-32B como los de familias tipo Llama, Qwen o Gemma) no puede construirse con datos de la informacion proporcionada: no hay parametros, contexto ni licencia de esas familias en este material.

## Limitaciones y advertencias

- Riesgo de alucinacion: como en cualquier modelo de lenguaje de este tamano no hay evaluacion publicada en esta ficha; los perfiles de 2 y 3 bits (UD-IQ2_XXS, UD-IQ3_XXS) degradan notablemente la calidad frente a Q4/Q5/Q6, y no se dispone de mediciones que cuantifiquen esa perdida.
- Origen abliterated: al derivar de una variante sin capas de rechazo, el modelo no aplica negativas sobre contenido sensible. Debe desplegarse con filtros y politicas de uso propios, sobre todo en aplicaciones expuestas a usuarios finales.
- Licencia: el modelo se publica como Apache 2.0, pero se incluyen `LICENSE` y `USAGE_POLICY.md` del modelo origen literalmente. Hay que leer ese `USAGE_POLICY.md` antes de uso comercial: la existencia de una politica de uso adicional puede imponer restricciones que la etiqueta Apache 2.0 no revela.
- Idiomas: la informacion solo confirma ingles y una etiqueta generica `multilingual` sin lista de idiomas ni evaluaciones; no hay datos de rendimiento en castellano.
- Contexto: 32.768 tokens es el valor de ejemplo de la guia; no se indica si es la longitud maxima soportada ni como se comporta el modelo donde no hay referencia.
- Multimodalidad: la calidad de la parte de vision no esta documentada; el proyector se distribuye en BF16 (3,59 GiB) y anade memoria y latencia.
- Repositorio: ocupa 105,5 GB por los siete ficheros; la descarga completa no es necesaria en produccion, pero requiere elegir el perfil segun la VRAM disponible.
- Popularidad baja: 83 descargas y 2 likes en el momento de la ficha. Es un artefacto de cuantizacion comunitario, no una publicacion oficial del autor del modelo base.
- No hay benchmarks ni datos de latencia publicados, por lo que no se puede verificar el rendimiento frente a alternativas antes de desplegar.

## Enlaces

- Repositorio de la cuantizacion: https://huggingface.co/tuhoiisa/Muse-Glimmer-1.5-30B-OBLITERATED-UD-GGUF
- Modelo origen (OBLITERATUS, abliterated): https://huggingface.co/OBLITERATUS/Muse-Glimmer-1.5-30B-OBLITERATED
- Modelo base (meta-models): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Perfiles de cuantizacion dinamica (Unsloth): https://huggingface.co/unsloth
- Apoyo al autor de la cuantizacion: https://buymeacoffee.com/tuhoiisa
