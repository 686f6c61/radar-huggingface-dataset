# psychometrics-ai/seedling-124m-mamba-seed2026

## Resumen
Seedling-124m-mamba-seed2026 es un modelo de lenguaje de 125,2 millones de parametros entrenado con arquitectura Mamba-2 (state space model, sin capas de atencion ni feed-forward independientes). Lo desarrolla psychometrics-ai como parte de la suite Seedling, un conjunto de modelos disenado para investigacion psicometrica comparativa: todos los modelos de la suite vieron exactamente los mismos 20.000 millones de tokens, en el mismo orden y con el mismo tokenizador.

El modelo es una de las cuatro variantes de seedling-124m-mamba, que difieren unicamente en la semilla aleatoria de inicializacion de pesos (1974, 2012, 2015 y 2026). Esta variante, con semilla 2026, incluye 87 checkpoints intermedios desde la inicializacion hasta los 20.000 millones de tokens, lo que permite estudiar la evolucion del comportamiento del modelo durante el entrenamiento. Su relevancia radica en que proporciona un punto de comparacion controlado para medir como afecta la semilla de inicializacion a metricas como la perdida de validacion, la perplejidad o el rendimiento en tareas de evaluacion.

El modelo no esta pensado para produccion: es un artefacto de investigacion con ventana de contexto de 1.024 tokens, entrenado solo en ingles y sin ajuste por instrucciones (RLHF/DPO).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba-2 (state space model), 23 bloques con RMSNorm + Mamba-2 mixer, sin atencion ni FFN separado, embeddings de entrada y salida compartidos |
| Parametros totales | 125.236.600 (125,2 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizaciones especificas) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers); tamano del repo 43,6 GB incluyendo todos los checkpoints |

Dimensiones de la arquitectura: 768 dimensiones de embedding, 24 cabezas de state space, dimension de cabeza 64, dimension de estado 128.

## Arquitectura y entrenamiento
El modelo sigue una arquitectura Mamba-2 pura: 23 bloques, cada uno con RMSNorm seguido de un mixer de space state Mamba-2, sin capas de atencion ni capas feed-forward independientes. Los embeddings de entrada y salida estan compartidos. La longitud de secuencia durante el entrenamiento fue de 1.024 tokens.

El entrenamiento cubrio 20.000 millones de tokens mezclando FineWeb y FineWeb-Edu al 50% (ambos bajo licencia ODC-By 1.0). El tokenizador, compartido por toda la suite Seedling, es un BPE a nivel de byte entrenado sobre OpenWebText. Se realizaron 76.293 pasos de 262.144 tokens cada uno, con AdamW (weight decay 0,1, betas 0,9 y 0,95). El learning rate subio linealmente hasta 0,0006 en 200 pasos y despues siguio un schedule coseno hasta 0,00006. No se documenta RLHF ni DPO.

El coste estimado de entrenamiento fue de 203,03 USD con una NVIDIA H100 80GB HBM3 (46,25 horas registradas a 4,39 USD/hora), de los cuales 198,90 USD corresponden a los pasos de entrenamiento (45,31 horas).

## Capacidades
- Generacion de texto autoregresiva en ingles, entrenada sobre datos web y web educativos.
- Razonamiento secuencial basico: 93,9% de acierto en la tarea "Next in a sequence" (3 shots, 33 items), pero 0,0% en la tabla del 9 y 19,0% en "Next prime".
- Matematicas basicas limitadas: 13,3% en "Graded maths, written" y 36,7% en "Graded maths, chosen" (3 shots, 60 items cada una).
- Conocimiento gramatical en ingles: 81,6% en BLiMP (0 shots, 3.350 items).
- Comprension lectora y sentido comun limitados: LAMBADA 33,2%, HellaSwag 43,6%, PIQA 65,4%, ARC-Easy 49,6% (500 items cada uno, cero shots).
- No hay soporte documentado de tool calling, function calling, agentes, vision, audio, thinking mode ni razonamiento multi-paso.
- Capacidades multilingues: solo ingles.
- Checkpoints intermedios: 87 revisiones disponibles como ramas del repositorio, desde la inicializacion hasta los 20.000 millones de tokens.

