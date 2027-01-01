# ProtonKicker/glm-ocr-1blk-tq1

## Resumen

ProtonKicker/glm-ocr-1blk-tq1 es un repositorio de cuantizaciones GGUF de `zai-org/GLM-OCR`, un modelo multimodal de tipo image-text-to-text orientado a reconocimiento optico de caracteres (OCR) y extraccion estructurada de documentos. Lo publica el usuario ProtonKicker como builds listos para `llama.cpp`, junto con los artefactos de benchmark de un barrido de compresion. El modelo base, GLM-OCR, esta desarrollado por zai-org (Z.ai / Zhipu).

El repositorio expone un decodificador con 673.285.632 parametros (aproximadamente 0,67 G) y un proyector visual (`mmproj`) separado; el repo ocupa 6,7 GB en total porque incluye todas las variantes del barrido de compresion, no una sola. La relevancia practica esta en que permite ejecutar OCR de documentos reales en hardware modesto: las combinaciones recomendadas rondan los 640-728 MiB de peso en disco, con una variante q8 de referencia de unos 1,15 GiB. Es relevante ahora porque demuestra que un modelo OCR con capacidades conversacionales puede correr en CPU o en GPU de consumo con cuantizaciones agresivas, algo interesante para pipelines de digitalizacion en local.

El identificador `1blk` del repositorio corresponde a una variante experimental de un unico bloque orientada a explorar el limite de compresion; segun la propia model card, las variantes por debajo de unos 2,3 bpw colapsan en calidad y se publican solo por reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador GLM-4 + proyector visual `mmproj`); familia detectada por `glm4.block_count` en la configuracion de llama.cpp |
| Parametros totales | 673.285.632 (decodificador, segun metadatos del Hub); el proyector visual va en un archivo aparte |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | no disponible; la model card usa `--image-max-tokens 4096`, que limita tokens de imagen, no la ventana de texto |
| Tipos de cuantizacion | Q4_K_M, Q3_K_S, Q2_K, IQ3_XXS, IQ2_XS, IQ2_XS_LMHEAD8, IQ1_S, IQ2_XXS, q8_0 detallado; proyector visual en q5_k_m y q8_0; variante experimental `1blk` |
| Idiomas soportados | no disponible en los metadatos del Hub |
| Licencia | Apache-2.0 (heredada del modelo base `zai-org/GLM-OCR`) |
| Formato de pesos | GGUF para llama.cpp |

## Arquitectura y entrenamiento

El modelo base `zai-org/GLM-OCR` sigue una arquitectura multimodal de dos componentes: un codificador/proyector visual (`mmproj`) que convierte imagenes en tokens y un decodificador de lenguaje de la familia GLM-4. La configuracion usada por el autor en llama.cpp sobreescribe `glm4.block_count=16` y `glm4.nextn_predict_layers=0`, es decir, se ejecuta con 16 bloques y sin capas de prediccion anticipada (MTP), lo que simplifica la inferencia y elimina la decodificacion especulativa nativa.

Los pesos del repositorio son cuantizaciones del modelo base; no hay informacion en la documentacion disponible sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni si se aplicaron fases de RLHF o DPO en el modelo original. La contribucion tecnica de este repositorio es el barrido de cuantizacion: comparacion sistematica de cuantizaciones del decodificador (de q8 a IQ1_S) con el proyector visual, midiendo el impacto en OCRBench y en extraccion estructurada. Las conclusiones del autor son que la cuantizacion del componente de vision es practicamente gratuita (q5_k_m es el mejor compromiso), que Q4_K_M es la opcion segura por defecto, que Q3_K_S es el decodificador mas pequeno que sigue siendo ampliamente util y que la calidad se derrumba por debajo de unos 2,3 bits por peso (IQ1_S e IQ2_XXS se marcan explicitamente como no usar).

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre imagenes de documentos, incluida la variante de documento real.
- Extraccion estructurada de informacion (campos, tablas, formularios) a partir de imagenes.
- Generacion de texto conversacional multi-turno en modo image-text-to-text; el tag `conversational` esta presente en los metadatos.
- Entrada multimodal: imagenes y texto combinados en un unico prompt.
- Compatible con la API de servidor de `llama.cpp` (`llama-server`) y con endpoints compatibles.
- Soporte de cuantizacion selectiva del proyector visual y del decodificador de forma independiente.
- No se documenta tool calling ni function calling en la informacion disponible.
- No se documenta modo de razonamiento (thinking) ni capacidades de audio.
- Capacidades multilingues: no disponibles en los metadatos del Hub.

## Casos de uso

- Digitalizacion masiva de facturas y recibos en local: con Q4_K_M (~728 MiB) y `mmproj` q5_k_m se puede montar un servicio `llama-server` que procese imagenes de facturas y devuelva JSON con importes, fechas y emisores, sin enviar documentos a la nube.
- Extraccion de tablas de informes escaneados: el modelo image-text-to-text puede recibir la imagen de una pagina y generar una representacion textual estructurada, util en procesos de auditoria o contabilidad.
- Pipeline de OCR en entornos sin GPU: las variantes Q3_K_S y Q4_K_M caben en memoria RAM de un portatil y permiten ejecutar la inferencia en CPU, algo ventajoso para desplegar en oficinas o entornos de borde.
- Procesamiento de documentos en un servidor modesto compartido: con ~728 MiB de pesos y `-fa 1` (flash attention) se puede atender un flujo de digitalizacion con concurrencia moderada en una sola GPU de consumo.
- Validacion de calidad de OCR en investigacion: el repositorio incluye los artefactos del barrido de compresion y permite reproducir la comparativa entre cuantizaciones para decidir por que factor de compresion apostar.
- Prototipado rapido de aplicaciones multmodales con llama.cpp: el modelo cabe en un contenedor ligero y sirve de forma compatible con endpoints para probar demos de lectura de imagenes.
- Integracion en herramientas de escritorio tipo asistente documental: al ser GGUF y Apache-2.0, se puede empaquetar en aplicaciones locales sin restricciones de licencia adicionales.

