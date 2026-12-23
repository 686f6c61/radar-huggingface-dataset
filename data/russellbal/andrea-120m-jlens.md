# russellbal/ANDREA-120M-jlens

## Resumen

ANDREA-120M-jlens es un artefacto de interpretabilidad publicado por russellbal: un paquete de lentes jacobianas (formato `blah-jacobian-lens` version 1) asociado al modelo base `russellbal/ANDREA-120M`. No es un modelo generativo en si mismo, sino un instrumento de lectura que permite decodificar las representaciones internas del modelo a traves de su propia ruta final de decodificacion, sitio por sitio y posicion por posicion. Lo consume la plataforma `evals.blah.dev` para renderizar lecturas de Logit Lens y Jacobian Lens.

El modelo base ANDREA-120M es un transformer causal de 12 bloques decoder pre-norm, 768 de anchura, 12 cabezas, MLP con ReLU, posiciones absolutas aprendidas (ventana de 1024) y RMSNorm sin parametros, sin norma final y con `lm_head` sin atar. El checkpoint publicado declara 98.698.752 parametros en float32. El paquete de lentes contiene 13 matrices de transporte densas de 768x768 (una por sitio: `embed.post` y `block.000.post` a `block.011.post`) mas las medias por sitio y la media objetivo.

Su relevancia es metodologica: permite inspeccionar que informacion es linealmente decodificable en cada capa de un modelo pequeno, con procedencia completamente publica del corpus de ajuste y una bateria de validacion documentada (paridad de logits finales, determinismo, comprobacion de diferencias finitas del VJP, orientacion de matrices, convergencia split-half y fixtures dorados). El autor advierte explicitamente que no es un autoencoder disperso y que no emite afirmaciones arquitectonicas sobre espacio de trabajo, difusion ni necesidad causal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (`AndreaForCausalLM`): 12 bloques pre-norm, 768 de anchura, 12 cabezas, MLP ReLU, posiciones absolutas aprendidas (1024), RMSNorm sin parametros, sin norma final, `lm_head` sin atar |
| Parametros totales | 98.698.752 (checkpoint `model.safetensors`, float32) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 posiciones aprendidas; las lentes se ajustaron con `max_seq_len` 128 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | Safetensors (`model.safetensors` para el base; `transports.safetensors` para las matrices de las lentes, float16, con medias en float32) |
| Biblioteca | `blah-jlens` |
| Revision base fijada | `6f81f00f9669db77d9fe6e62b525fac0650b34d8` |
| Tokenizador | Harris successor-variety, byte-level, 8192 segmentos aprendidos + BOS (vocab 8449) |
| Codigo personalizado | Si, requiere `trust_remote_code=True` (`modeling_andrea.py`, `tokenization_andrea.py`) |
| Tamano del repo | 0.0 GB (segun metadatos de Hugging Face) |
| Sitios de lectura | 13 sitios alineados por token, anchura 768, layout BTD (`embed.post` + `block.000.post` a `block.011.post`) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de tipo GPT con 12 bloques pre-norm de 768 dimensiones y 12 cabezas de atencion. Usa MLP con activacion ReLU, embeddings posicionales absolutos aprendidos con ventana de 1024, RMSNorm sin parametros entrenables, ausencia de norma final y cabecera de lenguaje sin atar a los embeddings. La ausencia de norma final hace que la decodificacion final sea exactamente `lm_head(h)` con un cast a float32, lo que permite definir un Logit Lens directo en cualquier sitio (`logit_lens_supported: true`).

El paquete de lentes se ajusta con un estimador de tipo `same_position`: para cada sitio `s`, se estima `J_s = E_t[∂ target[t] / ∂ site_s[t]]`, inyectando la cotangente en una posicion objetivo cada vez y leyendo el gradiente en la misma posicion fuente, sobre posiciones `[skip_first, T-2]`, promediando primero sobre posiciones y luego sobre prompts, con acumulacion en float64 y VJP por lotes de dimension sobre pares (posicion, dimension). La aplicacion es afin: `transported = target_mean + (h_s - source_mean_s) @ J^T_s`, seguida de `exact_final_decode(transported)`. Las matrices se almacenan como `J[out, in]` y se aplican como `h @ J^T`.

El corpus de ajuste son 256 prompts muestreados de forma determinista (reservoir con semilla 42) del dataset publico `russellbal/smol-seeds`, en una revision fijada, intercalando `chat.txt` y `smoltalk.txt` (dos fuentes nucleares del compuesto megachat con el que se entreno el modelo). Se reservaron 8 prompts en heldout. Los parametros de ajuste son `max_seq_len` 128, `skip_first` 16, `dim_batch` 96, `dtype` float32. No se documenta en la informacion disponible el numero de tokens de entrenamiento del modelo base, la composicion completa del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto autorregresiva con el modelo base ANDREA-120M (no es una capacidad del paquete de lentes en si).
- Lectura de representaciones internas mediante Logit Lens en los 13 sitios definidos (embedding de entrada y salida de cada uno de los 12 bloques).
- Lectura mediante Jacobian Lens con transporte afin por sitio, que aproxima la contribucion de cada representacion a los logits finales.
- Decodificacion exacta de logits finales en el sitio `block.011.post` (identidad por construccion, ya que no hay norma final).
- Soporte de `chat` mediante plantilla de chat del modelo base, sin rol de sistema (ANDREA se entreno sin rol de sistema).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponibles. El autor indica que las etiquetas think no forman parte de este artefacto.

## Casos de uso

