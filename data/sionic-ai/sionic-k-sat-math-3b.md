# sionic-ai/sionic-K-SAT-MATH-3B

## Resumen

sionic-K-SAT-MATH-3B es un modelo de razonamiento matematico especializado en el examen de acceso a la universidad de Corea del Sur (CSAT, conocido como suneung). Lo desarrolla sionic-ai partiendo de Nanbeige/Nanbeige4.2-3B, un transformer denso de aproximadamente 4.170 millones de parametros segun los pesos en safetensors. El modelo se ha afinado con dos fases de aprendizaje por refuerzo GRPO sobre enunciados reales y variantes sinteticas de examenes oficiales entre 2017 y 2026.

La propuesta es acotada y muy vertical: no busca competencia general, sino maximizar la precision en problemas de matematicas del CSAT con modo de razonamiento activado y respuestas largas (hasta 32.768 tokens de salida). Segun la model card, el checkpoint de la primera fase de RL (step 40) alcanza 100 puntos por mayoria de voto en las tres optativas del examen 2027 (probabilidad y estadistica, calculo y geometria), mientras que el checkpoint publicado en este repositorio (segunda fase, step 10) obtiene 96 en las tres.

Es relevante ahora porque demuestra que un modelo de 3B puede resolver examenes de alta dificultad mediante RL con verificacion determinista de respuestas y seleccion curricular de problemas, y porque publica artefactos practicos (GGUF Q8_0, parches para llama.cpp, implementacion de entrenamiento) que facilitan su reproduccion y despliegue en entornos limitados. La licencia Apache 2.0 y el soporte de coreano e ingles amplian su interes para investigacion en razonamiento matematico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Nanbeige4.2-3B, con codigo propio `modeling_nanbeige.py`) |
| Parametros totales | 4.169.800.704 (aprox. 4,17 B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens recomendados para inferencia; entrenamiento con respuestas de hasta 32.768 tokens |
| Tipos de cuantizacion | Q8_0 GGUF publicado (4,13 GiB); BF16 para evaluacion en servidor; cuantizaciones adicionales no disponibles |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) y GGUF (Q8_0) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 4,17 mil millones de parametros heredado de Nanbeige4.2-3B, con pesos con los mismos nombres que el modelo original y `auto_map` apuntando al codigo oficial (`modeling_nanbeige.py`). El repositorio incluye ademas `modeling_nanbeige_train.py`, una implementacion orientada a entrenamiento con FlashAttention 4 en modo varlen, entradas empaquetadas y sin cache KV, pensada para calculo de log-probabilidades y continuacion del RL.

El entrenamiento se estructura en dos fases de GRPO. La primera (step 40) usa 683 problemas: 181 de examenes 2022-2026, 146 de items de 4 puntos de 2017-2021 y 356 variantes sinteticas de validacion, con 8 rollouts por problema, temperatura 0,8, sin KL, clip 0,2/0,28, correccion de rollout por importance sampling (cap 2,0), learning rate 1e-6 y 40 pasos (4 epocas) en 8 GPU B300 durante unas 8,7 horas. La segunda fase (step 10, el checkpoint de este repositorio) emplea 1.145 filas sobre 1.078 problemas unicos re-seleccionados con la tasa de acierto del modelo de la primera fase, duplica los 67 problemas con acierto menor o igual al 25 %, reduce clip-high a 0,2 e incorpora muestreo dinamico DAPO para descartar grupos con todas las respuestas correctas o todas incorrectas. El limite de respuesta se bajo de 48k a 32k tras comprobar que el 98,6 % de los truncamientos correspondian a soluciones ineficientemente largas, no a bucles degenerados.

Los datos se construyen a partir de OCR de PDFs oficiales, con las respuestas tomadas exclusivamente de las tablas oficiales, y variantes sinteticas aceptadas solo si tres de cuatro resoluciones independientes coincidian. El examen 2026 y el simulacro de septiembre de 2026, junto con sus variantes, se excluyeron de todas las fases como conjunto de test y validacion.

## Capacidades

- Razonamiento matematico de nivel de bachillerato y acceso universitario coreano, con cadenas de razonamiento largas y verificables.
- Generacion de texto conversacional en coreano e ingles.
- Modo de razonamiento (thinking) activado por defecto en la evaluacion, con formato de respuesta final en `\boxed{}`.
- Resolucion de problemas de respuesta corta (entero entre 0 y 999) y de opcion multiple (1-5).
- Entrenamiento especifico para producir soluciones mas cortas y eficientes tras la segunda fase de RL.
- Soporte de tool calling y function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso general: no documentadas mas alla del razonamiento matematico.
- Capacidades multimodales (vision, audio): no disponibles; los problemas con figuras se han tratado como descripcion textual.

## Casos de uso

- Evaluacion de modelos de razonamiento matematico: sirve como referencia reproducible para medir precision en un examen estandarizado con protocolo de muestreo multiple (16 muestras por problema) y mayoria de voto.
- Investigacion en RL con verificacion determinista: el repositorio documenta hiperparametros, seleccion curricular y analisis de truncamientos, lo que permite reproducir o extender el pipeline GRPO en dominios con respuesta exacta.
- Tutoria de matematicas en coreano: el modelo puede generar soluciones paso a paso de problemas tipo CSAT, util para plataformas educativas que necesiten explicaciones detalladas en ese idioma.
- Despliegue en movil o dispositivos de bajos recursos: el GGUF Q8_0 de 4,13 GiB con contexto de 32k y cache KV q8_0 permite ejecucion local en hardware consumer mediante llama.cpp con el parche de tokenizador incluido.
- Generacion de datos sinteticos de matematicas: sus cadenas de razonamiento pueden usarse como semilla para crear corpus de entrenamiento, siempre con verificacion posterior de la respuesta.
- Filtrado y clasificacion de dificultad de problemas: la tasa de acierto del modelo sobre un banco de ejercicios permite estimar dificultad relativa y seleccionar items para otros entrenamientos.
- Prototipado de asistentes de examen en ingles y coreano: con prompts de sistema que fijen el formato `\boxed{}` y el idioma de salida.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el examen CSAT 2027 (46 problemas unicos: 22 comunes y 8 por optativa; puntuacion por optativa sobre 30 problemas). Muestreo con temperatura 0,6, top_p 0,95, top_k 20, thinking activado y 16 muestras por problema.

