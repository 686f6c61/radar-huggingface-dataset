# ProtonKicker/glm-ocr-gguf-quantizations

## Resumen

`ProtonKicker/glm-ocr-gguf-quantizations` es un repositorio de conversiones GGUF cuantizadas de GLM-OCR, un modelo multimodal de tipo image-text-to-text desarrollado originalmente por Z.ai (zai-org) y pensado para tareas de reconocimiento optico de caracteres y extraccion estructurada de documentos. El repositorio lo mantiene ProtonKicker y publica builds listos para usar con `llama.cpp`, junto con los artefactos de benchmark del barrido de compresion que justifica cada cuantizacion.

El modelo base tiene 673.285.632 parametros segun los metadatos del Hub y un tamano total de repositorio de 6,7 GB, lo que incluye todas las variantes de cuantizacion. La relevancia practica del proyecto es que permite ejecutar un modelo OCR multimodal en hardware modesto: las combinaciones recomendadas ocupan entre 640 MiB y 728 MiB, con una build de referencia q8 de unos 1,15 GiB.

El repositorio no introduce cambios de arquitectura respecto al modelo original: su valor esta en la seleccion empirica de que cuantizaciones merecen la pena (Q4_K_M como opcion por defecto, Q3_K_S como frontera de compresion) y en documentar explicitamente que builds colapsan y no deben usarse. La licencia es Apache-2.0, heredada del modelo upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en detalle (se deduce un bloque decodificador tipo GLM-4 con proyector de vision `mmproj`; los scripts de `llama-server` sobreescriben `glm4.block_count=int:16` y `glm4.nextn_predict_layers=int:0`) |
| Parametros totales | 673.285.632 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de uso fija `--image-max-tokens 4096`) |
| Tipos de cuantizacion | Decodificador: Q8_0 (q8full), Q4_K_M, Q3_K_S, Q2_K, IQ3_XXS, IQ2_XS, IQ2_XS_LMHEAD8, IQ1_S, IQ2_XXS; vision (`mmproj`): q5_k_m y q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (para `llama.cpp`) |

## Arquitectura y entrenamiento

El repositorio distribuye el modelo como un decodificador multimodal acompanado de un fichero `mmproj` para el codificador de vision. El modelo base `zai-org/GLM-OCR` se describe con pipeline `image-text-to-text`, y la denominacion de las claves en los comandos de ejemplo (`glm4.block_count`, `glm4.nextn_predict_layers`) apunta a una implementacion de familia GLM-4. Las builds recomendadas se denominan `nomtp`, lo que sugiere que se desactivan capas de prediccion especulativa multipaso (`nextn_predict_layers=0`) para reducir tamano e inestabilidad; las pruebas con la variante completa no se documentan como recomendadas.

No hay informacion en el repositorio sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre el uso de RLHF, DPO u otras tecnicas de ajuste en el modelo original. La innovacion documentada aqui es metodologica: un barrido sistematico de cuantizacion que muestra que la cuantizacion del proyector de vision sale casi gratis (q5_k_m fue el mejor fichero de vision practico del estudio), que Q4_K_M sigue siendo la eleccion mas segura para el decodificador, que Q3_K_S es el checkpoint mas pequeno que sigue siendo ampliamente usable, y que por debajo de aproximadamente 2,3 bits por peso la calidad del decodificador colapsa.

## Capacidades

- Reconocimiento optico de caracteres sobre documentos reales, incluida la extraccion de texto de imagenes.
- Extraccion estructurada de informacion a partir de documentos escaneados o fotografias.
- Generacion de texto conversacional sobre contenido visual (`conversational`, `image-text-to-text`).
- Entrada de imagen junto con texto en un unico prompt, gestionada por el proyector `mmproj`.
- Compatibilidad con endpoints de `llama.cpp` (`endpoints_compatible`), es decir, sirve mediante `llama-server`.
- Ajuste del presupuesto de tokens de imagen (`--image-max-tokens 4096` en el ejemplo oficial).
- Soporte de aceleracion por GPU y atencion flash (`-ngl 99 -fa 1`).
- Soporte de tool calling y agentes, modo thinking y capacidades de audio: no disponible.

## Casos de uso

- Digitalizacion por lotes de facturas y albaranes: el modelo, al ser de tipo image-text-to-text y estar disenado para OCR, puede procesar imagenes de documentos y devolver texto y campos estructurados; con un decodificador Q4_K_M de 728 MiB es viable ejecutarlo en un servidor modesto sin GPU dedicada.
- Extraccion de datos de formularios administrativos: el barrido del repositorio indica que Q4_K_M es fuerte en "structured extraction", por lo que se puede usar como paso previo a un parser dominios sobre el texto obtenido.
- Digitalizacion de archivo historico en entornos con hardware limitado: la build Q3_K_S de unos 640 MiB permite desplegar el pipeline en maquinas sin acelerador, asumiendo una caida de calidad en OCRBench frente al valor por defecto.
- Servicio OCR embebido en una aplicacion de escritorio: un GGUF de menos de 1 GiB se distribuye con la aplicacion y se carga mediante `llama.cpp` sin depender de una API externa.
- Pipeline de microservicios con `llama-server`: el repositorio declara compatibilidad con endpoints, de modo que puede exponerse un endpoint HTTP de extraccion de texto a partir de imagenes para ser consumido por servicios de ingestao.
- Evaluacion y reproducibilidad de cuantizaciones: los artefactos de benchmark publicados (graficas `benchmark_comparison.svg` y `compression_sweep.svg`) sirven para reproducir el estudio de compresion o para comparar cuantizaciones en otros modelos de la misma familia.
- Tareas de lectura de carteles y texto en escenas fotograficas: el modelo base es de OCR multimodal y recibe imagenes directamente, por lo que admite texto presente en fotografias, siempre con validacion humana por el riesgo de alucinacion.

