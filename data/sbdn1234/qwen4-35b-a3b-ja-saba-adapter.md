# sbdn1234/Qwen4-35B-A3B-JA-Saba-Adapter

## Resumen

Saba es un adaptador LoRA en formato safetensors para el modelo Qwen4-35B-A3B, desarrollado por el usuario sbdn1234. Su objetivo es mejorar la calidad de las respuestas en japones del modelo base sin censura `OpenUncensored/Qwen4-35B-A3B-Uncensored`, que a su vez deriva del `Qwen/Qwen4-35B-A3B` original (Apache-2.0). El adaptador corrige tres defectos concretos: la mezcla de caracteres chinos simplificados en texto japones, la generacion del proceso de razonamiento en ingles en lugar de japones, y la imprecision en las llamadas a herramientas.

El modelo emplea una arquitectura MoE (mezcla de expertos) con 35.000 millones de parametros totales y 3.000 millones activos por token, segun se deduce de la nomenclatura A3B. El adaptador se entrena sobre pesos cuantizados a INT4 en los expertos enrutados, manteniendo el resto en BF16. Se trata de un ajuste supervisado (SFT) en tres etapas encadenadas, con un total de unas 2.553 iteraciones de entrenamiento y datos generados integramente por un modelo profesor (Gemma 4 31B).

La relevancia de este adaptador radica en su enfoque metodologico: el autor documenta con detalle el proceso de destilacion, las metricas de evaluacion sobre un conjunto de validacion de 299 ejemplos y los modos de fallo detectados, incluyendo la sensibilidad a la cuantizacion. Es un ejemplo de ficha de modelo con trazabilidad completa del entrenamiento, algo poco habitual en adaptadores de la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atencion lineal; arquitectura llama.cpp `qwen4exp` |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Adaptador en safetensors (BF16); pesos del modelo base cuantizados a INT4 (group=128 simetrico) durante el entrenamiento; GGUF F16 disponible; Q4_K_M y Q8_0 desaconsejados |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA); GGUF F16 en repositorio separado |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 35B parametros totales y 3B activos, equipado con atencion lineal (proyecciones `in_proj_qkv`, `in_proj_z`, `out_proj`) y una tabla n-gram. El adaptador LoRA se aplica sobre las proyecciones de atencion (q/k/v/o_proj y las de atencion lineal) y sobre el experto compartido (gate/up/down_proj del `shared_expert`), manteniendo congelados los expertos enrutados, el enrutador y la tabla n-gram. La configuracion LoRA es rango 16, alpha 32 y dropout 0.

El entrenamiento se realizo en tres etapas de SFT encadenadas. La primera etapa (29.994 ejemplos de japones basico: conversacion, keigo, redaccion, lectura, resumen y traduccion) se entreno con tasa de aprendizaje 2e-5, 1.855 pasos, batch efectivo 16 y longitud maxima 1.024. La segunda etapa (5.427 ejemplos de razonamiento y llamadas a herramientas, con razonamiento retroactivo estilo STaR) uso tasa 1e-5 y 339 pasos. La tercera etapa (5.752 ejemplos de correccion de defectos, regenerados con la misma configuracion de inferencia que en evaluacion) uso tasa 1e-5 y 359 pasos. Todos los datos fueron generados por Gemma 4 31B como profesor, sin usar datasets publicos, y pasaron controles automaticos y auditorias manuales por muestreo.

## Capacidades

- Generacion de texto en japones e ingles con calidad mejorada respecto al modelo base.
- Conversacion multiturno con mantenimiento de contexto.
- Uso de registro formal japones (keigo) y redaccion de correos y documentos.
- Razonamiento con proceso de pensamiento en japones (etiquetas think), con capacidad de razonar en japones incluso ante contexto en ingles.
- Llamada a herramientas (tool calling) con precision mejorada (9/10 en la comprobacion interna).
- Resumen, lectura comprensiva y traduccion.
- Capacidad de razonamiento matematico y logico basica (28/30 en la prueba interna de capacidad, tanto con pensamiento activo como desactivado).
- Capacidades multilingues limitadas a japones e ingles.

## Casos de uso

- Atencion al cliente en japones: el modelo gestiona conversaciones multiturno con registro formal y mantiene la coherencia en respuestas largas, adecuado para soporte por chat en empresas japonesas.
- Generacion de correos electronicos formales: el adaptador corrige el error sistematico de confundir el envio de correo con la consulta de calendario, lo que lo hace fiable para tareas de redaccion y envio asistido.
- Asistentes con llamada a herramientas en japones: la mejora en tool calling (9/10) permite integrarlo en agentes que consultan APIs, bases de datos o servicios externos con instrucciones en japones.
- Traduccion y localizacion ja-en: util para pipelines de traduccion donde se requiere salida en japones natural sin contaminacion de caracteres simplificados.
- Resumen de documentos y actas: con capacidad de lectura comprensiva y sintesis en japones, aplicable a la generacion de resumenes de reuniones o informes.
- Razonamiento con traza en japones: para aplicaciones que necesitan auditar el proceso de razonamiento del modelo en japones (por ejemplo, sistemas de soporte a decisiones con explicabilidad).
- Procesamiento de contextos mixtos ja-en: aunque el modelo tiende a mantener el razonamiento en japones, es util en entornos donde conviven documentacion tecnica en ingles e instrucciones en japones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor proporciona evaluaciones internas sobre conjuntos propios:

