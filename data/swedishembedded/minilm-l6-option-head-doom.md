# swedishembedded/minilm-l6-option-head-doom

## Resumen

minilm-l6-option-head-doom es un adaptador de 445.673 parámetros (1,7 MB en safetensors) que convierte el codificador de frases congelado `sentence-transformers/all-MiniLM-L6-v2` en una política de decisión. No genera texto ni acciones: recibe una situación descrita en lenguaje natural y una lista variable de opciones candidatas, y devuelve una probabilidad para cada una. Lo desarrolla Martin Schröder (Swedish Embedded AB) y está pensado para sustituir controladores escritos a mano en dispositivos embebidos y de borde, donde no cabe un modelo grande.

La pieza entrenable es únicamente una cabeza de atención cruzada de 445k parámetros; el encoder base permanece congelado. El modelo se entrenó en DOOM mediante clonación de comportamiento de un jugador scriptado y posterior refinamiento con PPO. Sobre 24 episodios compartidos iguala a su profesor (10 salidas, progreso 0,73 frente a 0,70) pero no lo supera, y el propio autor lo presenta como demostración de arquitectura más que como agente competente.

Su relevancia es conceptual: muestra cómo un adaptador minúsculo sobre un encoder de 22,7M de parámetros puede puntuar conjuntos de acciones definidos en tiempo de ejecución, sin lista fija de acciones y con un coste de memoria despreciable. La licencia es Apache 2.0 y el repositorio no incluye pesos del encoder base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Cabeza de atención cruzada (cross-attention) sobre encoder transformer congelado all-MiniLM-L6-v2 |
| Parámetros totales | 445.673 (solo la cabeza; el encoder base no está incluido) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; la situación se trocea en ventanas de `max_span` tokens con solapamiento (valor de `max_span` no especificado) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (1,7 MB) |
| Librería | brain |
| Modelo base | sentence-transformers/all-MiniLM-L6-v2 (congelado, requerido) |
| Dimensión oculta | 384 |
| Pipeline | reinforcement-learning |
| Descargas / likes | 59 / 0 |

## Arquitectura y entrenamiento

El encoder all-MiniLM-L6-v2 procesa una única secuencia empaquetada: las filas 0..R contienen la situación en ventanas de `max_span` tokens con solapamiento, y las filas R..R+S contienen un span por opción con el formato `<instructions> [SEP] <option text>`, cada uno comenzando por `[CLS]`. La cabeza toma los tokens `[CLS]` de las opciones como consultas, aplica atención cruzada sobre las filas de la situación y emite un escalar por opción. La softmax se calcula en el host sobre las opciones de esa llamada concreta, lo que permite que el número de opciones cambie entre decisiones sin recompilar ni ajustar kernels.

Los tensores son: `head.wq.weight [384,384]`, `head.wq.bias [384]`, `head.wkv.weight [768,384]`, `head.wkv.bias [768]`, `head.ln.weight [384]`, `head.ln.bias [384]`, `head.score.weight [1,384]` y `head.score.bias [1]`. El entrenamiento se realizó en DOOM a través de un motor que entrega al agente una observación textual y una lista de opciones en cada decisión: primero clonación de comportamiento de un jugador scriptado y después PPO durante doce iteraciones, que no mejoraron lo alcanzado por la clonación.

## Capacidades

- Puntuación de opciones: asigna una probabilidad a cada opción de una lista arbitraria y variable en cada llamada.
- Toma de decisiones basada en texto: interpreta la situación y las instrucciones como lenguaje natural mediante el encoder congelado.
- Aprendizaje por refuerzo: política entrenada con PPO sobre recompensas de entorno (en este caso, DOOM).
- Clonación de comportamiento: capacidad de imitar un controlador scriptado existente.
- Integración como adaptador: se acopla a un encoder estándar de sentence-transformers sin modificarlo.
- No soporta generación de texto, tool calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido; no es un modelo generativo.

## Casos de uso

