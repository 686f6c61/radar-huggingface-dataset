# S-Dreamer/LogicGuard

## Resumen

LogicGuard (publicado como "synthetic pilot v0.1.0") es un paquete experimental de datos sinteticos y recetas de entrenamiento para un sistema de evaluacion de acciones de agentes frente a politicas de confianza, con veredictos ALLOW/HOLD/DENY. Lo publica el usuario S-Dreamer en Hugging Face el 18 de abril de 2025 (ultima actualizacion el 29 de diciembre de 2026). La model card declara explicitamente que no es un modelo entrenado ni un control de seguridad de produccion.

El activo principal es un dataset en formato JSONL de 351 filas conversacionales (243 de entrenamiento, 54 de validacion y 54 de test) con etiquetas equilibradas (117 ALLOW, 117 HOLD, 117 DENY). Cada ejemplo es un prompt con politicas de sistema y un caso de usuario, junto con una respuesta JSON del asistente. Las etiquetas se generaron de forma determinista como ejemplos sinteticos de politica, sin logs, credenciales, personas ni sistemas reales.

Su relevancia es metodologica: sirve como plantilla de evaluacion fail-closed y como receta de ajuste fino (SFT con PEFT/LoRA y cuantizacion NF4) sobre un checkpoint candidato Qwen/Qwen3-4B-Instruct-2507 (Apache-2.0), aunque los pesos entrenados no se han publicado y no existen metricas medidas de VRAM ni de rendimiento. Los datos citan el paper arXiv:2612.14924, cuyos detalles no figuran en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo entrenado; receta de ajuste fino SFT sobre Qwen/Qwen3-4B-Instruct-2507 (checkpoint de instruccion solo texto, Apache-2.0) |
| Parametros totales | No disponible (el checkpoint base propuesto tiene 4B; no se publican pesos del adaptador) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens de secuencia maxima propuesta para el piloto (reducible a 512 solo si no hay truncamiento) |
| Tipos de cuantizacion | NF4 con doble cuantizacion (bitsandbytes) para entrenamiento; la model card advierte de no importar blobs cuantizados de Ollama como pesos de entrenamiento |
| Idiomas soportados | No disponible |
| Licencia | No disponible en los metadatos; el checkpoint base propuesto es Apache-2.0 |
| Formato de pesos | No se publican pesos; el dataset se distribuye en JSONL y las recetas en JSON (`pilot-config.json`) |

## Arquitectura y entrenamiento

El paquete no contiene un modelo propio: propone el ajuste fino (SFT) del checkpoint Qwen/Qwen3-4B-Instruct-2507 mediante Hugging Face Transformers, PEFT, bitsandbytes en NF4 con doble cuantizacion y TRL SFT. Las instrucciones indican congelar los pesos base, aplicar loss solo sobre los tokens de finalizacion (completion-only loss) y no usar DPO ni RL en la fase inicial. Los hiperparametros propuestos en `pilot-config.json` (receta, no ejecutable) son: limite de secuencia 1024, batch 1, acumulacion 8, gradient checkpointing, rango 16 en proyecciones de atencion, 2 epocas a 1e-4. No se han publicado pesos entrenados, resultados de entrenamiento ni evaluaciones ejecutadas.

El dataset sintetico se organiza por "familias" de escenarios con tres estados contrastantes cada una: 27 familias en train, 9 en validacion y 9 en test, con 81, 27 y 27 estados distintos respectivamente (135 en total). Train tiene tres renderizados por estado y las particiones de evaluacion dos. Un script validador (`validate_dataset.py`) comprueba esquema, atribucion de evidencia contra la fuente, correspondencia de etiquetas, balance, unicidad y separacion exacta de familias, pero la model card aclara que esta validacion no es semantica e independiente: las tres particiones comparten politica, plantilla y varios conceptos, por lo que la ausencia de solapamiento exacto de familias no garantiza ausencia de fuga conceptual. Los scripts `build_dataset.py` y `score_predictions.py` verifican y puntuan predicciones JSONL con flujo fail-closed, y el scorer informa validez estricta de esquema, metricas por etiqueta, F1 macro, coincidencia exacta de evidencia y respuesta, falsos ALLOW, predicciones ausentes y consistencia a nivel de caso.

