# nitpicky-app/nitpicky-grammar-open

## Resumen

Nitpicky grammar open es un conjunto de modelos de corrección gramatical en inglés publicado por nitpicky-app bajo licencia CC BY-SA 4.0, pensado para poder usarse comercialmente sin arrastrar licencias no comerciales de checkpoints, datos o profesores. El repositorio agrupa cinco artefactos: un modelo ligero en ONNX de 8 bits (346 MB), dos etiquetadores grandes en ONNX de 32 bits (`standard` y `thorough`), un pequeño verificador en safetensors (`checker`) que descarta correcciones dudosas y un adaptador LoRA para `google/gemma-4-12B` (`12b-adapter`).

Los etiquetadores siguen el enfoque GECToR: asignan una etiqueta por palabra y aplican las ediciones de forma iterativa varias veces. Los modelos base declarados en la model card son `microsoft/deberta-base`, `microsoft/deberta-large` y `google/gemma-4-12B`, con `distilroberta-base` mencionado también entre los checkpoints de partida. El conjunto completo ocupa 4,1 GB y está orientado exclusivamente al inglés, procesando una frase cada vez.

Su relevancia es acotada pero clara: los modelos por defecto de la aplicación (Standard, Light, Thorough y 12B) son más fuertes pero solo libres para uso no comercial; esta variante "open" es la alternativa con licencia permisiva para uso comercial, a cambio de detectar menos errores. La propia model card advierte que no son los modelos que la aplicación usa por defecto y que encuentran menos fallos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Etiquetadores tipo GECToR (encoder tipo DeBERTa/RoBERTa con etiquetado por token iterativo) y adaptador LoRA sobre transformer denso (`gemma-4-12B`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; procesamiento de una frase cada vez |
| Tipos de cuantizacion | 8 bits (carpeta `light/`, 346 MB) y 32 bits (carpetas `standard/` y `thorough/`); el adaptador LoRA se distribuye en safetensors |
| Idiomas soportados | ingles (`en`) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX (`light/`, `standard/`, `thorough/`), safetensors (`checker/`, `12b-adapter/`) |

## Arquitectura y entrenamiento

Los etiquetadores (`light/`, `standard/` y `thorough/`) funcionan como GECToR: generan una etiqueta de edición para cada palabra y aplican las correcciones de forma iterativa varias veces. `light/` es un ONNX de 8 bits de 346 MB con todos los ficheros del modelo Light de la aplicación; `standard/` es un ONNX de 32 bits con todos los ficheros del modelo Standard salvo su detector de huecos (que vio mensajes de chat con licencia poco clara); `thorough/` es el etiquetador grande en ONNX de 32 bits y funciona junto con `standard/`. El `checker/` es un modelo pequeño en safetensors que descarta correcciones dudosas y forma parte de las puntuaciones de Standard y Thorough, aunque la aplicación no puede ejecutarlo. El `12b-adapter/` es un adaptador LoRA para `google/gemma-4-12B` que se usa con una única frase, decodificación greedy y parada en el primer salto de línea, mediante el prompt "Fix grammatical errors in this sentence: <sentence>" seguido de "Corrected:".

Los datos de entrenamiento provienen de C4_200M (CC BY 4.0), C4 (ODC-BY), Stack Exchange (CC BY-SA), Wikipedia a través de WikEd (CC BY-SA), REALEC (CC BY-SA 4.0), ELLIPSE y PERSUADE 2.0 (CC BY 4.0), ErAConD, Wikinews (CC BY 2.5), Tatoeba (CC BY 2.0 FR), Project Gutenberg y errores generados por los propios scripts del autor. Parte de las respuestas correctas las escribió el propio modelo 12B de este conjunto y parte las del 12B las generó `gpt-oss-20b` (Apache 2.0). Los checkpoints de partida son `microsoft/deberta-base` y `deberta-large` (MIT), `distilroberta-base` (Apache 2.0) y `google/gemma-4-12B` (Apache 2.0); las listas ortográficas provienen de SCOWL. El autor indica que ninguna fila de entrenamiento, checkpoint de partida ni profesor arrastra una licencia no comercial. No se informa de RLHF ni DPO.

## Capacidades

- Corrección gramatical de frases en inglés mediante etiquetado iterativo de tokens (enfoque GECToR) en `light/`, `standard/` y `thorough/`.
- Corrección de frases sueltas en inglés mediante el adaptador LoRA sobre `google/gemma-4-12B` con instrucción de tipo "Fix grammatical errors in this sentence" y decodificación greedy.
- Filtrado de correcciones dudosas mediante el modelo `checker/`, que forma parte de las puntuaciones de Standard y Thorough.
- Detección y edición de errores en artículos, preposiciones, tiempos verbales y comas, que son las categorías donde la model card reporta mayor tasa de fallo.
- Procesamiento de una frase cada vez, sin capacidades de contexto largo ni conversación multi-turno.
- Solo inglés: no hay soporte multilingüe declarado.
- No se declaran capacidades de tool calling, agentes, visión, audio ni razonamiento en varios pasos.

## Casos de uso

- Revisión ortográfica y gramatical en un editor de texto o corrector integrado: el etiquetador puede ejecutarse en local con ONNX y proponer ediciones token a token, con el `checker/` descartando las propuestas dudosas en las integraciones que puedan incluirlo.
- Integración en un pipeline de publicación de contenidos en inglés: un paso previo al renderizado aplica el etiquetador a cada frase del documento y marca las correcciones para revisión humana; el requisito de una frase cada vez encaja con el procesamiento frase a frase.
- Filtrado de textos generados por usuario en foros o comentarios: el modelo `light/` de 346 MB en ONNX de 8 bits admite despliegue en CPU y permite señalar errores frecuentes en inglés con coste bajo.
- Corrección de artículos y documentación técnica en inglés: con `standard/` o `thorough/` más el `checker/`, el sistema hace más correcciones en textos de hablantes nativos que en escritura de aprendices, según los datos del propio autor.
- Investigación sobre corrección gramatical con licencia permisiva: el conjunto permite entrenar o evaluar sistemas GEC en proyectos que no puedan usar los modelos por defecto de nitpicky-app por sus restricciones no comerciales.
- Generación de texto corregido como servicio interno: el adaptador LoRA sobre `gemma-4-12B` permite usar el modelo base con una instrucción fija para devolver la frase corregida, encajando en un servicio de corrección de una frase por petición.
- Evaluación de modelos de corrección: los etiquetadores ONNX y el `checker` sirven como línea base reproducible con licencia CC BY-SA 4.0 frente a otros sistemas GEC.

## Benchmarks y rendimiento

Resultados F0.5 en BEA-2019 test (escritura de aprendices), medidos con la aplicación completa y comparados con la misma aplicación usando su modelo por defecto (puntuaciones subidas en Codabench el 2026-12-19; los modelos por defecto son las versiones del 2026-12-15):

| Modelo | BEA-2019 test (F0.5, P, R) | Modelo por defecto |
|---|---|---|
| Light | no medido | 71.4 |
| Standard, con el checker | 64.5 (78.6, 37.6) | 72.3 |
| Thorough, con el checker | 67.4 (79.2, 42.2) | 73.9 |
| 12B | 71.4 (80.6, 49.0) | 77.5 |

Resultados sobre 300 frases de ediciones recientes de Wikipedia (180 con corrección de un editor, 120 correctas), puntuadas una sola vez:

| Modelo | Puntuacion | Correccion del editor aplicada | Frases correctas modificadas | Puntuacion del modelo por defecto |
|---|---|---|---|---|
| Light | 49.0% | 41.7% | 1.7% | 50.2% |
| Standard, con el checker | 48.5% | 45.6% | 4.2% | 50.2% |
| Thorough, con el checker | 49.0% | 46.7% | 3.3% | 49.6% |

No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generalistas en la información disponible. En BEA-2019 la brecha frente al modelo por defecto es casi toda de recall: fallan más, sobre todo en artículos, preposiciones, tiempos verbales y comas. En Wikipedia reciente, que es mayoritariamente escritura nativa, las puntuaciones son muy cercanas a las del modelo por defecto.

## Requisitos de hardware

- `light/` ocupa 346 MB en ONNX de 8 bits y puede ejecutarse en CPU; la VRAM necesaria es mínima y no está especificada.
- `standard/` y `thorough/` son ONNX de 32 bits; su tamaño exacto no está detallado en la información disponible, aunque el repositorio completo suma 4,1 GB.
- `12b-adapter/` es un adaptador LoRA para `google/gemma-4-12B`: requiere servir o cargar el modelo base de 12B, con requisitos de VRAM de una GPU de gama alta, aunque el autor no especifica cifras.
- GPU recomendadas: no disponible. No hay datos sobre A100, H100 ni RTX 4090.
- No se especifica si los modelos caben en GPU de consumo; por tamaño, `light/` sí es viable incluso en CPU.
- Opciones de despliegue: los etiquetadores se distribuyen en ONNX, desplegables con ONNX Runtime; el `12b-adapter/` requiere cargar `gemma-4-12B` y aplicar el adaptador LoRA (por ejemplo, mediante frameworks de inferencia que soporten LoRA). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay tabla comparativa con otros modelos GEC en la información proporcionada. La única comparación disponible es interna, frente a los modelos por defecto de nitpicky-app:

| Modelo | Licencia | BEA-2019 F0.5 | Estado |
|---|---|---|---|
| Nitpicky Light (por defecto) | solo uso no comercial | 71.4 | mas fuerte, no comercial |
| Nitpicky Standard (por defecto) | solo uso no comercial | 72.3 | mas fuerte, no comercial |
| Nitpicky Thorough (por defecto) | solo uso no comercial | 73.9 | mas fuerte, no comercial |
| Nitpicky 12B (por defecto) | solo uso no comercial | 77.5 | mas fuerte, no comercial |
| Nitpicky grammar open Light | CC BY-SA 4.0 | no medido | uso comercial permitido |
| Nitpicky grammar open Standard + checker | CC BY-SA 4.0 | 64.5 | uso comercial permitido |
| Nitpicky grammar open Thorough + checker | CC BY-SA 4.0 | 67.4 | uso comercial permitido |
| Nitpicky grammar open 12B | CC BY-SA 4.0 | 71.4 | uso comercial permitido |

Los links citados en la model card apuntan a `nitpicky-grammar-standard`, `nitpicky-grammar-light`, `nitpicky-grammar-thorough` y `nitpicky-grammar-12b` como los modelos por defecto de la aplicación.

## Limitaciones y advertencias

- Solo inglés y una frase cada vez: no admite contexto multi-frase ni conversación.
- La model card advierte de que estos modelos fallan más de la mitad de los errores en escritura de aprendices (recall de 37.6 en Standard y 42.2 en Thorough frente a precisiones cercanas al 80).
- Son más débiles que los modelos por defecto de la aplicación, que están restringidos a uso no comercial.
- La licencia CC BY-SA 4.0 es copyleft y obliga a compartir bajo la misma licencia las obras derivadas y a dar atribución; conviene revisar su compatibilidad con el producto antes de usarla comercialmente.
- El texto de C4 recopila contenido web cuyos derechos pertenecen a sus autores, aunque la recopilación se publique bajo ODC-BY; la model card señala esta salvedad.
- El `standard/` no incluye el detector de huecos del modelo Standard de la aplicación por una licencia poco clara en mensajes de chat.
- El `checker/` forma parte de las puntuaciones de Standard y Thorough, pero la aplicación no puede ejecutarlo; si no se despliega, los resultados pueden diferir de los publicados.
- En Wikipedia reciente los modelos tienden a modificar más frases correctas que la versión Light (4.2% y 3.3% frente a 1.7%), lo que introduce riesgo de cambios innecesarios.
- Riesgo de alucinaciones en la corrección: no hay evaluación de casos fuera de los conjuntos reportados.
- No hay datos de sesgo; al entrenarse con datos de C4, Wikipedia y Stack Exchange, puede heredar los sesgos presentes en esas fuentes.

## Enlaces

- [nitpicky-app/nitpicky-grammar-open en Hugging Face](https://huggingface.co/nitpicky-app/nitpicky-grammar-open)
- [Repositorio de la aplicacion Nitpicky](https://github.com/nitpicky-app/nitpicky)
- [DATA_LICENSES.md en el repositorio](https://github.com/nitpicky-app/nitpicky/blob/main/DATA_LICENSES.md)
- [Modelo Nitpicky grammar Standard](https://huggingface.co/nitpicky-app/nitpicky-grammar-standard)
- [Modelo Nitpicky grammar Light](https://huggingface.co/nitpicky-app/nitpicky-grammar-light)
- [Modelo Nitpicky grammar Thorough](https://huggingface.co/nitpicky-app/nitpicky-grammar-thorough)
- [Modelo Nitpicky grammar 12B](https://huggingface.co/nitpicky-app/nitpicky-grammar-12b)
- [Dataset C4_200M](https://github.com/google-research-datasets/C4_200M-synthetic-dataset-for-grammatical-error-correction)
