# senaro/atlasv28-qwen4-35b-a3b-GGUF

## Resumen

Atlas v28 — Qwen4-35B-A3B GGUF es una cuantizacion en formato GGUF del checkpoint base `senaro/atlasv28-qwen4-35b-a3b`, publicado por el usuario senaro en Hugging Face. Se trata de un modelo de generacion de texto etiquetado por el autor como "research checkpoint", es decir, un punto de control experimental sin garantias de estabilidad ni de calidad de produccion. El nombre sugiere una arquitectura Qwen4 con 35B de parametros totales y 3B activos (esquema MoE), aunque los pesos reales en safetensors del modelo base suman 55.518.065.792 parametros, una discrepancia que conviene tener en cuenta.

El repositorio incluye unicamente dos ficheros cuantizados: Q8_0 (59 GB) y Q4_K_M (36 GB). No se publican datos sobre composicion del dataset, proceso de entrenamiento, licencia, idiomas soportados ni resultados de benchmarks. La relevancia de esta ficha es, por tanto, acotada: sirve para evaluar si merece la pena descargar y probar el checkpoint, y para documentar sus carencias de informacion antes de integrarlo en cualquier flujo.

La model card es extremadamente escueta y se limita a listar los ficheros y a indicar que requiere una build reciente de llama.cpp con soporte para Qwen4 y que la plantilla de chat esta integrada (flag `--jinja`). No hay informacion sobre el autor, el paper asociado ni el proceso de alineamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el nombre sugiere Qwen4 con esquema MoE, sin confirmar) |
| Parametros totales | 55.518.065.792 (segun safetensors del modelo base); el nombre indica 35B-A3B |
| Parametros activos | 3B (segun el nombre del modelo, no confirmado en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (59 GB) y Q4_K_M (36 GB) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (el base en safetensors) |

## Arquitectura y entrenamiento

No se dispone de informacion verificada sobre la arquitectura interna. El identificador "Qwen4-35B-A3B" apunta a un transformer con mezcla de expertos (MoE) de 35B parametros totales y 3B activos por token, pero la model card no lo confirma ni detalla numero de expertos, dimension del hidden state, atencion (completa, lineal o hibrida) ni tipo de normalizacion. Los pesos del modelo base en safetensors suman 55.518.065.792 parametros, lo que no cuadra con los 35B del nombre; podria tratarse de un modelo distinto al que sugiere la etiqueta o de un conteo que incluye embeddings y capas no activas.

Tampoco hay informacion sobre volumen de tokens de entrenamiento, composicion del dataset, uso de RLHF, DPO u otras tecnicas de alineamiento, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. El autor solo indica que el checkpoint es de investigacion y que la plantilla de chat esta integrada en el GGUF.

## Capacidades

- Generacion de texto conversacional: la etiqueta `conversational` y la plantilla de chat integrada indican soporte para dialogos multi-turno.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere que puede servirse a traves de infraestructura compatible con la API de Hugging Face.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Razonamiento multi-paso y agentes: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Evaluacion experimental de checkpoints: el modelo esta etiquetado como research checkpoint, por lo que su uso natural es la experimentacion controlada en laboratorio, comparando su salida con la del modelo base sin cuantizar.
- Pruebas de cuantizacion: los dos ficheros GGUF (Q8_0 y Q4_K_M) permiten medir la degradacion de calidad entre cuantizaciones sobre el mismo checkpoint, algo util para calibrar pipelines de despliegue.
- Despliegue local con llama.cpp: al requerir una build reciente con soporte Qwen4, sirve para validar esa integracion en entornos de desarrollo antes de adoptar el modelo en produccion.
- Prototipado de asistentes conversacionales: la plantilla de chat integrada y el flag `--jinja` facilitan montar un chatbot de prueba con `llama-server` sin escribir codigo adicional.
- Generacion de texto offline: con 36 GB en Q4_K_M puede ejecutarse en estaciones de trabajo con suficiente VRAM o RAM, util para tareas de redaccion o resumen en entornos sin conexion.
- Base para fine-tuning posterior: al ser un checkpoint abierto en GGUF, puede servir como punto de partida para experimentos de adaptacion, aunque la falta de licencia clara es un riesgo a valorar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: Q4_K_M requiere aproximadamente 36 GB de VRAM (o RAM si se usa offloading); Q8_0 requiere unos 59 GB.
- GPU recomendadas: A100 80 GB o H100 para Q8_0; A100 40 GB, L40S o RTX 6000 Ada para Q4_K_M.
- GPU de consumo: Q4_K_M no cabe en una RTX 4090 (24 GB) sin offloading parcial a RAM; Q8_0 tampoco. Ambas cuantizaciones necesitan offloading o hardware profesional.
- Opciones de despliegue: llama.cpp (build reciente con soporte Qwen4 y flag `--jinja`); Ollama y vLLM no estan confirmados para esta arquitectura.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Checkpoint de investigacion: el propio autor lo etiqueta como "research checkpoint", sin garantias de estabilidad, calidad ni soporte.
- Licencia no especificada: no se indica licencia, lo que impide determinar si el uso comercial esta permitido; conviene contactar con el autor antes de cualquier despliegue productivo.
- Idiomas no declarados: se desconoce que lenguas cubre el modelo y con que calidad.
- Discrepancia de parametros: el nombre indica 35B-A3B pero los safetensors del base suman 55.518.065.792 parametros; hay que verificar que el checkpoint es el esperado.
- Riesgo de alucinacion: sin datos de alineamiento ni evaluaciones, el riesgo es desconocido y potencialmente alto.
- Dependencia de build especifica: requiere una version reciente de llama.cpp con soporte Qwen4; versiones antiguas pueden fallar al cargar el modelo.
- Sin benchmarks ni evaluaciones de sesgo: no hay evidencia publica sobre sesgos, toxicidad o robustez.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la probabilidad de que otros usuarios hayan validado su comportamiento.

## Enlaces

- Repositorio GGUF: https://huggingface.co/senaro/atlasv28-qwen4-35b-a3b-GGUF
- Modelo base: https://huggingface.co/senaro/atlasv28-qwen4-35b-a3b