## Capacidades

- Evaluacion de acciones de agentes frente a politicas de confianza: la salida es una etiqueta ALLOW, HOLD o DENY en un objeto JSON del asistente, no una cadena de razonamiento ni una cadena de pensamiento oculta.
- Comprobacion de evidencia: el scorer exige coincidencia exacta de evidencia y respuesta, y detecta falsos ALLOW (llamadas erroneas de autorizacion).
- Consistencia entre estados contraprueba de una misma familia (los tres estados contrastantes del dataset).
- Ajuste fino supervisado compatible en formato con TRL SFTTrainer (registros conversacionales prompt-completion).
- Validez estricta de esquema como requisito de aceptacion (meta propuesta: 100 % de predicciones esquema-validas).
- No dispone de capacidades de tool calling, multimodalidad, audio, razonamiento multi-paso ni agentes declaradas; el modelo solo propone una decision que un motor externo confiable debe validar y hacer cumplir.

## Casos de uso

- Orquestacion de agentes con compuerta de politicas: el modelo emite ALLOW/HOLD/DENY como dictamen consultivo y un componente deterministico externo valida autorizacion, vincula actor, accion, argumentos, objetivo y caducidad, comprueba revocaciones y limites y bloquea el despacho fail-closed. Es adecuado porque la model card exige que el modelo nunca sea la autoridad de aprobacion unica.
- Motor de politicas determinista con asesoramiento en lenguaje natural: para reglas estructuradas simples, un motor deterministico resuelve la mayoria de los casos y el modelo solo se usa como asesor cuando la evidencia en lenguaje natural es ambigua; es la alternativa "mas fuerte" indicada en la model card.
- Filtro previo de solicitudes acreditadas en pipelines de automatizacion: se construye un JSON del caso del usuario y se exige que la respuesta sea JSON valido ALLOW/HOLD/DENY; el scorer penaliza falsos ALLOW, lo que permite fijar umbrales de aceptacion antes de pasar a ejecucion real.
- Evaluacion y regresion de pruebas de seguridad en CI: `score_predictions.py` puede ejecutarse sobre predicciones generadas en un pipeline para reportar F1 macro, validez estricta y falsos ALLOW, con el conjunto de test reservado para una unica evaluacion tras seleccionar el candidato en validacion.
- Arranque de un experimento de ajuste fino (piloto): la receta PEFT/LoRA sobre Qwen3-4B-Instruct-2507 con NF4 y loss marcial de finalizacion permite medir primero el checkpoint sin modificar sobre validacion, luego una prueba de humo de diez pasos y solo despues lanzar el piloto completo; conviene por su bajo consumo objetivo (pico estable por debajo de aproximadamente 10,5 GiB de memoria GPU dedicada) y su diseno de aislamiento de familias.
- Formacion y auditoria metodologica de conjuntos sinteticos de politicas: el repositorio incluye un generador determinista con validacion de esquema, atribucion de evidencia, balance y separacion de familias, util como referencia para disenar benchmarks de decision ALLOW/HOLD/DENY y para documentar fugas conceptuales entre particiones.
- Analisis de consistencia de decisiones contrafactuales: cada familia tiene tres estados contrastantes, lo que permite comprobar si el modelo mantiene coherencia entre variantes del mismo caso, hasta ahora solo como diseno experimental y sin resultados publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card define puertas de salida propuestas (100 % de esquema valido, 0 falsos ALLOW validos, >=90 % de recall en HOLD y DENY, >=90 % de coincidencia exacta de evidencia, y mejora sobre el modelo base en F1 macro o reduccion significativa de falsos ALLOW sin falsos DENY intolerables), pero explicitamente no son resultados alcanzados. Tampoco existen mediciones de VRAM ni de throughput para la configuracion propuesta.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El piloto de entrenamiento apunta a un pico estable por debajo de aproximadamente 10,5 GiB de memoria GPU dedicada, con un umbral propuesto de aborto de operador de 11.000 MiB (no aplicado por el propio paquete).
- GPU recomendadas: no disponibles. La model card advierte que 12 GB de VRAM fisica no garantizan 12 GB disponibles en WSL; conviene cerrar otras cargas GPU y medir con `nvidia-smi`.
- Cabeza en GPU de consumo: no confirmada; el objetivo del piloto esta dentro del rango de GPUs de 12 GB en el papel, pero no hay mediciones.
- Almacenamiento: al menos 25 GiB libres en el volumen de WSL previsto para un checkpoint de aproximadamente 8 GB en precision completa, cache y adaptadores.
- Opciones de despliegue: no se documenta vLLM, llama.cpp, Ollama ni TGI; la model card prohibe expresamente importar blobs cuantizados de Ollama como pesos de entrenamiento y pide fijar la revision exacta del checkpoint, versiones, hashes del dataset y plantilla de chat.
- Precisión: comprobar disponibilidad de BF16; usar FP16 solo si no esta disponible y verificar estabilidad. Un solo modelo cargado a la vez.
- Latencia y throughput estimados: no disponibles; la evaluacion propuesta usa decodificacion greedy con presupuesto de respuesta corto.