## Benchmarks y rendimiento

No se han publicado tablas numericas de benchmarks (MMLU, HumanEval, GSM8K u OCRBench con cifras) en la informacion disponible. El repositorio solo aporta un resumen cualitativo del barrido de compresion:

| Conclusion del barrido | Implicacion |
|---|---|
| `q5_k_m` en `mmproj` fue el mejor fichero de vision practico | La cuantizacion de la vision es "casi gratis" en calidad |
| `Q4_K_M` sigue siendo la eleccion mas segura para el decodificador | Mejor equilibrio tamano/calidad (~728 MiB combinado) |
| `Q3_K_S` es el decodificador mas pequeno que sigue siendo ampliamente sano | Frontera de compresion (~640 MiB combinado), mas debil en OCRBench y extraccion estructurada |
| Por debajo de ~2,3 bpw la calidad colapsa | IQ1_S e IQ2_XXS se marcan como "do not use" |
| `q8full` + `q8_0-mmproj` | Referencia casi sin perdida (~1,15 GiB) |

No hay cifras concretas por benchmark ni comparaciones numericas con otros modelos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: entre 640 MiB (Q3_K_S + mmproj q5_k_m) y 728 MiB (Q4_K_M + mmproj q5_k_m) en los pares recomendados; unos 1,15 GiB para la pareja de referencia q8. Hay que anadir el espacio de la cache KV y los tokens de imagen (hasta 4096 tokens de imagen en el ejemplo).
- GPU recomendadas: no se especifica ninguna. Por tamano, cualquier GPU consumer con al menos 2 GB de VRAM libre deberia ser suficiente para las builds recomendadas; en CPU la inferencia tambien es viable dado el reducido tamano.
- Caber en GPU consumer: si; el modelo completo en Q4_K_M es de ~728 MiB, por lo que cabe en practicamente cualquier tarjeta consumer moderna, y puede ejecutarse en modo parcialmente CPU con `-ngl` ajustado.
- Opciones de despliegue: `llama.cpp` mediante `llama-server` (ejemplo oficial con `-ngl 99 -fa 1` y sobreescritura de claves `glm4.block_count` y `glm4.nextn_predict_layers`). Compatibilidad con vLLM, Ollama o TGI no esta documentada en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de resultados numericos del modelo base ni de comparaciones oficiales con otras alternativas de OCR multimodal. A modo orientativo, esta es la comparacion con los propios pares de cuantizacion del repositorio, que es el unico contraste documentado:

| Variante | Decodificador | Vision | Tamano aprox. | Recomendacion |
|---|---|---|---|---|
| Safest default | Q4_K_M.nomtp | mmproj q5_k_m | ~728 MiB | Mejor equilibrio tamano/calidad |
| Smaller option | Q3_K_S | mmproj q5_k_m | ~640 MiB | Frontera de compresion, mas debil en OCRBench |
| Reference | q8full | q8_0-mmproj | ~1,15 GiB | Referencia casi sin perdida |
| Research only | Q2_K, IQ3_XXS, IQ2_XS, IQ2_XS_LMHEAD8, 1blk | mmproj q5_k_m | no disponible | Solo investigacion |
| Do not use | IQ1_S, IQ2_XXS | mmproj q5_k_m | no disponible | Colapso de calidad, solo reproducibilidad |

Comparacion con otros modelos OCR de terceros: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion: como modelo generativo de texto sobre imagenes, puede producir texto que no aparece en la imagen; requiere validacion en extraccion estructurada.
- Cuantizaciones degradadas: IQ1_S e IQ2_XXS colapsan en evaluacion y estan marcadas como "do not use"; por debajo de ~2,3 bits por peso la calidad del decodificador se degrada fuertemente.
- Q3_K_S es una frontera de compresion: el propio autor advierte que es mas debil en OCRBench y en extraccion estructurada respecto a Q4_K_M.
- Idiomas soportados: no disponible; no hay confirmacion de cobertura multilingue para OCR.
- Longitud de contexto: no disponible; el ejemplo limita los tokens de imagen a 4096.
- Licencia: Apache-2.0, permisiva para uso comercial, pero conviene verificar que las obligaciones de la licencia upstream `zai-org/GLM-OCR` son identicas.
- Requiere sobreescribir claves de configuracion (`glm4.block_count`, `glm4.nextn_predict_layers`) en `llama-server`: una configuracion incorrecta puede romper la carga del modelo.
- Las builds se publican tambien como artefactos de investigacion (incluida una variante `1blk`), por lo que hay que elegir conscientemente el fichero recomendado.
- Datos de calidad: no hay cifras publicadas de benchmarks en la informacion disponible, solo conclusiones cualitativas.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/ProtonKicker/glm-ocr-gguf-quantizations
- Modelo base: https://huggingface.co/zai-org/GLM-OCR
- Repositorio GitHub con scripts e historial de experimentos: https://github.com/ProtonKicker/glm-ocr-gguf-quantizations
- Artefactos de benchmark citados en la model card: `benchmark_comparison.svg` y `compression_sweep.svg` (en el repositorio de Hugging Face)
