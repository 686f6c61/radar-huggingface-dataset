# reaperdoesntknow/Dualmind-Qwen-1.7B-Thinking

## Resumen

Dualmind-Qwen-1.7B-Thinking es un modelo de lenguaje de 2.031.739.904 parametros (1.7B efectivos) desarrollado por reaperdoesntknow bajo el sello Convergent Intelligence LLC: Research Division. Se trata de un ajuste fino por SFT sobre Disctil-Qwen3-1.7B, que a su vez deriva de Qwen3-1.7B, entrenado sobre aproximadamente 2,5 millones de tokens de trazas de razonamiento de Claude Opus 4.6 procedentes del dataset Opus-4.6-Reasoning-3000x-filtered, complementado con LongWriter-6k.

El objetivo declarado es destilar el "shape of deliberation" de un modelo frontera en un modelo pequeno: cadenas de razonamiento largas, autocorreccion, backtracking y sintesis de multiples enfoques. La tesis DualMind sostiene que el bucle cognitivo (explorar, examinar, responder) puede absorberse como senal de entrenamiento mediante SFT estandar, sin cambios arquitectonicos.

Es relevante por su enfoque de destilacion de trazas de razonamiento de un profesor propietario hacia un modelo de 1.7B con licencia Apache 2.0, orientado a despliegue en el borde (edge). La arquitectura es un transformer Qwen3ForCausalLM con 28 capas, atencion GQA (16 cabezas Q, 8 KV), hidden size 2048 y ventana de contexto maxima de 40.960 tokens, aunque el entrenamiento se realizo con longitud maxima de secuencia de 4.096.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only, GQA) |
| Parametros totales | 2.031.739.904 (~2,03B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens (posicion maxima); entrenado a 4.096 |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16 safetensors) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); repo de 8,1 GB |
| Hidden size | 2048 |
| Capas | 28 |
| Cabezas de atencion | 16 (Q) / 8 (KV), GQA |
| Dimension de cabeza | 128 |
| Intermediate size | 6144 |
| Vocabulario | 151.936 |
| Funcion de activacion | SiLU |
| Precision de entrenamiento | BF16 |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen3 con atencion de consultas agrupadas (GQA) de 16 cabezas de consulta y 8 de clave/valor, 28 capas, hidden size 2048, dimension de cabeza 128 e intermediate size 6144, con activacion SiLU y vocabulario de 151.936 tokens. Los pesos se distribuyen en BF16. No emplea mezcla de expertos ni arquitecturas hibridas SSM.

El entrenamiento consistio en un SFT con TRL SFTTrainer sobre el modelo base Disctil-Qwen3-1.7B, usando el dataset Opus-4.6-Reasoning-3000x-filtered (trazas de razonamiento extendido de Claude Opus 4.6 con rechazos eliminados) y anadiendo LongWriter-6k. Se anadieron aproximadamente 2,5 millones de tokens, con longitud maxima de secuencia 4.096, 512 pasos totales y aproximadamente 7,4 epocas sobre una NVIDIA H100 en BF16. La perdida de entrenamiento paso de 1,744 a 1,455 y la de evaluacion cerro en 1,406, por debajo de la de entrenamiento, lo que el autor interpreta como ausencia de sobreajuste. La precision por token subio del 61,0% al 67,8%. No se documenta RLHF ni DPO; la innovacion declarada es la destilacion de trazas de razonamiento de un profesor frontera como senal de SFT para inducir un patron de deliberacion multifase (explorar, reconsiderar, concluir).

## Capacidades

- Generacion de texto conversacional en ingles con cadenas de razonamiento extendidas.
- Razonamiento multifase con autocorreccion, backtracking y sintesis de enfoques alternativos, inducido por las trazas del profesor.
- Estructura deliberativa natural: el modelo puede explorar, reconsiderar y concluir en la misma respuesta.
- Soporte de plantilla de chat mediante `apply_chat_template` (formato Qwen3).
- Capacidad de generacion larga (ventana de entrenamiento de 4.096 tokens, recomendacion de 1.024 a 2.048 tokens nuevos).
- Capacidades multilingues: no disponibles; la model card solo declara ingles.
- Tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad formal; el razonamiento multi-paso interno si esta inducido por entrenamiento.
- Vision, audio o modo thinking explicito con etiquetas: no disponible.

## Casos de uso