## Benchmarks y rendimiento

La model card menciona que el barrido de compresion se evaluo sobre OCRBench y tareas de extraccion estructurada, y enlaza dos graficos (`benchmark_comparison.svg` y `compression_sweep.svg`), pero no se publican en los metadatos disponibles las cifras numericas concretas.

| Modelo / variante | OCRBench | Extraccion estructurada | Notas |
|---|---|---|---|
| GLM-OCR q8 (referencia) | no disponible | no disponible | Baseline casi sin perdida |
| GLM-OCR Q4_K_M | no disponible | no disponible | Recomendado por equilibrio |
| GLM-OCR Q3_K_S | no disponible | no disponible | Frontera de compresion viable |
| GLM-OCR IQ1_S / IQ2_XXS | no disponible | no disponible | Colapsan; no usar |

No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: las combinaciones recomendadas ocupan entre ~640 MiB y ~1,15 GiB de pesos en disco; en inferencia hay que sumar la cache KV y las activaciones. Con `--image-max-tokens 4096` y contexto de texto moderado, una estimacion razonable es de 2 a 4 GB de VRAM o RAM total, aunque no hay medicion publicada.
- GPU recomendadas: al ser un modelo pequeno con `-ngl 99`, funciona en practicamente cualquier GPU con al menos 4-6 GB; cabe sobradamente en RTX 3060, RTX 4070, RTX 4090, A10, L4 o incluso en las iGPU modernas con suficiente memoria compartida.
- GPU de consumo: si cabe; es una de las categorias donde mejor encaja, incluidas tarjetas de 8 GB o menos y portatiles.
- Despliegue: `llama.cpp` (`llama-server`, `llama-cli`), y por formato GGUF tambien es compatible con envoltorios que consuman GGUF como Ollama o LM Studio, aunque el autor no los documenta. La model card proporciona un comando de arranque con `--override-kv` para forzar `glm4.block_count=16` y `glm4.nextn_predict_layers=0`.
- Latencia y throughput: no disponibles en la informacion proporcionada. El uso de flash attention (`-fa 1`) y el limite de 4096 tokens de imagen son los unicos parametros de rendimiento documentados.

## Comparativa con modelos similares

| Aspecto | GLM-OCR (GGUF) | no disponible | no disponible |
|---|---|---|---|
| Tarea | image-text-to-text / OCR | no disponible | no disponible |
| Parametros del decodificador | 673 M | no disponible | no disponible |
| Licencia | Apache-2.0 | no disponible | no disponible |
| Formato | GGUF | no disponible | no disponible |
| Consumo en disco | 640 MiB - 1,15 GiB | no disponible | no disponible |

No se identifican en la informacion disponible modelos comparables de la misma categoria y tamano; la referencia natural es el propio modelo original en safetensors (`zai-org/GLM-OCR`), que seria la alternativa sin cuantizar.

## Limitaciones y advertencias

- Riesgo de alucinacion: como cualquier modelo OCR generativo, puede inventar caracteres o campos en documentos borrosos o mal iluminados; conviene validar el texto extraido cuando se use para datos financieros o legales.
- Cuantizaciones de baja precision: por debajo de ~2,3 bpw (IQ1_S, IQ2_XXS, IQ2_XS) la calidad colapsa segun el autor; estas variantes se publican solo para reproducibilidad y no deben usarse en produccion.
- El tag `1blk` del repositorio indica una variante experimental de un unico bloque; no es la opcion recomendada para uso real.
- Contexto: no se especifica la ventana de contexto de texto; el limite `--image-max-tokens 4096` restringe la resolucion efectiva de la imagen procesada, lo que puede afectar a documentos con texto muy pequeno.
- Idiomas: no disponibles en los metadatos; no se garantiza rendimiento en espanol ni en alfabetos no latinos.
- Sesgos: no hay informacion sobre sesgos conocidos del modelo base en la documentacion disponible.
- Licencia: Apache-2.0 permite uso comercial, pero el autor indica que la licencia sigue la del modelo base; conviene revisar la model card de `zai-org/GLM-OCR` para condiciones adicionales.
- Requiere `llama.cpp` reciente: el comando de la model card usa `--override-kv` para forzar la configuracion de bloques, por lo que versiones antiguas de `llama.cpp` pueden no cargar correctamente los pesos.
- Riesgo de confusion entre archivos: el repo contiene muchas variantes del barrido, no solo una; hay que descargar el par decodificador + `mmproj` concreto que se quiera usar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ProtonKicker/glm-ocr-1blk-tq1
- Modelo base: https://huggingface.co/zai-org/GLM-OCR
- Repositorio espejo de cuantizaciones en Hugging Face: https://huggingface.co/ProtonKicker/glm-ocr-gguf-quantizations
- Repositorio GitHub del barrido: https://github.com/ProtonKicker/glm-ocr-gguf-quantizations
- Ruta de artefactos de benchmark: `benchmark_comparison.svg` y `compression_sweep.svg` en el repositorio
