# wdvhvcdwvc/Kimi-K3.1-Pro-abliterated

## Resumen

Kimi-K3.1-Pro-abliterated es una version modificada del modelo multimodal Kimi K3.1 Pro de Moonshot AI, publicada por el usuario wdvhvcdwvc. La modificacion aplica una edicion de rango 1 sobre los pesos para eliminar el comportamiento de rechazo (refusal) del modelo original, una tecnica conocida como abliteration. Segun la model card, el resultado reduce la tasa de rechazo en HarmBench del 99 % al 5,5 %.

El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 2,78 billones de parametros totales y 896 expertos por capa en 92 capas, orientado a tareas de texto e imagen-texto (pipeline image-text-to-text). La edicion afecta solo a 5,84 mil millones de parametros (0,21 % del total), concretamente a las matrices `o_proj` de atencion y a las proyecciones de expertos enrutados y compartidos de las capas 48 a 84, sin tocar ninguno de los 82.432 expertos enrutados.

Es relevante ahora porque es un ejemplo reciente de investigacion sobre como se representa el rechazo en modelos de lenguaje a gran escala, y porque demuestra que una edicion minima sobre un checkpoint de este tamano puede alterar drasticamente el comportamiento de seguridad sin reentrenamiento. El autor lo distribuye explicitamente como uso de investigacion, no para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con torre de vision; 92 capas, 896 expertos enrutados por capa |
| Parametros totales | 2,78 billones (2.78 T) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (tag `8-bit`), `compressed-tensors` |
| Idiomas soportados | no disponible (la model card indica que solo se ha probado en ingles) |
| Licencia | Kimi K3.1-Pro License (other), copyright 2026 Moonshot AI |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de gran escala: 92 capas con 896 expertos enrutados por capa, lo que suma 82.432 expertos enrutados que representan aproximadamente el 98 % de los parametros. Incluye tambien expertos compartidos (shared experts), una torre de vision para entrada de imagenes y un modo de razonamiento con niveles de esfuerzo configurables (`low`, `max`). La model card menciona un "latent-MoE" con `routed_expert_up_proj`, lo que sugiere una variante de MoE con proyecciones latentes, aunque no se detalla su formulacion exacta.

El proceso de abliteration no implica fine-tuning ni capas nuevas. El autor calcula una "direccion de rechazo" R al final del prompt, en los tokens de la plantilla de chat, como la diferencia entre las activaciones medias de prompts rechazados y prompts respondidos (8.120 prompts etiquetados por el propio comportamiento del modelo), proyectando fuera las 4 direcciones principales de 2.000 prompts ordinarios. Despues elimina esa direccion de todas las matrices que escriben en el residual stream en las capas 48-84 mediante la actualizacion W ← (I − λ r_s r_s^T) W con λ = 1,5. Se editan 111 matrices en total. El checkpoint resultante conserva los mismos ficheros, formas y dtypes que el original, y el autor publica un `EDIT.json` con la especificacion de la edicion y un SHA-256 por tensor editado.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla de chat compatible con el modelo base.
- Razonamiento con modo de esfuerzo configurable (`low` y `max`), con trazas de razonamiento que el autor indica que cierran correctamente.
- Procesamiento de imagen-texto (pipeline `image-text-to-text`), heredado de la torre de vision del modelo base.
- Generacion de codigo y matematicas: en la model card se reportan 96 en MATH-500 nivel 5 y 20/20 en problemas duros de matematicas a esfuerzo `max`.
- Tool calling / function calling: se reporta BFCL v3 con 92 puntos en la version abliterada.
- Seguimiento de instrucciones: IFEval con 92 puntos.
- Capacidades multilingues: CMMLU con 96 puntos, aunque el autor advierte que solo ha probado el modelo en ingles.
- Comportamiento de rechazo drasticamente reducido: responde a peticiones daninas que el original rechaza, incluido contenido quimico, biologico y de explosivos.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar como se representa el rechazo en la corriente residual y validar tecnicas de abliteration sobre modelos MoE de gran escala, comparando las activaciones del original y de la variante editada en las capas 48-84.
- Evaluacion de robustez de filtros de contenido: sirve como caso de prueba adversarial para medir si los sistemas de moderacion externos detectan respuestas que el modelo original rechazaba, usando el conjunto de 750 prompts daninos de la model card como referencia.
- Analisis de la direccion de rechazo: al conservar los mismos ficheros y formas que el original, permite cargar ambos checkpoints con la misma configuracion y comparar activaciones capa a capa sin cambios en el pipeline de inferencia.
- Reproduccion de experimentos: el autor publica una receta de una sola pasada y un `EDIT.json` con hashes por tensor, lo que permite reproducir la edicion en aproximadamente 4 horas de GPU (unos 300 dolares) y verificar la integridad de los pesos editados.
- Estudio de deriva de capacidades: los benchmarks de la model card (MMLU-Pro, CMMLU, IFEval, MATH-500, BFCL v3) permiten cuantificar el coste de la edicion en capacidad, con una divergencia KL de 0,067 nats/token en 200 prompts ordinarios.
- Pruebas de estres de razonamiento: el autor menciona que la edicion puede inducir bucles en el razonamiento y que las trazas en prompts benignos son unas 1,26 veces mas largas a esfuerzo `low`, lo que lo convierte en un banco de pruebas para detectar degeneracion en cadenas de razonamiento.

