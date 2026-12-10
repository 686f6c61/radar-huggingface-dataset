# NihalGazi/IsoLM-WT103-Pure-4L

## Resumen

IsoLM-WT103-Pure-4L es un modelo de lenguaje de tipo base, muy pequeno (14,4 millones de parametros entrenables), desarrollado por el usuario NihalGazi y publicado bajo licencia MIT. Se enmarca en la familia IsoLM (Isotropic Language Model), una propuesta experimental que sustituye las matrices de embedding de vocabulario y de proyeccion softmax aprendidas (tipicamente de dimension V x d) por una variedad contrastiva compartida y blanqueada mediante ZCA, derivada de representaciones congeladas del modelo google/embeddinggemma-2. El objetivo declarado es habilitar la insercion zero-shot de vocabulario fuera de lista (OOV, out-of-vocabulary) sin reentrenar la cabeza de salida.

El modelo se entrena sobre WikiText-103 (aproximadamente 10 millones de tokens) con un vocabulario de 30.000 palabras y una arquitectura transformer compacta de 4 capas (d_model=512, 8 cabezas, d_ff=1408, RoPE, SwiGLU y RMSNorm). Su relevancia es fundamentalmente de investigacion: explora si es posible desacoplar el lexico del modelo y anclar la generacion en un espacio geometrico preentrenado, lo que permitiria ampliar el vocabulario sin coste de reentrenamiento. No es un modelo orientado a produccion ni a tareas generales.

