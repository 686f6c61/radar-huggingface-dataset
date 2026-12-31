# Sentovara/Sentinel-214M-RGLL-Clean-Instruct

## Resumen

Sentinel-214M-RGLL-Clean-Instruct es un modelo de generacion de texto de 213,9 millones de parametros desarrollado por Sentovara, afinado a partir de Sentinel-214M-Base. Sigue la arquitectura Qwen3 (carga con `transformers` estandar) e incorpora tokenizador propio, con una ventana de contexto de 2.048 tokens. Su proposito es servir como modelo pequeno ("small language model") entrenado desde cero, orientado a conversacion de un solo turno.

Su interes principal reside en el metodo de entrenamiento: RGLL (Retention-Gated Learning Loops), una tecnica de aprendizaje continuo disenada por Jonathan Harriss para mejorar capacidades concretas sin provocar olvido catastrofico del conocimiento ya adquirido. El autor reporta mejoras notables frente a Sentinel-214M-Instruct en tareas como ARC-Challenge (+31,4%) y ArithMark-3 (+71,0%) sin emplear preguntas de esos tests como material de practica.

El modelo es relevante para quienes investigan entrenamiento eficiente de modelos pequenos con aprendizaje continuo, y para desarrolladores que necesitan un modelo de ~214M parametros, ligero y desplegable en hardware muy modesto, con licencia permisiva CC-BY-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer denso), tokenizador propio |
| Parametros totales | 213.945.344 (~213,9M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | BF16, Q8_0 (GGUF); safetensors en precision nativa |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

Sentinel-214M-RGLL-Clean-Instruct emplea la arquitectura Qwen3 en configuracion densa de 213,9M de parametros, con el mismo diseno y tokenizador que Sentinel-214M-Base, del que deriva por finetune. La longitud maxima de contexto es de 2.048 tokens.

El entrenamiento combina dos fases. Primero se aplica RGLL (Retention-Gated Learning Loops) de forma dirigida, una habilidad cada vez, usando datasets externos, matematicas generadas por el propio proyecto y lecciones redactadas por un modelo profesor. El autor afirma que no se utilizo ninguna pregunta de HellaSwag, ARC, PIQA ni ArithMark como material de practica. Despues se aplica el mismo estadio instruct que en Sentinel-214M-Instruct. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles, disenada para un unico turno (una pregunta, una respuesta).
- Razonamiento basico y respuesta a preguntas de sentido comun y ciencia (evaluado en HellaSwag, ARC-Easy y ARC-Challenge).
- Aritmetica y matematicas elementales, con mejoras destacadas en ArithMark-3 respecto al modelo base de la saga.
- Inferencia fisica basica (evaluado en PIQA).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles.
- Modos especiales (thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Clasificacion y respuesta a preguntas en ingles de baja carga: con 213,9M de parametros y 2.048 tokens de contexto, cabe en CPUs o GPUs integradas y responde a preguntas cortas de dificultad moderada, como demuestran sus resultados en ARC-Easy (70,5).
- Evaluacion academica de tecnicas de aprendizaje continuo: sirve como referencia reproducible para comparar metodos que mitigan el olvido catastrofico frente al modelo Sentinel-214M-Instruct.
- Generacion de respuestas cortas en aplicaciones embebidas: su tamano permite integrarlo en dispositivos con memoria limitada para tareas de conversacion de un solo turno.
- Prototipado rapido de pipelines con `transformers` y TGI: al usar la arquitectura Qwen3 y exportarse a GGUF, se puede desplegar en llama.cpp o entornos compatibles con text-generation-inference.
- Tareas de aritmetica sencilla dentro de flujos automatizados (por ejemplo, verificacion de operaciones) aprovechando la mejora del 71,0% en ArithMark-3 respecto a la variante anterior.
- Investigacion comparativa de modelos pequenos: util como linea base en benchmarks de razonamiento de modelos por debajo de 300M de parametros.

## Benchmarks y rendimiento

Precision zero-shot normalizada, lm-evaluation-harness 0.4.13:

| Modelo | HellaSwag | ARC-Easy | ARC-Challenge | PIQA | ArithMark-3 | Indice |
|---|---|---|---|---|---|---|
| Sentinel-214M-RGLL-Clean-Instruct | 46.1 | 70.5 | 43.2 | 70.1 | 77.8 | 43.6 |
| Sentinel-214M-Instruct | 45.5 | 59.3 | 32.9 | 69.9 | 45.5 | 30.9 |
| Cambio | +1.4% | +18.9% | +31.4% | +0.2% | +71.0% | +41.3% |

El indice emplea la formula de Open_SLM_Leaderboard con ArithMark-3, con ejecucion propia del autor. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, aproximadamente 0,43 GB solo de pesos (213,9M x 2 bytes), mas memoria de activaciones y cache KV; en Q8_0, aproximadamente 0,21 GB de pesos.
- GPU recomendadas: cualquier GPU consumer es sobrada; el modelo es adecuado incluso para CPU y GPUs integradas. No se dispone de datos especificos de A100, H100 o RTX 4090.
- Cabe en GPU consumer: si, en practicamente cualquier GPU actual (GTX 1060, RTX 3060, RTX 4090) y en muchas CPUs con GGUF.
- Opciones de despliegue: `transformers`, llama.cpp (via GGUF), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible`) y cualquier entorno compatible con endpoints.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Indice / rendimiento | Disponibilidad |
|---|---|---|---|---|---|
| Sentinel-214M-RGLL-Clean-Instruct | 213,9M | 2.048 | CC-BY-4.0 | Indice 43,6 | Hugging Face (safetensors, GGUF) |
| Sentinel-214M-Instruct | ~213,9M | 2.048 | CC-BY-4.0 | Indice 30,9 | Hugging Face |
| Sentinel-214M-Base | ~213,9M | 2.048 | CC-BY-4.0 | No disponible | Hugging Face |

No se dispone de datos comparativos con modelos de otros autores de tamano y tarea equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues declaradas.
- Contexto limitado a 2.048 tokens, suficiente para preguntas cortas pero no para conversaciones largas ni documentos extensos.
- Disenado para chat de un unico turno; no hay garantia de coherencia multi-turno ni soporte de agentes.
- Riesgo de alucinacion propio de un modelo de 213,9M de parametros con entrenamiento limitado; la precision en ARC-Challenge (43,2) indica margen de mejora en razonamiento complejo.
- La licencia CC-BY-4.0 permite uso comercial, pero exige atribucion y no garantiza ausencia de sesgos en los datos de entrenamiento, que no se detallan.
- El autor indica que el modelo fue ejecutado por Claude (Anthropic) bajo las decisiones de Jonathan Harriss; conviene revisar la documentacion de credito para atribucion correcta.
- No se detallan composicion del dataset ni proceso de alineacion; el autor afirma que no se incluyeron preguntas de los benchmarks como practica, pero no hay verificacion independiente publica.

## Enlaces

- Hugging Face: https://huggingface.co/Sentovara/Sentinel-214M-RGLL-Clean-Instruct
- Modelo base: https://huggingface.co/Sentovara/Sentinel-214M-Base
- Variante instruct previa: https://huggingface.co/Sentovara/Sentinel-214M-Instruct
- GGUFs incluidos en el repositorio: `Sentinel-214M-RGLL-Clean-Instruct-BF16.gguf` y `Sentinel-214M-RGLL-Clean-Instruct-Q8_0.gguf`
