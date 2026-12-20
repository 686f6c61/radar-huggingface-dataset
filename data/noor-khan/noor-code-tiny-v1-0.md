# Noor-Khan/noor-code-tiny-v1.0

## Resumen

Noor Code Tiny v1.0 es un transformer decoder-only a nivel de caracter de 14.469.120 parametros desarrollado por Noorullah Zamindar (perfil Noor-Khan) dentro de su portfolio de modelos pequenos. Se ha entrenado desde cero (inicializacion aleatoria, sin pesos preentrenados ni fine-tuning) sobre el codigo fuente de la biblioteca estandar de Python 3.13.18. El objetivo no es actuar como asistente de programacion, sino aprender las estadisticas superficiales de Python a nivel de caracter.

El modelo emplea una arquitectura transformer pre-norm de 8 bloques con d_model 384, 6 cabezas de atencion, contexto de 512 caracteres y un vocabulario fijo de 99 tokens (caracteres ASCII imprimibles, `<unk>`, `<file>`, salto de linea y tabulador). Al ser character-level, no depende de tokenizador y no tiene sorpresas de vocabulario fuera de rango, a costa de dedicar gran parte de su capacidad a la ortografia.

Su relevancia es principalmente educativa y de investigacion: sirve como referencia reproducible de entrenamiento from-scratch, con metricas reales sobre un split por fichero y sin contaminacion entre train y validacion. No esta pensado para uso en produccion como generador de codigo funcional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only pre-norm, 8 bloques, d_model 384, 6 cabezas, GELU MLP, dropout 0.1, cabeza de salida no atada (untied) |
| Parametros totales | 14.469.120 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 caracteres |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizaciones) |
| Idiomas soportados | code (Python, a nivel de caracter) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 0.1 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con 8 bloques pre-norm, dimension de modelo 384, 6 cabezas de atencion, posiciones aprendidas (no RoPE ni ALiBi), MLP con activacion GELU, dropout 0.1 y cabeza de salida no atada al embedding de entrada. El vocabulario es fijo de 99 tokens: `<unk>`, `<file>`, salto de linea, tabulador y caracteres ASCII imprimibles. La longitud de contexto es de 512 caracteres.

El entrenamiento se realizo desde cero con AdamW, learning rate 0.0006 con warmup de 200 pasos seguido de decaimiento coseno, batch 32 x 512, precision mixta, gradient clipping 1.0 y 4000 pasos totales. El tiempo de entrenamiento fue de 771,3 segundos en una Tesla T4. El checkpoint enviado es el de mejor perdida de validacion (paso 4000 de 4000). Los datos provienen de los ficheros `.py` de la biblioteca estandar de Python 3.13.18 (Python Software Foundation License), excluyendo tests, IDLE, turtledemo y algunos paquetes de tooling: 487 ficheros de entrenamiento (9.351.670 caracteres) y 54 de validacion (1.218.126 caracteres), con split por fichero y semilla 42, de modo que ningun fichero aparece en ambos lados. No se documenta RLHF, DPO ni tecnicas de alineacion.

## Capacidades

- Generacion de texto a nivel de caracter imitando el estilo de la biblioteca estandar de Python (codigo limpio, muy comentado, con docstrings).
- Modelado de lenguaje autoregresivo con contexto de 512 caracteres.
- No dispone de tokenizador externo: el vocabulario es fijo y cubre ASCII imprimible, `<unk>`, `<file>`, salto de linea y tabulador.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No es multilingue: solo Python, y solo a nivel de caracter.
- No dispone de modo de razonamiento (etiquetas think), vision, audio ni otras modalidades.
- El autor advierte explicitamente de que no es un asistente de programacion y de que las muestras generadas no deben esperarse ejecutables.

## Casos de uso

