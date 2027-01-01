# paultang0516/Qwen2.5-Math-1.5B-Check-Retry-Step150

## Resumen

Qwen2.5-Math-1.5B-Check-Retry-Step150 es una publicacion de checkpoints de ajuste fino por refuerzo sobre el modelo base Qwen/Qwen2.5-Math-1.5B, realizada por el usuario de Hugging Face paultang0516. El repositorio agrupa cuatro variantes experimentales de entrenamiento con RL (GRPO, PPO con critico aprendido, GRPO con sonda a nivel de frase tras el bloque 14 y GRPO con sonda a nivel de token tras el bloque 14) en subcarpetas independientes, todas correspondientes a la actualizacion de optimizador 150.

El objetivo del entrenamiento es mejorar el comportamiento de "comprobar y reintentar" en la resolucion de problemas matematicos: el prompt incita al modelo a verificar su solucion y volver a intentarlo cuando detecta errores. Cada checkpoint contiene unicamente la politica en BF16 y el tokenizer (sin estados de optimizador ni critico), lo que lo hace apto para evaluacion o ajuste fino posterior.

Su relevancia es acotada: se trata de un experimento de investigacion con 0 descargas y 0 likes en el momento de la consulta, sin resultados de benchmarks publicados, y con un modelo base de 1.5 mil millones de parametros orientado a matematicas. Resulta interesante para quien quiera comparar metodologias de RL (GRPO frente a PPO, y el efecto de sondas internas) sobre un mismo modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-Math-1.5B) |
| Parametros totales | 1,5 mil millones (modelo base Qwen/Qwen2.5-Math-1.5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 posiciones originales; entrenado con contextos extendidos mas alla de 4.096 manteniendo las frecuencias rotatorias base |
| Tipos de cuantizacion | no disponible (checkpoints publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16), con tokenizer incluido por subcarpeta |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Math-1.5B Base y no modifica la arquitectura: se trata de un transformer decoder-only de 1,5 mil millones de parametros. El entrenamiento se realiza por aprendizaje por refuerzo con cuatro metodos independientes que arrancan del mismo punto de partida: GRPO, PPO con critico aprendido, GRPO con una sonda de frase tras el bloque 14 y GAE λ = 0,9, y GRPO con una sonda de token tras el bloque 14 y GAE λ = 0,95 aplicada solo en los limites de frase detectados.

Cada lote de rollouts utiliza 8 preguntas de entrenamiento del dataset MATH (niveles 3 a 5) con 16 muestras por pregunta. El muestreo emplea temperatura 1, top-p 1 y un limite de 8.192 tokens de respuesta. El prompt anima al modelo a comprobar la solucion y reintentar cuando sea necesario. Se mantienen las frecuencias rotatorias base del modelo, extendiendo los contextos de entrenamiento mas alla de las 4.096 posiciones originales. Un lote con ventaja todo ceros avanza el cursor de datos aunque omita la actualizacion del optimizador; el detalle de ronda de rollout y paso de optimizador esta en el `training_summary.json` de cada subcarpeta.

## Capacidades

- Generacion de texto y razonamiento matematico, orientado a problemas del dataset MATH (niveles 3 a 5 durante el entrenamiento).
- Comportamiento de autocomprobacion y reintento: el prompt de entrenamiento induce a verificar la solucion y volver a intentarlo si detecta errores.
- Generacion de cadenas de razonamiento largas, con un limite de muestreo de 8.192 tokens de respuesta.
- Contexto extendido mas alla de 4.096 posiciones durante el entrenamiento (frecuencias rotatorias base).
- Multiples variantes de politica seleccionables por subcarpeta (`grpo`, `ppo`, `probe-l14`, `token-probe-l14`).
- Compatible con la libreria `transformers` y con `endpoints_compatible` segun los tags del repositorio.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Capacidades de agentes, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Evaluacion comparativa de metodos de RL: cargar las cuatro subcarpetas (`grpo`, `ppo`, `probe-l14`, `token-probe-l14`) y medir en un conjunto de MATH (niveles 3 a 5) cual produce mas tasa de exito con menos reintentos. El repositorio esta disenado exactamente para esta comparacion.
- Investigacion sobre sondas internas: `probe-l14` y `token-probe-l14` permiten estudiar el efecto de una sonda tras el bloque 14 sobre el comportamiento de verificacion y reintento, con GAE λ = 0,9 y 0,95 respectivamente.
- Ajuste fino posterior: al publicarse solo la politica en BF16 y el tokenizer, cualquiera de los checkpoints sirve como punto de partida limpio para SFT o RL adicional sin arrastrar estados de optimizador.
- Generacion de soluciones matematicas con autoverificacion: usar el prompt que anima a comprobar y reintentar para obtener respuestas con un paso explicito de revision, util en entornos donde el coste de un error es alto.
- Integracion en pipelines de evaluacion rapida: el tamano de 1,5 mil millones permite ejecutar evaluaciones sobre cientos de problemas en una sola GPU de consumo, lo que facilita validar rapidamente hipotesis de entrenamiento.
- Estudio del efecto de la extension de contexto: los checkpoints se entrenaron con contextos por encima de 4.096 posiciones con frecuencias rotatorias base, por lo que permiten analizar degradacion o mantenimiento de calidad en respuestas largas de hasta 8.192 tokens.
- Reproduccion academica: el repositorio documenta rondas de rollout, pasos de optimizador y criterios de lotes con ventaja nula, lo que permite replicar el protocolo experimental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 3 GB solo para pesos (1,5 mil millones de parametros a 2 bytes), mas cache KV; con contexto de 8.192 tokens el consumo total tipico se situa entre 6 y 10 GB segun el lote.
- VRAM estimada en cuantizacion de 8 bits: en torno a 1,5 GB de pesos; en 4 bits, en torno a 0,8 GB. Los checkpoints se publican en BF16, por lo que habria que cuantizarlos localmente (por ejemplo con `llama.cpp`) si se quiere reducir memoria.
- GPU recomendadas: cualquier GPU de consumo con 8 GB o mas de VRAM es suficiente para BF16 con contexto moderado; A100, H100 o L4 resultan adecuadas para lotes grandes o contextos de 8.192 tokens.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 12 GB, RTX 4070, RTX 4080 y RTX 4090 con BF16 y contexto corto; en 4 bits cabria incluso en GPUs de 4 a 6 GB.
- Opciones de despliegue: `transformers` (metodo documentado en la model card, con `subfolder` para seleccionar metodo), vLLM y TGI para servido de alto rendimiento, Ollama o `llama.cpp` tras convertir los pesos a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-Math-1.5B-Check-Retry-Step150 | 1,5 B | 4.096 originales; entrenado con extension | RL sobre Qwen2.5-Math-1.5B (GRPO, PPO, sondas) | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen2.5-Math-1.5B (base) | 1,5 B | 4.096 | Modelo base matematico de referencia | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-Math-1.5B-Instruct | 1,5 B | 4.096 | Ajuste instructivo sobre el base matematico | Apache 2.0 | Hugging Face |
| No disponible | | | | | |

## Limitaciones y advertencias

- Repositorio experimental: 0 descargas y 0 likes, sin resultados de evaluacion publicados ni validacion externa documentada.
- Ausencia de benchmarks: no hay datos de MMLU, GSM8K, MATH u otros que permitan afirmar mejoria frente al modelo base; la mejoria queda por verificar.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de Qwen2.5-Math-1.5B conviene revisar las condiciones del modelo base original.
- Idiomas: no se documenta la lista de idiomas soportados; el entrenamiento se centra en problemas matematicos en el idioma del dataset MATH (ingles), por lo que el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion: el comportamiento de "comprobar y reintentar" no elimina errores aritmeticos o de razonamiento, especialmente fuera de los niveles 3 a 5 de MATH vistos en entrenamiento.
- Riesgo de sobreajuste al prompt de entrenamiento: el modelo fue entrenado con un prompt concreto que induce la verificacion; fuera de ese formato el comportamiento puede degradarse.
- Contexto: se entrena con contextos por encima de 4.096 posiciones manteniendo las frecuencias rotatorias base, lo que puede introducir degradacion en posiciones muy alejadas.
- Exclusion de estados de entrenamiento: no se publican estados de optimizador ni critico, por lo que no es posible reanudar exactamente los entrenamientos RL.
- Checkpoints incompletos: algunas subcarpetas pueden faltar mientras su ejecucion no alcance la actualizacion 150.
- Lotes con ventaja nula: avanzan el cursor de datos sin actualizar el optimizador, lo que puede desalinear el numero de paso respecto al conteo de lotes.

## Enlaces

- Hugging Face: https://huggingface.co/paultang0516/Qwen2.5-Math-1.5B-Check-Retry-Step150
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Math-1.5B
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion proporcionada.
