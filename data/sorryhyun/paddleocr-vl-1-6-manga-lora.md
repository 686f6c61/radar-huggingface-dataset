# sorryhyun/paddleocr-vl-1.6-manga-lora

## Resumen

PaddleOCR-VL-1.6 manga crop reader es un adaptador LoRA publicado por el usuario sorryhyun sobre el modelo base PaddleOCR-VL-1.6 de PaddlePaddle. Su proposito es leer recortes (crops) de texto en manga, incluyendo globos de dialogo, furigana, texto secundario y efectos de sonido dibujados a mano, en japones, coreano, chino e ingles. No es un modelo OCR de pagina completa: esta disenado para recibir un unico recorte delimitado por un detector de texto y devolver la transcripcion de su contenido.

El adaptador introduce dos prefijos de prompt que separan la lectura en dos niveles: `OCR:` devuelve el texto principal del recorte (los glifos mas grandes, una linea por columna impresa de derecha a izquierda o por fila) y `OCR2:` devuelve el resto del texto (furigana, letras mas pequenas, apartes), devolviendo cadena vacia cuando no hay nada. Esta separacion resuelve un problema practico del OCR de manga: la mezcla de texto principal y anotaciones auxiliares en un mismo recorte degrada la transcripcion si se tratan como un solo flujo.

El repositorio incluye tres versiones del adaptador (v7, v8_preview y v8) con distintas revisiones de etiquetas y vocabulario. La version v7 combina un adaptador LoRA de rango 64 y alfa 128 sobre la torre de vision y el proyector (143 MB) con pesos del decodificador ajustados en bf16 (510 MB). El modelo base es un modelo de imagen a texto de PaddlePaddle; el adaptador hereda su arquitectura y solo modifica las capas indicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre modelo base de imagen a texto PaddleOCR-VL-1.6 |
| Parametros totales | No disponible (depende del modelo base; el adaptador LoRA v7 ocupa 143 MB y los pesos del decodificador 510 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el ejemplo de uso limita la salida a 80 tokens nuevos y el recorte a 1280 x 28 x 28 pixeles) |
| Tipos de cuantizacion | No disponible (los pesos se publican en bf16 y safetensors) |
| Idiomas soportados | Japones, coreano, chino e ingles (la model card indica ja, ko, zh; el ingles se menciona en la descripcion del lector) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA y pesos del decodificador) |

## Arquitectura y entrenamiento

El adaptador se construye sobre PaddleOCR-VL-1.6, un modelo de imagen a texto, y se distribuye como un LoRA de rango 64 y alfa 128 aplicado sobre la torre de vision y el proyector, mas un conjunto de pesos del decodificador ajustados en bf16 que se cargan sobre el modelo base tras fusionar el adaptador. El flujo de carga documentado exige fusionar el adaptador con el modelo base y despues superponer los pesos del decodificador con `load_state_dict` en modo no estricto, verificando que no haya claves inesperadas.

El ajuste se realizo sobre la tarea `OCR:` del modelo base, con objetivos normalizados de forma explicita: normalizacion Unicode NFKC, conservacion de saltos de linea como `\n`, conversion de rachas de puntos suspensivos, unificacion de guiones largos y comillas, y tratamiento diferenciado de corazones rellenos (`♥`) y contorneados (`♡`). La version v8_preview introduce un `vocab.safetensors` con `♡` y `💢` como tokens propios, necesarios para que el lector pueda emitirlos. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Lectura de texto principal en recortes de manga con el prefijo `OCR:`, devolviendo una linea por columna impresa (de derecha a izquierda) o por fila.
- Lectura de texto secundario con el prefijo `OCR2:`: furigana, letras pequenas, apartes y efectos de sonido menores, con cadena vacia cuando no hay contenido.
- Reconocimiento de efectos de sonido dibujados a mano, en orientacion vertical o diagonal, incluyendo corazones y kana pequena.
- Soporte de japones, coreano, chino e ingles en el mismo adaptador.
- Devolucion de bloques multilinea con `\n` entre lineas.
- Capacidad de distinguir corazones rellenos y contorneados en las versiones v8_preview y v8.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un lector de recortes especializado.

## Casos de uso

- Digitalizacion de mangas doujin: el adaptador lee globos de dialogo y efectos de sonido de recortes individuales, lo que permite reconstruir el texto de una pagina combinando un detector de texto con este lector por recorte.
- Traduccion automatica de manga: al separar texto principal (`OCR:`) y texto secundario (`OCR2:`), se puede traducir el dialogo sin mezclar furigana ni anotaciones, y reinyectar cada flujo en su posicion original.
- Catalogacion y busqueda de obras japonesas, coreanas y chinas: la transcripcion de efectos de sonido y dialogos permite indexar paginas por contenido textual para motores de busqueda internos.
- Preservacion de archivos de manga: la lectura de recortes con normalizacion NFKC y reglas de glifos facilita generar transcripciones consistentes para archivos de patrimonio cultural.
- Control de calidad editorial: comparar la transcripcion del lector con el texto original de una edicion permite detectar erratas tipograficas o glifos mal renderizados en escaneos.
- Extraccion de datos para investigacion en linguistica: la separacion entre texto principal y furigana permite estudiar la frecuencia de lecturas auxiliares en corpus de manga en japones.
- Procesamiento por lotes de recortes: el ejemplo de uso agrupa recortes por area y procesa lotes de hasta 16 imagenes, adecuado para pipelines de digitalizacion a gran escala.