| Metrica (holdout 299, sin pensamiento) | Base | Etapa 1 | Etapa 2 | Etapa 3 (final) |
|---|---|---|---|---|
| Caracteres simplificados (total) | 70 | 1 | 0 | 1 |
| Respuestas con simplificados | 12/299 | 1/299 | 0/299 | 1/299 |
| Respuestas con rechazo | 0 | 0 | 0 | 0 |
| Bucles de repeticion | 0 | 3 | 2 | 3 |
| Caracteres totales | 72.308 | 92.935 | 80.836 | 99.717 |

| Metrica (spot check 60, con pensamiento) | Etapa 1 | Etapa 2 | Etapa 3 (final) |
|---|---|---|---|
| Bloque de pensamiento abierto y cerrado | 58/60 | 58/60 | 59/60 |
| Llegada a respuesta (tareas de prosa) | 49/50 | 50/50 | 50/50 |
| Bucles o cortes | 4/60 | 3/60 | 1/60 |
| Pensamiento predominantemente en ingles | 49 | 49 | 4 (no japones) |
| Acierto en tareas de capacidad (con/sin pensamiento) | 30/30 y 28/30 | 30/30 y 28/30 | 28/30 y 28/30 |
| Llamada a herramienta valida | 8/10 | 8/10 | 9/10 |
| Mantenimiento del japones y valores clave | 9/10 | 10/10 | 10/10 |

## Requisitos de hardware

- El adaptador LoRA en si ocupa aproximadamente 0,1 GB (repositorio de 0,1 GB), pero requiere cargar el modelo base completo de 35B parametros.
- El modelo base en BF16 requiere aproximadamente 70 GB de VRAM; con cuantizacion INT4 (group=128) se reduce a unos 18-20 GB, aunque el autor advierte que la cuantizacion degrada el razonamiento en japones.
- El GGUF F16 ocupa aproximadamente 113 GB, por lo que requiere multiples GPU o una maquina con suficiente RAM y almacenamiento rapido.
- En una maquina con 16 GB de memoria, el autor recomienda usar un motor con streaming desde SSD para el GGUF F16.
- GPU recomendadas: A100 80GB, H100 80GB o configuraciones multi-GPU para BF16/F16; para INT4, una RTX 4090 (24 GB) podria ser suficiente, aunque con la advertencia de degradacion del razonamiento.
- Opciones de despliegue: llama.cpp (arquitectura `qwen4exp`) con llama-cli para el GGUF F16; vLLM o TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles.
- Recomendacion del autor: usar repetition penalty de 1,05 a 1,1 para mitigar los bucles de repeticion.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Saba (este adaptador) | 35B | 3B | no disponible | Apache-2.0 | Adaptador japones sobre base sin censura; evaluacion interna limitada |
| Qwen/Qwen4-35B-A3B (base) | 35B | 3B | no disponible | Apache-2.0 | Modelo original sin ajuste japones; sin las correcciones de Saba |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B | 3B | no disponible | Apache-2.0 | Base sin censura sobre la que se aplica el adaptador; sin mejoras en japones |
| Gemma 4 31B (profesor) | 31B | no aplica (denso) | no disponible | Apache-2.0 | Usado como profesor para generar los datos de entrenamiento; no es un adaptador |

No se dispone de datos de benchmarks estandar para comparar rendimiento entre estos modelos. La comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Bucles de repeticion residuales: 3 de 299 casos en el holdout generan repeticiones hasta el limite (por ejemplo, "towards" o "もし" repetidos). Se mitiga con repetition penalty, pero no se elimina por completo.
- Persiste un caracter simplificado aislado ("过") en una respuesta conversacional.
- El razonamiento puede volver al ingles en contextos con muchas definiciones de herramientas o logs en ingles.
- Baja tolerancia a la cuantizacion: Q4_K_M y Q8_0 invierten el razonamiento al ingles, aunque la exactitud de la respuesta se mantiene. Para razonamiento en japones es necesario el F16.
- La evaluacion se limita a 299 ejemplos de holdout y 60 de spot check; no hay benchmarks a gran escala ni evaluacion humana de fluidez.
- Hereda las caracteristicas del modelo base sin censura, incluida la ausencia de filtros de seguridad; la exactitud y seguridad de las salidas no estan garantizadas.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base sin censura puede generar contenido inapropiado; el despliegue en produccion requiere moderacion adicional.
- Idiomas limitados a japones e ingles; no se garantiza calidad en otros idiomas.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/sbdn1234/Qwen4-35B-A3B-JA-Saba-Adapter
- Repositorio GGUF del mismo autor: https://huggingface.co/sbdn1234/Qwen4-35B-A3B-JA-Saba-GGUF
- Modelo base sin censura: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo profesor Gemma 4: https://huggingface.co/google/gemma-4-31B-it-qat-w4a16-ct
