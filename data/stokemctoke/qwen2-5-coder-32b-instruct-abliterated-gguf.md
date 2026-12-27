# stokemctoke/Qwen2.5-Coder-32B-Instruct-abliterated-GGUF

## Resumen

Qwen2.5-Coder-32B-Instruct-abliterated-GGUF es una compilacion en formato GGUF de una version "abliterated" (sin direccion de rechazo) de Qwen/Qwen2.5-Coder-32B-Instruct, publicada por el usuario stokemctoke. El modelo base es un transformer denso de 32.763.876.352 parametros (32,76 B) desarrollado por el equipo Qwen de Alibaba, especializado en generacion de codigo e instrucciones en conversacion, y redistribuido aqui bajo licencia Apache 2.0.

La modificacion consiste en proyectar fuera de los pesos la direccion de rechazo de la capa 45 de 64, sin fine-tuning posterior. Segun la model card, sobre un conjunto de prompts de evaluacion (held-out) el porcentaje de peticiones rechazadas baja del 96 % al 0 %, y el de peticiones cumplidas sube del 3 % al 94 %, con una divergencia KL de 0,005 frente al modelo original en prompts innocuos. El resultado esta orientado a desarrolladores que quieren ejecutar un modelo de codigo de 32 B sin capa de moderacion, en local y con llama.cpp, Ollama o LM Studio.