## Casos de uso
- Investigacion psicometrica comparativa: usar las cuatro semillas (1974, 2012, 2015, 2026) para medir la variabilidad de metricas como la perdida de validacion y la perplejidad (3,087 y 21,908 respectivamente para esta semilla) frente al cambio de inicializacion.
- Estudio de trayectorias de entrenamiento: las 87 ramas permiten analizar como emergen o se degradan capacidades (gramatica, matematicas, secuencias) entre la inicializacion y los 20.000 millones de tokens.
- Comparacion de arquitecturas en condiciones controladas: al compartir datos, orden y tokenizador con el resto de la suite Seedling, el modelo sirve como referencia de una arquitectura SSM (Mamba-2) frente a modelos transformer comparables.
- Validacion de pipelines de evaluacion estandar: los resultados publicados sobre WikiText-2 (0,940 bits por byte), BLiMP, LAMBADA, HellaSwag, PIQA y ARC-Easy permiten reproducir y calibrar arneses de evaluacion para modelos pequenos.
- Investigacion en eficiencia de arquitecturas secuenciales: el modelo ejecuta inferencia sin matriz de atencion; su coste de entrenamiento (46,25 horas en una H100) y su tamano (125 M de parametros) sirven como punto de referencia para estudios de escalado con SSM.
- Analisis de estado intermedio para transferencia o continuacion de entrenamiento: el estado final de entrenamiento esta disponible en el repositorio seedling-124m-mamba-seed2026-training para retomar o continuar el desarrollo.
- Generacion de texto en ingles para experimentos controlados de laboratorio: con contexto de 1.024 tokens, es adecuado para tareas de completado corto en entornos de investigacion, no para aplicaciones de usuario final.

## Benchmarks y rendimiento

Metricas agregadas del checkpoint final (rama `main`, 20B tokens):

| Metrica | Valor |
|---|---|
| Validation loss | 3,087 |
| Validation perplexity | 21,908 |
| WikiText-2 bits por byte (zero-shot, 62 articulos) | 0,940 (menor es mejor) |

Tabla de evaluacion (precision; mayor es mejor):

| Tarea | Shots | Items | Precision |
|---|---:|---:|---:|
| 9 times table | 3 | 12 | 0,0% |
| Graded maths, written | 3 | 60 | 13,3% |
| Graded maths, chosen | 3 | 60 | 36,7% |
| Next in a sequence | 3 | 33 | 93,9% |
| Next prime | 3 | 21 | 19,0% |
| Grammar (BLiMP) | 0 | 3.350 | 81,6% |
| Last word (LAMBADA) | 0 | 500 | 33,2% |
| Story ending (HellaSwag) | 0 | 500 | 43,6% |
| Physical sense (PIQA) | 0 | 500 | 65,4% |
| Science (ARC-Easy) | 0 | 500 | 49,6% |

