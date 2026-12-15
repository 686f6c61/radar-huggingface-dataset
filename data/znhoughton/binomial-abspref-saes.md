# znhoughton/binomial-abspref-saes

## Resumen

`znhoughton/binomial-abspref-saes` no es un modelo de lenguaje, sino una colección de seis autoencoders dispersos (SAE, *sparse autoencoders*) entrenados sobre los *residual streams* de seis modelos de lenguaje pequenos (tres Pythia de EleutherAI y tres OPT-BabyLM del propio autor). El objetivo es la investigación en interpretabilidad: identificar qué características internas sesgan la preferencia de orden de binomios en inglés ("salt and pepper" frente a "pepper and salt") incluso en pares que el modelo nunca ha visto.

Cada carpeta del repositorio contiene un SAE independiente, asociado a una capa concreta del modelo base, con un diccionario de 32 veces la anchura del modelo y `k = 64` latentes activos por token según el protocolo BatchTopK de `sae_lens`. El repositorio ocupa 4,1 GB y se distribuye bajo licencia Apache 2.0.

La relevancia actual es metodológica: estos SAE permiten experimentos causales de ablación y *steering* sobre el flujo residual, y el autor verifica que los pesos exportados reproducen la codificación de `sae_lens` de forma bit-exacta (diferencia absoluta máxima 0,0) en texto de validación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder disperso (BatchTopK, estilo JumpReLU en inferencia) sobre residual stream de transformer |
| Parametros totales | No disponible (diccionario de 24 576 a 65 536 latentes según carpeta) |
| Parametros activos | `k = 64` latentes activos por token (media de batch en entrenamiento) |
| Longitud de contexto | 1024 tokens (contexto de entrenamiento de los SAE) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (corpus de entrenamiento: Wikipedia en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (`sae_weights.safetensors`) + `cfg.json` |

Tabla de las seis variantes incluidas:

| Carpeta | Modelo base | Bloque | d_in | d_sae | k | EV validación | Latentes muertos |
|---|---|---|---|---|---|---|---|
| babylm-125m | znhoughton/opt-babylm-125m-20eps-seed964 | 8 | 768 | 24 576 | 64 | 0,897 | 5 |
| babylm-350m | znhoughton/opt-babylm-350m-20eps-seed964 | 16 | 1024 | 32 768 | 64 | 0,841 | 2 |
| babylm-1.3b | znhoughton/opt-babylm-1.3B-20eps-seed964 | 16 | 2048 | 65 536 | 64 | 0,737 | 2 |
| pythia-160m | EleutherAI/pythia-160m | 8 | 768 | 24 576 | 64 | 0,928 | 13 |
| pythia-410m | EleutherAI/pythia-410m | 10 | 1024 | 32 768 | 64 | 0,966 | 55 |
| pythia-1.4b | EleutherAI/pythia-1.4b | 11 | 2048 | 65 536 | 64 | 0,929 | 36 |

## Arquitectura y entrenamiento

Cada artefacto es un autoencoder disperso que codifica la entrada del bloque `layer` del transformer (equivalente a `hidden_states[layer]` en Hugging Face y `blocks.{layer}.hook_resid_pre` en TransformerLens). El diccionario tiene 32 veces la anchura del modelo (`d_sae = 32 * d_in`), con `k = 64` latentes activos por token de media en batch. El entrenamiento usa Adam con `lr = 1e-4` y `beta2 = 0.9999`, decaimiento coseno con *warmup*, contexto de 1024 tokens y una pérdida auxiliar de reconstrucción para revivir latentes muertos.

El protocolo es idéntico para las seis variantes: corpus compartido y fijado de Wikipedia en inglés (98M tokens, sha256 `cd0c879c...`), parada en la meseta de varianza explicada en validación (2M tokens, paciencia 3 x 0,05 %, mínimo 64M tokens, máximo 400M). La semántica es BatchTopK en entrenamiento, pero en inferencia se usa un umbral fijo exportado (estilo JumpReLU), por lo que el número de latentes activos por token fluctúa alrededor de `k`.

## Capacidades

- No genera texto ni realiza tareas de lenguaje: es un artefacto de interpretabilidad que codifica y reconstruye activaciones internas de los modelos base.
- Codificación y decodificación del flujo residual en la capa indicada para cada carpeta.
- Permite experimentos causales de ablación (`acts[..., j] -> 0`) y *steering* (`x + c * w_dec[j]`) dentro del *forward pass*.
- Reproducción bit-exacta de la codificación de `sae_lens` (diferencia máxima 0,0 verificada en texto de validación).
- Análisis de características asociadas a preferencias de orden de binomios en inglés.
- Compatible con `sae_lens >= 6.x` y con `transformers` para extraer `hidden_states`.
- No dispone de *tool calling*, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Investigación de interpretabilidad sobre orden de binomios: cargar el SAE de `pythia-160m` en el bloque 8, codificar frases con pares como "salt and pepper" y analizar qué latentes se activan diferencialmente frente al orden invertido.
- Experimentos causales de ablación: poner a cero un latente concreto en la entrada del bloque y medir si cambia la puntuación de preferencia de orden del modelo, para establecer relaciones causa-efecto.
- *Steering* controlado: sumar `c * w_dec[j]` al residual stream y observar el desplazamiento en la preferencia de orden, útil para validar hipótesis sobre representaciones internas.
- Comparación entre escalas y familias: usar las seis variantes (Pythia 160M/410M/1.4B y OPT-BabyLM 125M/350M/1.3B) para estudiar cómo evoluciona la representación de la preferencia de orden con el tamaño y el régimen de entrenamiento.
- Auditoría de modelos base: analizar latentes muertos (de 2 a 55 según carpeta) y curvas de varianza explicada (`val_history.json`) para evaluar la calidad de la descomposición dispersa antes de usarla en estudios.
- Reproducibilidad de investigación: los ficheros `train_meta.json` y `val_history.json` permiten replicar el criterio de parada y auditar el número de tokens entrenados y los hashes del corpus.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos cuantitativos son las métricas de reconstrucción del propio SAE (varianza explicada en validación y número de latentes muertos), recogidas en la tabla de especificaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base y de la carpeta; los SAE de 24 576 latentes ocupan aproximadamente 150 MB y los de 65 536 latentes hasta ~1 GB, según indica la propia model card.
- GPU recomendadas: cualquier GPU con suficiente VRAM para el modelo base; para `pythia-1.4b` y `opt-babylm-1.3B` se recomienda al menos 8-16 GB (A100, H100, RTX 4090 o RTX 3090 son suficientes).
- Cabe en GPU de consumo: sí, para los modelos base pequenos (160M, 410M, 125M, 350M) en RTX 3060 o superiores; los de 1.3B-1.4B caben en RTX 3090/4090 con precisión FP16.
- Opciones de despliegue: `sae_lens >= 6.x` con `SAE.load_from_disk`, y `transformers` para extraer `hidden_states`; no aplica vLLM, llama.cpp, Ollama ni TGI porque no es un modelo generativo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Modelos base | d_sae | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| znhoughton/binomial-abspref-saes | SAE BatchTopK | Pythia 160M/410M/1.4B y OPT-BabyLM 125M/350M/1.3B | 24 576-65 536 | Apache 2.0 | Hugging Face |
| SAE de `sae_lens` (p. ej. `gpt2-small-res-jb`) | SAE JumpReLU/ReLU | GPT-2 small y otros | Variable | MIT/Apache según release | Hugging Face |
| SAE de Anthropic (Gemma 2) | SAE | Gemma 2 2B/9B/27B | Variable | No disponible | Investigación |

La comparativa con otros SAE públicos no está documentada en la información proporcionada; los datos de alternativas se indican solo como referencia de categoría y no provienen de la model card.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe usarse para generación, razonamiento ni tareas de NLP directas.
- Los SAE están entrenados sobre un corpus fijo de Wikipedia en inglés (98M tokens); su comportamiento fuera de ese dominio no está garantizado.
- La varianza explicada en validación varía entre 0,737 (babylm-1.3b) y 0,966 (pythia-410m), por lo que la fidelidad de la descomposición no es uniforme entre carpetas.
- Hay latentes muertos en todas las variantes (hasta 55 en pythia-410m), lo que reduce la cobertura del diccionario.
- En inferencia el número de latentes activos por token fluctúa alrededor de `k = 64` por el umbral fijo, a diferencia del BatchTopK de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero los modelos base (Pythia y OPT-BabyLM) tienen sus propias licencias que deben respetarse.
- Los SAE no se discuten en el paper citado; son artefactos separados y su validación externa es limitada.
- Riesgo de alucinación: no aplica directamente, pero cualquier conclusión interpretativa extraída de los latentes debe validarse con experimentos causales.
- Descargas y likes en el momento de la consulta: 0, lo que indica ausencia de validación comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/znhoughton/binomial-abspref-saes
- Paper citado (arXiv:2606.13993): https://arxiv.org/abs/2606.13993
- Librería `sae_lens`: https://github.com/decoderesearch/SAELens
- Modelo base EleutherAI/pythia-160m: https://huggingface.co/EleutherAI/pythia-160m
- Modelo base EleutherAI/pythia-410m: https://huggingface.co/EleutherAI/pythia-410m
- Modelo base EleutherAI/pythia-1.4b: https://huggingface.co/EleutherAI/pythia-1.4b
- Modelo base znhoughton/opt-babylm-125m-20eps-seed964: https://huggingface.co/znhoughton/opt-babylm-125m-20eps-seed964
- Modelo base znhoughton/opt-babylm-350m-20eps-seed964: https://huggingface.co/znhoughton/opt-babylm-350m-20eps-seed964
- Modelo base znhoughton/opt-babylm-1.3B-20eps-seed964: https://huggingface.co/znhoughton/opt-babylm-1.3B-20eps-seed964
