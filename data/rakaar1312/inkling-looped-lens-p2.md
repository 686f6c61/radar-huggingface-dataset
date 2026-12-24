# rakaar1312/inkling-looped-lens-p2

## Resumen

`rakaar1312/inkling-looped-lens-p2` es un repositorio de artefactos de interpretabilidad publicado en Hugging Face por el usuario rakaar1312 (copyright atribuido a "raghavendra"), correspondiente a la segunda entrada de su participacion en el NDIF Looped Lens Challenge. No es un modelo de lenguaje en si, sino un conjunto de tensores congelados ("readout maps") que permiten leer activaciones intermedias de un modelo base llamado Inkling 2 Mini en cinco puntos concretos del calculo (visitas 34, 43, 44, 45 y 46) y proyectarlas al espacio de vocabulario mediante la normalizacion de salida y la cabeza de vocabulario del propio modelo.

El problema que resuelve es el de extraer predicciones de vocabulario a partir de estados intermedios de un transformer con computo iterado (looped), algo que en modelos con esta arquitectura no es directo porque las activaciones de visitas intermedias no pasan por la cabeza final. La relevancia es acotada: se trata de un envio experimental de un reto de investigacion sobre interpretabilidad mecanistica, con 0 descargas y 0 likes en el momento de la consulta, y sin pesos del modelo base ni prompts incluidos.

El repositorio ocupa aproximadamente 0,1 GB y contiene dos ficheros safetensors: `readers-ffa12efefb25e580.safetensors` (entrada original) y `readers-4045e209e16d8d18.safetensors` (extension). Se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mapas de lectura (readout maps) sobre activaciones de un modelo base no incluido; no es un modelo generativo |
| Parametros totales | No disponible (el repo contiene tensores congelados de proyeccion, no pesos de un LLM) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del runner y del modelo base Inkling 2 Mini, no incluido) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`readers-ffa12efefb25e580.safetensors` y `readers-4045e209e16d8d18.safetensors`) |

## Arquitectura y entrenamiento

Los artefactos son mapas de lectura que transforman una activacion tomada en una visita concreta del modelo base y la proyectan al espacio de vocabulario aplicando la normalizacion de salida y la cabeza de vocabulario propias de Inkling 2 Mini. Cada mapa lee una unica activacion de una unica visita, en la posicion que indique el runner de evaluacion. Las operaciones por visita son las siguientes: en la visita 34 se suman dos predicciones RMS-normalizadas de mapas afines con correcciones de bajo rango; en la 43 se aplica un mapa jacobiano denso; en la 44 un mapa afin con correccion de bajo rango entrenado al final de la pregunta; en la 45 se suma una prediccion residual escalada y se atenuan dos direcciones de formato; y en la 46 se atenuan dos direcciones de formato.

La segunda entrada anade el fichero `readers-4045e209e16d8d18.safetensors`, que debe usarse junto al fichero original sin modificar. En la visita 45 introduce un multiplicador fijo que ajusta cada puntuacion de vocabulario antes del ranking, calibrado con la desviacion tipica sobre 512 ejemplos de entrenamiento balanceados entre dos formatos y sin usar etiquetas de pregunta. El resto de visitas conserva los mismos pesos y operaciones. No se especifica el numero de tokens, la composicion del dataset ni si hubo entrenamiento con RLHF o DPO; el unico dato de entrenamiento mencionado es el conjunto de calibracion de 512 ejemplos. Tampoco se incluyen los pesos del modelo base ni los prompts de entrenamiento.

## Capacidades

