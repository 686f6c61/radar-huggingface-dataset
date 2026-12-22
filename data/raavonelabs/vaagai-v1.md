# RaavOneLabs/vaagai-v1

## Resumen

Vaagai v1 es un tokenizador neuronal para tamil desarrollado por RaavOneLabs dentro de la familia "Paandiya Tamil-First AI". No es un modelo de lenguaje generativo, sino el componente de tokenizacion que convierte texto tamil en unidades discretas antes de alimentar a un LLM. Su propuesta es sustituir la segmentacion subword fija por una prediccion neuronal de fronteras sobre bytes UTF-8, con un mecanismo de seguridad que protege las fronteras de caracteres tamil (vocales, consonantes, signos vocales y pulli).

El modelo es muy compacto: 1,84 millones de parametros y un tamano de repo de 14,55 MB, con un vocabulario de 259 identificadores (256 valores de byte mas 3 IDs especiales). La arquitectura combina codificacion a nivel de byte, un encoder convolucional causal (Conv1D) y un "boundary router" neuronal que decide donde cortar, seguido de una capa de proteccion de fronteras de caracter.

Su relevancia actual es de nicho pero concreta: el tamil tiene una estructura Unicode compleja y los tokenizadores genericos suelen fragmentar caracteres compuestos, inflando el numero de tokens y reduciendo el texto util que cabe en la ventana de contexto. El autor reporta menos tokens que tres tokenizadores de referencia en un benchmark de 500 lineas de tamil, aunque no se publican los detalles completos de esa comparacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador neuronal byte-level: encoder causal Conv1D + boundary router neural + mecanismo de seguridad de fronteras de caracter |
| Parametros totales | 1,84 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (es un tokenizador, no un modelo generativo) |
| Tipos de cuantizacion | No disponible (inferencia en FP16 por lotes en CUDA segun la model card) |
| Idiomas soportados | Tamil (ta) |
| Licencia | Apache-2.0 |
| Formato de pesos | No disponible (tamano reportado del modelo: 14,55 MB; el repo figura con 0,0 GB) |

Otros datos: vocabulario de 259 IDs (256 bytes + 3 tokens especiales), inferencia batcheada en FP16 sobre CUDA, plataforma Hugging Face, descargas registradas 0 y 2 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El pipeline descrito en la model card tiene cinco etapas: entrada de texto tamil, codificacion a bytes UTF-8 (256 valores mas 3 IDs especiales), un encoder byte-level con convoluciones causales 1D que extrae caracteristicas de contexto local, un router neuronal de fronteras que predice posiciones de corte, y un mecanismo de seguridad de fronteras de caracter que evita segmentaciones que rompan estructuras tamil (vocal + signo vocal + pulli). La salida es una segmentacion dinamica en tokens, en lugar de una tabla subword estatica.

No se dispone de informacion sobre el corpus de entrenamiento del router (numero de tokens, composicion, fuentes), ni sobre si hubo ajuste fino, RLHF, DPO u otras tecnicas. Tampoco se detalla la profundidad del encoder convolucional, el numero de canales ni la funcion de perdida del boundary router. La unica innovacion tecnica documentada es la combinacion de prediccion neuronal de fronteras con proteccion explicita de fronteras de caracter tamil, orientada a eficiencia de tokens sin degradar la integridad del texto.

## Capacidades

- Tokenizacion de texto tamil a nivel de byte con segmentacion dinamica aprendida.
- Proteccion de fronteras de caracter tamil (vocales, consonantes, signos vocales, pulli) mediante un mecanismo configurable de seguridad.
- Vocabulario reducido de 259 IDs, lo que simplifica el embedding de cualquier LLM que lo adopte.
- Inferencia por lotes en FP16 sobre CUDA.
- Eficiencia de tokens: segun el autor, genera menos tokens que tres tokenizadores de referencia en un benchmark de 500 lineas de tamil.
- No es un modelo generativo: no realiza generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni razonamiento multi-paso.
- No se documenta soporte multilingue fuera del tamil.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Integracion en un LLM tamil propio: usar Vaagai como capa de tokenizacion en la entrada y en la decodificacion de un modelo de lenguaje entrenado desde cero para tamil, aprovechando su vocabulario de 259 IDs y su menor numero de tokens por texto.
- Reduccion del coste de contexto en aplicaciones tamil: en tareas de resumen, busqueda o clasificacion de documentos tamil, un tokenizador mas eficiente permite introducir mas texto en la misma ventana de contexto del LLM que lo utilice.
- Preprocesado de corpus tamil para entrenamiento: tokenizar grandes volumenes de texto tamil preservando la integridad de caracteres compuestos antes de construir datasets de entrenamiento o de calcular estadisticas de longitud.
- Sistemas de recuperacion de informacion (RAG) en tamil: tokenizar consultas y fragmentos de documentos de forma consistente para indexar y comparar pasajes con menos tokens por fragmento.
- Investigacion en tokenizacion neuronal: servir como referencia reproducible (Apache-2.0) para comparar segmentacion aprendida frente a BPE/SentencePiece en lenguas de escritura abugida.
- Normalizacion y analisis linguistico de texto tamil: al proteger fronteras de caracter, facilita tareas posteriores de conteo de caracteres, morfologia o alineacion con transcripciones.
- Evaluacion de eficiencia de tokenizadores: usar el benchmark de 500 lineas reportado por el autor como punto de partida para medir tokens por caracter en tamil frente a otros tokenizadores.

