# Remek/basal-3.0-max-GGUF

## Resumen

basal-3.0-max-GGUF es la distribucion en formato GGUF del modelo basal-3.0-max, un modelo de 11.167.748.096 parametros desarrollado por Remek y afinado a partir de speakleash/Bielik-PL-11B-v3.0-Instruct. No es un modelo conversacional al uso: esta especializado en "decisiones tipadas" (typed decisions), es decir, en emitir codigos de respuesta de una sola letra ASCII acompanados de sus probabilidades, lo que lo orienta a clasificacion, toma de decisiones y calibracion mas que a generacion libre de texto.

El modelo se entrena para "leerse de dos maneras", y esa es la advertencia central de la model card: llama.cpp y Ollama lo leen de una sola manera, lo que degrada la precision de forma medible. Segun el autor, sobre 8.560 decisiones de test reservadas, el fichero Q8_0 obtiene una precision de 0,7819 frente a 0,8936 del modelo servido en dos vias con basal-serve (-11,17 puntos), y Q5_K_M queda en 0,7818 (-11,18 puntos); el modelo bf16 leido en una sola via pierde -11,30 puntos, de modo que el coste procede de la lectura en una via y no de la cuantizacion.

Este repositorio incluye los ficheros Q8_0 y Q5_K_M con la calibracion ajustada sobre el fichero Q8_0 mediante llama.cpp, y esta pensado para servirse con llama.cpp poniendo basal-serve por delante. Es relevante ahora porque ofrece una via de despliegue local y ligera (19,9 GB de repositorio) para un modelo de decision calibrado en polaco e ingles, aunque con una perdida de precision asumida respecto al modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: speakleash/Bielik-PL-11B-v3.0-Instruct) |
| Parametros totales | 11.167.748.096 |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | 8.192 tokens (valor usado en el ejemplo de llama-server con `-c 8192`) |
| Tipos de cuantizacion | Q8_0, Q5_K_M |
| Idiomas soportados | pl, en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (libreria declarada: transformers) |

## Arquitectura y entrenamiento

No se dispone de detalles de arquitectura interna en la informacion proporcionada; el modelo deriva del base speakleash/Bielik-PL-11B-v3.0-Instruct, de 11.167.748.096 parametros. La innovacion tecnica documentada no esta en la arquitectura sino en el regimen de inferencia: el modelo esta entrenado para "leerse de dos maneras", y la model card cuantifica el efecto de leerlo en una sola via. Sobre 8.560 decisiones de test reservadas, el modelo bf16 leido en una via pierde 11,30 puntos de precision respecto al servido en dos vias por basal-serve.

La calibracion de estos ficheros GGUF se ajusto sobre el fichero Q8_0 a traves de llama.cpp. La model card reporta la concordancia con el modelo bf16 leido de la misma manera: Q8_0 alcanza un 99,1% de concordancia (mas del 99,9% con margen bf16 >= 0,2) con una diferencia de precision de +0,13 puntos; Q5_K_M alcanza un 98,2% de concordancia (99,9% con margen >= 0,2) y +0,12 puntos. En cuanto a reproducibilidad, con la cache de prompt de llama-server activada, dos ejecuciones identicas de un mismo fichero GGUF coinciden en el 99% de las respuestas principales (diferencia mediana de |p| de 0,003), medido sobre el Q8_0 de basal-3.0-mini-GGUF (el GGUF de dos vias de 4,5B). No se detalla la composicion del dataset de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Emision de decisiones tipadas: el modelo produce codigos de respuesta de una sola letra ASCII y expone las probabilidades asociadas, lo que permite leer directamente la confianza de cada decision.
- Clasificacion con calibracion: la calibracion se ajusta sobre el fichero Q8_0 mediante llama.cpp, y la model card reporta diferencias de precision de +0,13 y +0,12 puntos frente al bf16 leido igual.
- Toma de decisiones en modo "dos vias": el regimen para el que fue entrenado requiere servirse con basal-serve por delante de llama.cpp.
- Generacion de texto y conversacion: la pipeline declarada es text-generation y el modelo base es un instruct conversacional (Bielik-PL-11B-v3.0-Instruct).
- Capacidades multilingues limitadas a polaco e ingles.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Clasificacion binaria o multiclase con umbral calibrado: el modelo emite codigos de una letra con probabilidades, de modo que se puede fijar un umbral de confianza sobre la probabilidad leida en lugar de sobre texto generado, lo que simplifica el control de calidad en produccion.
- Enrutamiento de peticiones y triaje: usar la letra de decision como etiqueta de destino (por ejemplo, derivar a un humano o a un flujo automatico) y descartar las peticiones con probabilidad baja por debajo de un umbral.
- Moderacion y filtrado de contenido en polaco e ingles: la salida de una sola letra con probabilidad permite registrar la confianza de cada decision y auditar los casos limite.
- Despliegue local en llama.cpp: con el fichero Q8_0 servido mediante `llama-server` y basal-serve delante, se puede montar un servicio de decision en una maquina con GPU de consumo, asumiendo la perdida de precision documentada de unos 11 puntos frente al modelo de dos vias.
- Evaluacion de calibracion en investigacion: el repositorio publica metricas de concordancia y reproducibilidad (99% de coincidencia entre ejecuciones identicas, diferencia mediana de probabilidad de 0,003), utiles para estudiar el efecto de la cuantizacion en modelos de decision.
- Procesamiento por lotes de decisiones sobre conjuntos de test reservados: el autor reporta resultados sobre 8.560 decisiones, un volumen manejable para validar el modelo contra un conjunto propio antes de adoptarlo.
- Sustitucion controlada de un modelo mayor: al estar afinado sobre un instruct de 11B, puede cubrir tareas de decision en polaco e ingles donde no se requiera generacion libre extensa.

