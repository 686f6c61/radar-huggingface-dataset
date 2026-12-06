# trixyL/transformerlm-ar-4k-simplestories

## Resumen

TransformerLM AR 4k SimpleStories es un checkpoint de un modelo de lenguaje autorregresivo de pequeno tamano, desarrollado por el usuario trixyL como parte del proyecto abierto transformerlm (repositorio triloy8/transformerlm en GitHub). El modelo se ha entrenado desde cero sobre el dataset SimpleStories, un corpus de historias cortas en ingles, con una ventana de contexto de 2048 tokens y un tokenizador de vocabulario reducido de 4096 entradas. Su proposito no es competir con modelos de gran escala, sino servir como artefacto reproducible para experimentacion, docencia e investigacion en entrenamiento de transformers de bajo coste.

Arquitectura y tamano son deliberadamente modestos: 12 capas, 8 cabezas de atencion, dimension de modelo de 512 y dimension de feed-forward de 1344, lo que situa el modelo en el orden de decenas de millones de parametros. El entrenamiento completo se realizo en una unica GPU NVIDIA A40 de 48 GB durante aproximadamente 24 horas, alcanzando los 60 000 pasos. El checkpoint publicado incluye pesos en safetensors, estado del optimizador y estado del generador de numeros aleatorios, lo que facilita la reanudacion exacta del entrenamiento.

La relevancia actual del modelo es fundamentalmente metodologica: demuestra un flujo completo de entrenamiento reproducible (commit fijado, configuracion de ejecucion incluida, tokenizador propio) sobre un dataset controlado. No esta pensado para produccion ni para tareas generales, sino como banco de pruebas para estudiar dinamicas de entrenamiento, tokenizacion de vocabulario pequeno y generacion de texto en dominios restringidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo (decoder-only) |
| Parametros totales | no disponible (estimado en el orden de decenas de millones a partir de d_model=512, 12 capas, d_ff=1344) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (incluye estado del optimizador y estado RNG) |

## Arquitectura y entrenamiento

El modelo es un transformer autorregresivo decoder-only con 12 capas, 8 cabezas de atencion, dimension de modelo 512 y dimension de feed-forward 1344. Emplea un tokenizador propio con vocabulario de 4096 entradas, lo que reduce el tamano de la matriz de embeddings y acelera el entrenamiento a costa de secuencias mas largas en tokens para el mismo texto. La ventana de contexto es de 2048 tokens.

El entrenamiento se realizo sobre el dataset SimpleStories (referenciado como trixyL/simplestories-4k-megatron), un corpus de historias cortas en ingles. Se completaron 60 000 pasos en una unica NVIDIA A40 de 48 GB en aproximadamente 24 horas. No se documentan en la informacion disponible el numero total de tokens procesados, la composicion exacta del dataset ni si se aplicaron fases de RLHF, DPO o ajuste supervisado. El checkpoint incluye estado del optimizador y estado RNG, y se indica el commit exacto del repositorio de entrenamiento (7ae6b9ba829a3ad37d85d2d8d201c717a423fb73), lo que permite reproducir la ejecucion.

## Capacidades

- Generacion de texto autorregresiva en ingles, orientada a narrativa corta y dominios similares al corpus de entrenamiento (SimpleStories).
- Continuacion y generacion de historias simples con coherencia local dentro de la ventana de 2048 tokens.
- Modelado de lenguaje a nivel de token con vocabulario reducido (4096 entradas).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles; no se declaran otros idiomas.
- No se documentan modos especiales (thinking, vision, audio) ni capacidades multimodales.

## Casos de uso

- Experimentacion academica en entrenamiento de transformers: el checkpoint permite reanudar el entrenamiento exacto (incluye estado del optimizador y RNG) para estudiar curvas de perdida, estabilidad y convergencia en configuraciones de bajo coste.
- Docencia en cursos de machine learning: sirve como ejemplo completo y reproducible de un pipeline de entrenamiento (dataset, tokenizador, configuracion, pesos) que cabe en una sola GPU.
- Investigacion sobre tokenizacion de vocabulario pequeno: el tokenizador de 4096 entradas permite estudiar el efecto del tamano de vocabulario en la calidad de generacion y en la longitud efectiva de contexto.
- Generacion de historias cortas sinteticas en ingles para aumentar datasets de narrativa simple o para pruebas de pipelines de datos.
- Banco de pruebas para tecnicas de inferencia (muestreo, temperatura, top-k, top-p) en modelos pequenos donde el coste computacional es minimo.
- Baseline de referencia en experimentos de escalado o de comparacion de arquitecturas, dado que la configuracion y el commit de entrenamiento estan fijados y documentados.
- Pruebas de integracion en frameworks de inferencia (por ejemplo, carga de safetensors y generacion con transformers) antes de desplegar modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamano de la arquitectura (d_model=512, 12 capas) se espera que quepa holgadamente en GPUs consumer, aunque no se documentan cifras.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; el entrenamiento se realizo en una NVIDIA A40 de 48 GB, pero la inferencia no requiere ese hardware.
- Cabe en GPU consumer: si, previsiblemente en tarjetas como RTX 3060, RTX 4060 o superiores, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: no se documentan; al publicarse en safetensors, es compatible con cargas via transformers u otras librerias que lean ese formato. No se proporcionan pesos GGUF para llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| TransformerLM AR 4k SimpleStories (trixyL) | no disponible (arquitectura pequena, 12 capas, d_model 512) | 2048 | Apache 2.0 | Hugging Face |
| Modelos tipo GPT-2 small | ~124 M | 1024 | MIT | Hugging Face |
| Modelos tipo TinyStories (variantes) | del orden de 1-30 M | variable | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a parametros estructurales y licencia.

## Limitaciones y advertencias

- Modelo de muy pequeno tamano y entrenado sobre un corpus restringido (SimpleStories); la calidad de generacion fuera de ese dominio sera limitada.
- Riesgo alto de alucinacion y de incoherencia en textos largos o complejos.
- Solo soporta ingles; no se declaran capacidades multilingues.
- Ventana de contexto de 2048 tokens, insuficiente para tareas que requieran contexto largo.
- No se documentan evaluaciones de sesgo; al entrenarse sobre historias sinteticas o curadas, los sesgos dependeran del dataset de origen.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de benchmarks y de garantias de calidad desaconseja su uso en produccion sin validacion previa.
- El checkpoint incluye estado del optimizador y RNG, lo que incrementa el tamano del repositorio (29.9 GB) y no es necesario para inferencia.
- No se proporcionan pesos cuantizados ni formatos alternativos, lo que puede complicar el despliegue en entornos sin soporte de safetensors.

## Enlaces

- Hugging Face: https://huggingface.co/trixyL/transformerlm-ar-4k-simplestories
- Repositorio de entrenamiento: https://github.com/triloy8/transformerlm
- Commit de reproducibilidad: https://github.com/triloy8/transformerlm/commit/7ae6b9ba829a3ad37d85d2d8d201c717a423fb73
- Dataset: https://huggingface.co/datasets/trixyL/simplestories-4k-megatron
