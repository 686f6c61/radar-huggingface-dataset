# sorryhyun/paddleocr-vl-1.6-manga-lora

## Resumen

PaddleOCR-VL-1.6 manga crop reader es un adaptador LoRA (junto con pesos del decodificador) publicado por el usuario sorryhyun que convierte el modelo base PaddlePaddle/PaddleOCR-VL-1.6 en un lector especializado de texto en recortes de manga. No es un modelo independiente: se distribuye como un adaptador PEFT que debe fusionarse con el modelo base antes de cargar los pesos del decodificador afinados. Su proposito es leer los globos de dialogo y las onomatopeyas dibujadas a mano de obras japonesas, coreanas y chinas, incluyendo furigana, texto pequeno y efectos sonoros verticales o diagonales.

El modelo resuelve un problema concreto: los OCR genericos fallan con la tipografia del manga (glifos deformados, verticalidad, corazones, kana pequenas, onomatopeyas caligrafiadas). Para ello define dos tareas mediante prefijo: `OCR:` devuelve el texto principal del recorte (los glifos mas grandes, una linea por columna impresa de derecha a izquierda) y `OCR2:` devuelve el resto (furigana, texto menor, apartes), devolviendo cadena vacia cuando no hay nada. Es un lector de recortes, no de paginas completas, por lo que debe combinarse con un detector de texto.

La relevancia actual radica en su especializacion: el autor publica varias versiones (v7, v8_preview y v8) con correcciones de errores tipicos en coreano, vocabulario ampliado con simbolos como corazon relleno y contorno o la marca de enfado, y una normalizacion Unicode NFKC documentada regla a regla. La licencia Apache 2.0 y su tamano reducido (adaptador de 143 MB mas 510 MB de decodificador) lo hacen viable en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre PaddleOCR-VL-1.6 (modelo vision-lenguaje image-text-to-text) |
| Parametros totales | no disponible (el adaptador LoRA es r 64 / alfa 128 sobre el vision tower y el proyector; el decodificador afinado son 18 capas en bf16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos distribuidos en bf16 y safetensors; el modelo base admite las cuantizaciones que soporte PaddleOCR-VL-1.6) |
| Idiomas soportados | japones (ja), coreano (ko), chino (zh); la model card indica que tambien lee ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors para el LoRA y lm.safetensors para el decodificador) |

## Arquitectura y entrenamiento

El modelo es un afinado por LoRA del modelo base PaddleOCR-VL-1.6, un sistema de vision-lenguaje para image-text-to-text. El adaptador se aplica sobre el vision tower y el proyector con rango 64 y alfa 128, mientras que las 18 capas del decodificador se afinan por separado y se distribuyen en bf16. La carga requiere fusionar el adaptador en el modelo base con `merge_and_unload()` y despues superponer los pesos del decodificador con `load_state_dict(..., strict=False)`, comprobando que no haya claves inesperadas.

El entrenamiento se realizo sobre recortes de manga con margen ajustado de 4 px y objetivos normalizados (NFKC, saltos de linea conservados como `\n`, runs de puntos suspensivos convertidos a `…`, guiones largos unificados a `ー`, corazones unificados y comillas tipograficas normalizadas). La version v8 incorpora correcciones de errores criticos en coreano (por ejemplo `쨩 -> 짱`, `저녁 -> 저녀`) y amplia el vocabulario con `♡` y `💢` como tokens propios, ademas de aumentar la cobertura de onomatopeyas de doujin de 351 a 428 sobre 593. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset, ni si se empleo RLHF o DPO.

## Capacidades

- Lectura de texto principal en recortes de manga mediante el prefijo `OCR:`, devolviendo una linea por columna impresa de derecha a izquierda o por fila.
- Lectura de texto secundario mediante `OCR2:`: furigana, globos mas pequenos, apartes y efectos sonoros, con cadena vacia cuando no existe.
- Reconocimiento de onomatopeyas dibujadas a mano, verticales o diagonales, con corazones y kana pequenas.
- Soporte multilingue para japones, coreano y chino, con lectura adicional de ingles segun la model card.
- Normalizacion consistente de la salida: NFKC, saltos de linea preservados, unificacion de guiones largos, puntos suspensivos y simbolos como corazones rellenos y de contorno.
- Procesamiento por lotes de recortes con ordenacion por area para mejorar el rendimiento.
- No es un modelo de pagina completa: requiere un detector de texto externo que produzca los recortes.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso; es un modelo especializado en OCR.

## Casos de uso

