# shafire/Quantumfied-Guide-5M-GGUF

## Resumen

Quantumfied Guide 5M es un modelo de clasificación de intenciones de 5,14 millones de parámetros desarrollado por Shafaet Brady Hussain (ResearchForumOnline) y publicado en Hugging Face bajo el identificador `shafire/Quantumfied-Guide-5M-GGUF`. Su propósito es servir como selector de acciones dentro de una aplicación offline de simulación cuántica: el modelo recibe una frase corta en inglés del usuario y elige una de diez acciones (resultados de hardware, ajustes de pulso, ayuda, fallback, etc.) que ZMath Code ejecuta a continuación.

El modelo se distribuye en formato GGUF v3 con una arquitectura personalizada denominada `quantumfied`, no compatible con los cargadores estándar de llama.cpp, Ollama ni LM Studio. La inferencia se realiza mediante un runner en NumPy incluido en el repositorio, pensado para CPU y para entornos sin conexión ni GPU. Su relevancia radica en su tamaño extremadamente reducido (10,28 MB en F16) y en su enfoque de despliegue offline verificable mediante SHA-256, torrent y app de escritorio en HTML.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal de 4 bloques, 320 canales, 5 cabezas de atencion por bloque, posiciones aprendidas, LayerNorm y ReLU |
| Parametros totales | 5.139.200 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (vocabulario de 340 tokens; entradas validas limitadas a 18 palabras reconocidas) |
| Tipos de cuantizacion | F16 en GGUF; representacion original ZMath V14 con valores con signo de -15 a 15 y escala flotante por fila |
| Idiomas soportados | Ingles |
| Licencia | no disponible |
| Formato de pesos | GGUF v3 (arquitectura `quantumfied` personalizada) y binario `guide.v14` original |

## Arquitectura y entrenamiento

El modelo es un transformer causal de cuatro bloques con 320 canales, cinco cabezas de atencion por bloque, embeddings de posicion aprendidos, normalizacion LayerNorm y activaciones ReLU. El vocabulario es de 340 tokens a nivel de palabra. La salida no es texto generativo, sino una unica seleccion de token correspondiente a una de las diez acciones definidas por la aplicacion (checks automaticos, ajustes de pulso, resultados de hardware archivados, conteo de eventos, comparaciones clasicas, trafico de control, codigo, geometria de fusion, ayuda y fallback).

El entrenamiento utilizo 11.000 ejemplos aumentados derivados de frases originales en ingles, durante 480 pasos con semilla 2871, ejecutado localmente en una GPU. No se emplearon conversaciones personales ni mediciones cuanticas como datos de entrenamiento. La representacion original ZMath V14 almacena valores con signo entre -15 y 15 y una escala flotante por fila; el conversor a GGUF preserva las decisiones del modelo original en 60 de 60 prompts de desarrollo. El mayor cambio de puntuacion top tras la conversion fue de 0,000646.

## Capacidades

- Clasificacion de intenciones en ingles hacia un conjunto fijo de diez acciones.
- Seleccion de una unica accion por inferencia; no genera respuestas conversacionales.
- Regla de fallback: devuelve `other` si la puntuacion es inferior a 0,65, o si la entrada carece de palabras reconocidas, supera las 18 palabras reconocidas o tiene menos del 25 % de palabras reconocidas.
- Ejecucion en CPU mediante runner en NumPy, sin GPU, cuenta ni clave API.
- Integracion con la aplicacion offline Quantumfied.html y con el backend ZMath Code para lanzar simulaciones y mostrar resultados.
- Procesamiento por lotes (proceso "Run V14 batch" sobre 4096 entradas ideales en CPU).
- No dispone de tool calling generico, capacidades de agente, vision, audio ni modo de razonamiento (etiquetas think).

## Casos de uso

- Selector de acciones en una app de simulacion cuantica offline: a partir de frases como "show me real results" o "find the shortest pulse", el modelo decide que panel o herramienta debe invocarse y la aplicación muestra los resultados correspondientes.
- Asistente de escritorio sin conexion: extraer el ZIP de Quantumfied-Offline, abrir Quantumfied.html en un navegador moderno y escribir una pregunta corta en "Auto check" para obtener una decision local sin dependencias de red.
- Evaluacion reproducible de modelos diminutos en CPU: ejecutar "Run V14 batch" para procesar 4096 entradas ideales y comparar la salida del GGUF con la del modelo ZMath V14 original.
- Enrutado de comandos en herramientas de investigacion internas: usar el modelo como clasificador de primer nivel que decide si el usuario quiere una comparacion clasica, conteo de eventos o geometria de fusion antes de invocar modulos especializados.
- Validacion de conversiones de formato en pipelines de investigacion: el script `verify.py` y `evaluation.json` permiten verificar que el GGUF reproduce 60 de 60 decisiones top del modelo original antes de integrarlo en un flujo mayor.
- Reconstruccion y auditoria del modelo sobre Kaggle: importar el notebook Quantumfied-Guide-Kaggle.ipynb en una sesion de CPU con internet y regenerar el artefacto para comprobar la reproducibilidad con semilla 2871.
- Publicacion academica reproducible: emplear el identificador DOI de Zenodo y el torrent de Academic Torrents para citar y distribuir una version verificable mediante SHA-256 del conjunto de pesos y codigo.

## Benchmarks y rendimiento

| Comprobacion sobre 60 prompts de desarrollo | Resultado |
|---|---:|
| La eleccion top del GGUF coincide con la del V14 original | 60/60 |
| Coincidencia tras aplicar la regla de fallback | 60/60 |
| La eleccion top coincide con la accion pretendida | 55/60 |
| La accion tras fallback coincide con la pretendida | 53/60 |
| Frase mas cercana por solapamiento de Jaccard | 45/60 |

