# siraw/AmharicGPT-Small

## Resumen

AmharicGPT-Small es un modelo de lenguaje a nivel de caracter para amárico, desarrollado desde cero por el autor independiente siraw. Se trata de un transformer causal de arquitectura propia, con 6 capas, 6 cabezas de atención y una dimensión de modelo de 192, entrenado sobre aproximadamente 99,4 millones de caracteres procedentes de noticias y de Wikipedia en amárico. Su ventana de contexto es de 256 caracteres y su vocabulario consta de 397 tokens de carácter.

El modelo se presenta explícitamente como una línea base educativa y de referencia para experimentos de investigación sobre modelos pequeños en amárico, no como un asistente conversacional. Su relevancia radica en que documenta de forma reproducible todo el proceso de entrenamiento (configuración, pérdida de validación, métricas de coherencia y repetición) para un idioma con recursos limitados como el amárico.

La model card advierte que el modelo no está afinado para instrucciones y que no debe emplearse para preguntas fácticas, chatbots, traducción ni usos críticos de seguridad. La discrepancia entre el número de parámetros declarado en la model card (2.867.712) y el metadato del Hub (5.227.008) debe tenerse en cuenta al evaluar el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only de arquitectura propia (no compatible con transformers) |
| Parametros totales | 2.867.712 según la model card; 5.227.008 según el metadato del Hub |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 caracteres |
| Tipos de cuantizacion | No disponible (pesos en safetensors en precisión de entrenamiento; no se documentan cuantizaciones) |
| Idiomas soportados | Amárico (código `am`) |
| Licencia | MIT (modelo); datos de entrenamiento CC-BY-4.0 y Apache-2.0 |
| Formato de pesos | safetensors (archivo `model.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un transformer causal decoder-only a nivel de carácter con 6 capas, 6 cabezas de atención y dimensión de modelo 192. El vocabulario tiene 397 tokens de carácter, con `UNK=0` y `EOS=1`. La implementación es en PyTorch con código propio (`model.py`, `inference.py`), por lo que no es compatible con `AutoModelForCausalLM` ni con el widget de inferencia de Hugging Face.

El entrenamiento se realizó desde cero durante 15.000 pasos con batch de 32, optimizador AdamW (beta2=0.95, weight decay=0.1), recorte de gradiente de 1.0, 200 pasos de warmup y decaimiento coseno de 3e-4 a 3e-5, en aproximadamente 29 minutos sobre una GPU T4. Los datos proceden en un 70% del dataset `rasyosef/amharic-news-category-classification` (CC-BY-4.0) y en un 30% de `addisai/wikipedia-amharic` (Apache-2.0), sumando unos 99,4 millones de caracteres. El checkpoint publicado corresponde al paso 14.000, con pérdida de validación de 1,7759, BPC de 2,562 y perplejidad por carácter de 5,91. No se documenta RLHF ni DPO.

## Capacidades

- Generación de texto a nivel de carácter en amárico, con continuaciones de hasta 256 caracteres de contexto.
- Modelado de lenguaje autoregresivo para experimentos de investigación y reproducibilidad.
- Generación con control de temperatura (se documentan evaluaciones a T=0,7 y T=1,0).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No es multilingüe: solo amárico.
- No dispone de modo de razonamiento (thinking), visión, audio ni otras modalidades.
- No está afinado para instrucciones: no responde a preguntas ni sigue directrices.

## Casos de uso

- Línea base educativa para modelado de lenguaje en amárico: sirve para enseñar y comparar el entrenamiento desde cero de un LM a nivel de carácter, con métricas reproducibles (BPC, perplejidad, coherencia).
- Referencia de reproducibilidad: el repositorio incluye configuración, código de inferencia y métricas, lo que permite replicar el entrenamiento en una GPU T4 en menos de media hora.
- Experimentos de investigación sobre modelos pequeños en amárico: útil como punto de partida para estudiar tokenización a nivel de carácter, sesgos de registro o escalado en idiomas de bajos recursos.
- Generación de continuaciones de texto de estilo periodístico: dado que el 70% de los datos son noticias, puede producir fragmentos con registro informativo, aunque sin garantía factual.
- Evaluación de métricas de repetición y memorización: el modelo documenta 0/10 en memorización y 0,068 en repetición de 4-gramas, lo que lo hace útil como caso de estudio de estas métricas.
- Prototipado de pipelines de inferencia personalizados: al no ser compatible con transformers, sirve para probar integraciones con código PyTorch propio y `huggingface_hub.snapshot_download`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí reporta métricas internas de entrenamiento y evaluación:

| Metrica | Valor |
|---|---|
| Perdida de validacion (step 14.000) | 1,7759 |
| BPC | 2,562 |
| Perplejidad por caracter | 5,91 |
| Memorizacion | 0/10 |
| Repeticion de 4-gramas | 0,068 |
| Coherencia (T=0,7) | 6/12 |
| Coherencia (T=1,0) | 5/12 |

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida, inferior a 1 GB, dado que el modelo tiene entre 2,87 y 5,23 millones de parámetros; no se documenta una cifra oficial.
- GPU recomendadas: cualquier GPU consumer es suficiente; el entrenamiento se realizó en una NVIDIA T4 en unos 29 minutos.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, etc.) e incluso en CPU.
- Opciones de despliegue: no es compatible con vLLM, TGI, llama.cpp, Ollama ni transformers; requiere el código PyTorch propio del repositorio (`inference.py` con `load_model` y `generate_text`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas con modelos comparables en la información proporcionada. Como referencia cualitativa, se trata de un modelo de menos de 6 millones de parámetros, a nivel de carácter, de un solo idioma y con contexto de 256 caracteres, por lo que no es directamente comparable con modelos multilingües de miles de millones de parámetros.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| AmharicGPT-Small | 2,87M (model card) / 5,23M (Hub) | 256 caracteres | MIT | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgo de registro: los datos de entrenamiento son mayoritariamente noticias, lo que condiciona el estilo de las generaciones.
- Contexto muy corto: 256 caracteres, aproximadamente 3 o 4 frases.
- Sin fundamento factual: los nombres y las fechas se alucinan.
- Repetición a temperaturas bajas.
- Aparición de caracteres raros a T=1,0.
- No está afinado para instrucciones.
- Capacidad limitada: 2,87 millones de parámetros es una escala insuficiente para tareas complejas.
- No es compatible con transformers, por lo que no funciona con el widget de inferencia de Hugging Face ni con `AutoModelForCausalLM`.
- Restricciones de licencia: el modelo es MIT, pero el dataset de noticias es CC-BY-4.0 y exige atribución; el de Wikipedia es Apache-2.0.
- Discrepancia entre el número de parámetros de la model card y el metadato del Hub, que debe verificarse antes de usarlo en producción.
- No apto para preguntas fácticas, chatbots, traducción ni usos críticos de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/siraw/AmharicGPT-Small
- GitHub: https://github.com/siraw21/AmharicGPT-Small
- Dataset de noticias: https://huggingface.co/datasets/rasyosef/amharic-news-category-classification
- Dataset de Wikipedia en amárico: https://huggingface.co/datasets/addisai/wikipedia-amharic