- Sustitución de lógica de decisión scriptada en dispositivos embebidos: el adaptador de 1,7 MB puntúa acciones definidas en tiempo de ejecución y cabe en memoria muy limitada, lo que permite reemplazar árboles de decisión rígidos por una política aprendida.
- Selección de acciones en robótica de bajo consumo: dado un estado descrito en texto y un conjunto de comandos disponibles, el modelo devuelve la opción preferida sin necesidad de GPU dedicada.
- Enrutamiento de peticiones en sistemas de borde: las opciones pueden ser rutas o servicios descritos textualmente y el modelo puntúa cuál conviene según el contexto de la petición.
- Prototipado de políticas de RL con observaciones textuales: sirve como base para experimentar con clonación de comportamiento y PPO en entornos donde el estado se representa como texto.
- Investigación en arquitecturas de decisión: el diseño de atención cruzada con softmax en host es un ejemplo reproducible para estudiar cómo desacoplar el número de opciones del grafo computacional.
- Agentes de juego ligeros: integrado en un motor que expone observaciones textuales y opciones, puede controlar un personaje con un coste computacional mínimo, como demuestra el experimento en DOOM.
- Filtrado o ranking de alternativas: cualquier tarea donde haya que ordenar un conjunto de opciones descritas en lenguaje natural (respuestas candidatas, configuraciones, acciones) y el criterio sea inferible del texto de la situación.

## Benchmarks y rendimiento

Resultados del autor sobre 24 episodios compartidos en DOOM (10 salidas por episodio):

| Métrica | Scripted (profesor) | Esta política |
|---|---|---|
| Salidas | 10 | 10 |
| Muertes | 5 | 2 |
| Progreso | 0,70 | 0,73 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: despreciable para la cabeza (1,7 MB); el grueso corresponde al encoder all-MiniLM-L6-v2 congelado (22,7M de parámetros, del orden de 90 MB en fp32 y menos de 50 MB en fp16).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; también CPU. No requiere A100 ni H100.
- Cabe en GPU consumer: sí, en cualquier modelo con al menos unos cientos de MB de memoria libre, e incluso en CPU y dispositivos embebidos.
- Opciones de despliegue: la librería `brain` del autor; al ser un adaptador sobre sentence-transformers, puede servirse con PyTorch estándar. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Por el tamaño (445k parámetros de cabeza más un encoder MiniLM), la latencia esperada es de milisegundos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de información sobre modelos directamente comparables en la documentación proporcionada. Como referencia estructural, se compara con su propio encoder base y con políticas de RL convencionales:

| Modelo | Parámetros entrenables | Contexto | Tarea | Licencia |
|---|---|---|---|---|
| minilm-l6-option-head-doom | 445.673 | ventanas de `max_span` (no especificado) | puntuación de opciones | Apache 2.0 |
| all-MiniLM-L6-v2 (base) | 0 (congelado aquí) | 256 tokens típicos | embeddings de frases | Apache 2.0 |
| Política RL convencional (MLP sobre observaciones) | variable, típicamente similar o mayor | no aplica (vector de estado) | selección de acciones con lista fija | depende |

## Limitaciones y advertencias

- No supera a su profesor: doce iteraciones de PPO no mejoraron lo alcanzado por clonación de comportamiento; el autor lo describe como demostración de arquitectura.
- Las opciones solo se acoplan mediante la softmax de normalización: no hay mecanismo para comparar dos opciones directamente, por lo que cualquier preferencia entre ellas debe ser inferible del texto de la situación.
- Dependencia total del encoder base: los pesos de la cabeza no significan nada sin `sentence-transformers/all-MiniLM-L6-v2`.
- No es un generador: no produce texto ni acciones, solo puntúa opciones suministradas.
- Riesgo de sobreajuste al dominio de entrenamiento (DOOM); no hay evidencia de generalización a otros entornos.
- Sesgos conocidos: no documentados, pero al entrenarse clonando un controlador scriptado hereda los sesgos de ese profesor.
- Idiomas soportados: no disponibles; el encoder base es mayoritariamente inglés.
- Licencia Apache 2.0 permite uso comercial, pero el autor ofrece servicios de adaptación a medida y no documenta garantías de rendimiento en producción.
- Sin datos de cuantización ni de latencia, la planificación de despliegue en producción requiere medición propia.

## Enlaces

- Hugging Face: https://huggingface.co/swedishembedded/minilm-l6-option-head-doom
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- LinkedIn del autor: https://www.linkedin.com/in/martinschroder/
- Contacto del autor: info@swedishembedded.com
