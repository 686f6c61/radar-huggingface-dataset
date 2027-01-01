# SLM-Records/AxiomicLabs__NCN-RW

## Resumen

NCN-RW es un modelo de lenguaje base de 9,72 millones de parametros desarrollado por AxiomicLabs (publicado en el Hub bajo la cuenta SLM-Records), entrenado desde cero sobre aproximadamente 10.000 millones de tokens. Pertenece a la familia Neuromodulatory Control Networks (NCN), una linea experimental que explora arquitecturas inspiradas en neurociencia: combina un tronco Transformer con memoria recurrente GRU y un controlador neuromodulador que ajusta dinamicamente como se procesa la representacion.

El modelo resuelve dos tareas concretas: generacion de texto (continuacion) y puntuacion de continuaciones, con una ventana de contexto de 512 tokens y un vocabulario byte-level BPE de 4.096 tokens. Su interes tecnico radica en la hibridacion: seis bloques Transformer compartidos que se aplican en dos pasadas (14 aplicaciones de bloque principales sumando preludio y coda), cinco expertos densos SwiGLU que votan propuestas sobre un espacio de representacion compartido y un controlador de 64 dimensiones que modula precision de atencion, ganancias pre y post-sinapticas, compuertas FFN y la tasa de refresco del espacio de trabajo.

Es relevante ahora por su caracter de prueba de concepto reproducible: 9,72M de parametros, licencia Apache 2.0 y pesos en safetensors lo hacen viable para investigacion sobre recurrencia, atencion compartida entre pasadas y control tipo neuromodulador sin requerir infraestructura de gran escala. No es un modelo para produccion generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida recurrente Transformer + GRU + controlador neuromodulador MLP (NCN); tronco causal con atencion agrupada, SwiGLU y cinco expertos densos |
| Parametros totales | 9.720.527 |
| Parametros activos | no disponible (los cinco expertos son densos, no se especifica dispersion de activacion) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PyTorch, custom_code) |

Datos adicionales de arquitectura: tamano oculto 256; vocabulario 4.096 tokens (byte-level BPE); atencion causal grouped-query con 8 cabezas de consulta y 2 de clave/valor, normalizacion QK y RoPE; red feed-forward principal SwiGLU de ancho 896; cinco adaptadores de caracteristicas SwiGLU de ancho 256; anchura del controlador 64; dropout 0; seis bloques nucleares aplicados en dos pasadas (14 aplicaciones de bloque principales) mas un preludio y una coda.

## Arquitectura y entrenamiento

El modelo fusiona tres componentes. El Transformer construye la representacion principal de 256 dimensiones: un preludio genera un ancla de estado, seis bloques nucleares forman el tronco compartido y una coda produce la representacion final, todo con atencion causal y FFN SwiGLU. Un GRU mantiene un estado tonico de 64 dimensiones a lo largo de los tokens, y un GRUCell separado actualiza el estado del controlador a lo largo de la profundidad computacional. Los caminos MLP combinan memoria tonica con cambios fasicos, decodifican controles neuromoduladores, predicen cambios internos de representacion y transforman el estado del controlador en senales de enrutamiento de expertos.

La recurrencia presenta tres formas: recurrencia de token en el GRU tonico, recurrencia de profundidad en el GRUCell de retroalimentacion y recurrencia semantica mediante el tronco repetido. Cada pasada dispone de sus propias ranuras de cache de atencion aunque comparta pesos. Antes de la segunda pasada, una compuerta de refresco aprendida por caracteristica mezcla el espacio de trabajo actual con el ancla del preludio, y una embedding de pasada aprendida distingue las rondas para el controlador. Los expertos funcionan como consenso ponderado: cinco propuestas densas se agregan y pasan por un refinador SwiGLU compartido, con una compuerta escalar que regula cuanto entra en el flujo residual.

Los controles acotados del controlador ajustan precision de atencion por cabeza (escalado de queries normalizadas), ganancia presinaptica por cabeza, ganancia postsinaptica por caracteristica, una senal de broadcast global de 256 dimensiones que actua sobre la entrada de compuerta SwiGLU via receptores por capa, ganancia de salida FFN, retencion del espacio de trabajo y magnitud de la actualizacion del espacio de trabajo. El modulo Compass anade tres pronosticos aprendidos a horizontes de 8, 32 y 64, usados como objetivos de entrenamiento con tokens futuros sin entrar en el camino de control durante la inferencia. El entrenamiento se hizo desde cero (sin checkpoint padre) sobre ~10.000 millones de tokens con mezcla de fineweb-edu, cosmopedia, dclm-baseline-1.0, finemath y TinyStories. No se indica si hubo RLHF o DPO; la model card describe un modelo base sin etapas de alineamiento.

## Capacidades

- Generacion de texto autoregresiva y completado de secuencias en ingles.
- Puntuacion de continuaciones (continuation scoring), tarea declarada explicitamente por el autor.
- Razonamiento de corto alcance dentro de una ventana de 512 tokens; sin modo de pensamiento explicito.
- Modelado matematico basico atribuible a la inclusion de finemath en el dataset, no documentado como capacidad evaluada.
- Procesamiento de codigo: no documentado, aunque el dataset incluye fuentes generales de web educativa.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles; no se declara soporte de otros idiomas.
- Capacidades especiales: recurrencia de profundidad con pesos compartidos entre pasadas, control neuromodulador aprendido y pronostico interno de representaciones (Compass). No hay vision ni audio.