- Razonamiento explicito en asistentes tecnicos: el modelo genera cadenas de deliberacion con autocorreccion, util para explicar decisiones paso a paso en dominios como fisica o logica, donde el usuario necesita ver el proceso y no solo la respuesta.
- Despliegue en el borde (edge): con 2,03B parametros y pesos BF16 de 8,1 GB, puede ejecutarse en hardware con recursos limitados (estaciones de trabajo, dispositivos con GPU de gama media) para tareas de generacion de texto sin depender de la nube.
- Prototipado de pipelines de razonamiento: sirve como banco de pruebas para evaluar tecnicas de destilacion de trazas de razonamiento antes de escalar a modelos mayores, gracias a su bajo coste de inferencia.
- Generacion de explicaciones educativas: su tendencia a explorar y reconsiderar encaja en la produccion de tutoriales o resoluciones comentadas donde se muestran intentos fallidos y correcciones.
- Investigacion sobre SFT y destilacion: util para reproducir o comparar metodologias DualMind frente a variantes con otros profesores (LogicInference, TopologicalQwen) dentro de la misma familia.
- Generacion de texto largo controlada: con temperatura 0,6-0,8 y penalizacion de repeticion 1,1-1,2, adecuado para redactar borradores extensos o analisis con estructura deliberativa.
- Fine-tuning posterior como base: al estar bajo Apache 2.0 y sobre Qwen3, puede servir de punto de partida para ajustes especificos de dominio en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas de entrenamiento:

| Metrica | Inicio | Fin |
|---|---|---|
| Perdida de entrenamiento | 1,744 | 1,455 |
| Perdida de evaluacion | no disponible | 1,406 |
| Precision por token | 61,0% | 67,8% |

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 4,1 GB solo para pesos (2,03B x 2 bytes), mas overhead de activaciones y cache KV; en la practica, en torno a 5-7 GB con contexto moderado.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 2,1 GB de pesos; en 4 bits, alrededor de 1,1 GB, aunque el autor no publica variantes cuantizadas oficiales.
- GPU recomendadas: NVIDIA H100 fue el hardware de entrenamiento; para inferencia son suficientes GPUs consumer como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090 24 GB.
- Cabe en GPU consumer: si, en modelos con 8 GB o mas de VRAM en BF16, y en GPUs de 4-6 GB si se cuantiza.
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y previsiblemente llama.cpp, Ollama o vLLM mediante conversion a GGUF, aunque no se documentan de forma oficial.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Senal de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dualmind-Qwen-1.7B-Thinking | ~2,03B | 40.960 (entrenado a 4.096) | Trazas de Claude Opus 4.6 (SFT) | Apache 2.0 | Hugging Face |
| DualMind | no disponible | no disponible | LogicInference | no disponible | Hugging Face |
| TopologicalQwen | no disponible | no disponible | 30B-Thinking (TKD) | no disponible | Hugging Face |
| Disctil-Qwen3-1.7B (base) | ~2,03B | no disponible | Refinamiento DISC | no disponible | Hugging Face |

La comparativa externa con modelos de otros autores no esta disponible en la informacion proporcionada; las alternativas documentadas pertenecen a la misma familia DualMind del mismo autor, con la misma metodologia y distintos profesores.

## Limitaciones y advertencias

- Entrenado principalmente en ingles; el soporte multilingue no esta garantizado y la model card solo declara `en`.
- Riesgo de alucinacion inherente a un modelo de 1.7B destilado; las trazas de razonamiento no garantizan correccion factual.
- El dataset de destilacion proviene de trazas de un modelo propietario de Anthropic; el autor indica que se eliminaron los rechazos, lo que puede reducir los comportamientos de rechazo de seguridad y aumentar el riesgo de respuestas inapropiadas.
- La destilacion de un modelo frontera puede reproducir sesgos presentes en las trazas del profesor, no documentados por el autor.
- Ventana de entrenamiento de 4.096 tokens frente a una posicion maxima de 40.960: el rendimiento mas alla de 4.096 no esta validado.
- Tendencia a cadenas de razonamiento largas; requiere penalizacion de repeticion (1,1-1,2) para evitar bucles y un presupuesto de tokens generosos (1.024-2.048).
- Licencia Apache 2.0 permite uso comercial, pero el origen de los datos de entrenamiento (trazas de un modelo propietario) puede plantear dudas legales que el autor no aborda.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas, por lo que no deberia adoptarse en produccion sin evaluacion propia.
- Modelo de nicho con 1 like y alrededor de 2.000 descargas en el momento de la consulta; soporte y mantenimiento limitados.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/Dualmind-Qwen-1.7B-Thinking
- Modelo base: https://huggingface.co/reaperdoesntknow/Disctil-Qwen3-1.7B
- Modelo base declarado en metadatos: https://huggingface.co/reaperdoesntknow/DualMinded-Qwen3-1.7B
- Variante DualMind: https://huggingface.co/reaperdoesntknow/DualMind
- Variante TopologicalQwen: https://huggingface.co/reaperdoesntknow/TopologicalQwen
- Dataset de destilacion: https://huggingface.co/datasets/nohurry/Opus-4.6-Reasoning-3000x-filtered
- Dataset adicional: https://huggingface.co/datasets/zai-org/LongWriter-6k
- Repositorio del modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
