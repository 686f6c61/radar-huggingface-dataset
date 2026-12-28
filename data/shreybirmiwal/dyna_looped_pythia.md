# shreybirmiwal/dyna_looped_Pythia

## Resumen

dyna_looped_Pythia es un modelo experimental de generacion de texto derivado de EleutherAI/pythia-14m, ajustado mediante aprendizaje por refuerzo para realizar sumas y restas de varios operandos. El autor, shreybirmiwal, introduce un mecanismo de computo adaptativo: el modelo decide cuantas veces ejecutar sus dos capas centrales (entre 1 y 5 iteraciones) antes de emitir la respuesta en un unico token. La arquitectura base es GPT-NeoX con 14.083.265 parametros y codigo personalizado (`custom_code`), empaquetado en formato safetensors.

El modelo es relevante como prueba de concepto de computo adaptativo en modelos pequenos: en lugar de aumentar parametros, reutiliza un bloque de capas un numero variable de veces segun la dificultad de la operacion aritmetica. En 1.536 sumas de prueba alcanza un 93,95 % de acierto, ligeramente por debajo del 96,03 % de un Pythia equivalente entrenado con la misma recompensa pero sin bucles, lo que sugiere que el bucle no aporta ventaja en esta tarea concreta a este tamano.

Se trata de un modelo de investigacion con cero descargas y cero likes en el Hub, sin idiomas declarados y sin benchmarks generales publicados. Su interes es metodologico, no de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-NeoX (transformer decoder-only) con bucle adaptativo en las dos capas centrales |
| Parametros totales | 14.083.265 |
| Parametros activos | no disponible (no es MoE; el computo varia por numero de bucles, no por parametros activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el repo ocupa 0,1 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de EleutherAI/pythia-14m, un transformer decoder-only de la familia GPT-NeoX con 14 millones de parametros. Sobre esa base se anade un mecanismo de computo adaptativo: las dos capas centrales se ejecutan entre 1 y 5 veces, y el modelo aprende a elegir el numero de iteraciones antes de generar la respuesta. La salida se emite en un unico token, lo que encaja con tareas aritmeticas de respuesta cerrada.

El ajuste se realizo con aprendizaje por refuerzo. La model card indica que se ensenó al modelo a sumar y restar con una recompensa compartida con una variante de Pythia sin bucles, lo que permite comparar directamente el efecto del bucle. No se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas como DPO o RLHF clasico. Tampoco se especifica la longitud de contexto ni la configuracion de atencion.

## Capacidades

- Aritmetica basica de sumas y restas encadenadas con varios operandos (por ejemplo, `18+19-4+10+12+11=`).
- Computo adaptativo: selecciona entre 1 y 5 iteraciones de las dos capas centrales segun la operacion.
- Generacion de texto en un unico token para la respuesta aritmetica.
- Razonamiento de un solo paso orientado a resultado numerico.
- No hay evidencia de soporte de tool calling, function calling, agentes ni razonamiento multi-paso general.
- No hay evidencia de capacidades multilingues ni de vision o audio.
- No se documenta modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Evaluacion de investigacion sobre computo adaptativo: el modelo sirve para comparar, en igualdad de condiciones, el rendimiento de un transformer pequeno con y sin bucle recurrente en tareas aritmeticas.
- Prototipado de mecanismos de bucle en transformers: util como referencia minima para implementar y depurar capas recurrentes con numero variable de iteraciones antes de escalar a modelos mayores.
- Docencia y experimentacion en aprendizaje por refuerzo: el caso de exito del 93,95 % en 1.536 sumas permite ilustrar como una recompensa simple guia el aprendizaje de una politica de computo.
- Validacion de pipelines de inferencia con `custom_code`: permite probar la carga de modelos con codigo personalizado en Transformers y en MLX sobre Apple Silicon.
- Generacion de respuestas aritmeticas de formato fijo en entornos controlados: solo si la tarea se limita a sumas y restas de operandos pequenos y se acepta la tasa de error del 6 %.
- Banco de pruebas de cuantizacion y despliegue ligero: con 14 millones de parametros y 0,1 GB de repo, es adecuado para validar flujos de conversion y servido en hardware muy limitado, aunque no hay cuantizaciones publicadas.

## Benchmarks y rendimiento

| Benchmark | dyna_looped_Pythia | Pythia con misma recompensa sin bucles |
|---|---|---|
| Acierto en 1.536 sumas de prueba | 93,95 % | 96,03 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa para 14 millones de parametros; el repo ocupa 0,1 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con mas de 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: Transformers con `custom_code` y MLX para Apple Silicon, segun la model card; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento aritmetico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dyna_looped_Pythia | 14.083.265 | no disponible | 93,95 % en 1.536 sumas | Apache 2.0 | Hugging Face |
| Pythia-14M con misma recompensa sin bucles | ~14 M | no disponible | 96,03 % en 1.536 sumas | Apache 2.0 (base) | Referencia interna del autor |
| EleutherAI/pythia-14m | ~14 M | 2.048 tokens (base Pythia) | no disponible para aritmetica | Apache 2.0 | Hugging Face |

No se dispone de comparativas con otros modelos de computo adaptativo en la informacion proporcionada.

## Limitaciones y advertencias

- Tarea muy restringida: solo sumas y restas de operandos pequenos; no generaliza a otras operaciones ni a texto libre.
- Tasa de error del 6,05 % en el conjunto de prueba, superior a la variante sin bucles, por lo que el bucle no mejora el resultado en este tamano.
- Riesgo de alucinacion en cualquier entrada fuera de distribucion: el modelo no esta entrenado para conversacion ni para preguntas abiertas.
- Sin idiomas declarados ni contexto documentado; no se recomienda su uso fuera de la tarea aritmetica.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no es apto para produccion por su alcance y su tasa de error.
- Requiere `custom_code` para cargarse en Transformers, lo que anade riesgo de mantenimiento y compatibilidad con versiones futuras.
- Cero descargas y cero likes en el Hub; no hay validacion externa ni soporte comunitario.
- No se documentan sesgos, pero el entrenamiento aritmetico sintetico no permite afirmar nada sobre sesgos en lenguaje natural.

## Enlaces

- Hugging Face: https://huggingface.co/shreybirmiwal/dyna_looped_Pythia
- Guia de uso (referenciada en la model card): ./GUIDE.md (secciones "Try it on an Apple Silicon Mac", "Try it with Transformers" y "What did looping buy")
- Modelo base: https://huggingface.co/EleutherAI/pythia-14m
