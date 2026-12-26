# RockTheBoat/poziomka-instruct-OPRD-Link-White-Conditional-PowerOPD-1000

## Resumen

Poziomka Instruct OPRD-Link White Conditional PowerOPD 1000 es un checkpoint experimental de un modelo de lenguaje en polaco con arquitectura MoE (Bailing MoE), desarrollado por el usuario RockTheBoat a partir del modelo base `cpral/poziomka_instruct_eksperyment_bieg15_5214`. Se trata de un estudiante independiente de aproximadamente 4.120 millones de parametros entrenado mediante destilacion de conocimiento con la tecnica OPRD-Link y un maestro de 7B (`cpral/instruktor-lotnictwa-7B-2-hf`).

El modelo es relevante unicamente como material de investigacion sobre fallos de entrenamiento: la propia model card advierte de que la generacion esta colapsada. Con decodificacion greedy, 8 de 12 pruebas produjeron solo saltos de linea y las 4 restantes generaron puntuacion, espacios y caracteres de reemplazo. En el paso 1000, 197 de 199 respuestas de validacion alcanzaron el limite de 256 tokens. No debe considerarse un modelo utilizable en produccion.

El checkpoint fue creado el 26 de diciembre de 2026, cuenta con 0 descargas y 0 likes en Hugging Face, y se distribuye en formato safetensors con codigo personalizado (`trust_remote_code`) requerido para la inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bailing MoE (mixture of experts) |
| Parametros totales | 4.119.797.632 (~4,12 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 2048 tokens (limite de secuencia completo en entrenamiento); maximo de respuesta 256 tokens |
| Tipos de cuantizacion | no disponible (exportado en BF16 con routers en FP32) |
| Idiomas soportados | polaco (pl) |
| Licencia | no disponible |
| Formato de pesos | safetensors (requiere codigo Bailing incluido en el repo, `custom_code`) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Bailing MoE con routers congelados durante el entrenamiento y exportacion en BF16 con routers en FP32. Es un estudiante independiente entrenado con destilacion de conocimiento frente al maestro `cpral/instruktor-lotnictwa-7B-2-hf` usando OPRD-Link y la variante PowerOPD. El entrenamiento se realizo con AdamW, LR pico de 1e-05, 5 pasos de warmup, schedule constante tras el warmup y batch global de 64. La longitud maxima de respuesta fue de 256 tokens y el limite de secuencia completo de 2048.

Durante el entrenamiento el estudiante genero 64.000 respuestas (14.941.009 tokens de respuesta). Se congelo el enlace Link con SHA-256 `6b9d7cec0b14f404f3a17e2a1f2266c0acb7c2abb82cffc1684f19240873c9c1`; se usaron similitudes condicionales blanqueadas de ancho completo sobre tokens y retropropagacion local por bloque. Los gradientes de PowerOPD alcanzaron unicamente el ultimo bloque decodificador, la normalizacion final y la cabeza de salida. PowerOPD muestreado por token con alpha 10 y coeficiente 0,001; la normalizacion final y la cabeza de salida fueron entrenables.

## Capacidades

- Generacion de texto en polaco, en teoria, pero en la practica la generacion esta colapsada (solo saltos de linea, puntuacion, espacios y caracteres de reemplazo en las pruebas realizadas).
- No se ha verificado soporte de tool calling ni function calling.
- No se ha verificado soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al polaco segun los metadatos del modelo.
- No dispone de vision, audio ni modo de razonamiento (thinking) documentado.

## Casos de uso

- Analisis de fallos de destilacion: el checkpoint permite estudiar por que un estudiante MoE colapsa hacia salidas degeneradas pese a reducir la KL por token, comparando las metricas K1/K3 y la longitud media de respuesta entre pasos.
- Experimentos de recuperacion de checkpoints: sirve como punto de partida para probar tecnicas de correccion (re-entrenamiento de la cabeza de salida, ajuste de temperatura o reinicio del schedule) sobre un modelo ya degradado.
- Investigacion sobre OPRD-Link y PowerOPD: permite reproducir y auditar el efecto de la retropropagacion limitada al ultimo bloque, la normalizacion final y la cabeza de salida.
- Estudio de la relacion entre KL por token y calidad generativa: el modelo documenta un caso en el que una KL baja no implica mejor generacion, util para disenar metricas de evaluacion mas robustas.
- Pruebas de infraestructura de inferencia con Bailing MoE y `trust_remote_code`: sirve para validar pipelines de carga, exportacion BF16 y ejecucion de codigo personalizado en entornos controlados.
- Analisis de colapso de longitud: al alcanzar el 99% de respuestas el limite de 256 tokens, permite estudiar patologias de muestreo y limites de longitud en destilacion sobre modelos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La evaluacion de Łodyga se omitio porque fallo la prueba de generacion. Se publican, no obstante, metricas de diagnostico de entrenamiento y evaluacion sobre respuestas muestreadas:

| Metrica | Primeros 5 pasos | Ultimos 5 pasos | Cambio |
|---|---:|---:|---:|
| loss | 0,00079 | 0,00012 | -0,00066 |
| white_conditional_mse | 0,00077 | 0,00012 | -0,00064 |
| opd_surrogate | 0,02169 | 0,00227 | -0,01942 |
| power_weighted | 0,00002 | 0,00000 | -0,00002 |
| student_nll | 0,89186 | 0,24233 | -0,64952 |
| teacher_nll | 1,58539 | 0,60782 | -0,97757 |
| train_rollout_logp_abs_diff | 0,01207 | 0,00578 | -0,00629 |
| grad_norm | 0,00066 | 0,00006 | -0,00060 |
| kl_k1 | 0,69398 | 0,36560 | -0,32839 |

| Paso | K1 | K3 | KL por secuencia | Tokens medios de respuesta | Limite alcanzado |
|---:|---:|---:|---:|---:|---:|
| 0 | 0,6480 | 0,6222 | 94,51 | 145,9 | 29,1% |
| 100 | 0,6303 | 0,6481 | 97,11 | 154,1 | 31,7% |
| 200 | 0,9825 | 0,9793 | 225,37 | 229,4 | 85,9% |
| 300 | 0,9566 | 0,9293 | 244,15 | 255,2 | 99,5% |
| 400 | 2,2155 | 2,1495 | 565,49 | 255,2 | 99,5% |
| 500 | 0,7991 | 0,7422 | 204,56 | 256,0 | 100,0% |
| 600 | 0,6907 | 0,6553 | 175,23 | 253,7 | 99,0% |
| 700 | 0,4986 | 0,5002 | 125,24 | 251,2 | 97,5% |
| 800 | 0,3908 | 0,3471 | 99,65 | 255,0 | 99,0% |
| 900 | 0,3617 | 0,3299 | 92,01 | 254,4 | 99,0% |
| 1000 | 0,3654 | 0,3187 | 93,37 | 255,5 | 99,0% |

K1 y K3 estiman la KL inversa del estudiante al maestro por token; miden acuerdo distribucional, no calidad generativa.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Con 4,12 B parametros en BF16, el peso ocupa aproximadamente 8,2 GB, por lo que se requiere un minimo de ese orden mas memoria para activaciones y cache KV; los datos exactos no estan publicados.
- GPU recomendadas: no disponibles. No hay lista oficial de GPU probadas.
- Cabe en GPU de consumo: previsiblemente en tarjetas con al menos 12-16 GB de VRAM en BF16, pero no se ha confirmado experimentalmente.
- Opciones de despliegue: la inferencia requiere el codigo Bailing incluido en el repositorio y habilitar `trust_remote_code` tras revisarlo y fijar una revision. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Poziomka Instruct OPRD-Link White Conditional PowerOPD 1000 | ~4,12 B (MoE) | 2048 | Generacion colapsada; sin benchmarks | no disponible | Hugging Face |
| Modelo base `cpral/poziomka_instruct_eksperyment_bieg15_5214` | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Maestro `cpral/instruktor-lotnictwa-7B-2-hf` | ~7 B | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos publicados de estos modelos comparables para una comparacion cuantitativa de rendimiento.

## Limitaciones y advertencias

- Generacion colapsada: con decodificacion greedy, 8 de 12 pruebas produjeron solo saltos de linea y las 4 restantes puntuacion, espacios y caracteres de reemplazo.
- En el paso 1000, 197 de 199 respuestas de validacion alcanzaron el limite de 256 tokens (99% segun la tabla de evaluacion).
- Una KL por token menor no garantiza mejor calidad; el modelo es explicitamente un checkpoint de investigacion para analisis de fallos y experimentos de recuperacion.
- Sesgos conocidos: no documentados.
- Riesgo de alucinacion: no evaluable dado el colapso de la generacion.
- Idioma: solo polaco; no hay soporte multilingue documentado.
- Licencia: no disponible, por lo que el uso comercial no esta autorizado de forma explicita.
- Requiere `trust_remote_code` para cargar el codigo Bailing incluido; revisar el codigo y fijar una revision antes de habilitarlo.
- Contexto limitado a 2048 tokens y respuestas de 256 tokens.
- 0 descargas y 0 likes: no existe validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RockTheBoat/poziomka-instruct-OPRD-Link-White-Conditional-PowerOPD-1000
- Modelo base: https://huggingface.co/cpral/poziomka_instruct_eksperyment_bieg15_5214
- Maestro: https://huggingface.co/cpral/instruktor-lotnictwa-7B-2-hf
- Repositorio OPRD-Link: https://github.com/adamo1139/OPRD-Link