| Modelo | Probabilidad y estadistica (media / mayoria) | Calculo (media / mayoria) | Geometria (media / mayoria) |
|---|---|---|---|
| Nanbeige4.2-3B original | 94,0 / 96 | 93,5 / 96 | 92,6 / 96 |
| 1.ª fase RL, step 40 (Q8_0 GGUF) | 96,8 / 100 | 96,8 / 100 | 95,5 / 100 |
| sionic-K-SAT-MATH-3B (2.ª fase, step 10) | 95,5 / 96 | 95,2 / 96 | 95,2 / 96 |

La tasa de acierto global por problema paso del 93,8 % en el modelo original al 97,0 % en este checkpoint. El modelo falla de forma consistente el problema comun 21 (4 puntos) en las 16 muestras, lo que limita la puntuacion por mayoria a 96 en las tres optativas. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM en BF16: aproximadamente 8,3 GB solo para pesos, mas cache KV; con contexto de 32k el consumo total supera holgadamente los 10-12 GB.
- VRAM en Q8_0 GGUF: 4,13 GiB de pesos; con contexto de 32k y cache KV q8_0 se situa en torno a 6-8 GB, apto para GPU consumer de 8 GB o superiores con margen ajustado.
- GPU recomendadas: B300/Blackwell para el backend `trtllm_mha` de SGLang (configuracion usada en la evaluacion); A100, H100 o L40S para inferencia BF16 en servidor; RTX 4090 (24 GB) para BF16 o Q8_0 con contexto completo.
- GPU consumer: cabe en RTX 3090, RTX 4090 y tarjetas de 8 GB o mas en Q8_0 con contexto reducido; en moviles y equipos integrados se ha probado via Qualcomm GenieX con el parche de tokenizador.
- Despliegue: SGLang es la opcion recomendada (`--reasoning-parser nanbeige --attention-backend trtllm_mha`); llama.cpp/llama-server para GGUF; transformers 4.x para integracion en Python (en 5.x el buffer `inv_freq` de RoPE no se inicializa y produce NaN, salvo recálculo manual).
- Latencia y throughput: no disponibles de forma agregada; la model card solo indica tiempos de entrenamiento (8,7 h para la primera fase y unos 36 min por paso en la segunda, con 8 GPU B300).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sionic-K-SAT-MATH-3B | 4,17 B | 32k recomendado | RL GRPO en dos fases sobre matematicas CSAT | Apache 2.0 | safetensors + GGUF Q8_0 |
| Nanbeige4.2-3B (base) | aprox. 4 B | no disponible | Modelo generalista coreano/ingles | no disponible en la informacion | safetensors |
| Qwen2.5-Math-7B | 7 B | no disponible en la informacion | Especializacion matematica supervisada | no disponible en la informacion | safetensors, GGUF |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,5 B | no disponible en la informacion | Destilacion de razonamiento | no disponible en la informacion | safetensors, GGUF |

La comparacion cuantitativa con alternativas no es posible con los datos disponibles: no se han publicado resultados de benchmarks comunes entre este modelo y otros de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion estrecha: solo se ha entrenado para matematicas del CSAT; no cubre las secciones de lengua, ingles ni estudios sociales del examen.
- Los problemas con figuras se han convertido a descripciones textuales, por lo que el rendimiento con imagenes reales no esta validado.
- Los resultados provienen de una unica convocatoria (CSAT 2027) y de 46 problemas unicos; la varianza entre examenes es desconocida.
- El checkpoint publicado en este repositorio rinde peor que el de la primera fase (step 40) en puntuacion por mayoria; para maximizar precision conviene usar el Q8_0 de la primera fase.
- Riesgo de alucinacion en problemas fuera de distribucion: el formato `\boxed{}` puede contener respuestas plausibles pero incorrectas, sin senal de incertidumbre.
- Sesgos conocidos: no documentados por el autor; el corpus se limita a examenes oficiales coreanos y variantes sinteticas generadas por el propio modelo.
- Tokenizador: en llama.cpp y en la version integrada en Qualcomm GenieX existe un bug que anade `▁` tras tokens especiales; es obligatorio aplicar `mobile/patches/llama-vocab-spm-prepend-first.patch` para reproducir el comportamiento de entrenamiento.
- Incompatibilidad con transformers 5.x por el buffer `inv_freq` de RoPE; usar 4.x o recalcular el buffer tras cargar el modelo.
- Licencia Apache 2.0 permite uso comercial, pero el autor declara el repositorio como de investigacion y no ofrece garantias de idoneidad en produccion.
- El modelo base Nanbeige4.2-3B puede arrastrar sesgos de su propio corpus; no se han publicado evaluaciones de sesgo o seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sionic-ai/sionic-K-SAT-MATH-3B
- Checkpoint de la primera fase en GGUF Q8_0: https://huggingface.co/sionic-ai/sionic-K-SAT-MATH-3B-v1-Q8_0-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.2-3B
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