- Docencia y formacion sobre transformers: el modelo sirve como ejemplo minimo y reproducible de entrenamiento from-scratch con codigo y metricas publicadas, adecuado para explicar tokenizacion character-level, pre-norm y decaimiento coseno en un curso o taller.
- Investigacion en modelos character-level: permite estudiar el compromiso entre capacidad dedicada a ortografia y modelado de estructura sintactica en un regimen de 14 M de parametros y 9,35 M de caracteres de entrenamiento.
- Analisis de estilos de codigo: al haberse entrenado sobre stdlib de Python, puede usarse para generar ejemplos sinteticos con el estilo caracteristico de esa base (comentarios densos, docstrings extensos) en tareas de aumento de datos o estudios de estilo.
- Baseline de referencia: sus metricas de validacion (loss 0.7323 nats/char, perplejidad 2.0798) sirven como linea base para comparar experimentos propios de modelos pequenos entrenados sobre el mismo corpus.
- Pruebas de infraestructura de inferencia: por su tamano (0.1 GB de repo) y contexto corto, es util para validar pipelines de carga de safetensors, generacion autoregresiva y evaluacion de perplejidad en entornos de desarrollo.
- Experimentos de decodificacion: con temperatura 0.8 y top-k 40 (configuracion usada en `samples.txt`) permite estudiar el efecto de hiperparametros de muestreo en modelos character-level.
- Deteccion de fuga de datos en splits: el split por fichero con semilla 42 y la publicacion de los nombres de validacion en `metrics.json` lo convierten en un caso de estudio para metodologias de evaluacion sin contaminacion.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Validation loss (ficheros held-out) | 0.7323 nats/char |
| Validation perplexity | 2.0798 |
| Mejor paso | 4000 de 4000 |
| Tiempo de entrenamiento | 771,3 s en Tesla T4 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las unicas metricas reportadas son las de validacion sobre el split held-out descrito.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (14,47 M de parametros, ~58 MB de pesos) y del orden de decenas de MB en fp16/bf16; el repo completo ocupa 0,1 GB.
- GPU recomendadas: cualquier GPU consumer moderna es sobrada; el propio autor entreno en una Tesla T4 en 771,3 s.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM (GTX 1050, RTX 2060, RTX 3060, RTX 4090, etc.), e incluso en CPU.
- Opciones de despliegue: carga directa con PyTorch y safetensors; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y al ser character-level con vocabulario propio de 99 tokens no es directamente compatible con stacks estandar sin adaptacion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por tamano y contexto (512 caracteres) se espera baja latencia en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia cualitativa, los modelos character-level de codigo de este rango (decenas de millones de parametros, entrenados from-scratch sobre stdlib) no cuentan con benchmarks publicados comparables; se indica "no disponible".

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Noor Code Tiny v1.0 | 14.469.120 | 512 caracteres | loss 0.7323 nats/char, ppl 2.0798 (validacion propia) | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un asistente de programacion: el autor advierte explicitamente de que las muestras generadas no deben esperarse ejecutables.
- Sesgo de dominio: el corpus es la biblioteca estandar de Python 3.13.18, codigo inusualmente limpio, muy comentado y con docstrings; el modelo imita ese estilo y no codigo de aplicacion cotidiano.
- Ausencia de codigo de terceros, notebooks y otros lenguajes: no generaliza a otros dominios ni lenguajes.
- Contexto muy corto (512 caracteres): insuficiente para ficheros completos o conversaciones multi-turno.
- Tokenizacion character-level: gasta gran parte de su capacidad en ortografia y produce secuencias mas largas por token semantico.
- Riesgo de alucinacion: como modelo de lenguaje pequeno entrenado solo con estadisticas superficiales, puede generar codigo sintacticamente plausible pero incorrecto.
- No hay datos sobre sesgos sociales ni de otro tipo en la informacion disponible.
- Licencia MIT: permite uso comercial, pero la utilidad practica del modelo es limitada y el autor no lo recomienda como generador de codigo funcional.
- No se documentan cuantizaciones ni soporte en runtimes de inferencia populares; la integracion en produccion requeriria trabajo adicional.

## Enlaces

- Hugging Face: https://huggingface.co/Noor-Khan/noor-code-tiny-v1.0
- Fichero `metrics.json` (nombres de ficheros de validacion): referenciado en la model card, disponible en el repositorio de Hugging Face.
- Fichero `samples.txt` (generaciones sin editar a temperatura 0.8 y top-k 40): referenciado en la model card, disponible en el repositorio de Hugging Face.
- No se han encontrado otros enlaces relevantes (papers, blogs, repos o demos) en la busqueda web proporcionada; los resultados de busqueda sobre "Noor" corresponden a entidades no relacionadas con este modelo.