Los resultados reportados por el autor son modestos y coherentes con su tamano: perplejidad de validacion de 61,61 sobre el conjunto de WikiText-103, precision top-1 del 32,61 % y top-5 del 53,99 %, con una perplejidad muy elevada (12.821,67) en palabras raras. El modelo cabe en menos de 2 GB de VRAM durante el entrenamiento (peak_vram_gb de 1,98) y se entreno en unos 1.808 segundos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder de 4 capas (RoPE + SwiGLU + RMSNorm), con embeddings isotropicos ZCA derivados de google/embeddinggemma-2 |
| Parametros totales | 14.392.833 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible (entrenado sobre WikiText-103, predominantemente ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

IsoLM sustituye las dos matrices lexicas convencionales (embedding de entrada V x d y proyeccion softmax de salida V x d) por una representacion geometrica compartida: una variedad contrastiva blanqueada con ZCA construida a partir de las representaciones congeladas de google/embeddinggemma-2. El cuerpo del modelo es un transformer decoder de 4 capas con d_model=512, 8 cabezas de atencion, d_ff=1408, RoPE para codificacion posicional, SwiGLU como activacion y RMSNorm. La variante se denomina `pure_eg2` y el vocabulario geometrico (`geom`) incluye la transformacion ZCA guardada, lo que permite anadir palabras nuevas en inferencia (insercion OOV zero-shot) sin reentrenar.

El entrenamiento se realizo sobre WikiText-103 con unos 10 millones de tokens y un vocabulario de 30.000 palabras, en 1.807,9 segundos con un pico de 1,98 GB de VRAM. No se documenta en la informacion disponible el uso de RLHF, DPO ni fases de alineacion; se trata de un modelo base entrenado con objetivo de modelado de lenguaje autoregresivo. La innovacion tecnica central es el desacoplamiento del lexico respecto a los parametros del modelo, apoyado en un espacio de embeddings preentrenado y congelado.

## Capacidades

- Generacion de texto autoregresiva a nivel de palabra (tokenizacion por palabras mediante `tokenize_words`/`detokenize_words`).
- Insercion zero-shot de vocabulario fuera de lista (OOV) gracias a la variedad geometrica ZCA guardada.
- Modelado de lenguaje base: no se documenta ajuste por instrucciones ni modo de razonamiento.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues no disponibles (entrenamiento sobre corpus predominantemente en ingles).
- No se documentan capacidades de vision, audio ni thinking mode.

## Casos de uso

- Investigacion sobre embeddings lexicos: permite experimentar con la hipotesis de que un espacio geometrico preentrenado puede sustituir matrices de vocabulario aprendidas, comparando perplejidad frente a arquitecturas con embedding convencional del mismo tamano.
- Pruebas de expansion de vocabulario sin reentrenamiento: el autor documenta la insercion OOV zero-shot, util para estudiar como se comporta un modelo al anadir palabras nuevas en inferencia y medir el impacto en la distribucion de salida.
- Reproduccion de experimentos academicos: con 14,4 M de parametros y un entrenamiento de ~30 minutos en una sola GPU, sirve como banco de pruebas de bajo coste para tecnicas de blanqueado ZCA y embeddings isotropicos.
- Educacion y divulgacion: modelo lo bastante pequeno (repo de 0,1 GB) para ejecutarse en portatil y explicar el funcionamiento interno de un transformer con vocabulario geometrico.
- Generacion de texto de dominio limitado: dado su entrenamiento en WikiText-103, puede emplearse para completar frases en estilo enciclopedico en ingles, siempre con expectativas de calidad bajas (perplejidad ~61).
- Analisis de robustez ante palabras raras: la metrica `rare_ppl` de 12.821,67 lo convierte en un caso de estudio sobre el comportamiento de modelos pequenos con vocabulario poco frecuente.

## Benchmarks y rendimiento

Metricas reportadas por el autor en la model card (nombre del experimento: `P3_WT10M_PureWordEG2_4L_d512`):

| Metrica | Valor |
|---|---|
| Parametros | 14.392.834 |
| Pico de VRAM en entrenamiento | 1,98 GB |
| Tiempo de entrenamiento | 1.807,9 s |
| Perdida de validacion | 4,1208 |
| Perplejidad | 61,61 |
| Perplejidad solo palabras vistas | 66,59 |
| Perplejidad palabras raras | 12.821,67 |
| Precision top-1 | 32,61 % |
| Precision top-5 | 53,99 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el modelo pesa 14,4 M de parametros (repo de 0,1 GB), por lo que cabe holgadamente en cualquier GPU consumer con 4 GB o mas, e incluso en CPU.
- GPU recomendadas: cualquier GPU moderna (RTX 3060, RTX 4090, A100, H100); el entrenamiento reportado uso un pico de 1,98 GB de VRAM, por lo que una GPU de gama media es suficiente.
- Cabe en GPU consumer: si, en practicamente todas (incluso integradas con suficiente memoria compartida).
- Opciones de despliegue: la model card usa la libreria propia `isolm` con `IsoLM.from_pretrained(...)`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, dado el caracter experimental del formato lexico.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (modelos base de ~14 M de parametros con vocabulario geometrico). Como referencia de orden de magnitud, los modelos de lenguaje pequenos convencionales de ese rango de parametros no son directamente comparables porque IsoLM introduce un esquema de embedding distinto; no se dispone de datos de rendimiento de alternativas en la informacion disponible.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no debe usarse como asistente conversacional ni para seguir instrucciones.
- Calidad de generacion limitada: perplejidad de 61,61 y precision top-1 del 32,61 % indican un modelado de lenguaje debil, propio de un modelo de 14 M de parametros entrenado con 10 M de tokens.
- Rendimiento muy pobre en palabras raras (perplejidad de 12.821,67): la insercion OOV zero-shot es una capacidad experimental, no una garantia de calidad.
- Sesgos conocidos: no documentados, pero al entrenarse sobre WikiText-103 (texto enciclopedico en ingles) hereda los sesgos de ese corpus.
- Riesgo de alucinacion: alto en cualquier uso generativo, dado el bajo rendimiento reportado.
- Limitaciones de idioma: el corpus de entrenamiento es predominantemente ingles; el soporte multilingue no esta documentado.
- Longitud de contexto: no documentada; no debe asumirse una ventana amplia.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo depende de representaciones derivadas de google/embeddinggemma-2; conviene revisar los terminos de ese modelo base antes de un uso comercial.
- Dependencia de la libreria `isolm`: el formato lexico geometrico no es compatible con ecosistemas estandar (transformers, llama.cpp), lo que limita su integracion en produccion.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NihalGazi/IsoLM-WT103-Pure-4L
- Modelo base: https://huggingface.co/google/embeddinggemma-2
