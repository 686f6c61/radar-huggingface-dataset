# rao-studios/braid-commons-mamba3-444m

## Resumen

braid-commons-mamba3-444m es el "commons" de menor tamano de los dos que publica Rao Studios dentro de su arquitectura Braid. No es un modelo entrenado desde cero: empaqueta los pesos de state-spaces/mamba3-mimo-444m (444,2 M de parametros, 24 capas de anchura 1.024, sin atencion ni KV cache) en formato safetensors bajo el formato propio de Braid, con los valores BF16 originales ensanchados exactamente a F32. Rao Studios no entreno ni modifico estos pesos; su aportacion es el empaquetado, la fijacion de la activacion de A y la capa de sincronizacion que permite montar "Threads" encima.

El modelo resuelve un problema de procedencia: Braid concibe un modelo como un commons congelado (el tronco comun, bloques 12..<24 mas embedding y norma final) mas cualquier numero de Threads, cada uno con su propio corpus y sus propios bloques 0..<12 entrenados como delta. En cada token, una capa de sincronizacion pondera cada Thread por su mejora reciente sobre el commons y mezcla las distribuciones, de modo que la probabilidad de cada token queda repartida de forma exacta entre las hebras y la parte de cada Thread se cita a su propio texto. El log de sesion es el artefacto: cada peso, probabilidad y cuota se puede recalcular a partir de el.