- Investigacion de interpretabilidad mecanicista: aplicar las matrices de transporte a activaciones capturadas capa a capa para observar como evoluciona la prediccion del siguiente token a lo largo de la red, y localizar en que bloque aparece la informacion que determina el logit final.
- Auditoria de modelos pequenos en educacion e investigacion: usar ANDREA-120M-jlens como banco de pruebas reproducible para ensenar tecnicas de Logit Lens y Jacobian Lens con un modelo de 98,7 M de parametros y procedencia de datos completamente publica.
- Validacion de pipelines de evaluacion: integrar el paquete con `evals.blah.dev` para renderizar lecturas por capa y por token, aprovechando la comprobacion de huellas (`lens-manifest.json`) que obliga a rechazar el uso de las lentes sobre cualquier modelo con huellas distintas.
- Deteccion de atajos y sesgos en la prediccion: comparar los logits decodificados en capas intermedias frente a los finales para identificar si una prediccion se forma temprano (posible copia de contexto o atajo superficial) o tarde (computo genuino).
- Reproduccion de experimentos: regenerar el corpus de ajuste con `scripts/jlens-corpus.py` y reajustar las lentes con `python3 -m jlens fit` para verificar la reproducibilidad de los resultados publicados, usando las fixtures doradas (`fixtures/golden.json` y `fixtures/golden.safetensors`) como referencia.
- Analisis de modelos con arquitecturas no estandar: servir como ejemplo de como construir un instrumento de lectura para un modelo sin norma final, donde el Logit Lens directo es matematicamente bien definido y no requiere aproximaciones adicionales.
- Depuracion de tokenizacion: aprovechar las fixtures con identidades de token byte-exactas (`bytes_base64`) para verificar la correspondencia entre cadenas Harris y bytes, dado que la representacion textual de los tokens usa el mapeo de visualizacion de bytes de GPT-2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta validaciones internas del instrumento (paridad de logits finales exacta a 0.0 por construccion, determinismo, comprobacion de diferencias finitas del VJP, orientacion de matrices, formas de los transportes, identidad en el sitio final, paridad de dtype exportado, convergencia split-half y reproduccion de fixtures dorados), sin metricas comparativas de calidad del modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo base: aproximadamente 0,4 GB en float32 (98,7 M de parametros x 4 bytes), mas el estado de activaciones; el paquete de lentes anade 13 matrices de 768x768 en float16 (unos 15 MB) mas las medias en float32.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el modelo cabe holgadamente en GPUs de consumo como RTX 3060, RTX 4060, RTX 4090 o incluso en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna y en CPU.
- Opciones de despliegue: carga mediante `transformers` con `trust_remote_code=True` desde el repositorio base en la revision fijada; el paquete de lentes se consume con `blah-jlens` y la CLI `npx @blahai/lens validate`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. El autor indica que `execution.mode = "huggingface"`, con workers de `evals.blah.dev` cargando el modelo base desde su repositorio; no hay URL de runtime publica y `blah-lens-http/1` no se sirve.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (instrumentos de lentes jacobianas o Logit Lens publicados para modelos de ~100 M de parametros), ni datos de rendimiento del modelo base frente a alternativas.

## Limitaciones y advertencias

- Las lentes se ajustaron con `max_seq_len` 128 dentro de una ventana de posiciones aprendidas de 1024; los transportes promedian efectos de posicion solo sobre las posiciones ajustadas, por lo que su validez fuera de ese rango no esta garantizada.
- Las lineas del corpus de ajuste estan limitadas a 256 caracteres (limite de construccion de los datasets semilla), de modo que las secuencias ajustadas son cortas; se compensa con 256 prompts.
- La plantilla de chat no tiene rol de sistema, porque ANDREA se entreno sin el; introducir mensajes de sistema puede producir comportamiento no previsto.
- El artefacto es un instrumento de lectura: no es un autoencoder disperso y no respalda afirmaciones arquitectonicas sobre espacio de trabajo, difusion ni necesidad causal. Cualquier afirmacion de ese tipo requeriria intervenciones y controles que el autor declara como trabajo posterior.
- Las lentes solo son validas para el modelo base en la revision fijada `6f81f00f9669db77d9fe6e62b525fac0650b34d8`; un consumidor debe rechazar su aplicacion si las huellas de `lens-manifest.json` no coinciden.
- Las matrices de transporte se publican en float16 (medias en float32); la paridad frente al maestro float32 se midio antes de exportar, pero existe una perdida de precision inherente al dtype de exportacion.
- Licencia AGPL-3.0: impone obligaciones de copyleft y de divulgacion de codigo fuente modificado en caso de distribucion o de prestacion de servicio en red; conviene revisar su compatibilidad antes de cualquier uso comercial o integracion en productos propietarios.
- No se dispone de informacion sobre sesgos, tasas de alucinacion, cobertura idiomatica ni comportamiento en produccion del modelo base.
- El modelo base requiere `trust_remote_code=True`, lo que implica ejecutar codigo Python del repositorio del autor; debe revisarse antes de desplegarlo.
- El paquete no expone un endpoint HTTP publico (`blah-lens-http/1` no se sirve), por lo que la integracion depende de los workers de `evals.blah.dev` o de ejecucion local.

## Enlaces

- Repositorio del paquete de lentes: https://huggingface.co/russellbal/ANDREA-120M-jlens
- Modelo base: https://huggingface.co/russellbal/ANDREA-120M
- Dataset de procedencia del corpus de ajuste: https://huggingface.co/datasets/russellbal/smol-seeds
- Plataforma consumidora: https://evals.blah.dev
- Repositorio fuente del modelo (mencionado en la model card): `training.ai.unturf.com`, directorio `microgpt/`
