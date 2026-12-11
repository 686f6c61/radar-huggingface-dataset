# Noor-Khan/noor-math-tiny-v1.0

## Resumen

Noor Math Tiny v1.0 es un modelo de lenguaje decoder-only de tipo transformer entrenado desde cero por Noorullah Zamindar (ARK AI) para resolver operaciones aritmeticas simples en formato de texto. Con 8.406.528 parametros, es un modelo de investigacion y educacion que lee una expresion como `71*52=` y genera los digitos de la respuesta de forma autorregresiva y voraz. No parte de pesos preentrenados ni de fine-tuning: toda la capacitacion se hizo sobre datos sinteticos de aritmetica generados con semilla 42.

El modelo emplea una arquitectura transformer clasica con 8 capas, dimension de modelo 256, 8 cabezas de atencion, MLP SwiGLU con dimension 1024, embeddings posicionales RoPE, pre-LayerNorm y cabeza LM no atada. Su vocabulario es de 18 caracteres (digitos, operadores y tokens especiales) y su ventana de contexto es de solo 64 tokens, suficiente para el formato fijo de expresion aritmetica que maneja.

Es relevante como ejemplo reproducible de entrenamiento desde cero en hardware modesto: se entreno en una GPU Tesla T4 gratuita de Google Colab en unos 811 segundos, alcanzando un 88,975 % de exactitud global en el conjunto de test. Su utilidad principal es didactica y de investigacion sobre aprendizaje aritmetico en modelos pequenos, no como calculadora fiable en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (8 capas, d_model 256, 8 cabezas, SwiGLU d_ff 1024, RoPE, pre-LayerNorm, cabeza LM no atada) |
| Parametros totales | 8.406.528 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 64 tokens |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en fp16) |
| Idiomas soportados | en (ingles; en la practica solo formato aritmetico) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Vocabulario | 18 caracteres (PAD/BOS/EOS, digitos 0-9, operadores `+-*/=`) |
| Entrenamiento | Desde cero, sin pesos preentrenados ni fine-tuning |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 8 capas con dimension de modelo 256 y 8 cabezas de atencion. Usa MLP SwiGLU con dimension intermedia 1024, embeddings posicionales rotatorios (RoPE), normalizacion pre-LayerNorm y una cabeza de lenguaje no atada a los embeddings de entrada. El vocabulario es de 18 caracteres, lo que reduce drasticamente el tamano del embedding y de la cabeza de salida. La longitud de contexto es de 64 tokens.

El entrenamiento se realizo exclusivamente con datos sinteticos de aritmetica generados con semilla 42: 200.000 expresiones de entrenamiento, 4.000 de validacion y 4.000 de test, balanceadas entre suma, resta, multiplicacion y division exacta. Las expresiones de validacion y test son unicas y no aparecen en entrenamiento. Los operandos de suma y resta van de 0 a 999; la multiplicacion cubre 2 digitos x 2 digitos y 3 digitos x 1 digito; la division se construye para ser exacta. La perdida se calcula solo sobre los tokens de respuesta y EOS. Se uso AdamW con learning rate 1e-3, schedule coseno con 500 pasos de warmup, batch de 512, 30 epocas (11.730 pasos), clipping de gradiente 1.0 y fp16 en una Tesla T4. El mejor checkpoint se selecciono por exactitud en validacion en el paso 11.000. No se menciona RLHF ni DPO.

## Capacidades

- Generacion autorregresiva de digitos para expresiones aritmeticas en el formato `<operando><operador><operando>=`.
- Suma y resta de operandos entre 0 y 999 con exactitud cercana al 99,7-99,9 % en el conjunto de test.
- Multiplicacion de 2 digitos x 2 digitos y 3 digitos x 1 digito con exactitud del 64,6 %.
- Division exacta con exactitud del 91,6 %.
- Generacion de texto limitada al vocabulario de 18 caracteres; no hay lenguaje natural.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues: solo formato aritmetico en ingles.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Demostracion educativa de entrenamiento desde cero: sirve para ilustrar en un curso o taller como se construye, entrena y evalua un transformer pequeno en una GPU gratuita, con codigo y metricas reproducibles.
- Investigacion sobre aprendizaje aritmetico: permite estudiar por que la multiplicacion multi-digito es mas dificil que la suma o la resta en modelos pequenos, analizando los errores de carry.
- Baseline para experimentos de tokenizacion a nivel de caracter: su vocabulario de 18 caracteres lo convierte en referencia para comparar estrategias de tokenizacion en tareas aritmeticas.
- Prueba de pipelines de evaluacion exact-match: sus informes `metrics.json` y `evaluation_report.md` sirven para validar herramientas de evaluacion en tareas de generacion determinista.
- Prototipo de generacion greedy con contexto corto: util para probar infraestructura de inferencia (por ejemplo, llama.cpp u Ollama) con modelos de menos de 10 millones de parametros.
- Ejercicio de analisis de errores: sus fallos en multiplicacion y division permiten disenar tareas de diagnostico y comparacion entre checkpoints.
- Referencia docente sobre limitaciones de los modelos pequenos: ejemplifica de forma concreta por que un modelo de este tamano no debe usarse como calculadora en produccion.

