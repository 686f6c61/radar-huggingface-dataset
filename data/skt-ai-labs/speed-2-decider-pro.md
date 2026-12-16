# sKT-Ai-Labs/Speed-2-Decider-Pro

## Resumen

Speed-2 Decider Pro es un modelo especializado en la toma de decisiones tipificadas (typed decisions) desarrollado por sKT-Ai-Labs. Se trata de un ensemble de dos checkpoints afinados a partir de SPEED-2, un LLM MoE entrenado desde cero de aproximadamente 740 millones de parametros (881 millones contando embeddings con pesos atados). El modelo no genera texto libre: puntua opciones discretas y devuelve una distribucion de probabilidad calibrada sobre las alternativas presentadas.

Su relevancia radica en el enfoque: en lugar de un asistente conversacional generalista, es un clasificador de decisiones con calibracion por temperatura especifica para cada par (workflow, pregunta). Alcanza una precision de 0,606 en el conjunto de test oficial de typed-decisions (400 casos, 2000 decisiones), frente a 0,233 de la linea base zero-shot SFT y 0,5955 del mejor modelo individual. La licencia Apache-2.0 y el formato safetensors con codigo personalizado facilitan su inspeccion y reutilizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (32 expertos, top-2), 12 capas, hidden 512, atencion GQA 4 cabezas / 1 KV, head_dim 128, RoPE 10000 |
| Parametros totales | ~740M (~881M con embeddings, pesos atados) |
| Parametros activos | no disponible (MoE top-2 sobre 32 expertos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la model card no declara idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (dos checkpoints: `model.safetensors` y `decider-bigmix.safetensors`) |

## Arquitectura y entrenamiento

El modelo base Speed-2 es un transformer MoE de 12 capas con dimension oculta 512, 32 expertos con enrutamiento top-2 e intermedia de 1024, atencion con grouped-query attention (4 cabezas de consulta y 1 de clave-valor, head_dim 128) y RoPE con base 10000. El vocabulario es de 262.162 tokens. El repositorio ocupa 3,5 GB e incluye dos checkpoints.

Ambos checkpoints parten de `Shrijanagain/SPEED-2-DECISION-SFT`. El primero, `model.safetensors` (v3full), se afino con coincidencia de distribucion (KL mas 0,3 de entropia cruzada) sobre el split de entrenamiento de typed-decisions (1200 casos), 1 epoca a tasa de aprendizaje 5e-6. El segundo, `decider-bigmix.safetensors` (bigmix-6ep), se entreno adicionalmente con 731.215 elementos de decision de `MaziyarPanahi/OpenDecisionMix-1M` (sin solapamiento con el test) y despues 6 epocas de coincidencia de distribucion sobre el split de entrenamiento. La inferencia combina las dos distribuciones de probabilidad por opcion (media 0,5/0,5) y aplica una temperatura de calibracion por par (workflow, pregunta) almacenada en `calibration_params.json`, ajustada sobre entrenamiento. No se documentan datos sobre RLHF, DPO ni composicion del dataset de preentrenamiento del modelo base.

## Capacidades

- Puntuacion de decisiones tipificadas: dado un prompt con instrucciones, estado y una lista de opciones, devuelve una distribucion de probabilidad sobre las opciones y la decision por argmax.
- Ensemble de dos modelos con calibracion de temperatura por (workflow, pregunta).
- Salida calibrada: la model card reporta metricas de calibracion (ECE, Brier, KL) ademas de precision.
- Formato de chat personalizado: `### User:\n{instructions}\n\n{state}\n\nOptions:\n{opts}\n### Assistant:\n` con el tokenizador y la plantilla proporcionados.
- No dispone de generacion de texto libre, tool calling, capacidades de agente, vision, audio ni modo de razonamiento extendido segun la informacion disponible.
- Capacidades multilingues: no disponibles en la documentacion.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo puntua opciones discretas (categoria, prioridad, equipo) a partir del estado del ticket y devuelve probabilidades calibradas, lo que permite umbralizar y escalar a revision humana cuando la confianza es baja.
- Triage en flujos de trabajo automatizados: integrado en un orquestador que presenta al modelo el estado actual y las acciones posibles, el argmax selecciona la siguiente accion y la distribucion permite auditar la incertidumbre.
- Clasificacion de decisiones en pipelines de datos: con 2000 decisiones evaluadas en formato oficial y un archivo `predictions.jsonl` rescoreable, encaja en procesos de validacion y regresion de clasificadores de decision.
- Sistemas de recomendacion de opciones discretas: al devolver probabilidades calibradas por opcion, puede ordenar alternativas (planes, productos, configuraciones) en lugar de solo elegir una.
- Evaluacion de politicas de decision: el ensemble y la calibracion por workflow permiten comparar el comportamiento del modelo frente a una linea base SFT (0,233 de precision) en entornos controlados.
- Investigacion sobre calibracion en modelos pequeños: con 740M de parametros y metricas ECE/Brier/KL publicadas, sirve como referencia reproducible para estudiar el efecto de la coincidencia de distribucion y la calibracion por temperatura.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el test oficial de typed-decisions (400 casos, 2000 decisiones):

| Modelo | Precision | KL | Brier | ECE |
|---|---|---|---|---|
| Zero-shot SFT | 0,233 | 1,558 | 0,447 | 0,323 |
| v3 specialist (individual) | 0,5955 | 0,2859 | 0,1558 | 0,0843 |
| v3full (refit con 1200) | 0,598 | 0,317 | 0,162 | 0,036 |
| bigmix-6ep (731k decisiones) | 0,586 | 0,320 | 0,163 | 0,051 |
| Decider Pro (ensemble + temp cal) | 0,606 | 0,273 | 0,147 | 0,098 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con ~740M de parametros (881M con embeddings) en fp16 el peso ronda 1,5-1,8 GB por checkpoint, y el ensemble requiere cargar dos checkpoints en memoria (del orden de 3-3,5 GB en fp16).
- GPU recomendadas: no disponible en la documentacion; por tamano, el modelo cabe en GPU de consumo como RTX 3090 o RTX 4090 en fp16.
- Cabe en GPU de consumo: si, segun el tamano de pesos, aunque la model card no lo confirma.
- Opciones de despliegue: la model card solo documenta inferencia con `transformers` (`AutoModelForCausalLM` con `trust_remote_code=True`) y `safetensors`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card indica inferencia estilo batch-1 y un unico forward por modelo para puntuar todas las opciones.

## Comparativa con modelos similares

No se han identificado modelos comparables en la informacion proporcionada. La model card solo compara contra variantes del propio Speed-2 (zero-shot SFT, v3 specialist, v3full, bigmix-6ep), recogidas en la tabla de benchmarks. No hay datos de parametros, contexto, rendimiento ni licencia de alternativas de la misma categoria.

## Limitaciones y advertencias

- Modo especialista: el checkpoint v3full esta ajustado sobre el split de entrenamiento de typed-decisions, por lo que su rendimiento fuera de esa distribucion no esta documentado.
- Inferencia estilo batch-1 y prompts de decision de un solo turno; no soporta conversaciones multiturno ni generacion libre.
- Formato de chat personalizado obligatorio (`### User:` / `### Assistant:`); usar otra plantilla puede degradar los resultados.
- Requiere `trust_remote_code=True` y codigo personalizado, lo que implica revisar el codigo antes de ejecutarlo en produccion.
- ECE del ensemble (0,098) es peor que el de v3full (0,036), aunque la precision es mayor; conviene valorar el compromiso entre precision y calibracion.
- No se documentan sesgos conocidos, riesgo de alucinacion (el modelo no genera texto libre) ni limitaciones de idioma.
- Licencia Apache-2.0: permite uso comercial, pero al ser codigo personalizado conviene verificar las dependencias del repositorio.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/sKT-Ai-Labs/Speed-2-Decider-Pro
- Modelo base de partida citado en la model card: `Shrijanagain/SPEED-2-DECISION-SFT` (no se proporciona URL)
- Dataset citado en la model card: `MaziyarPanahi/OpenDecisionMix-1M` (no se proporciona URL)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
