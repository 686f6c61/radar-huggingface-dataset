# walsoup/chess-sft-reasoning-gemma-3-4b-10ep

## Resumen

`chess-sft-reasoning-gemma-3-4b-10ep` es un ajuste fino completo (full fine-tune, no LoRA) de `google/gemma-3-4b-pt` especializado en seleccion de jugadas de ajedrez. Lo publica el usuario `walsoup` y el entrenamiento lo realiza Adaption Labs AutoScientist sobre un dataset de razonamiento ajedrecistico de 12.358 filas (7.285 filas de ajedrez sobre 6.889 FEN unicos, mas una mezcla de preguntas y respuestas generales) durante 10 epocas.

El modelo recibe una posicion en notacion FEN junto con el diagrama del tablero y metadatos de turno, enroque, captura al paso y jaque, razona sobre la posicion y devuelve una jugada en notacion UCI envuelta en etiquetas `<move>...</move>`. Es relevante porque demuestra un caso de uso muy acotado de ajuste fino de un modelo de 4B parametros con datos sinteticos y un ciclo de evaluacion automatizado, aunque su validacion publica es minima (24 posiciones reservadas) y no constituye una medida de fuerza de juego.

El checkpoint es un modelo base (pretrained), no instruct, por lo que requiere el formato de prompt exacto usado en entrenamiento. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3, variante `gemma3_text`) |
| Parametros totales | 4B (heredados de `google/gemma-3-4b-pt`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (el dataset de entrenamiento es mayoritariamente en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-3-4b-pt`, un transformer decoder-only de 4.000 millones de parametros de la familia Gemma 3 en su variante de texto (`gemma3_text`). Sobre esa base se aplica un ajuste fino completo de todos los pesos (no LoRA) durante 10 epocas, con tasa de aprendizaje 1e-5, planificador coseno, warmup de 0.1, `max_grad_norm` 0.5, batch maximo y `train_on_inputs` desactivado. La ejecucion de AutoScientist (`b09e214f-9dd3-427e-b629-3fe15c30342c`) se detuvo tras 1 de 3 iteraciones al alcanzar una tasa de victoria reportada de 0.8665 frente a un objetivo de 0.7.

Los datos de entrenamiento son el dataset `chess-sft-reasoning (augmented)` de Adaption (identificador `8ebad60b-f2cb-4e84-9ae9-e086be146091`), con 12.358 filas y columnas `original_prompt` / `original_completion`. De ellas, 7.285 son filas de ajedrez sobre 6.889 FEN unicos; el resto es una mezcla de preguntas y respuestas generales. El autor verifico que ninguna de las 12.358 filas de ajedrez contiene listas de candidatos ni puntuaciones de Stockfish en el prompt, por lo que el checkpoint no esta entrenado para elegir de una lista precalculada. El 89% de las filas de ajedrez (6.513 de 7.285) usan la misma forma de prompt; el 11% restante emplea variantes de tablero, metadatos o instruccion reformulada.

## Capacidades

- Generacion de texto autoregresiva con razonamiento intermedio: el modelo produce un bloque de razonamiento (etiquetas think) seguido de la jugada en etiquetas `<move>...</move>`.
- Seleccion de jugadas de ajedrez a partir de FEN, diagrama del tablero y metadatos (turno, enroque, captura al paso, jaque).
- Salida en notacion UCI dentro del formato de etiquetas especificado.
- Mezcla residual de preguntas y respuestas generales heredada del dataset de entrenamiento.
- No dispone de soporte documentado de tool calling, function calling, agentes, vision, audio ni modo de razonamiento configurable.
- Capacidades multilingues: no documentadas.

## Casos de uso

- Analisis de posiciones en lote: dado un conjunto de FEN, el modelo genera una jugada candidata por posicion con su razonamiento asociado, util para explorar alternativas en estudios o en la generacion de datos de entrenamiento adicionales.
- Generacion de datos sinteticos de razonamiento ajedrecistico: las trazas de razonamiento y las jugadas producidas pueden filtrarse por legalidad y usarse como corpus para entrenar o evaluar otros modelos de ajedrez.
- Prototipado de interfaces de ajedrez conversacional: integrar el modelo en un frontend que muestre el razonamiento y la jugada sugerida, siempre con validacion de legalidad mediante una libreria como `python-chess`.
- Evaluacion de tecnicas de ajuste fino: al ser un fine-tune completo reproducible con hiperparametros documentados, sirve como referencia para comparar estrategias de SFT sobre modelos base de 4B.
- Filtro previo en pipelines de motores: usar el modelo para descartar posiciones triviales o generar una primera propuesta antes de invocar un motor de ajedrez como Stockfish, reduciendo el numero de llamadas al motor.
- Investigacion sobre alineacion de formato: el modelo ilustra como un ajuste fino con `train_on_inputs` desactivado y prompt fijo condiciona la salida a etiquetas concretas, util para estudiar sensibilidad al formato de prompt.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor reporta una tasa de victoria de 0.8665 en la metrica propia de Adaption sobre evaluaciones derivadas del dataset, que no equivale a un rating de ajedrez. La evaluacion reservada cubre 24 posiciones ausentes del entrenamiento (0 de 24 FEN presentes en el dataset), con prompt sin candidatos, decodificacion greedy, 600 tokens nuevos y batch 8 en un Space ZeroGPU privado (`walsoup/chess-eval-a10g`); los resultados concretos de esa evaluacion no estan disponibles en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa para un modelo de 4B en safetensors, la carga en precision completa requiere del orden de 8-16 GB segun el tipo de dato, y en cuantizacion de 8 bits o 4 bits se reduce aproximadamente a la mitad o a un cuarto, pero estos valores no estan confirmados por el autor.
- GPU recomendadas: no disponibles. El autor menciona ejecuciones en un Space ZeroGPU con A10G para la evaluacion.
- Compatibilidad con GPU de consumo: no confirmada; depende de la cuantizacion elegida, que no se documenta.
- Opciones de despliegue: `transformers` (libreria declarada) y `text-generation-inference` (tag `text-generation-inference` y `endpoints_compatible`). No se documentan recetas para vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `walsoup/chess-sft-reasoning-gemma-3-4b-10ep` | 4B | no disponible | Fine-tune de Gemma 3 4B para ajedrez (FEN a UCI) | apache-2.0 | Hugging Face, 6 descargas |
| `google/gemma-3-4b-pt` | 4B | no disponible | Modelo base multimodal/texto de proposito general | Gemma Terms (no Apache 2.0) | Hugging Face |
| Motores de ajedrez clasicos (Stockfish, etc.) | no aplica | no aplica | Busqueda alfa-beta sobre evaluacion heuristica | GPL-3.0 (Stockfish) | Distribucion libre |

La comparacion con motores de ajedrez es pertinente porque el propio autor advierte de que este modelo no es un motor y no debe usarse para partidas o analisis que importen. Frente al modelo base `google/gemma-3-4b-pt`, el checkpoint especializado cambia la licencia declarada a Apache 2.0, lo que puede ser relevante para uso comercial, aunque conviene verificar la compatibilidad con los terminos del modelo base original.

## Limitaciones y advertencias

- Es un checkpoint base (pretrained), no instruct: continua texto y exige el formato de prompt exacto de entrenamiento para funcionar de forma fiable.
- La evaluacion reservada de 24 posiciones es demasiado pequena para estimar fuerza de juego; solo mide legalidad y formato.
- La tasa de victoria de 0.8665 es una metrica interna de Adaption sobre evaluaciones derivadas del dataset y no un rating de ajedrez.
- Dominio restringido al ajedrez: no hay garantia de jugadas legales fuera del formato de prompt documentado.
- El 11% de las filas de ajedrez usa variantes de prompt (tablero sin ordenar, metadatos separados por comas, instruccion reformulada), lo que puede introducir sensibilidad al formato.
- No es un motor de ajedrez; para partidas, analisis o aplicaciones con consecuencias reales debe usarse un motor como Stockfish.
- Riesgo de alucinacion en las trazas de razonamiento: el modelo puede generar justificaciones plausibles pero incorrectas, por lo que conviene validar la legalidad de la jugada con una libreria como `python-chess`.
- Sesgos conocidos: no documentados. El dataset mezcla preguntas y respuestas generales con datos de ajedrez, lo que puede sesgar las respuestas fuera de dominio.
- Restricciones de licencia: la model card declara Apache 2.0, pero el modelo base es `google/gemma-3-4b-pt`, sujeto a los terminos de Gemma; verificar la compatibilidad antes de uso comercial.
- El repositorio ocupa 15,6 GB, coherente con un fine-tune completo en safetensors de un modelo de 4B, lo que implica requisitos de almacenamiento y descarga considerables.

## Enlaces

- Hugging Face: https://huggingface.co/walsoup/chess-sft-reasoning-gemma-3-4b-10ep
- Modelo base: https://huggingface.co/google/gemma-3-4b-pt
- Space de evaluacion (privado, mencionado en la model card): https://huggingface.co/spaces/walsoup/chess-eval-a10g
- Dataset de entrenamiento (identificador Adaption): `8ebad60b-f2cb-4e84-9ae9-e086be146091` (sin URL publica en la informacion disponible)