- Proyeccion de activaciones intermedias al espacio de vocabulario en cinco visitas concretas (34, 43, 44, 45 y 46) del modelo base.
- Agrupacion de variantes ortograficas equivalentes de vocabulario tras pasar a minusculas y recortar espacios, mediante un vector entero; los valores negativos denotan tokens especiales.
- Devolucion de diez grafias distintas por consulta, segun se indica en la model card.
- Calibracion opcional de las puntuaciones de la visita 45 mediante un multiplicador fijo derivado de 512 ejemplos.
- No es un modelo generativo: no soporta generacion de texto, codigo, matematicas, vision, tool calling, agentes ni capacidades multilingues por si mismo.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Analisis de interpretabilidad mecanistica en modelos con computo iterado: usar los mapas para observar que conceptos o candidatos de respuesta aparecen en visitas intermedias antes de la salida final, comparando la evolucion entre las visitas 34, 43, 44, 45 y 46.
- Investigacion sobre "answer lens" o lectura temprana de respuestas: proyectar activaciones de la visita 44 (mapa afin con correccion de bajo rango entrenado al final de la pregunta) para estudiar si el modelo ya "sabe" la respuesta antes de terminar el calculo.
- Evaluacion comparativa de tecnicas de lectura: contrastar el mapa jacobiano denso de la visita 43 frente a los mapas afines con correcciones de bajo rango de las visitas 34 y 44 para determinar que familia de transformacion preserva mejor la informacion de vocabulario.
- Estudio de direcciones de formato: las atenuaciones de dos direcciones de formato en las visitas 45 y 46 permiten analizar como el modelo representa sesgos de formato (por ejemplo, plantillas de respuesta) y como eliminarlos del ranking.
- Calibracion de rankings de vocabulario: emplear el multiplicador fijo de la segunda entrada para reducir el sesgo de escala de las puntuaciones en la visita 45, con un conjunto de calibracion balanceado entre dos formatos y sin etiquetas.
- Reproduccion de envios en el NDIF Looped Lens Challenge: ejecutar el codigo de envio correspondiente junto con los dos ficheros safetensors para verificar los resultados declarados por el autor (hashes SHA-256 incluidos en la model card).
- Auditoria de fiabilidad de lectores experimentales: dado que el autor advierte que los lectores pueden no distinguir conceptos intermedios de respuestas probables, usar los mapas para cuantificar falsos positivos en la deteccion temprana de respuestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de exactitud, ranking ni comparaciones numericas con otros envios del reto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma precisa; el repositorio ocupa aproximadamente 0,1 GB, por lo que los tensores de lectura caben holgadamente en cualquier GPU consumer. La memoria real dependera del modelo base Inkling 2 Mini, cuyos pesos no se incluyen y cuyo tamano no se especifica.
- GPU recomendadas: no disponibles; al tratarse de tensores pequenos, cualquier GPU con suficiente memoria para el modelo base es valida. No se indica si el modelo base requiere A100, H100 o similar.
- Cabe en GPU consumer: si, los ficheros safetensors del repositorio (0,1 GB) caben en cualquier GPU consumer; la viabilidad completa depende del modelo base.
- Opciones de despliegue: no se especifican servidores de inferencia (vLLM, llama.cpp, Ollama, TGI). La model card indica que debe usarse con el codigo de envio correspondiente del reto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada otros repositorios comparables de mapas de lectura para el NDIF Looped Lens Challenge ni artefactos equivalentes con los que contrastar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Los lectores son experimentales y, segun el propio autor, pueden no distinguir conceptos intermedios de respuestas probables; no deben interpretarse como predicciones fiables del modelo.
- No se incluyen los pesos del modelo base Inkling 2 Mini ni los prompts; sin el runner y el modelo base, los tensores no son utilizables por si solos.
- Cada mapa lee una unica activacion de una unica visita en la posicion que fije el runner; no hay lectura multi-posicion ni agregacion entre visitas.
- La calibracion de la visita 45 se basa en 512 ejemplos balanceados entre dos formatos y sin etiquetas; su generalizacion a otros formatos o dominios no esta documentada.
- No hay informacion sobre sesgos, idiomas soportados, riesgo de alucinacion ni comportamiento fuera del reto, porque el artefacto no es un modelo generativo.
- La licencia MIT permite uso comercial, modificacion y redistribucion con aviso de copyright; no obstante, el uso practico esta condicionado por la disponibilidad del modelo base y del codigo de envio.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y no consta pipeline asociado; no hay evidencia publica de validacion independiente.
- Los hashes SHA-256 declarados (`ffa12efefb25e580...` para la entrada original y `4045e209e16d8d18...` para la extension) deben verificarse antes de usar los ficheros en produccion o en resultados reproducibles.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/rakaar1312/inkling-looped-lens-p2
- NDIF Looped Lens Challenge: https://ndif.us/looped-lens-challenge/
- Fichero de la primera entrada: `readers-ffa12efefb25e580.safetensors` (SHA-256 `ffa12efefb25e580c1d1cdc38f4d426492264e3249c8d97c648c0c67c1c44ab9`)
- Fichero de la segunda entrada: `readers-4045e209e16d8d18.safetensors` (SHA-256 `4045e209e16d8d1850aefecbe6cbf46099d71282b9dca64d0f9fd4659f038b6a`)
- No se han encontrado en la informacion disponible papers, blogs, repositorios de codigo ni demos adicionales.