## Comparativa con modelos similares

No se dispone de modelos comparables publicados en la informacion proporcionada. Como referencia de categoria, el unico baseline citado es el checkpoint base propuesto, Qwen/Qwen3-4B-Instruct-2507 (4B parametros, solo texto, Apache-2.0), frente al cual el piloto pretende medir una mejora en F1 macro o en reduccion de falsos ALLOW; no se han publicado metricas para esa comparacion.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Resultados publicados |
|---|---|---|---|---|---|
| LogicGuard (S-Dreamer) | No entrenado; receta sobre base de 4B | 1024 (secuencia maxima propuesta) | No disponible | Dataset y scripts sinteticos | No disponibles |
| Qwen/Qwen3-4B-Instruct-2507 (base propuesto) | 4B | No disponible | Apache-2.0 | Checkpoint publico | No disponible en esta ficha |

## Limitaciones y advertencias

- Estado experimental: no es un modelo entrenado ni un control de seguridad de produccion. No contiene pesos, no hay descargas del modelo y no se ha ejecutado inferencia real.
- Sesgos: dataset sintetico creado con etiquetas autoradas de forma determinista, sin logs, credenciales, personas ni sistemas reales; no hay validacion semantica independiente.
- Fuga conceptual: las tres particiones comparten politica, plantilla compacta y varios conceptos; la separacion exacta de familias no garantiza ausencia de filtraje conceptual.
- Riesgo de alucinacion no medido: no existe evaluacion de robustez en el mundo real; con solo 27 estados distintos por particion held-out, incluso puntuaciones perfectas no demuestran seguridad ni generalizacion, y la model card pide un holdout autorado independientemente antes del despliegue.
- Riesgo de falsos ALLOW: el scorer los reporta explicitamente, pero no hay datos de cuantas veces aparecen; la salida mal formada debe fallar cerrada en el tiempo de ejecucion real.
- Restricciones de licencia: la licencia del paquete figura como no disponible en los metadatos; la licencia Apache-2.0 corresponde solo al checkpoint base propuesto, no se extiende necesariamente al adaptador ni a los datos.
- Caveat de cadena de seguridad: el modelo solo propone decisiones; el codigo externo de confianza debe validar autorizacion, vincular actor/accion/argumentos/objetivo/caducidad, comprobar revocaciones y limites y aplicar authority fail-closed. No interpretar ALLOW como permiso de despacho, y no convertir metadatos ni etiquetas esperadas en texto de prompt.
- Caveat de entrenamiento: nunca truncar prompts y finalizaciones completas; aplicar loss solo a los tokens de finalizacion; mantener test.jsonl fuera del ajuste y usarlo una sola vez tras elegir el candidato en validacion.
- Gobernanza: la model card indica que este paquete no levanta ninguna cautela de gobernanza (HOLD).

## Enlaces

- Hugging Face: https://huggingface.co/S-Dreamer/LogicGuard
- Paper citado en los tags: arxiv:2612.14924 (sin detalles disponibles en la informacion proporcionada)
- Nota: la model card incluye una seccion de fuentes truncada que comienza por "https://huggingfa"; no se dispone del resto del enlace.
