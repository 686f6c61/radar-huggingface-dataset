# sbdn1234/Qwen4-35B-A3B-Uncensored-JA-Hamachi-GGUF

## Resumen

Hamachi es un ajuste fino supervisado (SFT) en japones del modelo `OpenUncensored/Qwen4-35B-A3B-Uncensored`, cuya base original es `Qwen/Qwen4-35B-A3B`. Lo desarrolla el usuario sbdn1234 y se distribuye en formato GGUF para llama.cpp, junto con un adaptador LoRA independiente. El objetivo declarado no es mejorar las capacidades generales del modelo, sino corregir tres defectos concretos en japones: la fuga de caracteres chinos simplificados en respuestas japonesas, el hecho de que la traza de razonamiento se generase en ingles y la precision del tool calling.

El modelo emplea una arquitectura MoE (mezcla de expertos) con 56.376.690.560 parametros totales segun los pesos en safetensors, aunque la nomenclatura del repositorio indica 35B en el nombre comercial y A3B (aproximadamente 3.000 millones de parametros activos por token). El entrenamiento se hizo en tres fases sobre unos 30.000 ejemplos japoneses generados de forma sintetica con Gemma 4 31B como modelo profesor, sin usar datasets publicos existentes.

Su relevancia actual es acotada pero clara: es un experimento de destilacion sintetica y correccion de defectos linguisticos sobre un MoE grande, con una documentacion de evaluacion inusualmente detallada (holdout de 299 ejemplos y spot-check de 60 casos de razonamiento). El propio autor advierte de que las versiones cuantizadas Q4_K_M y Q8_0 degradan la traza de razonamiento al ingles, por lo que solo la version F16 mantiene el comportamiento esperado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (arquitectura llama.cpp `qwen4exp`), atencion lineal con `in_proj_qkv`/`in_proj_z` y expertos enrutados con expertos compartidos |
| Parametros totales | 56.376.690.560 (segun safetensors); nombre comercial 35B-A3B |
| Parametros activos | A3B, aproximadamente 3.000 millones por token (segun nomenclatura) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q4_K_M (GGUF); entrenamiento con expertos enrutados en INT4 (group=128 simetrico) |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); adaptador LoRA separado en el repo `-Adapter` |

## Arquitectura y entrenamiento

La base es un transformer con mezcla de expertos: dispone de expertos enrutados (congelados durante el entrenamiento), un router tambien congelado y expertos compartidos sobre los que si se aplico el adaptador. La atencion incorpora proyecciones de atencion lineal (`in_proj_qkv`, `in_proj_z`, `out_proj`), una innovacion relevante frente a la atencion cuadratica clasica. El entrenamiento se realizo manteniendo los pesos de los expertos enrutados en una cuantizacion INT4 propia (grupo de 128, simetrica) y el resto en BF16, aplicando unicamente LoRA con rango 16, alpha 32 y dropout 0 sobre q/k/v/o_proj, las proyecciones de atencion lineal y las proyecciones gate/up/down del experto compartido.

El SFT consta de tres etapas. La primera (japones basico) usa 29.994 ejemplos (29.695 de entrenamiento y 299 de holdout) generados con Gemma 4 31B como profesor, cubriendo conversacion cotidiana, multiturno, keigo, redaccion, lectura, resumen y traduccion, con filtrado automatico de caracteres simplificados. La segunda (razonamiento y herramientas) anade 5.427 ejemplos, incluidos 1.016 con traza de razonamiento en japones generada por post-racionalizacion estilo STaR y 349 de tool calling. La tercera (correccion de defectos) usa 5.752 ejemplos regenerados con la misma configuracion de inferencia que en evaluacion, lo que resolvio la causa raiz de que la traza permaneciese en ingles. La tasa de aprendizaje fue de 2e-5 en la primera etapa y 1e-5 en las dos siguientes, con una epoca por etapa y batches efectivos de 16.

## Capacidades

- Generacion de texto conversacional en japones e ingles, con soporte de multiturno.
- Razonamiento con traza explicita (etiquetas think) que, en la version F16, se emite en japones.
- Tool calling / function calling, con mejora medida de 8/10 a 9/10 en validez de llamadas.
- Redaccion y composicion de textos, lectura comprensiva, resumen y traduccion en japones.
- Registro formal japones (keigo) en correos y comunicaciones profesionales.
- Capacidades de vision heredadas del modelo base mediante el proyector `mmproj-BF16.gguf`, aunque la entrada de imagen no esta verificada con este ajuste.
- Multilingue limitado a japones e ingles; no se declaran otros idiomas.
- Modo sin censura heredado del modelo base `OpenUncensored`.

## Casos de uso

- Atencion al cliente en japones: el modelo gestiona conversaciones multiturno con registro formal y evita la fuga de caracteres simplificados, un defecto frecuente en modelos multilingues que degrada la percepcion de calidad.
- Generacion de correos profesionales en japones: el ajuste incluye ejemplos de keigo y la tercera etapa corrige errores sistematicos como confundir una peticion de envio de correo con una consulta de calendario.
- Asistentes con tool calling en produccion: la validez de llamadas medida (9/10) permite integrarlo en pipelines donde el modelo debe invocar funciones externas, siempre con validacion posterior.
- Traduccion y localizacion ja-en: el modelo esta entrenado en ambas direcciones y puede usarse para borradores de traduccion que luego revise un humano.
- Razonamiento asistido con traza auditable: en la version F16 la traza de razonamiento se emite en japones, lo que facilita la supervision por parte de equipos japoneses.
- Procesamiento de documentos con imagen: el proyector de vision incluido permite experimentar con entrada de imagenes, aunque el autor no ha verificado su funcionamiento con este ajuste.
- Experimentacion e investigacion: como caso de estudio de destilacion sintetica con profesor Gemma 4 y de correccion iterativa de defectos mediante regeneracion de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor proporciona evaluaciones internas sobre holdout y spot-check:

