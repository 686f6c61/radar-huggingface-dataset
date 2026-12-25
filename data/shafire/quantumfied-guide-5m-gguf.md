# shafire/Quantumfied-Guide-5M-GGUF

## Resumen

Quantumfied Guide 5M es un modelo de clasificación de intenciones extremadamente pequeno (5.139.200 parametros) desarrollado por Shafaet Brady Hussain (ResearchForumOnline). Su funcion no es generar texto conversacional, sino seleccionar una de diez acciones o herramientas dentro de una aplicacion offline de simulacion cuantica: el modelo elige la accion y el codigo ZMath ejecuta el calculo. Se distribuye en formato GGUF v3 con una arquitectura personalizada denominada `quantumfied`, que no es compatible con llama.cpp, Ollama ni LM Studio.

El modelo emplea un Transformer causal de cuatro bloques con 320 canales, cinco cabezas de atencion por bloque, posiciones aprendidas, LayerNorm, ReLU y un vocabulario de 340 tokens de palabras. Se entreno con 11.000 ejemplos aumentados derivados de frases en ingles, durante 480 pasos y con semilla 2871, en una GPU local. El resultado es un clasificador de intenciones disenado para ejecutarse en CPU sin GPU, sin cuenta ni clave de API.

Su relevancia es acotada pero interesante como caso de estudio: demuestra un flujo completo de modelo diminuto entrenado desde cero, cuantizado en un formato propio (ZMath V14) y convertido a GGUF con un runner NumPy incluido. No existe evidencia publicada de ventaja cuantica ni benchmark independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal de 4 bloques, 320 canales, 5 cabezas de atencion por bloque, posiciones aprendidas, LayerNorm, ReLU |
| Parametros totales | 5.139.200 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (vocabulario de 340 tokens de palabras; el autor indica fallback con mas de 18 palabras reconocidas) |
| Tipos de cuantizacion | ZMath V14 (valores con signo de -15 a 15 y escala flotante por fila); GGUF F16 (10,28 MB) |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | GGUF v3 (arquitectura personalizada `quantumfied`), binario original `.v14` |

## Arquitectura y entrenamiento

El modelo es un Transformer causal de cuatro bloques con 320 canales y cinco cabezas de atencion por bloque, con embeddings posicionales aprendidos, LayerNorm y activacion ReLU. El vocabulario es de 340 tokens de palabras, lo que limita la entrada a frases cortas en ingles. La salida es una unica eleccion entre diez acciones: comprobaciones automaticas, ajustes de pulso, resultados de hardware archivados, conteo de eventos, comparaciones clasicas, trafico de control, codigo, geometria de fusion, ayuda y fallback.

El entrenamiento utilizo 11.000 ejemplos aumentados generados a partir de frases originales en ingles, durante 480 pasos con semilla 2871, ejecutado localmente en una GPU. La representacion original ZMath V14 almacena valores con signo de -15 a 15 y una escala flotante por fila; el conversor lee el vocabulario ZMath, verifica el checksum de origen y expande cada fila a FP16. La conversion no recupera informacion descartada en la cuantizacion original. No se menciona uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Clasificacion de intenciones en ingles sobre un conjunto cerrado de diez acciones.
- Seleccion de herramienta (tool routing) para invocar funciones del simulador ZMath Code.
- Inferencia en CPU sin GPU, sin cuenta y sin clave de API.
- Ejecucion offline tras la instalacion inicial de dependencias.
- Capacidad de procesar lotes: el modo "Run V14 batch" verifica 4.096 entradas ideales en CPU.
- Regla de fallback: puntuaciones por debajo de 0,65 devuelven `other`; entradas sin palabras reconocidas, con mas de 18 palabras reconocidas o con menos del 25 % de palabras reconocidas vuelven al menu.
- No genera respuestas conversacionales: el modelo selecciona un unico token.
- No dispone de tool calling generico, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Enrutamiento de comandos en una aplicacion de escritorio de simulacion cuantica: el modelo recibe una frase corta del usuario ("show me real results", "find the shortest pulse") y devuelve la accion que activa el panel o la simulacion correspondiente; es adecuado porque la tarea es una clasificacion cerrada de diez clases y el coste de inferencia en CPU es minimo.
- Pruebas de regresion de un pipeline de cuantizacion propio: el conjunto de evaluacion de 60 prompts permite verificar que la conversion ZMath V14 a GGUF preserva la decision top-1 (60/60 coincidencias) y medir la deriva de puntuaciones (cambio maximo de 0,000646).
- Educacion y demostracion de modelos de lenguaje diminutos: sirve para ilustrar el ciclo completo de entrenamiento, cuantizacion propietaria, conversion a GGUF y despliegue con un runner NumPy en un entorno de investigacion.
- Clasificacion de intenciones en entornos aislados (air-gapped): al no requerir red tras la instalacion, puede integrarse en estaciones de laboratorio sin conexion donde no se permite enviar datos a servicios externos.
- Validacion de lotes sinteticos: el modo batch de 4.096 entradas ideales permite comprobar la estabilidad del clasificador antes de conectar la aplicacion a herramientas reales.
- Reproducibilidad de investigacion: el notebook de Kaggle, el binario `.v14`, el codigo fuente y el checksum SHA-256 permiten reconstruir el modelo y auditar el proceso de conversion desde el bundle original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta una evaluacion propia sobre 60 prompts de desarrollo:

