# SJA-TheDude/brief-to-post-lora

## Resumen

`SJA-TheDude/brief-to-post-lora` es un adaptador LoRA publicado por Syeda Juveria Afreen (usuario SJA-TheDude) sobre el modelo cuantizado `mlx-community/Qwen2.5-7B-Instruct-4bit`. Su funcion es convertir un brief empresarial corto en una publicacion de marketing con una estructura fija: gancho, cuerpo de 2 a 3 frases, llamada a la accion y exactamente 3 hashtags, sin guiones largos (em dashes). El adaptador esta pensado para ejecutarse con MLX en Apple Silicon.

Se trata de un proyecto de aprendizaje personal, no de un modelo de produccion. El autor lo declara explicitamente en la model card. El valor tecnico esta en mostrar un flujo completo de ajuste fino con LoRA de rango bajo sobre un modelo de 7B cuantizado a 4 bits, entrenado en un MacBook Pro con M1 Pro y 16 GB de memoria, con 200 ejemplos sinteticos de entrenamiento y 20 de validacion.

El adaptador mejora de forma medible el cumplimiento de formato respecto al modelo base en una prueba de 20 briefs no vistos, pero no mide calidad ni veracidad del contenido generado. Es relevante ahora como ejemplo reproducible de ajuste fino local de bajo coste y como advertencia sobre los limites de los adaptadores LoRA pequenos entrenados con datos sinteticos escasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-7B-Instruct) con adaptador LoRA |
| Parametros totales | 7B en el modelo base; parametros del adaptador no disponibles (LoRA de rango 8 en 8 capas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | 4 bits en el modelo base (`mlx-community/Qwen2.5-7B-Instruct-4bit`) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato MLX (adaptador LoRA); libreria `mlx-lm` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-7B-Instruct, un transformer decoder-only de 7.000 millones de parametros de Alibaba Cloud, cargado en su version cuantizada a 4 bits para MLX. El ajuste es un LoRA de rango 8 aplicado en 8 capas, con tamano de lote 1, tasa de aprendizaje 1e-5, optimizador Adam y mascara de prompt sobre la perdida (el prompt no contribuye al calculo de la loss).

Los datos de entrenamiento son 200 ejemplos generados sinteticamente, con 20 ejemplos de validacion. Todas las empresas de los ejemplos son ficticias. El checkpoint final es la iteracion 125 de una ejecucion de 600 iteraciones, seleccionado por la menor perdida de validacion (1,296, frente a 2,904 inicial); los checkpoints posteriores sobreajustan. El entrenamiento se interrumpio y reanudo desde pesos guardados 7 veces, y cada reinicio reseteo el optimizador. Todo el proceso se ejecuto en un MacBook Pro con M1 Pro y 16 GB de memoria usando MLX LM 0.32.2.

## Capacidades

- Generacion de texto en ingles orientada a marketing: transforma un brief en una publicacion con estructura fija de cuatro partes.
- Cumplimiento de formato: gancho de 12 palabras o menos, cuerpo de 2 a 3 frases de 25 palabras o menos, llamada a la accion que empieza por un verbo y exactamente 3 hashtags.
- Restriccion estilistica: prohibicion de guiones largos (em dashes), emojis, encabezados y etiquetas.
- Fidelidad parcial al brief: el prompt de sistema exige usar solo hechos del brief, aunque el modelo puede incumplirlo.
- No soporta tool calling, function calling ni razonamiento multi-paso de forma especifica.
- No tiene capacidades de vision, audio ni modo de razonamiento extendido.
- Monolingue: solo ingles, con tono britanico.

## Casos de uso

- Generacion de borradores de publicaciones para redes sociales en pequenos negocios de consumo: el adaptador produce una estructura consistente (gancho, cuerpo, llamada a la accion, hashtags) a partir de un brief de una o dos frases, lo que acelera la redaccion inicial. Requiere revision humana por el riesgo de afirmaciones no presentes en el brief.
- Prototipado local en Apple Silicon: sirve como ejemplo de referencia para montar un pipeline de ajuste fino LoRA con `mlx-lm` en un portatil de 16 GB, sin GPU dedicada.
- Pruebas de evaluacion de formato: el conjunto de comprobaciones basadas en reglas (formato, numero de hashtags, llamada a la accion, ausencia de em dashes) puede reutilizarse como plantilla para evaluar otros adaptadores de generacion de texto estructurado.
- Generacion de variantes de copy para campanas: dado un brief con datos verificados, el modelo puede producir borradores rapidos que un redactor edita y valida.
- Educacion y demostracion: el repositorio de GitHub y la pagina de demo con las salidas guardadas permiten mostrar de forma tangible el efecto de un LoRA sobre el comportamiento de un modelo base.
- Integracion en flujos internos de bajo riesgo: por ejemplo, un asistente que propone borradores para revision humana antes de publicar, dado su caracter monoingles y su tasa de incumplimiento de formato del 40 por ciento en la prueba realizada.

## Benchmarks y rendimiento

Prueba sobre 20 briefs no vistos, con el mismo prompt y decodificacion greedy para ambos modelos. Las comprobaciones son basadas en reglas sobre la forma del texto; no miden calidad ni exactitud.

| Comprobacion | Modelo original | Con adaptador |
|---|---:|---:|
| Formato seguido | 0 / 20 | 12 / 20 |
| Exactamente 3 hashtags | 12 / 20 | 20 / 20 |
| Llamada a la accion | 20 / 20 | 20 / 20 |
| Sin em dashes | 19 / 20 | 20 / 20 |
| Las cuatro condiciones a la vez | 0 / 20 | 12 / 20 |

## Requisitos de hardware

- VRAM estimada: el modelo base cuantizado a 4 bits ocupa del orden de 4 GB de memoria; el adaptador LoRA anade una cantidad minima (rango 8 en 8 capas). El autor lo ejecuto en un MacBook Pro con M1 Pro y 16 GB de memoria unificada.
- GPU recomendadas: no hay datos especificos para GPU NVIDIA; el flujo esta disenado para Apple Silicon con MLX. En GPU NVIDIA seria necesario convertir el adaptador a otro formato, no cubierto en la documentacion.
- Compatibilidad con GPU de consumo: si, en Apple Silicon con memoria unificada suficiente (16 GB validados por el autor).
- Opciones de despliegue: `mlx-lm` (unica libreria documentada). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con otros adaptadores o modelos en la informacion disponible. Como referencia, el modelo base `Qwen2.5-7B-Instruct` (Alibaba Cloud, licencia Apache 2.0) es el punto de partida, y la unica comparacion documentada es la tabla de la seccion de benchmarks frente a ese mismo modelo base sin adaptador.

## Limitaciones y advertencias

- Alucinacion de hechos: en una prueba el modelo escribio "Day passes are free" cuando el brief solo mencionaba pases de dia. Hay que revisar cada publicacion antes de publicarla.
- Incumplimiento de formato: fallo en 8 de 20 briefs de prueba (40 por ciento).
- Muestra de evaluacion muy pequena (20 briefs) y procedente del mismo conjunto generado que los datos de entrenamiento; con briefs reales el rendimiento puede ser peor.
- Solo ingles, con tono britanico y orientado a pequenos negocios de consumo.
- Entrenamiento con datos sinteticos y empresas ficticias, con 200 ejemplos; riesgo de sobreajuste a ese estilo y vocabulario.
- Entrenamiento interrumpido 7 veces con reinicio del optimizador, lo que puede afectar a la reproducibilidad.
- Proyecto de aprendizaje, no un modelo de produccion segun el propio autor.
- Licencia Apache 2.0, igual que el modelo base; permite uso comercial, pero la calidad del adaptador no esta garantizada.

## Enlaces

- Hugging Face: https://huggingface.co/SJA-TheDude/brief-to-post-lora
- Modelo base en Hugging Face: https://huggingface.co/mlx-community/Qwen2.5-7B-Instruct-4bit
- Modelo base original (Qwen): https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Demo con salidas guardadas: https://brief-to-post.sjapathway.workers.dev
- Codigo y datos en GitHub: https://github.com/sja-thedude/brief-to-post-lora
