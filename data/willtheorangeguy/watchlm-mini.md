# willtheorangeguy/WatchLM-Mini

## Resumen

WatchLM Mini es un modelo de generacion de texto experimental de 13.760 parametros, desarrollado por willtheorangeguy, disenado para completar texto en ingles a nivel de caracter en dispositivos con memoria muy limitada. Forma parte de la familia WatchLM (Nano, Micro, Mini, Small y Plus), orientada a explorar la inferencia local en relojes Garmin mediante Connect IQ.

La arquitectura es minimalista: una unica capa GRU con 40 unidades ocultas, sin tokenizador (codificacion ASCII imprimible directa) y con la matriz de embedding reutilizada como proyeccion de salida. El checkpoint FP32 ocupa 55.504 bytes, lo que lo hace apto para entornos embebidos donde un transformer convencional no cabria.

Su relevancia es principalmente experimental: demuestra que es posible entrenar y desplegar un generador de caracteres desde cero en hardware de consumo (RTX 3090 Ti) y ejecutarlo en un reloj inteligente. No esta pensado para tareas de produccion ni para conocimiento factual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU (1 capa, 40 unidades ocultas) |
| Parametros totales | 13.760 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de entrenamiento de 64 pasos) |
| Tipos de cuantizacion | FP32 (checkpoint publicado); simulacion de INT8, 4 bits y 2 bits en evaluacion |
| Idiomas soportados | Ingles |
| Licencia | no disponible |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

El modelo es una red recurrente GRU de una sola capa con 40 unidades ocultas. La entrada se codifica como ASCII imprimible (espacio a tilde) restando 29 al valor ASCII, produciendo IDs 3-97; los IDs 0, 1 y 2 estan reservados (relleno, inicio de documento y fin de documento). El embedding de entrada se reutiliza como matriz de proyeccion de salida, lo que reduce drasticamente el numero de parametros. No requiere tokenizador ni ficheros auxiliares.

El entrenamiento se realizo desde cero en una RTX 3090 Ti con PyTorch y AdamW. La primera etapa duro 10.000 actualizaciones con lotes de 32 ventanas de 64 pasos; una segunda etapa anadio notas cotidianas durante 4.000 actualizaciones, seleccionandose el checkpoint en el paso 4.000 de esta segunda fase segun la perdida de validacion. Las fuentes de datos incluyen plantillas sinteticas de mensajes y dialogos, notas cortas, un extracto de aproximadamente 2 MiB de TinyStories, la autobiografia de Benjamin Franklin y *Pride and Prejudice*, normalizados, deduplicados y divididos por grupos en 90% entrenamiento, 5% validacion y 5% test.

## Capacidades

- Generacion de texto a nivel de caracter en ingles, orientada a completaciones cortas.
- Decodificacion greedy con bloqueo de secuencias repetidas de ocho caracteres.
- Codificacion ASCII imprimible sin tokenizador; no admite caracteres fuera de ese rango.
- Inferencia en dispositivos embebidos: existe una conversion INT8 que paso una prueba de prompt fijo en el simulador Connect IQ para el Forerunner 170.
- Sin soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- Sin capacidades multimodales (vision, audio) ni modo de razonamiento explicito.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Completacion de notas cortas en relojes Garmin: el modelo puede sugerir continuaciones de frases breves en un dispositivo con memoria muy restringida, aprovechando su huella de 55.504 bytes en FP32 y su conversion INT8 validada en simulador.
- Experimentacion educativa en arquitecturas recurrentes: sirve para estudiar el comportamiento de una GRU minima entrenada desde cero, con codigo de inferencia de pocas lineas en PyTorch.
- Pruebas de cuantizacion en modelos diminutos: la evaluacion publicada de bits por simbolo en FP32, INT8, 4 y 2 bits permite analizar el impacto de la cuantizacion en modelos de menos de 20.000 parametros.
- Prototipado de autocompletado en interfaces de texto ASCII: util para validar pipelines de generacion caracter a caracter en entornos sin tokenizador.
- Banco de pruebas de decodificacion con bloqueo de repeticiones: el mecanismo de bloqueo de secuencias de ocho caracteres puede servir como referencia para implementar heuristicas similares.
- Investigacion sobre sobreajuste a plantillas sinteticas: el modelo ilustra como un dataset con plantillas compartidas entre entrenamiento y test infla las metricas en dominios como mensajes y dialogos.

