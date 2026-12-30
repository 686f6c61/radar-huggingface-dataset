# psychometrics-ai/seedling-124m-gpt2-seed2015-training

## Resumen

`seedling-124m-gpt2-seed2015-training` es un repositorio de estado de entrenamiento publicado por psychometrics-ai el 26 de diciembre de 2026. No es un modelo utilizable directamente para inferencia: contiene los ficheros necesarios para reanudar el entrenamiento del modelo `seedling-124m-gpt2-seed2015` (un GPT-2 de 124 millones de parametros) justo donde se detuvo, en el paso 76.293. El paquete incluye pesos, estado del optimizador AdamW, posicion del data-loader, estado del generador aleatorio, configuracion de la ejecucion, metricas por paso, evaluaciones de validacion y resumenes de atencion.

Su relevancia es metodologica: dentro del proyecto Seedling, orientado a estudios de psicometria de modelos de lenguaje, este repositorio documenta de forma reproducible el entrenamiento completo de un transformer pequeno sobre un flujo de 40.000 millones de tokens provenientes de FineWeb-Mix. Permite auditar la curva de perdida, el comportamiento de la atencion por capa y por posicion, y verificar la conversion de cada checkpoint.

El modelo base es un transformer decoder-only de 124M de parametros con la arquitectura GPT-2 clasica, entrenado con esquema denso y semillas fijas (init-seed 2015; data-seed, train-seed y sample-seed 1974). El repositorio ocupa 1,5 GB y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo GPT-2 |
| Parametros totales | 124 millones |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (el repositorio contiene el checkpoint de entrenamiento `latest.pt` en precision de entrenamiento) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | PyTorch (`latest.pt`, cargado con `torch.load(path, weights_only=False)`) |
| Paso de entrenamiento | 76.293 |
| Volumen de datos de entrenamiento | 40.000 millones de tokens (FineWeb-Mix) |
| Tamano del repositorio | 1,5 GB |
| Semillas | init-seed 2015; data-seed 1974; train-seed 1974; sample-seed 1974 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GPT-2 canonica: un transformer decoder-only con atencion causal, normalizacion de capas pre-LN, embeddings posicionales aprendidos y capas feed-forward con activacion GELU. Con 124M de parametros corresponde a la variante pequena de la familia GPT-2. El entrenamiento utiliza un esquema denso (sin poda ni mezcla de expertos) y consume un flujo de 40.000 millones de tokens construido a partir de `fineweb-mix` mediante el script `tokenization.py`, que lee versiones fijadas de los datasets para reconstruir exactamente la misma secuencia de tokens.

El repositorio guarda el estado completo tras 76.293 pasos: pesos del modelo, estado del optimizador AdamW, posicion del data-loader y estado aleatorio, lo que permite una reanudacion bit a bit reproducible. Ademas registra metricas por paso (`metrics.jsonl`, con perdida, learning rate, norma del gradiente y throughput), evaluaciones de validacion cada 250 pasos (`evals.jsonl`, con perdida por posicion y muestras de texto), resumenes de atencion cada 250 pasos y verificaciones de conversion de cada checkpoint. No se indica en la informacion disponible si se aplico RLHF, DPO ni ninguna fase posterior de ajuste.

## Capacidades

- No es un modelo listo para inferencia; su proposito es reanudar el entrenamiento del modelo `seedling-124m-gpt2-seed2015`.
- Permite reconstruir el estado del optimizador AdamW y la posicion del data-loader para continuar el entrenamiento sin perdida de estado.
- Registra la evolucion de la perdida de entrenamiento y validacion, la norma del gradiente y el throughput por paso.
- Incluye evaluaciones periodicas cada 250 pasos, con perdida por posicion y muestras de texto generado.
- Incluye resumenes de atencion por capa y por posicion cada 250 pasos, utiles para analisis psicometrico y de interpretabilidad.
- Permite verificar la conversion de cada checkpoint mediante los ficheros en `run/verification/`.
- Capacidades de generacion de texto, razonamiento, codigo o multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Reproducibilidad de experimentos: un investigador puede reconstruir el flujo de 40.000 millones de tokens con versiones fijadas de FineWeb-Mix y reanudar el entrenamiento con las mismas semillas, obteniendo un estado identico al del autor. Es adecuado porque el repositorio guarda el estado aleatorio del data-loader y del generador de numeros.
- Analisis psicometrico de la curva de aprendizaje: los ficheros `metrics.jsonl` y `evals.jsonl` permiten estudiar la relacion entre perdida de entrenamiento, norma del gradiente y perdida de validacion por posicion, lo que encaja con el enfoque del proyecto Seedling.
- Estudio de patrones de atencion: los resumenes de atencion cada 250 pasos permiten analizar la emergencia de cabezas de atencion y su evolucion a lo largo de 76.293 pasos, sin necesidad de reentrenar.
- Continuacion de entrenamientos truncados: si un entrenamiento se interrumpe en un entorno con recursos limitados, este paquete permite reanudarlo exactamente donde se detuvo, con el optimizador restaurado.
- Auditoria de conversiones de checkpoint: los ficheros de `run/verification/` permiten comprobar que la conversion de pesos a otros formatos preserva las metricas del checkpoint original.
- Linea base para modelos de 124M: sirve como referencia reproducible para comparar tecnicas de entrenamiento (cambios de schedule, de datos o de inicializacion) sobre un modelo pequeno y bien documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye perdidas de entrenamiento y validacion en `run/metrics.jsonl` y `run/evals.jsonl`, pero no se han facilitado esos valores numericos en la informacion proporcionada, por lo que no se presentan cifras.

