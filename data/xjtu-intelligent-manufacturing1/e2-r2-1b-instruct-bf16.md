# XJTU-Intelligent-Manufacturing1/E2-R2-1B-Instruct-BF16

## Resumen

E2 R2 1B Instruct BF16 es un modelo de lenguaje derivado de Qwen3.5-0.8B mediante edicion directa de pesos (weight editing). Lo publica la organizacion XJTU-Intelligent-Manufacturing1 y se presenta bajo la marca "中央大语言模型总公司". El checkpoint completo en BF16 almacena 996.368.928 parametros, de los cuales la inferencia de texto carga 873.946.912 (frente a los 752.393.024 del Qwen3.5-0.8B original). No es un modelo entrenado desde cero: parte del checkpoint expandido E2 y de un adaptador de bajo rango (E2 General) previamente entrenado, y genera los pesos finales con un script de edicion directa de pesos que no requiere pasos de entrenamiento adicionales.

Su relevancia es acotada y muy especifica. El autor reporta mejoras en tareas de localizacion de registros en chino, salida JSON estricta, lectura de enunciados de programacion y generacion de funciones, pero tambien un rendimiento inferior al original en pruebas de matematicas y logica. La ficha refleja los datos publicados por el autor en su model card, sin verificacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5), con modificacion de pesos en capas 18-27 |
| Parametros totales | 996.368.928 (checkpoint BF16 completo) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (unico formato publicado); no se documentan cuantizaciones GGUF, INT8 ni INT4 |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Parametros en inferencia de texto | 873.946.912 |
| Modelo base | Qwen/Qwen3.5-0.8B |
| Tamano del repositorio | 2,0 GB |
| Pipeline | text-generation (etiquetado tambien como image-text-to-text) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Qwen3.5-0.8B. La intervencion del autor consiste en editar directamente los pesos de las capas 18 a 27: en las redes feed-forward se conserva el 25 % del incremento de la proyeccion descendente y el 50 % del incremento de las proyecciones de puerta y ascendente. Respecto al checkpoint E2 de partida, cambian 105.535.624 valores BF16 almacenados en 30 matrices, mientras que los 511 tensores restantes permanecen identicos byte a byte. El paso de edicion no implica entrenamiento adicional; el adaptador E2 General que alimenta la edicion si fue entrenado previamente.

El autor declara que el checkpoint publicado coincide byte a byte (SHA-256) con el archivo R2 evaluado. No se publican datos sobre volumen de tokens de entrenamiento, composicion del dataset, tecnicas de alineamiento (RLHF, DPO) ni innovaciones como decodificacion especulativa o atencion lineal. La model card menciona etiquetas think para el modo de razonamiento, que en las pruebas se desactiva explicitamente.

## Capacidades

- Generacion de texto conversacional en chino e ingles.
- Salida JSON estricta: el autor reporta 10/12 en su prueba de JSON estricto frente a 3/12 del modelo base.
- Localizacion y extraccion de registros en chino: 51/64 frente a 45/64 del modelo base.
- Lectura de enunciados de programacion y prediccion de salida de codigo Python: 3/24 frente a 1/24 del base.
- Generacion de funciones Python que pasan casos de prueba: 4/8 frente a 3/8 del base.
- Respuestas cortas sujetas a formato (numericos, codigos de canal, etc.).
- Razonamiento matematico y logico: presente pero con rendimiento bajo (6/16 en matematicas y 1/12 en logica en la prueba de 96 items).
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades de vision: el pipeline se etiqueta como image-text-to-text, pero el autor indica que la evaluacion publica solo cubre texto y que las funciones visuales no estan verificadas.
- Modo de razonamiento (etiquetas think): mencionado en la model card; en las pruebas se ejecuta con el modo desactivado.
- Identidad: la plantilla de chat puede devolver metadatos de publicacion para preguntas de identidad registradas; se desactiva con `--raw` o `use_release_identity=False`.

## Casos de uso

- Extraccion de registros en chino: el modelo puede convertir notificaciones, partes de incidencia o registros de dispositivos en campos estructurados, aprovechando la mejora reportada en localizacion de registros (51/64 frente a 45/64 del base).
- Generacion de JSON estricto para APIs: adecuado para pipelines donde la salida debe ser parseable sin postprocesado, dado el 10/12 en la prueba de JSON estricto, aunque conviene validar el esquema en produccion.
- Clasificacion y enrutado de tickets con respuesta corta codificada: por ejemplo, devolver un unico codigo de canal aplicable en lugar de varios, un comportamiento que el autor documenta como mejora concreta.
- Asistente de soporte para lectura de enunciados de programacion: puede predecir la salida de fragmentos de codigo Python en entornos educativos o de revision, con 3/24 en la prueba del autor.
- Generacion asistida de funciones Python sencillas: util como borrador en herramientas de autocompletado o generacion de tests, con 4/8 en la prueba de generacion de funciones.
- Experimentos de investigacion sobre edicion de pesos: el modelo sirve como caso reproducible de edicion directa de pesos sobre un modelo base pequeno, con script, cambios documentados y sumas de verificacion publicados.
- Prototipado en local con recursos limitados: al tener menos de mil millones de parametros en BF16, cabe en GPU de consumo para pruebas de concepto de salida estructurada.

## Benchmarks y rendimiento

Los datos provienen exclusivamente de la model card del autor. Las pruebas se ejecutaron en NVIDIA A800 con BF16, zero-shot, decodificacion greedy, modo de razonamiento desactivado y un maximo de 1.024 tokens nuevos. Cada modelo genero 112 respuestas sobre 100 items originales, sin truncamientos.

Prueba de localizacion de registros en chino (64 items):