## Benchmarks y rendimiento

Evaluacion en bits por siguiente simbolo sobre 128 ventanas de test equidistantes por grupo, promediadas de forma equitativa entre seis grupos (menor es mejor). La primera fila corresponde a los pesos publicados; el resto simula cuantizacion simetrica por fila con activaciones en coma flotante.

| Bits | Messages | Dialogue | Memoir | Fiction | Stories | Notes | Mean |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 32 | 0.7878 | 0.7234 | 2.8943 | 2.7603 | 2.4990 | 1.2905 | 1.8259 |
| 8 | 0.7885 | 0.7239 | 2.8988 | 2.7645 | 2.5009 | 1.2919 | 1.8281 |
| 4 | 1.4454 | 1.4559 | 3.3212 | 3.1965 | 2.9251 | 1.9345 | 2.3798 |
| 2 | 11.4005 | 11.4002 | 11.9517 | 12.0015 | 11.7660 | 11.5699 | 11.6816 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB en FP32 (checkpoint de 55.504 bytes); la conversion INT8 reduce aun mas la huella.
- GPU recomendadas: no requiere GPU; el entrenamiento se realizo en una RTX 3090 Ti, pero la inferencia puede ejecutarse en CPU.
- Cabe en cualquier GPU de consumo e incluso en microcontroladores; existe una conversion INT8 probada en el simulador Connect IQ para el Forerunner 170.
- Opciones de despliegue: PyTorch con safetensors y huggingface_hub (sin integracion con Transformers AutoModel); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la velocidad en reloj fisico aun no se ha medido para este modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WatchLM Mini | 13.760 | no disponible | GRU (1 capa, 40 ocultas) | no disponible | Hugging Face |
| WatchLM Nano | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| WatchLM Micro | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| WatchLM Small | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| WatchLM Plus | no disponible | no disponible | no disponible | no disponible | Hugging Face |

Los datos de los modelos hermanos de la familia WatchLM no estan disponibles en la informacion proporcionada. No se conocen modelos comparables de caracteristicas equivalentes en la informacion disponible.

## Limitaciones y advertencias

- Los documentos de entrenamiento y test comparten plantillas sinteticas, por lo que las metricas en mensajes y dialogos son mas optimistas que en prosa no vista.
- El modelo puede repetir frases, inventar detalles, combinar ideas inconexas y producir texto agramatical, como muestran las completaciones de ejemplo.
- No tiene conocimiento del calendario ni del entorno del usuario.
- Solo admite ASCII imprimible en ingles; cualquier caracter fuera de ese rango provoca un error.
- No debe usarse para respuestas factuales, consejos ni acciones; el autor lo restringe a experimentos de generacion compacta.
- La licencia no esta disponible, por lo que no se puede confirmar si permite uso comercial.
- La cuantizacion a 2 bits degrada gravemente el rendimiento (media de 11,68 bits frente a 1,83 en FP32).
- No existe integracion con Transformers AutoModel; la inferencia debe implementarse manualmente con PyTorch.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/willtheorangeguy/WatchLM-Mini
- WatchLM Nano: https://huggingface.co/willtheorangeguy/WatchLM-Nano
- WatchLM Micro: https://huggingface.co/willtheorangeguy/WatchLM-Micro
- WatchLM Small: https://huggingface.co/willtheorangeguy/WatchLM-Small
- WatchLM Plus: https://huggingface.co/willtheorangeguy/WatchLM-Plus
- Configuracion watchlm.json: https://huggingface.co/willtheorangeguy/WatchLM-Mini/blob/main/watchlm.json
- Datos de evaluacion y muestras INT8: https://huggingface.co/willtheorangeguy/WatchLM-Mini/blob/main/evaluation.json
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Autobiografia de Benjamin Franklin (Gutenberg): https://www.gutenberg.org/ebooks/20203
- Pride and Prejudice (Gutenberg): https://www.gutenberg.org/ebooks/1342