## Casos de uso

- Puntuacion de continuaciones en investigacion: el modelo se presenta como base para text completion y continuation scoring, por lo que puede usarse para ranking de hipotesis o seleccion de candidatos en tareas de reescritura, siempre en ventanas de 512 tokens.
- Prototipado de arquitecturas hibridas: al compartir seis bloques entre dos pasadas, sirve para estudiar el efecto de peso compartido y refresco hacia un ancla sin coste de parametros adicionales; util en labs con una sola GPU.
- Experimentos de neuromodulacion: el controlador expone ganancias de atencion y FFN acotadas alrededor de puntos operativos aprendidos, lo que permite ablaciones controladas sobre precision de atencion y magnitud de actualizacion.
- Generacion de texto corto en dominios infantiles o muy simples: TinyStories forma parte del dataset de entrenamiento, por lo que puede generar micro-relatos y frases sencillas con un checkpoint de 9,7M, embebible en entornos sin GPU dedicada.
- Clasificacion por probabilidad de secuencia: su rol de continuation scoring lo hace adecuado para puntuar pares (prompt, respuesta) en tareas de filtrado de datos o evaluacion rapida de calidad textual.
- Investigacion sobre cache de atencion multi-pasada: al disponer de ranuras de cache distintas por pasada con pesos compartidos, es util para medir memoria y latencia de mecanismos recurrentes de profundidad.
- Base para fine-tuning de tareas muy acotadas: con 9,7M de parametros y licencia Apache 2.0, permite ajustes especificos (formato de respuesta, dominio reducido) en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K, perplexity u otras metricas, ni comparaciones con modelos de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion del autor. Con 9.720.527 parametros, un forward en precisión completa en float32 ocupa aproximadamente 39 MB de pesos y en float16/bfloat16 unos 19 MB, mas la cache de atencion de dos pasadas para 512 tokens y vocabulario de 4.096; las cifras exactas de VRAM no estan confirmadas.
- GPU recomendadas: no indicadas por el autor. Por tamano, cualquier GPU consumer con 4 GB o mas es suficiente en terminos de pesos; no hay datos de latencia medidos.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer actual y tambien en CPU, dado el orden de magnitud (menos de 40 MB de pesos sin cuantizar).
- Opciones de despliegue: el modelo requiere custom_code (codigo propio del repo) para cargarse con PyTorch/transformers; no se declara soporte de llama.cpp, vLLM, Ollama u TGI. al no certificarse kernels estandar, la ruta viable es transformers con trust_remote_code y el repo original.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NCN-RW (AxiomicLabs) | 9,72 M | 512 | Hibrida Transformer + GRU + neuromodulador, 5 expertos densos | Apache 2.0 | Hub de Hugging Face, custom_code, 0 descargas y 0 likes en la ficha |
| TinyStories-class models (frecuentes en el ecosistema) | rango ~1M-30M | 256-512 tipico | Transformer decoder estandar | variable (MIT/Apache en su mayoria) | ampliamente disponibles |
| GPT-2 small | 124 M | 1.024 | Transformer decoder | MIT | ampliamente disponible, kernels estandar |

La comparativa concreta con alternativas oficiales es "no disponible" porque el autor no publica metricas que permitan situar NCN-RW frente a otros modelos. La diferencia arquitectonica principal frente a un Transformer pequeno convencional es la profundidad recurrente con pesos compartidos y el controlador neuromodulador, que no tienen equivalente directo en los modelos de la tabla.

## Limitaciones y advertencias

- Sesgos: derivados de la mezcla de datos (fineweb-edu, dclm-baseline, cosmopedia, finemath, TinyStories); no hay evaluacion de sesgos publicada ni mitiga ciones documentadas.
- Riesgo de alucinacion: alto para un modelo de 9,72M de parametros y ~10.000 millones de tokens de entrenamiento; no esta destinado a uso factual sin verificacion.
- Contexto muy limitado: 512 tokens, a lo que se suma el coste de cache por pasada. No apto para conversaciones multi-turno largas ni documentos extensos.
- Idioma: solo ingles declarado; rendimiento en castellano u otros idiomas no documentado y previsiblemente pobre con vocab de 4.096 tokens.
- Licencia: Apache 2.0, permisiva para uso comercial con atribucion y aviso de cambios; sin restricciones adicionales conocidas.
- Requiere custom_code: la carga exige confiar en el codigo del repositorio (trust_remote_code), lo que introduce superficie de riesgo en entornos de produccion y puede romper con actualizaciones de transformers.
- Ausencia de benchmarks y de metricas de evaluacion: no hay evidencia publicada de calidad; el modelo debe tratarse como experimental.
- Es un modelo base sin alineamiento: no se documenta instruccion, seguridad ni etapas de RLHF/DPO, por lo que no es adecuado como asistente directo.
- Senales de adopcion nulas en la ficha del Hub (0 descargas, 0 likes) y posible ausencia de releases en formato GGUF o cuantizado.
- El modulo de pronostico Compass usa tokens futuros como objetivos de entrenamiento; debe verificarse que no exista fuga de informacion futura en tareas downstream que reutilicen esas predicciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SLM-Records/AxiomicLabs__NCN-RW
- Repositorios y articulos del autor: no disponible en la informacion proporcionada.
- Otros materiales de la model card: imagen AxiomicBanner(1).png y ncnrw.png referenciadas en el README (archivos del propio repositorio).
- Paper, demo o blog asociados: no disponible.
