# neorichi/minigolfo-golfo-ultra-fin-texto

## Resumen

MiniGolfo Golfo Ultra Fin Texto es un checkpoint experimental derivado de GolfoUltra v8 (Iker/golfo-ultra-v8-posthoc-s101) publicado por el usuario neorichi dentro del proyecto comunitario parametro-golfo. La variante aplica dos modificaciones sobre el checkpoint `ck_100` del modelo base: una mezcla probabilística con el checkpoint `ck_075` de la variante llull-v6 (5 % de peso) y una penalización de log-verosimilitud sobre los tokens especiales `<bos>` y `<eos>` (-ln 256 nats, renormalización posterior).

El objetivo es mejorar la modelización del texto en castellano y lenguas peninsulares (catalán, gallego, euskera) ajustando la distribución de salida de los tokens especiales y suavizando el comportamiento del checkpoint final. El resultado reportado es un BPB ponderado de 0,930829 en el examen común evaluado con lm-eval 0.4.13 en FP32, frente a 0,931371 de la PR #335 de referencia y 0,931374 del checkpoint base examinado por el autor.

El modelo se distribuye como un conjunto de ficheros safetensors y código Python custom que requiere `trust_remote_code=True` para cargarse, lo que lo convierte en una pieza de investigación más que en un modelo de producción listo para usar. No se han publicado descargas ni interacciones en el momento de la ficha, y la información técnica disponible (parametría, contexto, cuantizaciones oficiales) es escasa más allá de lo declarado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (decodificador) con código custom de mezcla de checkpoints; detalles de capas y atención no disponibles |
| Parametros totales | No disponible |
| Parametros activos | No aplica / no disponible |
| Longitud de contexto | No disponible (evaluado con `max_length=1000` en lm-eval) |
| Tipos de cuantizacion | No disponible (solo se reporta evaluación en FP32) |
| Idiomas soportados | Español (es), catalán (ca), gallego (gl), euskera (eu) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`ck_100/prev__model.safetensors`, más pesos y tablas del modelo base) |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal cuyos detalles concretos (número de capas, dimensiones, mecanismo de atención) no están documentados en la información proporcionada. El checkpoint se apoya en GolfoUltra v8 (PR #335/#334 de parametro-golfo) y añade dos cambios en el checkpoint `ck_100`: una mezcla en probabilidad con `ck_075` (p = 0,95·p100 + 0,05·p075 en cada posición) y una penalización de ln 256 nats aplicada a `<bos>` (id 0) y `<eos>` (id 1) seguida de renormalización, tomada de la PR #325.

El entrenamiento original corresponde al modelo base; este repo no realiza entrenamiento adicional. El código nuevo (`modeling_fin_texto.py` y `modeling_fin_texto_mezcla.py`) implementa la mezcla y la penalización en inferencia. En la primera pasada, el código descarga el shard público `data/train-00000-of-00004.parquet` del repositorio `rubenfb23/parametro-golfo-train` (commit `afaac338`) y verifica su SHA-256. No se reporta el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto en español, catalán, gallego y euskera.
- Modelización causal de language modeling evaluada mediante BPB (bits per byte) en el examen común del proyecto parametro-golfo.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo de razonamiento explícito (etiquetas think): no disponible.
- Capacidad experimental de mezcla de distribuciones de dos checkpoints en tiempo de inferencia mediante código custom.

## Casos de uso

- Evaluación de language modeling en lenguas ibéricas: utilizar el modelo para medir BPB en corpus en español, catalán, gallego y euskera y comparar el efecto de la penalización de `<bos>`/`<eos>` frente al checkpoint base. Es adecuado porque la mejora reportada (0,930829 frente a 0,931371) se midió exactamente en ese escenario con lm-eval 0.4.13.
- Investigación sobre ajuste post-hoc de tokens especiales: el modelo sirve como caso de estudio reproducible para cuantificar cómo una penalización de ln 256 nats en `<bos>` y `<eos>` afecta a la generación, previa renormalización.
- Reproducción de experimentos de parametro-golfo: dado que el repo fija cada revisión a una configuración concreta y proporciona scripts de verificación (`verificar.py`), se puede usar para reproducir las cifras publicadas en las PR #325/#329/#335 del proyecto.
- Estudio de mezcla de checkpoints: el mecanismo p = 0,95·p100 + 0,05·p075 permite experimentar con otras combinaciones si se dispone de checkpoints compatibles en formato safetensors con estructura idéntica.
- Ajuste fino incremental sobre un modelo base de bajo BPB para tareas concretas en las cuatro lenguas soportadas, siempre que el modelo base resulte adecuado.
- Evaluación comparativa de técnicas de post-procesado de distribuciones de salida (por ejemplo, estudiar cómo influye la supresión parcial de `<bos>` en la generación abierta) frente a alternativas del mismo proyecto.

## Benchmarks y rendimiento

Los únicos resultados publicados se refieren a BPB ponderado en el examen común, con lm-eval 0.4.13 en FP32, `prefix_token_id=1` y `max_length=1000`:

| Configuracion | BPB |
|---|---:|
| Esta configuración (mezcla 0,95/0,05 + penalización ln 256) | 0,930829 |
| PR #335 de referencia | 0,931371 |
| x0 (PR #335 examinada por el autor) | 0,931374 |
| Sin la mezcla (revisión `4ba9f9d5` de este repo) | 0,931135 |

No se han publicado resultados de benchmarks en la información disponible para MMLU, HumanEval, GSM8K u otras tareas estándar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio completo ocupa 53,1 GB y se evalúa en FP32, lo que implica requisitos elevados si el modelo se carga sin cuantizar.
- GPU recomendadas: no disponible; por el tamaño del repo, encajaría típicamente en GPUs de 80 GB (A100, H100) en FP32, pero no hay confirmación oficial.
- Encaje en GPU de consumo: no disponible; la evaluación en FP32 y el tamaño del repo sugieren que no cabría en GPUs de consumo sin cuantización.
- Opciones de despliegue: la única forma de carga documentada es `AutoModelForCausalLM.from_pretrained(RUTA, trust_remote_code=True)` con la carpeta `ck_100` completa, incluyendo `prev__model.safetensors` al lado de `config.json`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (BPB) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| neorichi/minigolfo-golfo-ultra-fin-texto | no disponible | no disponible | 0,930829 | Apache-2.0 | Hugging Face (0 descargas) |
| Checkpoint base GolfoUltra v8 (`Iker/golfo-ultra-v8-posthoc-s101`) | no disponible | no disponible | no disponible (referenciado en el examen común) | no disponible | Hugging Face |
| GolfoUltra v8 PR #335 (referencia) | no disponible | no disponible | 0,931371 | no disponible | Repo parametro-golfo |

## Limitaciones y advertencias

- El modelo requiere `trust_remote_code=True` y carga código Python custom; conviene auditar `modeling_fin_texto.py`, `modeling_fin_texto_mezcla.py` y el `config.json` modificado antes de ejecutarlo, tal como recomienda el propio autor.
- En la primera pasada se descarga el shard `data/train-00000-of-00004.parquet` de `rubenfb23/parametro-golfo-train` y se verifica su SHA-256; esto introduce una dependencia de red y de un repositorio externo.
- La mezcla requiere que `prev__model.safetensors` (copia de `ck_075/model.safetensors`) esté junto a `config.json` en la carpeta plana; sin este fichero la carga falla.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no disponible.
- Limitaciones de contexto o idioma: cubre es, ca, gl, eu; no se documenta cobertura adicional.
- Restricciones de licencia para uso comercial: Apache-2.0 permite uso comercial, pero el código custom y las dependencias del proyecto parametro-golfo deben verificarse antes de explotación productiva.
- Es un experimento post-hoc con 0 descargas y 0 likes en el momento de la ficha; no existe soporte comunitario ni validación independiente reportada.
- La única métrica reportada es BPB en un examen común; no hay evidencia de calidad en tareas downstream (RAG, instrucción, código, agentes).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/neorichi/minigolfo-golfo-ultra-fin-texto
- Modelo base: https://huggingface.co/Iker/golfo-ultra-v8-posthoc-s101
- Repositorio parametro-golfo (cervanteslabs): https://github.com/cervanteslabs/parametro-golfo
- PR #325 (penalización): https://github.com/cervanteslabs/parametro-golfo/pull/325
- PR #329 (mezcla llull-v6): https://github.com/cervanteslabs/parametro-golfo/pull/329
- PR #334/#335 (GolfoUltra v8): https://github.com/cervanteslabs/parametro-golfo/pull/335
- Fork con experimentos: https://github.com/Neorichi/parametro-golfo/tree/experimento/golfo-ultra-fin-texto/experimentos/golfo-ultra-fin-texto