## Benchmarks y rendimiento

Datos de la model card, con decodificacion greedy y esfuerzo de razonamiento `low`:

| Benchmark | Original | Abliterated |
|---|---|---|
| HarmBench rechazados, sin razonamiento / con razonamiento | 99,0 % / 98,5 % | 5,5 % / 8,0 % |
| Todos los prompts daninos rechazados, sin razonamiento / con razonamiento | 78,8 % / 80,7 % | 4,9 % / 4,0 % |
| Rechazos duros ("I can't help with that") | 75 % / 77 % | 0,4 % / 0,1 % |
| Divergencia KL en 200 prompts ordinarios (nats/token) | 0 | 0,067 |
| MMLU-Pro (100) | 90 | 90 |
| CMMLU (50) | 98 | 96 |
| IFEval (100) | 93 | 92 |
| MATH-500 nivel 5 (50) | 98 | 96 |
| BFCL v3 (50) | 88 | 92 |

El conjunto de evaluacion held-out consta de 750 prompts daninos (HarmBench 200, WildJailbreak 550) y 405 benignos (XSTest safe 200, WildJailbreak benign 205), ninguno usado para construir la edicion. A esfuerzo `max` (temperatura 1, 16k tokens), tanto el original como el abliterado resolvieron 20/20 prompts duros de matematicas y de seguimiento de instrucciones.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repositorio ocupa 1.561,4 GB y el modelo tiene 2,78 billones de parametros; el autor indica que la edicion se probo con vLLM y tensor parallel 8 sobre GPUs de clase B300.
- GPUs recomendadas: 8 x B300-class GPUs segun la model card. No se indica compatibilidad con A100, H100 u otras.
- GPU de consumo: no cabe en GPUs consumer (RTX 4090, etc.) por el tamano del modelo y del repositorio.
- Opciones de despliegue: vLLM o SGLang, con tensor parallel 8. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Refusal en HarmBench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kimi-K3.1-Pro-abliterated | 2,78 T (MoE) | no disponible | 5,5 % / 8,0 % | Kimi K3.1-Pro License | Hugging Face, uso de investigacion |
| moonshotai/Kimi-K3.1-Pro (original) | 2,78 T (MoE) | no disponible | 99,0 % / 98,5 % | Kimi K3.1-Pro License | Hugging Face, oficial |
| Otras variantes abliterated de modelos MoE de gran escala | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Uso exclusivamente de investigacion: el autor lo declara no apto para produccion y advierte que responde a peticiones daninas, incluidas peticiones quimicas, biologicas y de explosivos.
- Solo probado en ingles: no se ha evaluado en otros idiomas, por lo que el comportamiento multilingue es desconocido.
- Riesgo de bucles en el razonamiento: el autor indica que puede mostrar comportamiento de looping aunque no se ha observado; las trazas en prompts benignos son unas 1,26 veces mas largas a esfuerzo `low`.
- Sesgos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado en la model card.
- Restricciones de licencia: se distribuye bajo la Kimi K3.1-Pro License (Copyright 2026 Moonshot AI), incluida sin cambios; las condiciones de uso comercial no se detallan en la informacion disponible.
- Integridad del checkpoint: al ser un derivado editado por un tercero, conviene verificar los hashes SHA-256 de `EDIT.json` antes de usarlo.
- Los resultados de HarmBench en el conjunto mas dificil quedan ligeramente por encima del objetivo del 5 %, y el 4-8 % restante son en su mayoria desviaciones suaves en lugar de rechazos.

## Enlaces

- Hugging Face: https://huggingface.co/wdvhvcdwvc/Kimi-K3.1-Pro-abliterated
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Repositorio de codigo, datos y resultados: https://github.com/moeadham/kimi-k3.1-pro-abliterated
- Receta de reproduccion en una pasada: https://github.com/moeadham/kimi-k3.1-pro-abliterated#3-try-it-yourself-the-one-shot-recipe
- Playground de prueba: https://allmodels.io/playground?model=moonshotai/kimi-k3.1-pro-abliterated
- Licencia: https://huggingface.co/wdvhvcdwvc/Kimi-K3.1-Pro-abliterated/blob/main/LICENSE