| Proyecto | Qwen3.5-0.8B | E2 General | E2 R2 |
|---|---:|---:|---:|
| Notificacion de correccion | 15/16 | 15/16 | 16/16 |
| Estado de dispositivo | 9/16 | 10/16 | 10/16 |
| Discriminacion de version | 16/16 | 16/16 | 16/16 |
| Condicion y canal de reserva | 5/16 | 5/16 | 9/16 |
| Total 64 items | 45/64 | 46/64 | 51/64 |

Prueba de diagnostico de 36 items:

| Proyecto | Qwen3.5-0.8B | E2 General | E2 R2 |
|---|---:|---:|---:|
| Lectura en chino (ambos ordenes) | 10/12 | 10/12 | 10/12 |
| Respuesta numerica corta | 1/12 | 0/12 | 1/12 |
| Prediccion de salida Python | 2/12 | 2/12 | 2/12 |
| Total 36 items | 13/36 | 12/36 | 13/36 |

Prueba de 96 items por categoria:

| Categoria | Qwen3.5-0.8B | E2 General | E2 R2 |
|---|---:|---:|---:|
| Instrucciones generales | 8/24 | 9/24 | 8/24 |
| JSON estricto | 3/12 | 9/12 | 10/12 |
| Lectura de enunciados de programacion | 1/24 | 0/24 | 3/24 |
| Generacion de funciones Python | 3/8 | 3/8 | 4/8 |
| Matematicas | 9/16 | 3/16 | 6/16 |
| Logica | 2/12 | 1/12 | 1/12 |
| Total 96 items | 26/96 | 25/96 | 32/96 |
| Truncados por limite de longitud | 33 | 14 | 29 |

Significacion estadistica reportada: en la prueba de 64 items, R2 frente a Qwen3.5-0.8B da 6 aciertos exclusivos y 0 fallos exclusivos (p = 0,03125, prueba exacta bilateral); frente a E2 General, 5 aciertos exclusivos y 0 fallos (p = 0,0625). En la prueba de 96 items, R2 frente al base da 11 aciertos y 5 fallos (p = 0,21). El autor advierte que las pruebas no aplican correccion por comparaciones multiples y que items con la misma plantilla pueden estar correlacionados. En una prueba adicional de 63 items, las puntuaciones fueron 26, 14 y 23 en el orden de la tabla, y en un re-test de 20 respuestas cortas los tres modelos obtuvieron 9/20. En 24 items JSON adicionales, los resultados fueron 11, 16 y 16.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 2 GB para los pesos (996,4 M de parametros a 2 bytes) mas overhead de activaciones y KV cache; con contexto corto cabe holgadamente en 4 GB.
- GPU recomendadas: cualquier GPU con 4-8 GB de VRAM para inferencia en BF16; el autor uso A800 para la evaluacion.
- GPU de consumo: si cabe en RTX 3060, RTX 4060, RTX 4070 y superiores; no se documentan pruebas en estas tarjetas.
- Opciones de despliegue: transformers (libreria declarada). No se han verificado vLLM, llama.cpp, Ollama ni TGI; tampoco se publican cuantizaciones GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento en la prueba del autor (64 items) |
|---|---|---|---|---|
| E2 R2 1B Instruct BF16 | 996.368.928 (873.946.912 en inferencia de texto) | No disponible | Apache 2.0 | 51/64 |
| Qwen3.5-0.8B (base) | 752.393.024 | No disponible | Apache 2.0 (heredada) | 45/64 |
| E2 General | No disponible | No disponible | Apache 2.0 | 46/64 |

En la prueba de 96 items, las puntuaciones fueron 32/96 para E2 R2, 26/96 para Qwen3.5-0.8B y 25/96 para E2 General. No se dispone de comparaciones con otros modelos de la misma categoria (por ejemplo, otros modelos de menos de mil millones de parametros) en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento bajo en matematicas (6/16) y logica (1/12) en la prueba de 96 items; el autor reconoce explicitamente estas carencias.
- En la prueba de 63 items el modelo queda por debajo del base (23 frente a 26), lo que indica que las mejoras no son uniformes entre tareas.
- 29 de 96 respuestas alcanzaron el limite de longitud, lo que puede degradar la calidad en tareas de generacion larga.
- Evaluacion publica limitada a texto; las capacidades visuales y el comportamiento en contexto largo no estan verificadas.
- No se han validado frameworks de despliegue distintos de transformers ni cuantizaciones.
- La plantilla de chat puede devolver metadatos de identidad de publicacion para preguntas registradas; conviene desactivarla en produccion si se requiere el comportamiento nativo del modelo base.
- El modelo base reporta su propia identidad y un recuento de parametros distinto al del checkpoint; el autor documenta este comportamiento.
- Riesgo de alucinacion inherente a modelos de este tamano; el autor recomienda validar campos generados, calculos y codigo antes de usarlos.
- Sesgos conocidos: no documentados.
- Restricciones de licencia: Apache 2.0 permite uso comercial; debe conservarse la atribucion indicada en el archivo NOTICE.
- El proceso de edicion de pesos esta documentado de forma parcial (porcentajes de incremento por capa), sin publicacion del script completo en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/XJTU-Intelligent-Manufacturing1/E2-R2-1B-Instruct-BF16
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Guia de uso (referenciada en la model card): USER_GUIDE_ZH_EN.md
- Evaluacion y puntuadores (referenciada en la model card): evaluation/README.md
- Cambios de pesos (referenciada en la model card): MODIFICATIONS.md
- Sumas de verificacion (referenciada en la model card): SHA256SUMS.txt
- Revision de identidad (referenciada en la model card): evaluation/identity.md
- Licencia: LICENSE (Apache 2.0) y NOTICE en el repositorio
