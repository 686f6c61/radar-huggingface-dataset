# recordrally/training-kit

## Resumen
`recordrally/training-kit` no es un modelo de pesos abiertos al uso, sino un kit de entrenamiento distribuido como repositorio de Hugging Face que contiene un notebook de Colab, scripts de evaluación y datos de práctica para entrenar un modelo pequeno sobre uno de tres juegos (`castles`, `word-vault` y `robot-vacuum`). Lo publica el usuario `recordrally` el 23 de diciembre de 2026 bajo licencia MIT, con descargas y likes a cero en el momento de la consulta.

El kit aplica un pipeline de aprendizaje por refuerzo en dos fases sobre modelos base de entre 3.1B y 5.1B parametros: primero una busqueda sin modelo genera respuestas de referencia para 480 problemas de practica y se hace SFT; despues el modelo responde ocho veces cada problema y aprende de sus propias puntuaciones con GRPO, con retroceso al checkpoint de SFT si las respuestas empeoran. El resultado es un adaptador LoRA de 46 a 66 MB, por lo que el coste de entrenamiento e inferencia es bajo y cabe en una GPU T4 gratuita de Colab en cuantizacion de 4 bits.

Su relevancia practica es metodologica: sirve como receta reproducible y verificable (con puntuacion antes y despues del entrenamiento) para experimentar con SFT + GRPO y LoRA en entornos de recursos limitados, y como banco de pruebas para evaluar modelos pequenos en tareas de decision estructurada y generacion de programas cortos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio no define arquitectura propia; entrena adaptadores LoRA sobre modelos base de terceros) |
| Parametros totales | No disponible (adaptador LoRA de 46 a 66 MB; los modelos base oscilan entre 3.1B y 5.1B parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits y 16 bits (parametro `bits` de `league_judge.py`; soporte de carga en 4 bits con `bitsandbytes`) |
| Idiomas soportados | No disponible |
| Licencia | MIT para el kit; cada modelo base conserva su licencia (Apache 2.0 y MIT segun la tabla del autor) |
| Formato de pesos | Adaptadores LoRA en PEFT y en MLX; pesos del modelo base en safetensors (segun repositorios de origen) |

Tabla de modelos base soportados por el kit:

| Clave `MODEL` | Modelo base | Parametros | Licencia |
|---|---|---|---|
| `qwen3-4b` | Qwen/Qwen3-4B | 4.0B | Apache 2.0 |
| `qwen3.5-4b` | Qwen/Qwen3.5-4B | 4.7B | Apache 2.0 |
| `gemma-4-e2b` | google/gemma-4-E2B-it | 5.1B | Apache 2.0 |
| `phi-4-mini` | microsoft/Phi-4-mini-instruct | 3.8B | MIT |
| `ministral-3-3b` | mistralai/Ministral-3-3B-Instruct-2512-BF16 | 3.8B | Apache 2.0 |
| `smollm3-3b` | HuggingFaceTB/SmolLM3-3B | 3.1B | Apache 2.0 |
| `granite-4.2-3b` | ibm-granite/granite-4.2-3b | 3.7B | Apache 2.0 |

## Arquitectura y entrenamiento
El kit no entrena un modelo desde cero: parte de modelos base transformer de terceros de 3.1B a 5.1B parametros y ajusta adaptadores LoRA. El proceso descrito por el autor consta de tres pasos: (1) una busqueda sin modelo que genera buenas respuestas para 480 problemas de practica; (2) SFT del modelo sobre esas respuestas; (3) GRPO, en el que el modelo responde ocho veces a cada problema de practica y aprende de sus propias puntuaciones, con recorrido de retroceso al estado posterior al paso 2 si las primeras respuestas empeoran. El adaptador resultante pesa entre 46 y 66 MB segun el modelo base.

Los tres juegos que definen la tarea son: `castles`, donde el modelo decide como repartir 100 soldados entre diez castillos frente a rivales que hacen lo mismo; `word-vault`, donde elige tres palabras de 25 candidatas que ocultan oro que pocos rivales tomaran; y `robot-vacuum`, donde genera un programa de hasta 24 letras para un robot de limpieza. Las reglas, prompts y puntuaciones viven en `record_rally_eval.py`, que solo requiere Python 3.9. El tiempo de entrenamiento declarado es de 10 a 25 minutos en una GPU T4 de Colab. No se aportan detalles sobre hiperparametros, rangos de LoRA, tokens de entrenamiento ni composicion del dataset mas alla de los 480 problemas de practica y las 800 tablas de `word-vault` en `practice_boards.json` (64 de ellas bajo `exam` con temas no presentes en `practice`).

## Capacidades
- Evaluacion y entrenamiento de modelos pequenos en tareas de decision estrategica con puntuacion objetiva y comparable antes y despues del ajuste.
- Aprendizaje de reparto de recursos (`castles`): asignacion de 100 soldados en diez castillos contra rivales simulados.
- Aprendizaje de seleccion bajo incertidumbre (`word-vault`): eleccion de tres palabras entre 25 candidatas condicionada por el comportamiento esperado de los rivales.
- Generacion de programas cortos (`robot-vacuum`): secuencias de hasta 24 letras ejecutables por un interprete de reglas.
- Soporte de adaptadores LoRA en formato PEFT y MLX, lo que permite entrenar y evaluar con cadenas de herramientas distintas.
- Inferencia con decodificacion sin muestreo y en lote (`league_judge.py`), con carga en 4 o 16 bits.
- Metricas reproducibles de temporada: `python league_judge.py season.json --run` vuelve a ejecutar las entradas de una temporada y compara las respuestas; con corte anticipado si un modelo no acierta ninguna respuesta de los primeros 25 problemas.
- No se documentan capacidades de tool calling, vision, audio ni razonamiento multi-paso fuera de lo que anaden los modelos base.

## Casos de uso
- Prototipado de RL en una sola GPU: investigadores y desarrolladores sin cluster pueden poner a punto la receta completa (busqueda de referencia, SFT y GRPO) sobre un modelo de ~4B en 10-25 minutos con una T4 gratuita, lo que permite iterar sobre el diseno de recompensas.
- Diseno y depuracion de funciones de recompensa: al estar las reglas y la puntuacion aisladas en `record_rally_eval.py` (solo Python 3.9), se pueden modificar las reglas y medir el efecto en la puntuacion media del modelo sin tocar el pipeline de entrenamiento.
- Comparacion reproducible de modelos base: la tabla de siete modelos base de 3.1B a 5.1B con la misma receta permite obtener una comparativa controlada del efecto del SFT+GRPO segun el modelo de partida.
- Evaluacion comunitaria tipo temporada: `league_judge.py` ejecuta entradas de temporada y compara respuestas contra las respuestas publicadas, de modo que sirve para clasificar adaptadores enviados por varios participantes bajo las mismas condiciones de lote y cuantizacion.
- Experimentacion con alineacion tipo enriquecimiento de respuestas sobre problemas de practica: el esquema de ocho respuestas por problema con retroceso al checkpoint de SFT es directamente reutilizable para analizar sensibilidad a hiperparametros de GRPO en funciones de recompensa escasas y deterministas.
- Benchmark sintetico para aprender a analizar agentes con final de episodio: los tres juegos emiten recompensas acotadas (por ejemplo `castles` devuelve el porcentaje de batallas ganadas), lo que los hace utiles como caso de juguete para probar infraestructura de entrenamiento por refuerzo en produccion controlada.
- Uso educativo: el notebook, los scripts y el conjunto de problemas con particion `exam` sirven como material de curso para explicar SFT, LoRA y GRPO con metricas tangibles.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor solo menciona que el notebook muestra la puntuacion antes y despues del entrenamiento para los tres juegos, sin cifras concretas en la model card.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; con modelos base de 3.1B a 5.1B en 4 bits, el rango tipico esperado esta entre 3 y 5 GB de pesos, pero el kit no publica medidas.
- GPU recomendadas: el autor indica una GPU T4 gratuita de Colab para entrenamiento; `league_judge.py` requiere una GPU CUDA.
- Cabe en GPU de consumo: el kit afirma que cada modelo base cabe en la GPU gratuita de Colab en 4 bits, lo que implica compatibilidad con GPU de consumo con al menos 8-16 GB de VRAM; modelos concretos no disponibles.
- Opciones de despliegue: PyTorch con `bitsandbytes` (`bits=4` o `bits=16`) mediante `league_judge.py`; carga de adaptadores PEFT y MLX; no se mencionan vLLM, TGI, Ollama ni llama.cpp.
- Latencia y throughput: no disponibles; solo se indica que `league_judge.py` lanza numerosos problemas a la vez sin muestreo.
- Aviso del autor: el valor de `bits` en evaluacion debe coincidir con el usado en entrenamiento, porque en el otro caso el adaptador puede perder buena parte de lo aprendido.

## Comparativa con modelos similares

| Elemento | recordrally/training-kit | Adaptador LoRA ya entrenado (cualquiera) | Repositorio de notebook de RL (generico) |
|---|---|---|---|
| Tipo de artefacto | Kit de entrenamiento (notebook + scripts + datos) | Pesos del adaptador | Receta o notebook |
| Parametros | Adaptador de 46-66 MB sobre base de 3.1B-5.1B | Variable | No aplica |
| Longitud de contexto | No disponible | Depende del base | No disponible |
| Rendimiento | Sin cifras publicadas por el autor | Depende del autor | Sin datos |
| Licencia | MIT (kit); Apache 2.0 o MIT segun el base | Declarada por el autor | Variable |
| Disponibilidad | Publico, acceso libre | Variable | Variable |

Como el repositorio no publica un adaptador entrenado ni resultados numericos, no es comparable en rendimiento con modelos de la misma categoria; la comparacion relevante es funcional (que modelos base admite y bajo que licencia) y esta resumida en la tabla de modelos base de la seccion de especificaciones.

## Limitaciones y advertencias
- No contiene pesos entrenados: el repositorio solo ofrece el procedimiento, por lo que no se puede usar como modelo listo para inferencia sin ejecutar el notebook.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia publica de validacion independiente de la receta.
- Sin datos sobre sesgos, idioma, contexto ni comportamiento fuera de las tres tareas de juego.
- La puntuacion depende de rivales simulados (`rr.house` con 40 rivales en el ejemplo), asi que las comparativas solo son validas dentro del mismo generador de rivales y semilla.
- El resultado es un adaptador LoRA sensible a la cuantizacion: cargarlo en 4 bits tras entrenar en 16 (o al contrario) puede degradar gran parte del aprendizaje, segun advierte el autor.
- El pipeline de evaluacion exige GPU CUDA y `bitsandbytes`, lo que excluye entornos CPU y encarece la reproductibilidad en portatiles o CI sin GPU.
- Las licencias de los modelos base son independientes de la MIT del kit; su uso comercial queda condicionado a la licencia del base elegido (Apache 2.0 o MIT segun la tabla del autor).
- El repositorio no documenta el esquema de `season.json` ni el formato exacto de las respuestas esperadas, mas alla de los ejemplos de codigo.
- El modelo aprende tareas muy acotadas (decisiones discretas y programas de 24 caracteres); no debe extrapolarse su calidad a razonamiento abierto, codigo general o conversacion.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/recordrally/training-kit
- Notebook en Colab: https://colab.research.google.com/#fileId=https://huggingface.co/recordrally/training-kit/blob/main/train_and_enter.ipynb
- Modelos base referenciados:
  - https://huggingface.co/Qwen/Qwen3-4B
  - https://huggingface.co/Qwen/Qwen3.5-4B
  - https://huggingface.co/google/gemma-4-E2B-it
  - https://huggingface.co/microsoft/Phi-4-mini-instruct
  - https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16
  - https://huggingface.co/HuggingFaceTB/SmolLM3-3B
  - https://huggingface.co/ibm-granite/granite-4.2-3b