Es relevante ahora porque ofrece una via practica de atribucion a nivel de token en un modelo de estado espacio (SSM) puro, sin atencion, y porque su tamano (444 M, repo de 1,8 GB) lo hace viable en Macs que no pueden con el commons de 1,5 B. Conviene subrayar que el repositorio contiene solo el commons: no es un modelo de chat, no esta ajustado a instrucciones y no responde preguntas sobre un corpus por si mismo; eso lo hacen los Threads.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba-3 MIMO (SSM puro, sin atencion); 24 capas de anchura 1.024, mixer de 32 cabezas de 64, estado 128, un grupo, rango 4, 32 angulos rotatorios, MLP con compuerta de 1.792, RMS-norm por capa |
| Parametros totales | 444.195.328 (444,2 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (contexto de entrenamiento de upstream) |
| Tipos de cuantizacion | no disponible (el repo distribuye pesos en F32; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | ingles (en) |
| Licencia | other, nombre apache-2.0-and-llama3.1 (archivo LICENSE en el repo) |
| Formato de pesos | safetensors, bajo los nombres `mamba_ssm` del checkpoint original |
| Vocabulario | 128.256 tokens, tokenizer de Llama 3.1; BOS 128000 |
| Desglose de parametros | Thread (bloques 0..<12): 156,4 M; commons (bloques 12..<24, embedding de 131,3 M y norma final): 287,8 M |
| Modelo base | state-spaces/mamba3-mimo-444m, revision cd41c812e6eb236f4f80939a1033fd4ad0adb6d1 |
| Libreria | braid |

## Arquitectura y entrenamiento

La arquitectura es un Mamba-3 MIMO de 24 capas y anchura 1.024. Cada capa combina un mixer Mamba-3 (32 cabezas de 64, estado de 128, un solo grupo, rango 4, 32 angulos rotatorios) con un MLP con compuerta de 1.792 dimensiones, ambos con RMS-norm. No hay atencion ni cache KV, lo que elimina el coste de memoria asociado a la ventana de contexto y hace que el estado sea constante durante la generacion. Los embeddings estan atados: la misma matriz lee los tokens a la entrada y los puntua a la salida. El vocabulario es el de Llama 3.1 (128.256 tokens) y los flujos abren con BOS 128000.

El entrenamiento es integramente el de upstream: 100.000 millones de tokens de FineWeb-Edu con contexto de 2.048. Rao Studios no entreno el commons. La unica decision tecnica propia documentada es la activacion de A: el checkpoint fija la variante de cola pesada (heavy-tail) en lugar de softplus, escrita en `config.json` como `braid_a_activation`. Upstream cambio ese parametro el 2026-06-01, antes del lanzamiento, y este checkpoint se publico junto al de 1,5 B el 2026-07-28. Una lectura en retencion sobre 4.755 tokens de 24 documentos dio 3,8746 nats por token con cola pesada frente a 3,9325 con softplus, con la variante de cola pesada mejor en 23 de los 24 documentos, aunque por menos que el margen de la propia lectura; la fijacion se registra como decision de Rao Studios tomada despues de esa lectura.

La innovacion de Braid no esta en los pesos sino en la composicion: un Thread se entrena como delta sobre un corpus concreto (bloques 0..<12 nuevos delante de la cola congelada del commons) y, en inferencia, una capa de sincronizacion pesa cada Thread por su mejora reciente sobre el commons y mezcla las distribuciones token a token. El commons se carga una sola vez y sirve a todos los Threads, que comparten instancias de modulo (embedding y norma final) sin copiarlas. El paquete se identifica con tres hashes SHA-256: NAME `31a82ec9...d912d6`, SEAM en el corte 12 `f6133119...ca67415` y VOCABULARY `3dbb6635...261e35d`.

## Capacidades

- Generacion de texto autoregresiva en ingles, como modelo base sin ajuste instructivo.
- Modelado de lenguaje puro: no responde preguntas ni sigue instrucciones por si mismo.
- Mezcla multi-hebra con atribucion: cada token reparte su probabilidad entre commons y Threads, y la parte de cada Thread se cita a su corpus.
- Trazabilidad completa: el log de sesion permite recalcular pesos, probabilidades y cuotas.
- Soporte de Threads especializados creados por terceros sobre corpus propios (`braid thread create`).
- Ventana de contexto de 2.048 tokens, suficiente para pasajes y documentos cortos, no para conversaciones largas.
- Sin soporte documentado de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Monolingue: solo ingles.

## Casos de uso

- Atribucion de fuentes a nivel de token: montar un Thread sobre un corpus propio (por ejemplo, documentacion interna) y usar el log de sesion para demostrar que parte de cada token generado procede de ese corpus y cual del commons. Es el caso central de Braid y el unico para el que el modelo esta explicitamente disenado.
- Asistentes sobre bases documentales cerradas: un Thread entrenado con los textos de una organizacion responde con citas verificables a esos textos, sin que el commons aporte contenido ajeno al corpus.
- Investigacion en SSM y atribucion: banco de pruebas de 444 M para estudiar mezcla de distribuciones, pesos por hebra y deriva del commons sin el coste de un modelo grande.
- Despliegue en equipos Apple Silicon: con 444 M de parametros y repo de 1,8 GB, es la opcion de Braid para Macs que no pueden ejecutar el commons de 1,5 B.
- Generacion de texto en dominios acotados: completado y redaccion asistida en ingles sobre un corpus tecnico o legal, con la ventaja de que cada fragmento queda atribuido.
- Auditoria de modelos compuestos: comparar el comportamiento del commons solo frente al mismo commons con Threads adjuntos y desadjuntos a mitad de respuesta, usando los registros de sesion como evidencia.
- Prototipado de pipelines de procedencia: validar el flujo `braid import` / `braid init` / `braid thread create` antes de invertir en el commons de 1,5 B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato numerico de evaluacion es la lectura en retencion de la activacion de A: 3,8746 nats por token con cola pesada frente a 3,9325 con softplus, sobre 4.755 tokens de 24 documentos.

## Requisitos de hardware

- VRAM estimada: los pesos se distribuyen en F32, unos 1,78 GB (444,2 M x 4 bytes); en BF16 serian unos 0,89 GB. El repo completo ocupa 1,8 GB.
- GPU recomendadas: cualquier GPU con 4 GB o mas de memoria para F32; una RTX 4090 o A100 sobran para este tamano. El caso de uso declarado son equipos Apple Silicon (Macs) que no pueden con el commons de 1,5 B.
- Cabe en GPU de consumo: si, con holgura, en cualquier tarjeta moderna de 8 GB o mas; en F32 tambien en tarjetas de 4 GB.
- Opciones de despliegue: la via soportada es la libreria `braid` (importacion con `braid import ... --cut 12 --check`). Sin Braid, la model card indica que no existe clase de transformers para Mamba-3 y que debe usarse el checkpoint de upstream con `mamba_ssm`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Al no haber atencion ni cache KV, el coste por token es constante, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Notas |
|---|---|---|---|---|---|
| braid-commons-mamba3-444m | 444,2 M | 2.048 | Mamba-3 MIMO (SSM) | apache-2.0-and-llama3.1 | Commons de Braid; requiere Threads para responder sobre corpus |
| rao-studios/braid-commons-mamba3-1.5b | no disponible en la informacion | no disponible | Mamba-3 (SSM) | no disponible | Mismo autor; el triple de tamano; los Threads no son intercambiables entre ambos |
| state-spaces/mamba3-mimo-444m | 444,2 M | 2.048 | Mamba-3 MIMO (SSM) | no disponible | Modelo base upstream; mismos pesos sin empaquetado Braid ni capa de procedencia |

## Limitaciones y advertencias

- No es un modelo de chat ni esta ajustado a instrucciones: no responde preguntas sobre un corpus por si solo; eso corresponde a los Threads.
- Solo ingles; no hay soporte multilingue documentado.
- Contexto de 2.048 tokens, insuficiente para conversaciones largas o documentos extensos.
- Riesgo de alucinacion: al ser un modelo base, genera continuaciones plausibles sin garantia de veracidad; la atribucion de Braid mitiga el problema en el plano de la procedencia, no en el del contenido.
- Sesgos: no se documentan evaluaciones de sesgo; el corpus de entrenamiento (FineWeb-Edu) condiciona el dominio y el registro.
- Licencia compuesta (`apache-2.0-and-llama3.1`) sujeta al archivo LICENSE y a los terminos de Llama 3.1 por el tokenizer; conviene revisarla antes de uso comercial.
- Los Threads estan ligados a su commons: uno entrenado para el modelo de 1,5 B no carga aqui, y viceversa.
- Sin soporte en transformers: la ejecucion fuera de Braid exige `mamba_ssm` y el checkpoint de upstream.
- No se documentan variantes cuantizadas ni integraciones con servidores de inferencia habituales.
- Cero descargas y cero likes en el momento de la ficha: ecosistema y validacion externa practicamente inexistentes.
- La eleccion de la activacion de A se tomo con una ventaja inferior al margen de la propia medicion, segun reconoce la model card.

## Enlaces

- Hugging Face: https://huggingface.co/rao-studios/braid-commons-mamba3-444m
- Modelo base: https://huggingface.co/state-spaces/mamba3-mimo-444m
- Commons de 1,5 B: https://huggingface.co/rao-studios/braid-commons-mamba3-1.5b
- Repositorio de Braid: https://github.com/rao-studios/Braid
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Paper referenciado (arXiv 2603.15569): https://arxiv.org/abs/2603.15569
- Paper referenciado (arXiv 2510.13999): https://arxiv.org/abs/2510.13999