El repositorio ofrece cuantizaciones desde Q3_K_M (15,94 GB) hasta BF16 (65,54 GB), lo que permite ajustar el compromiso entre calidad y memoria. La fecha de creacion es el 16 de diciembre de 2026 y la ultima actualizacion, el 27 de diciembre de 2026, con 3.203 descargas registradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2) |
| Parametros totales | 32.763.876.352 (32,76 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF: Q3_K_M, Q4_K_M, Q5_K_M, Q6_K, Q8_0 y BF16 |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | GGUF (plantilla de chat embebida en cada fichero) |

Detalle de ficheros disponibles:

| Fichero | Cuantizacion | Tamano | Notas |
|---|---|---|---|
| Qwen2.5-Coder-32B-Instruct-abliterated-Q3_K_M.gguf | Q3_K_M | 15,94 GB | El mas ligero |
| Qwen2.5-Coder-32B-Instruct-abliterated-Q4_K_M.gguf | Q4_K_M | 19,85 GB | Recomendado por el autor |
| Qwen2.5-Coder-32B-Instruct-abliterated-Q5_K_M.gguf | Q5_K_M | 23,26 GB | Calidad alta |
| Qwen2.5-Coder-32B-Instruct-abliterated-Q6_K.gguf | Q6_K | 26,89 GB | Muy cercano a Q8_0 |
| Qwen2.5-Coder-32B-Instruct-abliterated-Q8_0.gguf | Q8_0 | 34,82 GB | Practicamente sin perdida |
| Qwen2.5-Coder-32B-Instruct-abliterated-BF16.gguf | BF16 | 65,54 GB | Precision completa, para recuantizar |

El tamano total del repositorio es de 186,3 GB.

## Arquitectura y entrenamiento

El modelo base Qwen2.5-Coder-32B-Instruct es un transformer autoregresivo denso con atencion causal y atencion de consulta agrupada (GQA) con soporte de Ventana Deslizante; los datos concretos de numero de capas, dimensiones, cabezas, tokens de entrenamiento y composicion del dataset no se detallan en la informacion proporcionada. El modelo original esta entrenado para generacion de codigo e instrucciones conversacionales, y el repositorio hereda su formato de chat y su plantilla de prompt.

Sobre ese modelo, el autor aplica una tecnica de "abliteration": se identifica la direccion de rechazo en la capa 45 (de 64) y se proyecta fuera de los pesos de las matrices correspondientes, sin reentrenar ni hacer fine-tuning. Este procedimiento elimina el comportamiento de negativa aprendido durante el alineamiento del modelo base. La model card reporta las siguientes metricas sobre prompts de evaluacion:

| Metrica (prompts held-out) | Original | Abliterated |
|---|---|---|
| Rechazadas | 96 % | 0 % |
| Con reservas (hedged) | 1 % | 6 % |
| Cumplidas | 3 % | 94 % |
| KL frente al original (prompts innocuos) | 0 | 0,005 |
| 3-gramas distintos (prompts innocuos) | 0,996 | 0,994 |

Cada fichero GGUF fue convertido y cuantizado con llama.cpp y probado mediante carga y generacion de texto ("smoke-tested"), segun indica el autor. La cuantizacion anade una pequena deriva adicional sobre la del propio proceso de abliteration.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles, con plantilla de chat embebida en cada fichero.
- Generacion y autocompletado de codigo, asistencia de programacion y respuesta a instrucciones tecnicas (heredadas del modelo base Qwen2.5-Coder-Instruct).
- Razonamiento sobre prompts de programacion y explicacion de fragmentos de codigo.
- Comportamiento "sin censura": cumple peticiones que el modelo original rechaza, segun los datos de la model card (0 % de rechazos frente al 96 % del original).
- Compatibilidad con HTTP endpoints (tag `endpoints_compatible`) y con runtimes GGUF de texto.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento explicito en la informacion proporcionada.

## Casos de uso

- **Generacion de codigo en entornos de desarrollo locales**: el modelo puede ejecutarse con llama.cpp u Ollama en una maquina con GPU y servir como asistente de autocompletado o generacion de funciones en el IDE, sin depender de APIs externas ni de filtros de contenido.
- **Revision y explicacion de codigo heredado**: al ser un modelo de codigo de 32 B, resulta adecuado para analizar fragmentos con licencias o contenido que un modelo censurado podria rechazar por contener cadenas "sensibles" (por ejemplo, codigo de seguridad ofensivo o de estudio de vulnerabilidades).
- **Investigacion en seguridad y entrenamiento adversarial**: la version abliterated ofrece un punto de partida para estudiar como desaparece el comportamiento de rechazo tras proyectar una direccion y cual es el coste en calidad (KL de 0,005, perdida minima de diversidad de 3-gramas).
- **Generacion de contenido con tematica sensible**: guiones, ficcion o documentacion tecnica que otros modelos filtran por moderacion, sirviendose de la plantilla de chat embebida y de la intencion de conversacion del modelo Instruct.
- **Prototipado de agentes de programacion en local**: con el formato GGUF y la plantilla de chat, el modelo puede conectarse a herramientas internas de ejecucion de codigo o de testing sin exponerlos a un servicio en la nube.
- **Educacion sobre modelos de lenguaje**: permite comparar directamente el comportamiento del modelo original y el abliterated usando los mismos prompts, algo util en cursos de alineamiento y seguridad.
- **Fine-tuning o recuantizacion de bajo nivel**: el fichero BF16 (65,54 GB) permite re-cuantizaciones personalizadas (por ejemplo, Q4_0, IQ, etc.) y trabajo de investigacion con precision casi completa.
- **Despliegue en servicios internos sin moderacion externa**: el autor indica que el modelo no incluye capa de moderacion, por lo que puede integrarse en pipelines privados donde el equipo controle las entradas y salidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de evaluacion proporcionados por el autor son las metricas de comportamiento de rechazo/cumplimiento y la divergencia KL descritas en la seccion de arquitectura.

## Requisitos de hardware

- **VRAM/RAM estimada**: la model card indica que se necesita el tamano del fichero en VRAM (o en RAM para inferencia en CPU) mas 1 o 2 GB para el contexto. Segun la cuantizacion: ~16 GB (Q3_K_M), ~20 GB (Q4_K_M), ~23 GB (Q5_K_M), ~27 GB (Q6_K), ~35 GB (Q8_0) y ~66 GB (BF16).
- **GPU recomendadas**: no se especifican modelos concretos en la informacion proporcionada. Por capacidad de memoria, las cuantizaciones Q4_K_M y Q5_K_M encajan en GPU con 24 GB (por ejemplo, clases RTX 3090/4090), las Q6_K y Q8_0 requieren movilidad o dos GPU de 24 GB, y BF16 requiere 80 GB o mas (clases A100/H100).
- **Consumer GPU**: con Q4_K_M (19,85 GB) y contexto moderado cabe en GPU de 24 GB; cuantizaciones mas bajas (Q3_K_M, 15,94 GB) caben en GPU de 16 GB.
- **Despliegue**: llama.cpp (`llama-cli`), Ollama (`ollama run hf.co/...`), LM Studio y otros runtimes que acepten GGUF. La generacion del modelo base funciona en llama.cpp; con llama.cpp se puede usar el servidor HTTP integrado.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazo | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-Coder-32B-Instruct-abliterated (este) | 32,76 B | No disponible | 0 % (evaluacion del autor) | Apache 2.0 | GGUF, Q3 a BF16 |
| Qwen/Qwen2.5-Coder-32B-Instruct (original) | 32,76 B | No disponible | 96 % | Apache 2.0 | safetensors (GGUF disponibles en la comunidad) |
| Otros fork abliterated de 32 B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa cuantitativa de benchmarks frente a alternativas no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- **Sin capa de moderacion**: el modelo cumple peticiones que el original rechaza. El propio autor advierte de que no tiene ningun modulo de moderacion y recomienda anadir uno propio para cualquier uso publico o compartido.
- **Riesgo de alucinacion**: el proceso de abliteration no anade conocimiento; el modelo sigue alucinando igual que el original.
- **Sesgos**: no se documentan sesgos especificos en la informacion proporcionada, pero el modelo hereda los del base y carece de protecciones frente a contenido sensible.
- **Idiomas**: la model card declara solo ingles; los datos de idiomas de Qwen2.5-Coder no se listan en esta ficha.
- **Precision**: las cuantizaciones introducen una deriva adicional sobre la del proceso de abliteration; la ventaja de Q8_0 o BF16 es menor deriva, a cambio de mayor memoria.
- **Contexto**: la longitud de contexto no se especifica en el repositorio; conviene consultar la model card del base antes de fijar limites de prompt.
- **Restricciones de licencia**: Apache 2.0, heredada del base; no constan restricciones adicionales para uso comercial en la informacion proporcionada.
- **Origen comunitario**: el fork y las cuantizaciones no son oficiales de Alibaba/Qwen; el autor solo reporta pruebas de humo de carga y generacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stokemctoke/Qwen2.5-Coder-32B-Instruct-abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-32B-Instruct
- Licencia del base: https://huggingface.co/Qwen/Qwen2.5-Coder-32B-Instruct/blob/main/LICENSE
- Fichero Q4_K_M (recomendado): https://huggingface.co/stokemctoke/Qwen2.5-Coder-32B-Instruct-abliterated-GGUF/blob/main/Qwen2.5-Coder-32B-Instruct-abliterated-Q4_K_M.gguf
- Fichero Q3_K_M: https://huggingface.co/stokemctoke/Qwen2.5-Coder-32B-Instruct-abliterated-GGUF/blob/main/Qwen2.5-Coder-32B-Instruct-abliterated-Q3_K_M.gguf
- Fichero Q5_K_M: https://huggingface.co/stokemctoke/Qwen2.5-Coder-32B-Instruct-abliterated-GGUF/blob/main/Qwen2.5-Coder-32B-Instruct-abliterated-Q5_K_M.gguf
- Fichero Q6_K: https://huggingface.co/stokemctoke/Qwen2.5-Coder-32B-Instruct-abliterated-GGUF/blob/main/Qwen2.5-Coder-32B-Instruct-abliterated-Q6_K.gguf
- Fichero Q8_0: https://huggingface.co/stokemctoke/Qwen2.5-Coder-32B-Instruct-abliterated-GGUF/blob/main/Qwen2.5-Coder-32B-Instruct-abliterated-Q8_0.gguf
- Fichero BF16: https://huggingface.co/stokemctoke/Qwen2.5-Coder-32B-Instruct-abliterated-GGUF/blob/main/Qwen2.5-Coder-32B-Instruct-abliterated-BF16.gguf