| Comprobacion sobre 60 prompts | Resultado |
|---|---:|
| La opcion top-1 del GGUF coincide con V14 original | 60/60 |
| Coincidencia tras aplicar la regla de fallback | 60/60 |
| La opcion top-1 coincide con la accion prevista | 55/60 |
| La accion tras fallback coincide con la prevista | 53/60 |
| Frase mas cercana por solapamiento de Jaccard | 45/60 |

El autor advierte de que estos prompts comparten vocabulario y autoria con los datos de entrenamiento, que no existe benchmark independiente y que la regla de fallback redujo el numero de decisiones correctas en este conjunto (por ejemplo, "Pick a duration" se enruta incorrectamente a `other`).

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo esta pensado para inferencia en CPU. El fichero GGUF F16 ocupa 10,28 MB.
- GPU recomendadas: no se requiere GPU. El entrenamiento original se realizo en una GPU local, pero no se especifica el modelo.
- Cabe en cualquier equipo consumer: el consumo de memoria es del orden de decenas de MB con el runner NumPy.
- Opciones de despliegue: unicamente el runner NumPy incluido (`guide.py`) o la aplicacion offline en navegador (`Quantumfied.html`). llama.cpp, Ollama, LM Studio y vLLM no son compatibles con la arquitectura `quantumfied`.
- Latencia y throughput: no disponibles. El autor indica que el modo batch verifica 4.096 entradas ideales en CPU, pero no publica tiempos.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables de la misma categoria (clasificadores de intenciones de ~5M de parametros con arquitectura propietaria y formato GGUF personalizado) en la informacion disponible.

## Limitaciones y advertencias

- El modelo no genera texto conversacional: selecciona un unico token entre diez acciones. No debe usarse como chatbot ni como generador.
- Incompatibilidad con el ecosistema GGUF estandar: llama.cpp, Ollama y LM Studio no cargan la arquitectura `quantumfied`; solo funciona con el runner NumPy incluido.
- Evaluacion muy limitada: 60 prompts de desarrollo con vocabulario y autoria compartidos con el entrenamiento; no hay benchmark independiente.
- La regla de fallback (umbral 0,65, maximo 18 palabras reconocidas, minimo 25 % de palabras reconocidas) empeoro la precision en el conjunto de evaluacion (de 55/60 a 53/60).
- Vocabulario de 340 tokens de palabras y soporte unicamente en ingles: cualquier entrada fuera de ese dominio cae al menu.
- Las puntuaciones no estan calibradas, segun el propio autor.
- La conversion de ZMath V14 a FP16 no recupera informacion perdida en la cuantizacion original.
- Licencia no disponible: no se puede confirmar si se permite uso comercial.
- No existe evidencia de ventaja cuantica ni validacion cientifica independiente del modelo o de la aplicacion.
- Riesgo de alucinacion no aplicable en el sentido habitual, pero si riesgo de enrutamiento erroneo a una accion incorrecta sin aviso al usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shafire/Quantumfied-Guide-5M-GGUF
- Aplicacion offline (ZIP): https://huggingface.co/shafire/Quantumfied-Guide-5M-GGUF/resolve/main/Quantumfied-Offline.zip
- Modelo y codigo (ZIP): https://huggingface.co/shafire/Quantumfied-Guide-5M-GGUF/resolve/main/Quantumfied-Guide-5M.zip
- Paper (PDF): https://huggingface.co/shafire/Quantumfied-Guide-5M-GGUF/blob/main/ZMath-Quantumfied.pdf
- GGUF F16: https://huggingface.co/shafire/Quantumfied-Guide-5M-GGUF/resolve/main/Quantumfied-Guide-5M-F16.gguf
- Runner CPU: https://huggingface.co/shafire/Quantumfied-Guide-5M-GGUF/blob/main/guide.py
- Dependencias: https://huggingface.co/shafire/Quantumfied-Guide-5M-GGUF/resolve/main/requirements.txt
- Pesos ZMath V14: https://huggingface.co/shafire/Quantumfied-Guide-5M-GGUF/resolve/main/guide.v14
- Notebook de Kaggle: https://huggingface.co/shafire/Quantumfied-Guide-5M-GGUF/resolve/main/Quantumfied-Guide-Kaggle.ipynb
- Evaluacion detallada: https://huggingface.co/shafire/Quantumfied-Guide-5M-GGUF/blob/main/evaluation.json
- Checksums SHA-256: https://huggingface.co/shafire/Quantumfied-Guide-5M-GGUF/blob/main/SHA256SUMS.txt
- Academic Torrents: https://academictorrents.com/details/84b1adc68d0613a99c480674a7cb3c925dd0207b
- Torrent: https://huggingface.co/shafire/Quantumfied-Guide-5M-GGUF/resolve/main/Quantumfied-Guide-5M.zip.torrent
- Investigacion Quantumfied en GitHub: https://github.com/ResearchForumOnline/research/tree/main/papers/quantumfied-1.0
- ZMath Code en GitHub: https://github.com/ResearchForumOnline/ZMath-Code
- DOI Zenodo: https://doi.org/10.5281/zenodo.25619128
- Academia.edu: https://www.academia.edu/184853971/Quantumfied_on_a_classical_computer
