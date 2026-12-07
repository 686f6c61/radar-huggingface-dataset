# tachara-ai/Decisio-12b-tuned-mlx8-calibrated

## Resumen

Decisio-12b-tuned-mlx8-calibrated es una version cuantizada en 8 bits para Apple Silicon (formato MLX) del modelo tachara-ai/Decisio-12b-tuned-calibrated, un ajuste fino de google/gemma-4-12B-it orientado a la toma de decisiones estructurada. En lugar de generar texto libre, el modelo responde preguntas tipadas sobre un estado con una probabilidad calibrada para cada opcion disponible, lo que lo convierte en un componente especializado para sistemas que necesitan cuantificar incertidumbre en lugar de producir prosa.

El modelo mantiene los 11.907.350.272 parametros del Gemma 4 12B original y ha sido convertido a cuantizacion afina MLX de 8 bits por peso en grupos de 64 mediante mlx-lm 0.32.2. La calibracion de temperaturas por tipo de pregunta y banda de opciones se ajusto por minima perdida logaritmica sobre el modelo bf16, de modo que la confianza declarada coincide con la frecuencia real de acierto.

Su relevancia practica radica en dos factores: la licencia Apache 2.0 heredada del modelo base (Gemma 4 es de Google) y su huella de memoria contenida, que permite ejecutarlo en un Mac de 32 GB de RAM unificada. El repositorio incluye una rama `calculator` con soporte de aritmetica exacta para decisiones sobre numeros, y comparte pesos con la variante `commit`, diferenciandose unicamente en el archivo `decision_config.json`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4), ajuste fino orientado a decision |
| Parametros totales | 11.907.350.272 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como cifra oficial; se han medido estados de hasta 32k tokens |
| Tipos de cuantizacion | MLX affine 8 bits por peso, grupos de 64 (existe variante de 6 bits: Decisio-12b-tuned-mlx-calibrated) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 (heredada del modelo base; Gemma 4 es de Google) |
| Formato de pesos | safetensors con cuantizacion MLX; libreria mlx |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-12B-it, un transformer decoder-only de aproximadamente 12.000 millones de parametros, y se ajusta para una tarea especifica: dada una pregunta tipada sobre un estado, emitir una distribucion de probabilidad sobre las opciones disponibles. La variante `calibrated` fija las temperaturas por tipo de pregunta y banda de opciones mediante minimizacion de la perdida logaritmica sobre la lectura simple del modelo bf16, y esas temperaturas se reutilizan sin cambios en esta version cuantizada. No hay regla de commit si/no, ni doble lectura, ni modo de razonamiento extendido.

El proceso de cuantizacion consistio en fusionar el adaptador en el modelo base en fp32, redondear una sola vez a bf16 de forma estocastica (semilla 0) y convertir despues a MLX 8 bits con mlx-lm 0.32.2. El archivo `decision_config.json` registra cada fichero por sha256 y documenta que la conversion no es propia de decisio; `SHA256SUMS` lista los archivos del repositorio. Los datos de entrenamiento no se han divulgado: el autor indica que no se usaron elementos de evaluacion de Decision Index ni de JevBench, y que el conjunto se descontamino contra los test sets publicos de ambos tableros. El entrenamiento incluyo splits oficiales de entrenamiento de algunos benchmarks publicos bajo sus licencias, verificando cada fila contra los test sets publicos.

## Capacidades

- Respuesta a preguntas tipadas sobre un estado con una probabilidad calibrada por opcion (tipos yes/no, choice y score).
- Calibracion de confianza: la probabilidad declarada se corresponde con la tasa de acierto observada.
- Soporte de aritmetica exacta para decisiones sobre numeros en la rama `calculator` (requiere decisio 0.50.2 o superior).
- Servicio mediante el motor MLX de decisio (`--backend mlx`), con cabecera de prompt, letras de opcion y temperaturas propias del framework.
- Compatibilidad con mlx-lm para carga de pesos, aunque sin aplicar el layout de prompt ni la regla de lectura de decisio.
- No dispone de modo thinking, vision ni audio segun la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Enrutamiento de decisiones binarias en pipelines: el modelo responde preguntas yes/no con probabilidad calibrada, lo que permite fijar umbrales operativos con significado estadistico en lugar de depender de heuristicas.
- Clasificacion con incertidumbre cuantificada: para preguntas de tipo choice sobre un estado, la distribucion de probabilidad permite derivar ranking y margen de confianza, util en triaje automatico.
- Puntuacion de riesgo: las preguntas de tipo score devuelven probabilidades calibradas que pueden agregarse en un score compuesto para scoring de credito, moderacion o priorizacion de casos.
- Decisiones sobre numeros con aritmetica exacta: la rama `calculator` permite plantear decisiones donde las opciones dependen de calculos numericos, evitando errores aritmeticos del modelo de lenguaje.
- Inferencia local en estaciones de trabajo Apple: con 13,8 GB de pesos y un pico de 14,9 GB a 8k tokens de estado, cabe en un Mac de 32 GB, lo que habilita prototipado y despliegue en equipos de desarrollo sin GPU dedicada.
- Evaluacion de agentes y sistemas de decision: al no usar modo thinking ni doble lectura, la latencia es predecible y el coste por consulta se mantiene bajo, adecuado para bucles de evaluacion a gran escala.
- Comparacion de variantes de calibracion: los repositorios `calibrated` y `commit` comparten pesos y difieren solo en `decision_config.json`, lo que permite alternar la politica de decision sin recargar el modelo.

