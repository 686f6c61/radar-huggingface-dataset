# whoashish115/Kitsune-Tales-E4B-JP-GGUF

## Resumen

Kitsune-Tales-E4B-JP-GGUF es la distribucion en formato GGUF del modelo Kitsune-Tales-E4B-JP, un ajuste fino orientado a escritura creativa en japones especializado en novelas ligeras y fantasia. Lo desarrolla el usuario independiente whoashish115 y deriva de la familia Gemma 4, concretamente de una variante de aproximadamente 7.460 millones de parametros (etiquetada como E4B en la nomenclatura del autor). El repositorio contiene unicamente los pesos cuantizados para llama.cpp, no el modelo original en precision completa.

El modelo resuelve un nicho concreto: la generacion de prosa narrativa en japones con estilo de novela ligera (light novel), un dominio donde los modelos generalistas suelen producir texto correcto pero esteril. La model card documenta un pipeline de ajuste supervisado (SFT) sobre un dataset propio de fantasia en japones, con publicacion de informe, registro en Weights & Biases y una demo en Spaces. La licencia Apache 2.0 y el formato GGUF lo hacen directamente desplegable en hardware de consumo.

La relevancia actual es doble: por un lado, demuestra el flujo completo de un creador individual que publica dataset, LoRA, pesos fusionados, cuantizaciones y evaluacion; por otro, ofrece un caso de uso muy delimitado (ficcion japonesa) donde el ajuste fino supera a los modelos base en estilo, aunque a costa de capacidades generales reducidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Gemma 4 (según etiqueta del autor); detalles internos no disponibles |
| Parametros totales | 7.463.013.674 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (5,30 GB) y Q8_0 (7,97 GB) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base se distribuye en safetensors |
| Modelo base | whoashish115/Kitsune-Tales-E4B-JP |
| Commit de conversion | llama.cpp `7fe450e` |
| Tamano del repo | 13,3 GB |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de la etiqueta `gemma4` y del recuento de parametros en safetensors (7.463.013.674). No se especifican numero de capas, dimension del modelo, mecanismo de atencion ni longitud de contexto nativa. El proceso de creacion documentado es un ajuste supervisado (SFT) sobre el modelo base Kitsune-Tales-E4B-JP, que a su vez parte de una variante Gemma 4. El autor publica un LoRA separado (Kitsune-Tales-E4B-JP-LoRA), los pesos fusionados y el dataset de entrenamiento (Kitsune-Tales-JP-Fantasy-SFT), lo que permite reproducir el pipeline.

No se indica en la informacion proporcionada si hubo RLHF, DPO u otras fases de alineacion posteriores al SFT, ni el volumen de tokens de entrenamiento. La conversion a GGUF se realizo con el commit `7fe450e` de llama.cpp y se verifico con una prueba de humo en CPU. Un detalle relevante: las metricas de evaluacion de la model card del modelo fusionado se midieron sobre el modelo en bf16, no sobre los ficheros GGUF, de modo que el rendimiento de las cuantizaciones Q4_K_M y Q8_0 no esta validado numericamente en la informacion disponible.

## Capacidades

- Generacion de texto narrativo en japones, con enfasis en fantasia y estilo de novela ligera.
- Escritura creativa de formato largo: la invocacion de ejemplo usa `-n 900`, lo que sugiere generacion de pasajes extensos.
- Dialogo conversacional multi-turno mediante el formato de chat Gemma 4 (`<|turn>system`, `<|turn>user`, `<|turn>model`).
- Continuacion y desarrollo de tramas, descripciones de escenarios y caracterizacion de personajes dentro del dominio de fantasia.
- Soporte de parametros de muestreo estandar en llama.cpp (temperatura, top-p, top-k, repetition penalty).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue limitada: el unico idioma declarado es japones.

## Casos de uso