## Benchmarks y rendimiento

Resultados de exactitud greedy (exact-match) sobre expresiones no vistas en entrenamiento, mejor checkpoint en el paso 11.000:

| Split | Global | Suma | Resta | Multiplicacion | Division | Exactitud por digito |
|---|---|---|---|---|---|---|
| Validacion | 0,88775 | 0,997 | 0,997 | 0,654 | 0,903 | 0,9540 |
| Test | 0,88975 | 0,999 | 0,998 | 0,646 | 0,916 | 0,9553 |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en fp16 (8,4 M de parametros, unos 17 MB de pesos, mas overhead de activaciones y contexto).
- GPU recomendadas: cualquier GPU consumer moderna; el modelo cabe holgadamente en una GTX 1650, RTX 3060, RTX 4090 o incluso en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM; tambien en CPU.
- Opciones de despliegue: PyTorch con `transformers` (pesos safetensors), llama.cpp u Ollama si se convierte a GGUF (no se publica GGUF oficial), o inferencia directa con el codigo del autor.
- Latencia y throughput: no disponibles de forma oficial; por el tamano del modelo se espera latencia de milisegundos por expresion en GPU y de decenas de milisegundos en CPU.
- Entrenamiento de referencia: Tesla T4 gratuita de Google Colab, fp16, unos 811 segundos para 11.730 pasos.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparables en la informacion proporcionada para establecer una comparativa rigurosa con otros modelos aritmeticos pequenos. A continuacion se indican alternativas de categoria similar con los datos disponibles:

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Noor Math Tiny v1.0 | 8,4 M | 64 | Aritmetica sintetica desde cero | MIT | Hugging Face |
| Modelos aritmeticos tipo seq2seq (p. ej. variantes de char-level) | no disponible | no disponible | Aritmetica sintetica | variable | variable |
| Modelos de lenguaje pequenos generalistas (< 50 M) | no disponible | no disponible | Texto general | variable | variable |

No se han publicado comparativas directas con estos modelos en la informacion disponible.

## Limitaciones y advertencias

- Solo funciona en el formato exacto `<operando><operador><operando>=` y dentro de los rangos de operandos entrenados; fuera de ellos la salida no es fiable.
- La exactitud en multiplicacion es del 64,6 %; no debe usarse como calculadora y las respuestas deben verificarse de forma independiente.
- No maneja problemas verbales, decimales, resultados negativos ni expresiones de varios pasos.
- Vocabulario de 18 caracteres: no genera lenguaje natural ni texto libre.
- Ventana de contexto de 64 tokens, insuficiente para entradas largas o conversaciones.
- Entrenado solo con datos sinteticos con semilla 42; puede presentar sesgos derivados de la distribucion de esos datos (por ejemplo, sobrerrepresentacion de ciertos rangos).
- Riesgo de alucinacion elevado en multiplicaciones y divisiones: produce digitos plausibles pero incorrectos.
- Licencia MIT: permite uso comercial, pero el modelo no es adecuado para produccion como calculadora fiable.
- No se publican pesos en GGUF ni cuantizaciones oficiales; el despliegue en llama.cpp u Ollama requiere conversion propia.
- Sin datos de benchmarks estandar, por lo que no es comparable con modelos de mayor escala en tareas generales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Noor-Khan/noor-math-tiny-v1.0
- Resultados de busqueda web: no se han encontrado enlaces relevantes al modelo; los resultados obtenidos corresponden a una cantante homonima y no guardan relacion con este modelo.