- Digitalizacion de manga para traduccion: el modelo lee cada globo recortado por un detector y devuelve el texto japones, coreano o chino listo para pasar a un traductor automatico, respetando el orden de lectura por columnas.
- Catalogacion y busqueda de doujinshi: extraer el texto de las paginas permite indexar obras por dialogo, personajes o efectos sonoros y habilitar busqueda full-text en archivos escaneados.
- Preservacion de furigana en ediciones japonesas: la tarea `OCR2:` recupera la lectura fonetica sobre los kanji, util para generar ediciones con ruby o para estudios linguisticos.
- Extraccion de onomatopeyas para localizacion: la deteccion de SFX caligrafiados permite sustituirlos por equivalentes en el idioma destino sin perder el estilo grafico.
- Control de calidad de escaneos: comparar el texto leido con el de una edicion de referencia ayuda a detectar paginas borrosas, recortadas o con errores de digitalizacion.
- Analisis de estilo y autoria: la normalizacion de simbolos (corazones, marcas de enfado, guiones) permite estudiar convenciones graficas por autor o editorial.
- Pipelines de accesibilidad: generar transcripciones de manga para lectores de pantalla o versiones audio, combinando el lector de recortes con un TTS.

## Benchmarks y rendimiento

La model card incluye una tabla de resultados con decodificacion greedy, coincidencia exacta tras NFKC y plegado de glifos, ignorando espacios y saltos de linea, sobre recortes de 4 px con el prefijo `OCR:`. La informacion disponible solo muestra el encabezado de la tabla (conjuntos COO test y otros) y las columnas v6, v7, v8_preview y v8, pero los valores numericos no estan incluidos en los datos proporcionados.

| Conjunto | v6 | v7 | v8_preview | v8 |
|---|---|---|---|---|
| COO test y otros | no disponible | no disponible | no disponible | no disponible |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, que ademas no aplican a un modelo de OCR especializado.

## Requisitos de hardware

- VRAM estimada: el adaptador LoRA ocupa 143 MB y el decodificador afinado 510 MB en bf16; a esto se suma el modelo base PaddleOCR-VL-1.6 completo, cuyo peso no se detalla en la informacion disponible.
- GPU recomendadas: no disponible de forma especifica; el codigo de ejemplo usa `.cuda()` y `torch.bfloat16`, por lo que se requiere una GPU con soporte de bf16 (Ampere o posterior, como A100, H100, RTX 3090 o RTX 4090).
- Cabe en GPU de consumo si el modelo base completo lo permite; el adaptador y el decodificador por si solos son ligeros.
- Opciones de despliegue: transformers con PEFT (`PeftModel.from_pretrained` y `merge_and_unload`), `AutoModelForImageTextToText` y `AutoProcessor`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; el ejemplo recomienda procesar por lotes (batch_size 16), ordenar los recortes por area y activar `use_cache=True`, ya que el `generation_config.json` del modelo base desactiva la cache.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sorryhyun/paddleocr-vl-1.6-manga-lora | LoRA r 64 + 18 capas de decodificador | no disponible | OCR de recortes de manga (ja, ko, zh) | Apache 2.0 | Hugging Face |
| PaddlePaddle/PaddleOCR-VL-1.6 | no disponible | no disponible | OCR vision-lenguaje general | no disponible en la informacion | Hugging Face |
| sorryhyun/paddleocr-vl-1.8-manga-ft | no disponible | no disponible | Fine-tune completo de manga, version posterior | no disponible en la informacion | Hugging Face |

La comparativa con OCR genericos comerciales o con modelos como Tesseract o TrOCR no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No lee paginas completas: necesita un detector de texto que genere los recortes con margen de 4 px y en orientacion vertical.
- Puede repetir un glifo sin detenerse en un pequeno porcentaje de recortes cortos (por ejemplo `ぐくーーーー…`); se recomienda limitar `max_new_tokens` o anadir una guarda de repeticion.
- El modelo base tiene la cache de generacion desactivada en su `generation_config.json`; hay que pasar `use_cache=True` explicitamente.
- Los errores de version: v7 contiene erratas conocidas en coreano que v8 corrige; usar v7 en produccion con texto coreano puede introducir errores.
- La carga de pesos usa `strict=False`; es necesario comprobar que no haya claves inesperadas para evitar fallos silenciosos.
- Riesgo de alucinacion en recortes ambiguos o de baja calidad, comun en modelos vision-lenguaje.
- Sesgos derivados de los datos de entrenamiento (doujinshi y manga comercial japones, coreano y chino); el rendimiento en otros generos o idiomas no esta documentado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base PaddleOCR-VL-1.6 debe verificarse por separado.
- La informacion sobre cuantizaciones, contexto y rendimiento en benchmarks es escasa; conviene validar en el dominio concreto antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sorryhyun/paddleocr-vl-1.6-manga-lora
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.6
- Fine-tune posterior v1.8: https://huggingface.co/sorryhyun/paddleocr-vl-1.8-manga-ft
- Tarjeta de v7: https://huggingface.co/sorryhyun/paddleocr-vl-1.6-manga-lora/blob/main/v7/README.md
- Tarjeta de v8_preview: https://huggingface.co/sorryhyun/paddleocr-vl-1.6-manga-lora/blob/main/v8_preview/README.md
- Tarjeta de v8: https://huggingface.co/sorryhyun/paddleocr-vl-1.6-manga-lora/blob/main/v8/README.md