El mayor cambio de puntuacion top tras la conversion fue de 0,000646. La regla de fallback redujo el numero de decisiones correctas en este conjunto de evaluacion. La entrada "Pick a duration" se enruta incorrectamente a `other`. No existe benchmark independiente ni evidencia de ventaja cuantica segun la propia model card.

## Requisitos de hardware

- Inferencia exclusivamente en CPU: el modelo cabe holgadamente en RAM (10,28 MB en F16 para el archivo GGUF) y puede ejecutarse sin GPU, cuenta ni clave API.
- No es compatible con cargadores conversacionales de llama.cpp, Ollama ni LM Studio. La distribucion principal es un runner en NumPy con Python 3.11 o 3.12.
- Existe una edicion alternativa compatible con Ollama, LM Studio y llama.cpp publicada por el mismo autor en `shafire/Quantumfied-Guide-Llama-GGUF`, con un archivo minimo de 3,43 MB.
- GPU recomendadas: no aplica; el autor indica que el entrenamiento se ejecuto localmente en GPU pero el despliegue esta disenado para CPU.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Se menciona la opcion de procesar 4096 entradas ideales por lotes en CPU.
- Despliegue alternativo: aplicacion offline en HTML/JS (Quantumfied.html) y cuaderno de Kaggle para reconstruccion en sesion de CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo de salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Quantumfied Guide 5M (ZMath V14) | 5,14 M | no disponible | Una accion entre diez, clasificacion de intenciones | no disponible | Hugging Face, torrent, Zenodo |
| Quantumfied Guide Llama GGUF (mismo autor) | no disponible | no disponible | Clasificacion de intenciones (edicion compatible con Ollama/LM Studio/llama.cpp) | no disponible | Hugging Face |
| Otros clasificadores de intenciones pequenos | no disponible | no disponible | Clasificacion | variable | variable |

No se dispone de datos comparativos con modelos de la misma categoria mas alla de la edicion Llama GGUF del propio autor.

## Limitaciones y advertencias

- El modelo no es generativo: selecciona un unico token (accion) y no produce respuestas conversacionales.
- La representacion GGUF usa una arquitectura personalizada `quantumfied` no soportada por llama.cpp, Ollama ni LM Studio; se requiere el runner en NumPy incluido o la edicion Llama GGUF.
- Las puntuaciones no estan calibradas; el umbral de fallback de 0,65 devuelve `other` en entradas con baja confianza.
- En el conjunto de desarrollo, la regla de fallback empeoro la exactitud (de 55/60 a 53/60) y la entrada "Pick a duration" se clasifica erroneamente como `other`.
- El modelo esta restringido al ingles y a vocabulario limitado (340 tokens a nivel de palabra; maximo de 18 palabras reconocidas).
- No existe benchmark independiente ni evidencia de ventaja cuantica; los prompts de evaluacion comparten vocabulario y autoria con los de entrenamiento.
- La licencia no esta declarada en los metadatos del repositorio, por lo que el uso comercial no puede confirmarse.
- Las advertencias sobre sesgos y riesgo de alucinacion no estan documentadas en la informacion disponible, aunque el alcance limitado a diez acciones reduce la superficie de error.

## Enlaces

- Hugging Face: https://huggingface.co/shafire/Quantumfied-Guide-5M-GGUF
- Edicion Llama GGUF (Ollama, LM Studio, llama.cpp): https://huggingface.co/shafire/Quantumfied-Guide-Llama-GGUF
- Aplicacion offline: https://huggingface.co/shafire/Quantumfied-Guide-5M-GGUF/resolve/main/Quantumfied-Offline.zip
- Modelo y codigo: https://huggingface.co/shafire/Quantumfied-Guide-5M-GGUF/resolve/main/Quantumfied-Guide-5M.zip
- Paper (PDF): https://huggingface.co/shafire/Quantumfied-Guide-5M-GGUF/blob/main/ZMath-Quantumfied.pdf
- GGUF F16: https://huggingface.co/shafire/Quantumfied-Guide-5M-GGUF/resolve/main/Quantumfied-Guide-5M-F16.gguf
- Runner en Python: https://huggingface.co/shafire/Quantumfied-Guide-5M-GGUF/blob/main/guide.py
- Dependencias: https://huggingface.co/shafire/Quantumfied-Guide-5M-GGUF/resolve/main/requirements.txt
- Pesos ZMath V14 originales: https://huggingface.co/shafire/Quantumfied-Guide-5M-GGUF/resolve/main/guide.v14
- Cuaderno Kaggle: https://huggingface.co/shafire/Quantumfied-Guide-5M-GGUF/resolve/main/Quantumfied-Guide-Kaggle.ipynb
- Evaluacion: https://huggingface.co/shafire/Quantumfied-Guide-5M-GGUF/blob/main/evaluation.json
- SHA-256: https://huggingface.co/shafire/Quantumfied-Guide-5M-GGUF/blob/main/SHA256SUMS.txt
- Torrent: https://huggingface.co/shafire/Quantumfied-Guide-5M-GGUF/resolve/main/Quantumfied-Guide-5M.zip.torrent
- Academic Torrents: https://academictorrents.com/details/84b1adc68d0613a99c480674a7cb3c925dd0207b
- Investigacion Quantumfied en GitHub: https://github.com/ResearchForumOnline/research/tree/main/papers/quantumfied-1.0
- ZMath Code en GitHub: https://github.com/ResearchForumOnline/ZMath-Code
- DOI Zenodo: https://doi.org/10.5281/zenodo.25619128
- Academia.edu: https://www.academia.edu/184853971/Quantumfied_on_a_classical_computer