## Benchmarks y rendimiento

Datos publicados en la model card sobre 8.560 decisiones de test reservadas:

| Metrica | Q8_0 | Q5_K_M | bf16 una via |
|---|---|---|---|
| Precision | 0,7819 | 0,7818 | -11,30 pt frente a dos vias |
| Diferencia frente a dos vias (0,8936) | -11,17 pt | -11,18 pt | -11,30 pt |
| Concordancia con bf16 leido igual | 99,1% | 98,2% | no aplica |
| Concordancia con margen bf16 >= 0,2 | >99,9% | 99,9% | no aplica |
| Diferencia de precision | +0,13 pt | +0,12 pt | no aplica |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio completo ocupa 19,9 GB; el fichero Q8_0 requiere aproximadamente 11-12 GB de VRAM y el Q5_K_M alrededor de 7-8 GB (estimacion a partir del numero de parametros, no confirmada en la model card).
- GPU recomendadas: no especificadas en la informacion disponible; por tamano, una RTX 4090 (24 GB) o superior permite cargar el Q8_0 con holgura, y una GPU de 8-12 GB puede alojar el Q5_K_M.
- Cabe en GPU de consumo: si, en tarjetas con al menos 12 GB para Q8_0 y 8 GB para Q5_K_M, segun la estimacion anterior.
- Opciones de despliegue: llama.cpp mediante `llama-server` con basal-serve (motor 3.0.3) por delante; Ollama no esta soportado para esta carpeta (12 de las 8.560 decisiones de test volvieron sin probabilidades y Ollama no admite gramatica de servidor). Para Ollama, el autor remite a basal-3.0-max-one-way-GGUF.
- Parametros de servido: `-c 8192` y `--grammar 'root ::= [A-Za-z]+'`, que evita que llama-server descarte una decision cuyo siguiente token mas probable sea un byte UTF-8 incompleto; como todo codigo de respuesta es una letra ASCII, la gramatica no altera lo que lee el modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision reportada | Licencia | Formato |
|---|---|---|---|---|---|
| basal-3.0-max-GGUF (Q8_0) | 11,17B | 8.192 | 0,7819 en 8.560 decisiones | apache-2.0 | GGUF |
| basal-3.0-max (bf16, dos vias con basal-serve) | 11,17B | no disponible | 0,8936 en 8.560 decisiones | apache-2.0 | no disponible |
| basal-3.0-max-one-way-GGUF | no disponible | no disponible | no disponible | apache-2.0 | GGUF |
| speakleash/Bielik-PL-11B-v3.0-Instruct (base) | 11,17B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparables con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de precision por lectura en una via: servido con llama.cpp u Ollama, el modelo rinde unos 11 puntos por debajo del modelo de dos vias con basal-serve (0,7819 frente a 0,8936). Para maxima precision hay que servir basal-3.0-max con basal-serve.
- Ollama no esta soportado en esta carpeta: 12 de las 8.560 decisiones de test volvieron sin probabilidades y Ollama no admite gramatica de servidor; el autor remite a basal-3.0-max-one-way-GGUF.
- Dependencia de infraestructura: el flujo recomendado requiere basal-serve (motor 3.0.3) ademas de llama.cpp, lo que anade un componente a la pila de despliegue.
- Cobertura linguistica limitada a polaco e ingles; no se declaran otros idiomas.
- Contexto de 8.192 tokens en el ejemplo de servido, adecuado para decisiones pero no para documentos largos.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; al tratarse de un modelo de decision con salida restringida a letras ASCII, el riesgo se traslada a la calibracion de las probabilidades mas que al texto generado.
- Reproducibilidad condicionada: las cifras de concordancia corresponden a una unica ejecucion con cache de prompt activada; el propio autor indica que dos ejecuciones identicas coinciden en el 99% de las respuestas principales.
- Licencia apache-2.0, que permite uso comercial, pero conviene verificar las condiciones del modelo base speakleash/Bielik-PL-11B-v3.0-Instruct, no detalladas en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Remek/basal-3.0-max-GGUF
- Modelo completo de dos vias: https://huggingface.co/Remek/basal-3.0-max
- Variante de una via para Ollama: https://huggingface.co/Remek/basal-3.0-max-one-way-GGUF
- GGUF de dos vias de 4,5B (usado para la prueba de reproducibilidad): https://huggingface.co/Remek/basal-3.0-mini-GGUF
- Modelo base: https://huggingface.co/speakleash/Bielik-PL-11B-v3.0-Instruct