## Benchmarks y rendimiento

El autor publica una comparacion directa contra el repositorio bf16 servido por decisio con los mismos ajustes, sobre 1.894 preguntas no vistas en entrenamiento:

| Metrica | Resultado |
|---|---|
| Coincidencia de respuesta top (global) | 97,9 % |
| Coincidencia de respuesta top (yes/no) | 99,7 % |
| Coincidencia de respuesta top (choice) | 97,4 % |
| Coincidencia de respuesta top (score) | 98,1 % |
| Precision 8 bits | 69,8 % |
| Precision bf16 | 69,9 % |
| Diferencia de precision | -0,1 puntos (intervalo pareado 90 %: -0,5 a +0,3) |

En una comprobacion de 100 preguntas, la mayor diferencia de probabilidad respecto a bf16 fue 0,048 (media 0,0095) y las 100 respuestas top coincidieron. Un arranque limpio del servidor responde de forma identica a una muestra de 150 preguntas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria: pesos de 13,8 GB; pico de 14,9 GB con 8k tokens de estado, 16,2 GB con 16k y 18,6 GB con 32k (16,4 GB con diez preguntas a 32k), medido en el motor MLX de decisio sobre un Apple M5 Pro de 64 GB sin uso de swap.
- Un Mac de 32 GB de memoria unificada tiene margen suficiente para el modelo.
- GPU dedicadas: no aplica; el formato MLX esta pensado para Apple Silicon. Para CUDA seria necesario recurrir a los pesos bf16 del repositorio original.
- Despliegue: motor MLX de decisio (`uv run python -m decisio.serve.vllm_engine --backend mlx --base tachara-ai/Decisio-12b-tuned-mlx8-calibrated`), con decisio 0.34.0 o superior. mlx-lm puede cargar los pesos pero no aplica el layout de prompt, la lectura de letras de opcion, las temperaturas ni la regla de commit.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Decisio-12b-tuned-mlx8-calibrated | 11,9 B | no disponible (medido hasta 32k) | 69,8 % en 1.894 preguntas internas | Apache 2.0 | MLX 8 bits, 12,7 GB |
| Decisio-12b-tuned-mlx-calibrated (6 bits) | 11,9 B | no disponible | no disponible; el autor indica mayor desviacion respecto a bf16 | Apache 2.0 | MLX 6 bits, menor memoria |
| Decisio-12b-tuned-calibrated (bf16) | 11,9 B | no disponible | 69,9 % en el mismo conjunto | Apache 2.0 | bf16, mayor huella de memoria |
| google/gemma-4-12B-it (base) | 11,9 B | no disponible | no disponible para la tarea de decision | Apache 2.0 | safetensors bf16 |

No se dispone de datos publicos que permitan comparar con otros modelos de decision de la misma categoria.

## Limitaciones y advertencias

- Modelo especializado: no es un generador de texto general, sino un respondedor de preguntas tipadas con opciones; usarlo fuera de ese contrato produce resultados no validos.
- Datos de entrenamiento no divulgados, lo que impide auditar sesgos de composicion del corpus.
- Riesgo de alucinacion en la distribucion de probabilidad: la calibracion se ajusto sobre el modelo bf16 y se traslada sin reajuste a esta version cuantizada, con desviaciones de hasta 0,048 en probabilidad individual.
- Idiomas soportados no declarados; el rendimiento fuera del idioma o idiomas de entrenamiento es incierto.
- La cuantizacion introduce una pequena perdida de precision (-0,1 puntos en el conjunto interno), aunque dentro del intervalo de confianza declarado.
- La rama principal no incluye soporte de aritmetica exacta; para decisiones sobre numeros hay que servir explicitamente la rama `calculator` con decisio 0.50.2 o superior.
- La licencia Apache 2.0 se hereda del modelo base Gemma 4 de Google; conviene revisar `LICENSE` y `NOTICE` antes de un uso comercial.
- El uso de mlx-lm sin decisio omite el layout de prompt y las temperaturas, degradando la calibracion.
- Popularidad muy baja (47 descargas, 0 likes) y fecha de creacion reciente; no hay validacion independiente de los resultados declarados por el autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tachara-ai/Decisio-12b-tuned-mlx8-calibrated
- Repositorio bf16 de referencia: https://huggingface.co/tachara-ai/Decisio-12b-tuned-calibrated
- Variante de 6 bits: https://huggingface.co/tachara-ai/Decisio-12b-tuned-mlx-calibrated
- Variante con regla de commit: https://huggingface.co/tachara-ai/Decisio-12b-tuned-mlx8-commit
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Guia de la rama calculator (decisio v0.50.2): https://github.com/aminry/decisio/blob/v0.50.2/docs/calculator.md
- Repositorio decisio: https://github.com/aminry/decisio
