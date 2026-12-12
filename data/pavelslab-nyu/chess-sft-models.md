# pavelslab-nyu/Chess-SFT-Models

## Resumen

Chess-SFT-Models es una colección de modelos de lenguaje de pequeno tamano especializados en ajedrez, publicada por el grupo pavelslab-nyu (NYU) como material suplementario del estudio "Understanding Reasoning from Pretraining to Post-Training" (arXiv:2607.16097). No se trata de un unico modelo, sino de un repositorio con 49 subcarpetas, cada una correspondiente a un modelo entrenado con un presupuesto concreto de parametros y de tokens de preentrenamiento, lo que permite analizar empiricamente como escala el razonamiento en ajedrez segun el reparto de computo entre preentrenamiento y post-entrenamiento.

Los modelos van desde 20 millones hasta 680 millones de parametros y se han preentrenado con entre 0,080 y 53 mil millones de tokens, siempre sobre un corpus de partidas de ajedrez. Sobre cada base preentrenada se aplica un ajuste supervisado (SFT) en modo *thinking*, que ensena al modelo a emitir un razonamiento intermedio antes de jugar la jugada. El resultado es una familia de modelos que resuelve un problema muy concreto: el razonamiento multi-turno en un dominio cerrado y verificable (ajedrez), con la ventaja de que el exito se puede medir de forma objetiva mediante pass@k.

La relevancia actual es metodologica: el repositorio permite comparar directamente, para cada tamano, el rendimiento del modelo base frente al modelo con SFT-thinking, y trazar curvas de escalado de razonamiento. El modelo mas capaz de la tabla, `model_680m_32B`, alcanza un 85,3 % de pass@1 y un 100 % de pass@16 en el benchmark test_B0, mientras que el modelo mas pequeno util (`model_50m_17B`) llega al 62,5 % de pass@1 con solo 50 millones de parametros. La licencia es MIT y los pesos se distribuyen en formato safetensors para transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (variante denominada qwen3 en las etiquetas del repositorio; detalles de capas y atencion no disponibles) |
| Parametros totales | 20M, 32M, 50M, 100M, 200M, 410M y 680M segun la subcarpeta (49 variantes en total) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | no disponible (el dominio es notacion de ajedrez, no lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers, requiere `trust_remote_code=True` por tokenizer propio) |

## Arquitectura y entrenamiento

La familia sigue una receta de dos fases sobre un transformer decoder-only de escala reducida. En la primera fase, cada modelo se preentrena sobre partidas de ajedrez con un presupuesto fijo de tokens que varia entre 0,080 y 53 mil millones, segun la variante. En la segunda, se aplica un ajuste supervisado en modo *thinking*: el modelo aprende a generar una secuencia de razonamiento antes de emitir la jugada, y el prompt debe terminar con el token especial `<T>` (token think) para que el modelo arranque el rollout. Esta separacion preentrenamiento/post-entrenamiento es precisamente el objeto de estudio del paper: el repositorio existe para medir como cambia la contribucion del razonamiento segun el tamano del modelo y el numero de tokens vistos.

La innovacion tecnica destacable no es arquitectonica sino experimental: la malla de configuraciones (7 tamanos x varios presupuestos de tokens) permite estimar curvas de escalado del razonamiento en un dominio con recompensa verificable. Ademas, los modelos incorporan un tokenizer propio (`tokenizer.py`) adaptado a la notacion de ajedrez, lo que obliga a cargar con codigo remoto y a descargar la subcarpeta completa en local, ya que el cargador de codigo remoto ignora el argumento `subfolder`. El repositorio incluye un script `generate.py` con un prompt por defecto correspondiente a una posicion `test_B0`.

## Capacidades

- Generacion de jugadas de ajedrez a partir de una secuencia de movimientos en notacion algebraica.
- Razonamiento multi-turno en modo *thinking*: emite una cadena de razonamiento intermedia antes de la jugada, activada por el token `<T>`.
- Planificacion de lineas y calculo de continuaciones dentro de una partida (rollouts).
- Evaluacion objetiva de la calidad mediante pass@k sobre posiciones de test.
- Especializacion de dominio: no esta pensado para lenguaje natural general, codigo ni matematicas fuera del ajedrez.
- No se documenta soporte de tool calling, function calling, agentes genericos, vision, audio ni capacidades multilingues.

## Casos de uso