| Metrica (holdout 299, sin razonamiento) | Base | Etapa 1 | Etapa 2 | Etapa 3 (final) |
|---|---|---|---|---|
| Caracteres simplificados (total) | 70 | 1 | 0 | 1 |
| Respuestas con simplificados | 12/299 | 1/299 | 0/299 | 1/299 |
| Respuestas tipo rechazo | 0 | 0 | 0 | 0 |
| Bucles de repeticion | 0 | 3 | 2 | 3 |
| Caracteres totales | 72.308 | 92.935 | 80.836 | 99.717 |

| Metrica (spot-check 60, con razonamiento) | Etapa 1 | Etapa 2 | Etapa 3 (final) |
|---|---|---|---|
| Bloque de razonamiento abierto y cerrado | 58/60 | 58/60 | 59/60 |
| Llegada a respuesta (tareas de prosa) | 49/50 | 50/50 | 50/50 |
| Bucles o cortes | 4/60 | 3/60 | 1/60 |
| Razonamiento predominantemente en ingles | 49 | 49 | 4 (no predominantemente japones) |
| Acierto en tareas de capacidad (con/sin razonamiento) | 30/30 y 28/30 | 30/30 y 28/30 | 28/30 y 28/30 |
| Llamada a herramienta valida | 8/10 | 8/10 | 9/10 |
| Respuesta en japones con clave-valor | 9/10 | 10/10 | 10/10 |

## Requisitos de hardware

- VRAM estimada: la version F16 ocupa aproximadamente 113 GB, por lo que requiere multiples GPU o un sistema con memoria unificada grande. Las versiones Q8_0 y Q4_K_M reducen el requisito, pero el autor las desaconseja por la regresion del razonamiento al ingles.
- GPU recomendadas: para F16, configuraciones multi-GPU tipo A100 80 GB o H100; no es viable en una sola GPU de consumo.
- GPU de consumo: no cabe en tarjetas consumer en F16. En cuantizaciones bajas podria intentarse, pero con la advertencia de degradacion del razonamiento en japones.
- Despliegue: llama.cpp (arquitectura `qwen4exp`), con `llama-cli` verificado por el autor. En maquinas de 16 GB de memoria se recomienda un motor con streaming desde SSD. vLLM, TGI u Ollama no se mencionan como soportados en la informacion disponible.
- Latencia y throughput: no disponibles. El modelo es MoE con unos 3.000 millones de parametros activos, lo que en teoria reduce el coste por token frente a un denso de 56B, pero no se aportan mediciones.
- Recomendaciones de inferencia: repetition penalty de 1,05 a 1,1 y system prompt que exija responder solo en japones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Hamachi (este modelo) | 56,4B totales, ~3B activos (MoE) | no disponible | ja, en | Apache-2.0 | SFT japones sobre base sin censura; GGUF F16/Q8_0/Q4_K_M |
| Qwen/Qwen4-35B-A3B (base) | 35B (nomenclatura), A3B | no disponible | multilingue | Apache-2.0 | Modelo original sin ajuste japones especifico |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B (nomenclatura), A3B | no disponible | multilingue | Apache-2.0 | Version sin censura sobre la que se aplica el SFT |
| Gemma 4 31B (profesor) | 31B | no disponible | multilingue | Apache-2.0 | Usado como profesor para generar los datos sinteticos, no como alternativa de despliegue directo |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Bucles de repeticion residuales: 3 de 299 casos en holdout generan la misma frase hasta el limite de tokens (por ejemplo, repeticion de "towards" en correos formales o de "もし"). Se mitiga con repetition penalty, pero no se elimina.
- Persiste un caracter simplificado aislado (过) en una respuesta conversacional.
- La traza de razonamiento puede volver al ingles si el contexto contiene muchas definiciones de herramientas o logs en ese idioma.
- Baja tolerancia a la cuantizacion: en Q4_K_M y Q8_0 la traza de razonamiento se revierte al ingles, aunque la exactitud de las respuestas se mantiene. Solo F16 conserva el razonamiento en japones.
- Evaluacion limitada: holdout interno de 299 ejemplos y spot-check de 60, sin benchmarks estandar ni evaluacion humana de fluidez.
- Hereda las caracteristicas del modelo base sin censura, incluida la ausencia de filtros de seguridad; la exactitud y seguridad de las salidas no estan garantizadas.
- Idiomas restringidos a japones e ingles; no se declara soporte para castellano ni otros idiomas.
- Entrada de imagen no verificada con este ajuste; el proyector de vision proviene del modelo base sin modificaciones.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/sbdn1234/Qwen4-35B-A3B-Uncensored-JA-Hamachi-GGUF
- Adaptador LoRA: https://huggingface.co/sbdn1234/Qwen4-35B-A3B-Uncensored-JA-Hamachi-Adapter
- Modelo base sin censura: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo profesor: https://huggingface.co/google/gemma-4-31B-it-qat-w4a16-ct