Notas: BLiMP cubre 50 pares de frases por subtest en 67 subtests. LAMBADA, HellaSwag, PIQA y ARC-Easy usan los primeros 500 items. HellaSwag cubre solo ActivityNet. HellaSwag y PIQA usan exactitud normalizada por longitud. El autor publica una figura de comparacion con dos tamanos de GPT-2, SmolLM2 y Pythia sobre WikiText-2 y nueve pruebas de precision, pero los valores numericos de esa comparacion no estan disponibles en la informacion proporcionada.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita. Con 125,2 M de parametros, la inferencia en precision completa (fp32) requeriria del orden de 0,5 GB solo para pesos, pero el autor no publica cifras de VRAM.
- GPU recomendadas: no se documentan GPU de inferencia. La GPU usada para el entrenamiento fue una NVIDIA H100 80GB HBM3 (46,25 horas).
- GPU de consumo: no disponible; no se indica compatibilidad ni cifras en tarjetas consumer como RTX 4090.
- Opciones de despliegue: el modelo usa la libreria transformers (`AutoModelForCausalLM`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. El coste de entrenamiento fue de 203,03 USD a 4,39 USD/hora; no se publican metricas de inferencia.

## Comparativa con modelos similares
El autor publica una comparacion grafica con dos tamanos de GPT-2, SmolLM2 y Pythia en WikiText-2 y nueve pruebas de precision, pero los valores numericos no estan disponibles en la informacion proporcionada, por lo que no se puede construir una tabla comparativa con cifras.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Resultados |
|---|---:|---:|---|---|---|
| seedling-124m-mamba-seed2026 | 125,2 M | 1.024 tokens | MIT | Hugging Face (esta ficha) | Tabla de benchmarks anterior |
| GPT-2 (dos tamanos) | no disponible | no disponible | no disponible | no disponible | Comparado en figura del autor; cifras no disponibles |
| SmolLM2 (dos tamanos) | no disponible | no disponible | no disponible | no disponible | Comparado en figura del autor; cifras no disponibles |
| Pythia (dos tamanos) | no disponible | no disponible | no disponible | no disponible | Comparado en figura del autor; cifras no disponibles |

Alternativas directas dentro de la misma suite: seedling-124m-mamba (semilla 1974), seedling-124m-mamba-seed2012 y seedling-124m-mamba-seed2015, con la misma arquitectura y datos y distinta semilla.

## Limitaciones y advertencias
- Modelo de investigacion, no apto para produccion: sin instrucciones, sin alineacion (RLHF/DPO) y con capacidad de razonamiento matematico muy baja (0,0% en la tabla del 9, 19,0% en "Next prime").
- Ventana de contexto de solo 1.024 tokens: insuficiente para conversaciones multi-turno largas, documentos extensos o tareas de codigo complejo.
- Solo ingles: no hay soporte multilingue.
- Riesgo alto de alucinacion propio de un modelo pequeno (125 M) entrenado sobre datos web; los resultados en LAMBADA (33,2%) y ARC-Easy (49,6%) indican comprension limitada.
- Sesgos: al entrenarse con FineWeb y FineWeb-Edu, hereda los sesgos de datos web en ingles; el autor no documenta analisis de sesgos.
- Licencia MIT: permite uso comercial, pero la utilidad practica es limitada por las capacidades del modelo.
- El repositorio ocupa 43,6 GB por incluir 87 checkpoints; descargar solo una revision si no se necesita el historial completo.
- La salida de generacion y el comportamiento pueden variar de forma notable entre semillas; la suite existe precisamente para cuantificar esa variacion.
- No hay soporte documentado de tool calling, agentes, vision ni thinking mode.

## Enlaces
- Hugging Face (modelo): https://huggingface.co/psychometrics-ai/seedling-124m-mamba-seed2026
- Repositorio de estado final de entrenamiento: https://huggingface.co/psychometrics-ai/seedling-124m-mamba-seed2026-training
- Semilla 1974: https://huggingface.co/psychometrics-ai/seedling-124m-mamba
- Semilla 2012: https://huggingface.co/psychometrics-ai/seedling-124m-mamba-seed2012
- Semilla 2015: https://huggingface.co/psychometrics-ai/seedling-124m-mamba-seed2015
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- OpenWebText (tokenizador): http://Skylion007.github.io/OpenWebTextCorpus
- Paper citado (arxiv:2406.17557): https://arxiv.org/abs/2406.17557
- Penedo et al., 2024 (FineWeb/FineWeb-Edu): no disponible URL directa en la informacion proporcionada
- Gokaslan & Cohen, 2019 (OpenWebText): no disponible URL directa en la informacion proporcionada
- Demo: no disponible