- Investigacion sobre escalado del razonamiento: comparar, para un mismo tamano, el pass@1 del modelo base frente al modelo con SFT-thinking permite aislar la contribucion del post-entrenamiento y ajustar curvas de escalado con datos propios.
- Analisis de eficiencia de computo: con la malla de 49 configuraciones se puede responder a preguntas del tipo "con 50M de parametros, cuantos tokens de preentrenamiento hacen falta para superar el 60 % de pass@1" (la respuesta empirica esta en la tabla: unos 17B).
- Motor de sugerencia de jugadas en entornos docentes o de analisis: los modelos de 200M-680M ofrecen pass@16 cercanos al 100 %, utiles para generar candidatos que luego se filtran con un motor clasico.
- Generacion de datos sinteticos de ajedrez: los rollouts del modo thinking pueden servir para aumentar corpus de entrenamiento o para estudiar la calidad del razonamiento generado.
- Benchmark de infraestructura de inferencia: al ser modelos de 20M-680M, son ideales para validar pipelines de despliegue, tokenizers personalizados y evaluacion pass@k a bajo coste.
- Reproducibilidad academica: el repositorio incluye el script de generacion y las instrucciones de carga, lo que facilita replicar los experimentos del paper en un solo nodo con GPU de consumo.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card: pass@k sobre el benchmark multi-turno de ajedrez test_B0, modelo SFT-thinking. Se reproduce una seleccion representativa de la tabla completa.

| Modelo | Parametros | Tokens de preentrenamiento | pass@1 | pass@16 |
|---|---|---|---|---|
| model_20m_0.53B | 20M | 0,53B | 11,9 % | 71,6 % |
| model_20m_16B | 20M | 16B | 36,8 % | 93,2 % |
| model_20m_40B | 20M | 40B | 36,9 % | 95,5 % |
| model_50m_17B | 50M | 17B | 62,5 % | 98,9 % |
| model_100m_8.0B | 100M | 8,0B | 64,6 % | 100,0 % |
| model_200m_53B | 200M | 53B | 77,2 % | 99,6 % |
| model_680m_32B | 680M | 32B | 85,3 % | 100,0 % |
| model_680m_48B | 680M | 48B | 81,1 % | 100,0 % |

No se han publicado en la informacion disponible resultados de benchmarks estandar de lenguaje (MMLU, HumanEval, GSM8K) ni comparaciones con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: los modelos de 20M-50M caben en menos de 1 GB en fp32; los de 200M en torno a 1 GB; los de 680M en torno a 3 GB en fp32 y menos de 1 GB en cuantizacion de 8 bits. Son estimaciones a partir del numero de parametros, no datos publicados.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente para todas las variantes; no se requiere A100 ni H100.
- Cabe en GPU consumer: si, todas las variantes, incluidas las de 680M.
- Opciones de despliegue: transformers con `trust_remote_code=True` es la via documentada; el tokenizer propio y la carga desde ruta local limitan el uso directo de vLLM, TGI o llama.cpp, que no estan documentados por el autor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de comparaciones publicadas con otros modelos de ajedrez en la informacion proporcionada. Como referencia de categoria, se puede contrastar con motores clasicos de ajedrez (Stockfish, Leela Chess Zero), que no son modelos de lenguaje y no admiten comparacion directa en parametros ni en pass@k sobre este benchmark.

| Modelo | Parametros | Contexto | pass@1 (test_B0) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chess-SFT-Models (680M) | 680M | no disponible | 85,3 % | MIT | Hugging Face |
| Chess-SFT-Models (50M) | 50M | no disponible | 62,5 % | MIT | Hugging Face |
| Motores clasicos de ajedrez | no aplica | no aplica | no comparable | GPL u otras | Amplia |

## Limitaciones y advertencias

- Dominio estrictamente cerrado: los modelos solo generan ajedrez; no son utiles para texto general, codigo ni tareas multilingues.
- Requieren el token `<T>` al final del prompt; sin el, la generacion no funciona como se espera, segun advierte el autor.
- Carga no estandar: el tokenizer propio exige `trust_remote_code=True`, y el cargador de codigo remoto ignora `subfolder`, por lo que hay que descargar la subcarpeta en local antes de cargar.
- Riesgo de alucinacion: al ser modelos generativos, pueden producir jugadas ilegales o lineas incoherentes; la validacion con un motor o un comprobador de legalidad es imprescindible en produccion.
- No se documentan sesgos, limitaciones de contexto ni comportamiento fuera del dominio.
- La licencia MIT permite uso comercial, pero el repositorio no ofrece garantias ni soporte; conviene revisar el paper para entender el alcance de los resultados.
- El rendimiento no es monotonico con los tokens de preentrenamiento: por ejemplo, `model_680m_48B` (81,1 % pass@1) rinde peor que `model_680m_32B` (85,3 %), lo que desaconseja elegir la variante mas grande sin evaluar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/pavelslab-nyu/Chess-SFT-Models
- Paper: https://arxiv.org/pdf/2607.16097
- Referencia arXiv: arXiv:2607.16097
