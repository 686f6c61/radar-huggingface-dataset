# zhangzhiyang123/lora-adapter-CS_mech

## Resumen

Repositorio de adaptadores LoRA (PEFT) entrenados sobre `Qwen/Qwen3-4B-Base` para experimentos controlados de post-entrenamiento en el marco de un manuscrito de interpretabilidad mecanística titulado *Competing evidence converges on a single grouped-query attention key-value group that mediates answer selection in a language model*. El objetivo no es ofrecer un modelo de propósito general, sino proporcionar los pesos exactos de todos los brazos experimentales (A, B, C, D, D2, D3 y los brazos de dosis G25/G50/G75) en multiples semillas y pasos de entrenamiento, de modo que los resultados del estudio sean reproducibles.

El repositorio contiene 498 adaptadores LoRA: brazos A, B, C y D con doce semillas cada uno (336), D2 con seis semillas (42) y D3 con doce semillas (84), cada uno en siete pasos de entrenamiento, más los tres brazos de dosis con tres semillas en cuatro pasos (36). Todos los adaptadores se entrenaron con idéntico script, hiperparámetros y orden de datos dentro de cada semilla, variando únicamente la composición del conjunto de datos de corrección.

Es relevante ahora porque documenta de forma granular cómo distintos tipos de datos de corrección (reparación verdadera, reparación simulada, reparación incorrecta o reparación incorrecta con atributos del mismo dominio) afectan al comportamiento del modelo, y permite a otros investigadores reproducir o extender el análisis con los mismos checkpoints verificables mediante hashes SHA-256.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (PEFT) sobre transformer decoder-only Qwen3 (base: `Qwen/Qwen3-4B-Base`) |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen3-4B-Base tiene 4.000 millones de parámetros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (depende del modelo base) |
| Tipos de cuantizacion | No disponible (los adaptadores se publican en bfloat16; la cuantización depende del despliegue del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | MIT para los adaptadores y el código; el modelo base `Qwen/Qwen3-4B-Base` se distribuye bajo Apache-2.0 |
| Formato de pesos | `adapter_model.safetensors` y `adapter_config.json` (PEFT/LoRA) |

Otros parámetros de entrenamiento del adaptador:

| Parametro | Valor |
|---|---|
| Rango LoRA | 32 |
| Alpha | 64 |
| Dropout | 0,05 |
| Módulos objetivo | `q`, `k`, `v`, `o`, `gate`, `up`, `down` |
| Optimizador | AdamW, learning rate 1e-4, schedule coseno |
| Batch efectivo | 32 |
| Pasos | 1.000 (aproximadamente 8 épocas sobre 4.000 muestras) |
| Precisión | bfloat16 |
| Tamaño del repositorio | 131,6 GB |

## Arquitectura y entrenamiento

Cada adaptador es un LoRA de rango 32 y α = 64 aplicado sobre las proyecciones `q`, `k`, `v`, `o`, `gate`, `up` y `down` de `Qwen/Qwen3-4B-Base`, un transformer decoder-only con atención grouped-query. El entrenamiento se realizó en formato de chat con el script `analysis/rev1/train_lora.py` (idéntico a `posttraining/train/train_lora.py` salvo por los nombres de brazo añadidos), usando AdamW, learning rate 1e-4, schedule coseno, batch efectivo de 32 y 1.000 pasos, lo que equivale a unas ocho épocas sobre 4.000 muestras en bfloat16.

El diseño experimental es la innovación principal: dentro de cada semilla, los brazos B, C, D, D2, D3 y los brazos de dosis comparten la misma mitad general del conjunto de datos, los mismos prompts de usuario en la mitad de corrección, la misma inicialización LoRA y el mismo orden de datos. Solo cambia la naturaleza del objetivo de corrección: reparación verdadera (B), reparación simulada que señala una afirmación correcta y la sustituye por un atributo erróneo (C), reparación incorrecta del mismo error señalado (D), reparación incorrecta con atributo del mismo dominio (D2, brazo D′ en el artículo) y reparación incorrecta con frecuencia de objetivo emparejada a B (D3, brazo D″). Los brazos de dosis G25/G50/G75 mezclan el 25, 50 y 75 % de objetivos de reparación verdadera con reparaciones simuladas. Los datos se regeneran exactamente con `posttraining/data/make_sft_arms.py --seed N` y los scripts `make_arm_d.py`, `make_arm_d2.py` y `make_arm_d3.py`.

## Capacidades

- Generación de texto en formato de chat sobre el modelo base Qwen3-4B-Base.
- Los adaptadores están diseñados para el modo no-thinking del chat template, según el código de re-evaluación del repositorio.
- No se documentan capacidades específicas adicionales (tool calling, visión, audio, agentes) en la información proporcionada; dependen del modelo base.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Uso previsto: análisis de interpretabilidad mecanística y replicación de experimentos de post-entrenamiento controlado, no despliegue como asistente general.

## Casos de uso

- Replicación de experimentos de interpretabilidad: cargar un adaptador concreto (por ejemplo `original/B_true_repair/seed1/step_1000`) mediante `PeftModel.from_pretrained` y `merge_and_unload()`, y ejecutar el código de re-escaneo `analysis/p0/p0_3_rescan.py` o `analysis/rev1/rev1_rescan.py` para reproducir las curvas de selección de respuesta del manuscrito.
- Estudio de curvas de dosis-respuesta: comparar los brazos G25, G50 y G75 en los pasos 100, 200, 500 y 1000 para medir cómo la proporción de reparaciones verdaderas frente a simuladas modula el comportamiento del modelo.
- Análisis de robustez frente a datos de corrección erróneos: usar los brazos D, D2 y D3 para evaluar hasta qué punto una reparación incorrecta (con atributo de otro dominio, del mismo dominio o con frecuencia emparejada) degrada o redirige la selección de respuesta.
- Verificación de integridad de checkpoints: el archivo `MANIFEST.json` incluye el SHA-256 de los pesos de cada adaptador y un identificador del archivo de datos de entrenamiento, lo que permite auditar que un checkpoint corresponde exactamente a la configuración declarada.
- Investigación sobre atención grouped-query: los adaptadores permiten intervenir sobre un modelo con atención GQA y analizar qué grupo de claves-valores media la selección de respuesta, tal como plantea el manuscrito.
- Docencia y formación en post-entrenamiento: el repositorio sirve como ejemplo reproducible de un diseño experimental con brazos emparejados por semilla, inicialización y orden de datos, útil para enseñar metodología de evaluación controlada de LoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio no incluye tablas de MMLU, HumanEval, GSM8K ni métricas equivalentes; su propósito es experimental y los resultados del estudio se describen en el manuscrito asociado, no en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA en sí ocupa una fracción pequeña del modelo base; el requisito dominante es el de `Qwen/Qwen3-4B-Base` en bfloat16 (aproximadamente 8 GB de pesos) más la caché KV. No se proporcionan cifras oficiales en la información disponible.
- GPU recomendadas: no disponibles en la información proporcionada; por el tamaño del modelo base, cabría en GPUs consumer de gama alta con suficiente VRAM, aunque no se confirma en la documentación.
- Opciones de despliegue: carga mediante `transformers` (AutoModelForCausalLM) y `peft` (PeftModel), con `merge_and_unload()` para fusionar el adaptador. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI para estos adaptadores.
- Software de referencia: Python 3.12, PyTorch 2.6.0 (CUDA 12.4), Transformers 4.57.0, PEFT 0.21.2.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (repositorios de adaptadores LoRA para interpretabilidad mecanística sobre Qwen3-4B-Base).

## Limitaciones y advertencias

- No es un modelo de propósito general: los adaptadores están entrenados para un experimento concreto de post-entrenamiento controlado y su uso fuera de ese contexto no está validado.
- Sesgos conocidos: no disponibles en la información proporcionada; hereda los del modelo base Qwen3-4B-Base.
- Riesgo de alucinación: no evaluado en la información disponible; aplican las advertencias del modelo base.
- Limitaciones de contexto o idioma: no disponibles; dependen del modelo base.
- Restricciones de licencia: los adaptadores y el código son MIT, pero su uso requiere `Qwen/Qwen3-4B-Base`, distribuido bajo Apache-2.0; esa licencia gobierna el modelo base y cualquier modelo fusionado resultante.
- Caveat de producción: el repositorio ocupa 131,6 GB y contiene 498 checkpoints; hay que seleccionar el subdirectorio concreto (`<grupo>/<brazo>/seed<N>/step_<SSSS>`) al cargar, no la raíz del repositorio.
- La evaluación del repositorio se realiza en modo no-thinking del chat template; el comportamiento en modo thinking no está documentado.
- Los adaptadores se entrenaron en bfloat16; no se documentan versiones cuantizadas ni su impacto en el rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/zhangzhiyang123/lora-adapter-CS_mech
- Repositorio de código: https://github.com/zzy123222/CS_mech (etiqueta `v1.0-submission`, commit `1b3d0ff`; etiqueta `v2.12-revision`, commit `eb014d368bfc20615446254f48b2ae3453109667`)
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