- Generacion de borradores de novelas ligeras: el modelo produce prosa japonesa con registro y convenciones del genero, util para autores que necesitan primer borrador o variantes de escena sobre una premisa dada.
- Prototipado de guiones para visual novels: permite generar bloques de dialogo y narracion en japones que luego se integran en motores como Ren'Py, con muestreo controlado por semilla para reproducibilidad.
- Asistencia a traductores y editores: generar descripciones alternativas de una escena en japones para comparar registros estilisticos antes de fijar la version final.
- Creacion de contenido para juegos de rol de mesa: el modelo puede improvisar descripciones de lugares, PNJ y eventos fantasticos en japones durante una partida, ejecutandose en local con llama.cpp.
- Experimentacion academica sobre ajuste fino: al publicarse dataset, LoRA, pesos fusionados e informe, sirve como caso reproducible para estudiar como el SFT especializado desplaza el estilo de un modelo base.
- Despliegue en hardware modesto para escritura offline: con Q4_K_M (5,30 GB) cabe en GPUs de consumo y permite generar texto sin conexion ni coste por token.
- Generacion de material de ambientacion (lore) para proyectos de fantasia: fichas de personajes, descripciones de reinos y cronologias coherentes con el tono del corpus de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las cifras de evaluacion del modelo fusionado se midieron en bf16, no en los ficheros GGUF, pero no se incluyen dichos valores en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para Q4_K_M: en torno a 5,3 GB de pesos mas overhead de contexto y cache KV; con contexto moderado, un total practico de 6-8 GB.
- VRAM estimada para Q8_0: en torno a 8 GB de pesos mas overhead; un total practico de 9-11 GB.
- GPU de consumo: Q4_K_M cabe en RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB y RTX 4090; Q8_0 requiere al menos 12 GB para operar con holgura.
- GPU de datacenter: A100 y H100 soportan ambas cuantizaciones sin problema, aunque el modelo es pequeno para justificar su uso salvo por concurrencia.
- Despliegue: llama.cpp es la via documentada (`llama-cli`); al ser GGUF, es compatible con Ollama y con servidores basados en llama.cpp. No se documenta integracion con vLLM ni TGI.
- CPU: la conversion se verifico con una prueba de humo en CPU, por lo que la inferencia en CPU es viable a baja velocidad.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma principal | Licencia | Formato |
|---|---|---|---|---|---|
| Kitsune-Tales-E4B-JP-GGUF | 7,46 B | no disponible | japones | Apache 2.0 | GGUF |
| Gemma 4 base (variante de ~7 B) | ~7 B | no disponible | multilingue | licencia Gemma | safetensors, GGUF |
| Modelos generalistas de ~7-8 B en GGUF | ~7-8 B | variable | multilingue | variable | GGUF |

La comparacion cuantitativa con alternativas no esta disponible: no hay cifras de benchmarks publicadas para este modelo ni datos en la informacion proporcionada sobre las variantes concretas de Gemma 4 frente a las que comparar. La diferencia cualitativa esperable frente al modelo base es un mejor ajuste al registro de novela ligera japonesa, a cambio de menor cobertura de tareas generales y de idiomas.

## Limitaciones y advertencias

- Especializacion estrecha: el ajuste SFT sobre fantasia en japones puede degradar el rendimiento en tareas generales, codigo, matematicas o instrucciones fuera del dominio narrativo.
- Monolingue: solo se declara japones; el uso en castellano no esta soportado ni evaluado.
- Riesgo de alucinacion: como modelo generativo de ficcion, produce contenido inventado por diseno; no debe usarse como fuente de hechos.
- Sesgos: no se documenta ninguna evaluacion de sesgos, toxicidad ni seguridad en la informacion disponible.
- Contexto: se desconoce la longitud de contexto soportada, lo que impide planificar tareas de documento largo con garantias.
- Validacion de cuantizaciones: las metricas del autor corresponden al modelo bf16; el comportamiento de Q4_K_M y Q8_0 no esta medido.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de la licencia del modelo base Gemma 4 de la que deriva.
- Madurez: el repositorio tiene 602 descargas y 1 like, sin senales de adopcion amplia ni mantenimiento a largo plazo; el autor es individual.
- Formato de prompt obligatorio: requiere el formato de chat Gemma 4; un prompt mal formateado degrada la calidad de salida.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/whoashish115/Kitsune-Tales-E4B-JP-GGUF
- Pesos del modelo fusionado: https://huggingface.co/whoashish115/Kitsune-Tales-E4B-JP
- Adaptador LoRA: https://huggingface.co/whoashish115/Kitsune-Tales-E4B-JP-LoRA
- Dataset de SFT: https://huggingface.co/datasets/whoashish115/Kitsune-Tales-JP-Fantasy-SFT
- Demo en Spaces: https://huggingface.co/spaces/whoashish115/Kitsune-Tales
- Sitio del proyecto: https://kitsune-tales-qwen.vercel.app
- Repositorio GitHub: https://github.com/whoashish115/kitsune-tales-qwen
- Informe tecnico: https://github.com/whoashish115/kitsune-tales-qwen/blob/main/REPORT.md
- Registro en Weights & Biases: https://wandb.ai/whoashish115-base/Kitsune-Tales-E4B