## Benchmarks y rendimiento

La model card incluye resultados de coincidencia exacta tras normalizacion NFKC y plegado de glifos, con decodificacion greedy, sobre recortes de 4 px y bajo el prefijo `OCR:`. La tabla compara v6, v7, v8_preview y v8 sobre el mismo conjunto de etiquetas de 2026-11-29.

| Conjunto | v6 | v7 | v8_preview | v8 |
|---|---|---|---|---|
| COO test ∩ Manga109-s, SFX | 85,3 % | 82,0 % | 80,9 % | 81,9 % |
| COO test ∩ Manga109-s, speech | 95,3 % | No disponible (truncado en la informacion) | No disponible (truncado en la informacion) | No disponible (truncado en la informacion) |

Los datos de la fila de dialogo (`speech`) aparecen truncados en la informacion proporcionada, por lo que no se pueden presentar completos. No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales, lo cual es coherente con la naturaleza especializada del adaptador.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador LoRA ocupa 143 MB y los pesos del decodificador 510 MB en bf16, a lo que se suma el modelo base PaddleOCR-VL-1.6.
- GPU recomendadas: el ejemplo de uso emplea `model.cuda()` sin especificar modelo de GPU; no se documentan GPU concretas.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; depende del modelo base y de la cuantizacion aplicada.
- Opciones de despliegue: el codigo de ejemplo usa `transformers` con `AutoModelForImageTextToText`, `peft` para fusionar el adaptador y `safetensors` para cargar los pesos del decodificador. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El ejemplo procesa lotes de hasta 16 recortes con `max_new_tokens=80`, `do_sample=False` y `use_cache=True`, pero no se publican medidas de tiempo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| PaddleOCR-VL-1.6 manga crop reader (este adaptador) | No disponible (LoRA sobre base) | No disponible | ja, ko, zh, en | Apache 2.0 | OCR de recortes de manga con separacion texto principal/secundario |
| PaddleOCR-VL-1.6 (modelo base) | No disponible | No disponible | No disponible | No disponible | OCR de imagen a texto general |
| Otros lectores OCR de manga | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de datos de parametros, contexto ni rendimiento de alternativas comparables, por lo que la comparativa se limita al modelo base del que deriva el adaptador.

## Limitaciones y advertencias

- El adaptador lee recortes, no paginas completas: requiere un detector de texto previo que delimite cada caja con un margen de aproximadamente 4 px.
- Puede repetir un glifo sin detenerse en un pequeno porcentaje de recortes cortos (por ejemplo, `ぐくーーーー…`); la model card recomienda limitar la longitud de salida o anadir una guarda de repeticion.
- Los pesos del modelo base tienen la cache de generacion desactivada en su `generation_config.json`; es necesario pasar `use_cache=True` explicitamente.
- La version v8_preview requiere cargar `vocab.safetensors` para que el lector pueda emitir `♡` y `💢`; sin el, esos glifos no se generan.
- La normalizacion de salida no es la del texto original: se aplican NFKC, unificacion de guiones y comillas, y reglas especificas de puntos suspensivos y corazones, lo que puede alterar el texto tal como aparece impreso.
- El rendimiento en dialogos (`speech`) no esta completamente documentado en la informacion disponible, y los resultados de efectos de sonido muestran una ligera caida de v6 a v8 (85,3 % a 81,9 %).
- La licencia Apache 2.0 permite uso comercial, pero el modelo base PaddleOCR-VL-1.6 puede tener sus propias condiciones que conviene revisar.
- Riesgo de alucinacion en recortes ambiguos o de muy baja resolucion no cuantificado en la informacion disponible.
- Sesgos linguisticos y de dominio: el ajuste se centra en manga japones, coreano y chino; el rendimiento en otros generos o en texto no manuscrito no esta documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sorryhyun/paddleocr-vl-1.6-manga-lora
- Modelo base PaddleOCR-VL-1.6: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.6
- Tarjeta de la version v7: https://huggingface.co/sorryhyun/paddleocr-vl-1.6-manga-lora/blob/main/v7/README.md
- Tarjeta de la version v8_preview: https://huggingface.co/sorryhyun/paddleocr-vl-1.6-manga-lora/blob/main/v8_preview/README.md
- Tarjeta de la version v8: https://huggingface.co/sorryhyun/paddleocr-vl-1.6-manga-lora/blob/main/v8/README.md
- Imagen de ejemplo de la model card: https://huggingface.co/sorryhyun/paddleocr-vl-1.6-manga-lora/resolve/main/assets/ocr_main_sub.png