## Benchmarks y rendimiento

La model card reporta que, en un benchmark de 500 lineas de tamil, Vaagai genero menos tokens que tres tokenizadores de referencia. No se publican cifras concretas (numero de tokens, tokens por caracter, nombres de los baselines) ni resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, que no aplican a un tokenizador.

| Benchmark | Resultado | Notas |
|---|---|---|
| Benchmark tamil de 500 lineas | Menos tokens que tres tokenizadores de referencia | Sin cifras publicadas; baselines no identificados |
| MMLU / HumanEval / GSM8K | No aplica | Vaagai es un tokenizador, no un LLM |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 1,84 M de parametros y 14,55 MB de tamano del modelo, la inferencia en FP16 cabe en cualquier GPU consumer y probablemente en CPU.
- GPU recomendadas: cualquier GPU CUDA moderna es suficiente; la model card menciona inferencia por lotes en FP16 sobre CUDA, sin especificar modelos de GPU.
- Cabe en GPU consumer: si, en practicamente cualquier tarjeta NVIDIA con soporte CUDA (por ejemplo, series GTX 10xx en adelante y RTX 20xx/30xx/40xx), dado el tamano reducido.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser un tokenizador neuronal con encoder convolucional, requeriria un runtime propio (PyTorch o similar) y una libreria de tokenizacion que lo envuelva.
- Latencia y throughput estimados: no disponibles; el autor solo indica que soporta procesamiento por lotes en FP16 sobre CUDA.

## Comparativa con modelos similares

No se dispone de datos de los tres tokenizadores de referencia mencionados en la model card (no se identifican por nombre ni se publican sus metricas), por lo que la comparativa cuantitativa no esta disponible.

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Vaagai v1 | Tokenizador neuronal byte-level tamil | 1,84 M | No aplica | Menos tokens que 3 baselines en 500 lineas (sin cifras) | Apache-2.0 | Hugging Face (0 descargas, 2 likes) |
| Tokenizadores de referencia citados | No identificados | No disponible | No disponible | No disponible | No disponible | No disponible |
| BPE / SentencePiece para tamil | Tokenizadores subword estaticos | No aplica | No aplica | No disponible | Variable | Amplia |

## Limitaciones y advertencias

- Es un tokenizador, no un modelo de lenguaje: no genera texto ni resuelve tareas de razonamiento, codigo o matematicas.
- Solo cubre tamil; no se documenta comportamiento en otros idiomas ni en texto mixto tamil-ingles, muy comun en contextos reales.
- La eficiencia de tokens reportada se basa en un unico benchmark de 500 lineas sin cifras publicadas ni baselines identificados; no debe extrapolarse sin validacion propia.
- No se documenta el corpus de entrenamiento del router neuronal, lo que impide evaluar sesgos o cobertura de dominios (formal, coloquial, transliterado, ruido OCR).
- El mecanismo de proteccion de fronteras es "configurable" segun la card, pero no se detallan sus parametros ni su comportamiento en casos limite (texto corrupto, caracteres fuera del rango tamil).
- El repo figura con 0,0 GB de tamano y 0 descargas, mientras la card declara 14,55 MB de modelo; conviene verificar los artefactos disponibles antes de integrarlo.
- Licencia Apache-2.0: permite uso comercial con atribucion y sin garantias; no hay restricciones adicionales documentadas.
- No se documenta compatibilidad con ecosistemas de tokenizacion estandar (Hugging Face `tokenizers`, `transformers`), lo que puede exigir trabajo de integracion en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/RaavOneLabs/vaagai-v1
- Organizacion del autor: https://huggingface.co/RaavOne
- Familia Paandiya Tamil-First AI: https://huggingface.co/RaavOne
- Licencia Apache-2.0: https://opensource.org/licenses/Apache-2.0
