# NihalGazi/IsoLM-TinyStories-4L

## Resumen

IsoLM-TinyStories-4L es un modelo de lenguaje compacto de 8,2 millones de parametros entrenado por NihalGazi sobre el dataset TinyStories. Su particularidad es que sustituye las matrices de embedding de vocabulario aprendidas (tipicamente de dimension V x d) y la matriz de proyeccion del softmax por una variedad contrastiva compartida y blanqueada con ZCA, derivada de las representaciones congeladas de google/embeddinggemma-2. Esta tecnica, que el autor denomina IsoLM (Isotropic Language Model), busca que los embeddings de palabras sean isotropicos y reutilizables, lo que permite ampliar el vocabulario de forma zero-shot sin reentrenar la cabeza de salida.

El modelo tiene 4 capas transformer con d_model=384, 6 cabezas de atencion, d_ff=1024, RoPE, SwiGLU y RMSNorm, y una variante de cabeza denominada adapter_vocab_bias con funcion de similitud coseno. El vocabulario es a nivel de palabra con 14.593 entradas y se entrena en aproximadamente 18 minutos (1.080,8 segundos) sobre TinyStories.

Es relevante como prueba de concepto de una arquitectura alternativa de embeddings para modelos pequenos: el autor reporta que supera a lineas base con el doble de parametros en la tarea de generacion de historias simples, con una perplejidad de validacion de 6,69. No obstante, se trata de un modelo de investigacion con cero descargas y sin pipeline declarado, orientado a experimentacion, no a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (4 capas, d_model=384, 6 cabezas, d_ff=1024, RoPE + SwiGLU + RMSNorm) |
| Parametros totales | 8.228.994 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (entrenado sobre TinyStories, corpus en ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 4 capas con normalizacion RMSNorm, activacion SwiGLU y embeddings posicionales rotatorios (RoPE). La innovacion principal reside en la cabeza de salida y en el esquema de embeddings: en lugar de aprender una matriz V x d independiente para la entrada y otra para el softmax, IsoLM comparte una representacion derivada de un banco de conceptos construido a partir de google/embeddinggemma-2 congelado. Dicha representacion se blanquea con una transformacion ZCA para hacerla isotropica y se usa como manifold contrastivo comun. La cabeza es de tipo adapter_cosine, con un adaptador y un sesgo de vocabulario (variante adapter_vocab_bias).

El entrenamiento se realizo sobre TinyStories con un vocabulario a nivel de palabra de 14.593 entradas. El autor reporta un tiempo de entrenamiento de 1.080,8 segundos, una perdida de validacion de 1,9008 y una perplejidad de validacion de 6,69. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO. La transformacion ZCA se guarda junto con el modelo (campo geom), lo que habilita la expansion de vocabulario zero-shot: palabras fuera del vocabulario original pueden proyectarse al mismo espacio sin reentrenar la cabeza.

## Capacidades

- Generacion de texto narrativo simple: el modelo esta entrenado sobre TinyStories y produce cuentos cortos con vocabulario y sintaxis basicos.
- Prediccion de siguiente palabra con cabeza de similitud coseno (top-1 y top-5 reportados por el autor).
- Expansion de vocabulario zero-shot: al conservar la transformacion ZCA, permite incorporar palabras nuevas al espacio de embeddings sin reentrenar.
- Embeddings isotropicos reutilizables: la representacion compartida puede emplearse como espacio latente de palabras.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue; el corpus de entrenamiento es en ingles.
- No se documenta modo thinking, vision ni audio.

## Casos de uso

- Experimentacion academica con esquemas de embeddings alternativos: el modelo sirve como banco de pruebas reproducible (18 minutos de entrenamiento) para comparar cabezas de softmax tradicionales frente a cabezas coseno sobre manifold isotropico.
- Generacion de cuentos infantiles sinteticos: dado su entrenamiento en TinyStories, puede producir narrativas cortas y controladas para aumentar datasets de investigacion sobre coherencia en modelos pequenos.
- Prueba de expansion de vocabulario zero-shot: un investigador puede anadir palabras nuevas mediante la transformacion ZCA guardada y medir el impacto en perplejidad sin reentrenar.
- Estudio de isotropia de embeddings: el modelo permite analizar como afecta el blanqueamiento ZCA a la geometria del espacio de palabras en modelos de menos de 10 millones de parametros.
- Docencia y divulgacion: por su tamano (8,2 M de parametros) y su licencia MIT, es adecuado para demostrar el funcionamiento interno de un transformer en cursos y talleres.
- Baseline ligero para tareas de lenguaje controlado: puede emplearse como referencia en experimentos de destilacion o comparacion de arquitecturas en entornos con recursos muy limitados.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las metricas internas del autor sobre TinyStories, no benchmarks estandar:

| Metrica | Valor |
|---|---|
| Perdida de validacion | 1,9008 |
| Perplejidad de validacion | 6,69 |
| Precision top-1 | 55,98 % |
| Precision top-5 | 81,91 % |
| Perplejidad sobre contenido | 16,7 |
| Perplejidad sobre palabras raras | 5.677,34 |
| Tiempo de entrenamiento | 1.080,8 s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (8,2 M de parametros, aproximadamente 33 MB de pesos) y del orden de decenas de MB en fp16; el repositorio completo ocupa 0,1 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU; el modelo es trivial en terminos de memoria.
- Cabe en cualquier GPU consumer y en CPU sin dificultad.
- Opciones de despliegue: la model card solo documenta el uso mediante la libreria `isolm` (clase `IsoLM.from_pretrained`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al no haber pesos GGUF no es desplegable directamente en esos runners.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| IsoLM-TinyStories-4L | 8,2 M | no disponible | MIT | Embeddings isotropicos compartidos, cabeza coseno |
| GPT-2 small | 124 M | 1.024 tokens | MIT | Transformer clasico con softmax aprendido |
| TinyLlama-1.1B | 1,1 B | 2.048 tokens | Apache 2.0 | Transformer decoder-only estandar |
| SmolLM-135M | 135 M | 2.048 tokens | Apache 2.0 | Transformer decoder-only estandar |

La comparativa es orientativa: IsoLM-TinyStories-4L es dos ordenes de magnitud menor que las alternativas y esta especializado en TinyStories, por lo que no es directamente comparable en benchmarks generales. No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion con cero descargas y cero likes: no hay validacion externa de su comportamiento.
- Entrenado exclusivamente sobre TinyStories, un corpus de cuentos infantiles en ingles; su vocabulario y dominio son muy limitados y no generaliza a otros registros.
- La perplejidad sobre palabras raras es muy alta (5.677,34), lo que indica un mal comportamiento con vocabulario poco frecuente.
- Riesgo elevado de alucinacion y de generar texto incoherente fuera del dominio de entrenamiento.
- No se documentan sesgos conocidos, pero al derivar de google/embeddinggemma-2 puede heredar sesgos de ese modelo base.
- No se documenta la longitud de contexto soportada, lo que impide planificar usos con prompts largos.
- La licencia MIT permite uso comercial, pero el modelo no esta pensado para produccion y carece de soporte de runners estandar.
- Depende de la libreria `isolm` para cargar los pesos y de la transformacion ZCA guardada; sin ella, los safetensors no son directamente utilizables con transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NihalGazi/IsoLM-TinyStories-4L
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- No se han encontrado en la informacion disponible enlaces a papers, blogs, repositorios o demos adicionales.