## Requisitos de hardware

- Inferencia: no aplica; este repositorio no esta pensado para inferencia, sino para reanudar el entrenamiento.
- Memoria para reanudar el entrenamiento: los 1,5 GB del repositorio incluyen pesos y estado de AdamW; se requiere ademas memoria para activaciones del modelo de 124M y para el estado del optimizador. No se proporcionan cifras exactas de VRAM.
- GPU: un modelo de 124M de parametros es entrenable en tarjetas consumer como RTX 3090, RTX 4090 o RTX 4080, y tambien en A100 o H100 si se busca mayor throughput. No se especifica en la informacion disponible la configuracion usada por el autor.
- Cabe en GPU consumer: si, por el tamano del modelo (124M), aunque no se detalla el lote ni la precision.
- Despliegue: el codigo de entrenamiento es PyTorch y se ejecuta con `python training.py --resume`; no se indican integraciones con vLLM, llama.cpp, Ollama ni TGI porque el repositorio no es de inferencia.
- Latencia y throughput: no disponibles en la informacion proporcionada (el fichero `metrics.jsonl` registra el throughput, pero no se ha aportado su valor).

## Comparativa con modelos similares

La comparativa natural es con el modelo base ya entrenado y con la variante de training state del mismo proyecto, no con modelos listos para inferencia.

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| seedling-124m-gpt2-seed2015-training (este) | 124M | No disponible | Reanudar entrenamiento | MIT | Hugging Face, 0 descargas, 0 likes |
| seedling-124m-gpt2-seed2015 | 124M (mismo modelo) | No disponible | Inferencia | MIT (segun el proyecto) | Hugging Face |
| seedling-124m-gpt2-training | 124M | No disponible | Reanudar entrenamiento de la variante base | MIT | Hugging Face |
| GPT-2 124M (OpenAI) | 124M | 1.024 tokens | Inferencia | MIT | Hugging Face, ampliamente usado |

La diferencia clave frente a GPT-2 124M es que este repositorio contiene el estado de entrenamiento y no solo los pesos, con registros de metricas y atencion que GPT-2 no ofrece. Frente a la variante base `seedling-124m-gpt2-training`, cambia la semilla de inicializacion (2015 frente a la de la variante base) y la configuracion de la ejecucion.

## Limitaciones y advertencias

- No es un modelo para usar en produccion: los pesos en `latest.pt` incluyen el estado de AdamW y el data-loader, no un checkpoint limpio de inferencia; hay que usar el repositorio del modelo (`seedling-124m-gpt2-seed2015`) para generar texto.
- Requiere `torch.load(path, weights_only=False)`, lo que implica ejecutar codigo de deserializacion de confianza; debe cargarse solo en entornos controlados.
- No se ha publicado informacion sobre sesgos, idiomas soportados ni calidad de generacion en la informacion proporcionada.
- La longitud de contexto efectiva no se indica en la informacion disponible.
- La reproducibilidad depende de reconstruir exactamente el flujo de FineWeb-Mix con las versiones fijadas; un cambio en las versiones de los datasets rompe la correspondencia con el estado guardado.
- El modelo de 124M tiene capacidad limitada para tareas complejas de razonamiento o generacion de codigo, aunque no se han aportado evaluaciones que lo cuantifiquen.
- La licencia MIT permite uso comercial sin restricciones relevantes, pero la utilidad comercial de un estado de entrenamiento es marginal.
- El repositorio tiene 0 descargas y 0 likes y se creo el 26 de diciembre de 2026, por lo que no existe validacion externa de su contenido.

## Enlaces

- Repositorio de estado de entrenamiento: https://huggingface.co/psychometrics-ai/seedling-124m-gpt2-seed2015-training
- Modelo asociado: https://huggingface.co/psychometrics-ai/seedling-124m-gpt2-seed2015
- Repositorio de datos y manifiesto compartido: https://huggingface.co/psychometrics-ai/seedling-124m-gpt2-training
- Codigo del proyecto: https://github.com/mistr3ated/ai-psychometrics/tree/main/part2-how-llms-learn/seedling/gpt2/seedling-124m-gpt2-seed2015
