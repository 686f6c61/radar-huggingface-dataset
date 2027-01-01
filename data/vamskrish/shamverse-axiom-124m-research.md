# vamskrish/shamverse-axiom-124m-research

## Resumen

ShamVerse Axiom-124M es un informe tecnico de investigacion sobre un modelo de lenguaje decoder-only entrenado desde cero por Vamshi Krishna Adam (ShamVerse), con 123.980.544 parametros entrenables. El repositorio es exclusivamente documental: no publica pesos, datos de entrenamiento ni endpoint ejecutable. El informe recupera un checkpoint entrenado previamente en una estacion de trabajo local, verificando su integridad mediante SHA-256 contra manifiestos locales.

El modelo emplea una arquitectura transformer con atencion causal de consultas agrupadas (GQA), embeddings rotatorios (RoPE), normalizacion RMSNorm previa a la capa y MLP SwiGLU, con una longitud de contexto maxima de 1.024 tokens y un vocabulario de 32.000 tokens BPE a nivel de byte. Se entreno sobre FineWeb (configuracion sample-10BT) durante 80.751 pasos de optimizador, equivalentes a 2.646.048.768 posiciones de token.

Su relevancia es metodologica mas que practica: el informe documenta de forma transparente resultados negativos (42,09 % de precision macro en una evaluacion cero-shot propia, 2/8 casos satisfactorios en SFT y 1/8 en PPO) y concluye que la promocion del checkpoint esta bloqueada. Es un ejemplo de informe de investigacion con controles de integridad y puertas de publicacion basadas en evaluacion, en lugar de un lanzamiento de modelo utilizable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con GQA, RoPE, RMSNorm pre-capa y SwiGLU |
| Parametros totales | 123.980.544 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (los pesos no se publican) |

Detalles arquitectonicos adicionales recogidos en el informe:

| Componente | Valor |
|---|---|
| Vocabulario | 32.000 tokens BPE a nivel de byte |
| Anchura del transformer / bloques | 768 / 12 |
| Cabezas de consulta / cabezas KV agrupadas | 12 / 4 |
| Anchura de cabeza de atencion | 64 |
| Anchura intermedia SwiGLU | 2.912 |
| Base de embedding rotatorio | 10.000 |
| Normalizacion | RMSNorm pre-capa, epsilon 1e-5 |
| Dropout y sesgos de proyeccion | ninguno |
| Embeddings | entrada y salida compartidos (tied) |

## Arquitectura y entrenamiento

Cada bloque aplica atencion causal pre-normalizada con consultas agrupadas y embeddings rotatorios en consultas y claves, seguida de una actualizacion residual; despues aplica un MLP SwiGLU pre-normalizado y otra actualizacion residual. La atencion agrupada hace que cada cabeza KV sirva a tres cabezas Q, evitando cabezas clave/valor de tamano completo. La proyeccion de salida reutiliza los pesos del embedding de tokens. El recuento de parametros se desglosa como 32.000×768 de embeddings + 12×[2×768² + 2×768×256 + 3×768×2.912 + 2×768] + 768 parametros de normalizacion final = 123.980.544. La configuracion de entrenamiento observada habilita checkpointing de activaciones y desactiva dropout; la inferencia incluye cache KV.

El manifiesto de procedencia de la version V4 identifica el corpus FineWeb, configuracion sample-10BT, split de entrenamiento, revision 9bb295ddab0e05d785b879661af7260fed5140fc, en streaming y filtrado localmente. Se documentaron deduplicacion exacta y aproximada, eliminacion de solapamiento con benchmarks, redaccion de datos privados y filtrado semantico de seguridad, sin garantia de eliminacion completa. El inventario local de splits registra 4.170.393 documentos de entrenamiento, 42.560 de validacion y 42.705 de test, con 2.482.227.969, 25.431.681 y 25.383.259 tokens empaquetados respectivamente. Los tokens vistos en entrenamiento incluyen posiciones repetidas, no tokens unicos independientes.

La configuracion final registrada uso CUDA FP16, longitud de secuencia 1.024, microbatch 1, 32 pasos de acumulacion de gradiente, AdamW (betas 0,9 y 0,95, weight decay 0,1), norma de recorte 1,0, muestreo fijo de validacion y entropia cruzada por trozos. El calendario final registro una tasa de aprendizaje de 6e-5 descendiendo hasta 6e-6. En el paso 78.500 la mejor entropia cruzada de validacion registrada fue de 3,4824 nats/token (perplejidad aproximada de 32,54), como estimacion muestreada de validacion. El paso final 80.751 corresponde a 2.646.048.768 posiciones de token. La pila local registro tambien adaptacion supervisada de instrucciones, aprendizaje de recompensa y PPO; se recupero una rama separada de SFT de razonamiento sin nueva puntuacion independiente en este informe.

## Capacidades

- Generacion de texto autoregresiva en un modelo decoder-only de 124M de parametros.
- Evaluacion cero-shot por puntuacion de verosimilitud de candidatos en tareas de eleccion multiple (HellaSwag, PIQA, ARC-Easy, WinoGrande, BoolQ).
- Adaptacion a instrucciones mediante SFT y optimizacion de preferencias mediante PPO, con una tasa de acierto muy baja en pruebas directas de chat (2/8 en SFT, 1/8 en PPO).
- Aprendizaje por refuerzo con un modelo de recompensa cuya validacion reporto un 70 % de precision en preferencias por pares.
- Rama de SFT de razonamiento recuperada, sin evaluacion independiente de razonamiento en este informe.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; no se ha completado ningun benchmark de agente de horizonte largo.
- Capacidades multilingues: no disponibles; el informe no documenta composicion linguistica.
- Capacidad de vision o audio: no disponible.
- Modo de pensamiento o etiquetas think: no disponible.

## Casos de uso

- Reproduccion academica de una pila de entrenamiento desde cero: el informe detalla configuracion, calendario de aprendizaje, inventario de splits y entropia cruzada, lo que permite replicar el experimento a pequena escala para estudiar escalado y estabilidad de entrenamiento.
- Investigacion sobre GQA y eficiencia de atencion: con 12 cabezas Q y 4 cabezas KV, el checkpoint sirve como caso de estudio controlado del ahorro de memoria en la cache KV frente a atencion multi-cabeza completa.
- Auditoria de procedencia de datos: el manifiesto de procedencia con revisiones fijadas de FineWeb y el detalle de deduplicacion y filtrado son un ejemplo reutilizable para disenar pipelines de trazabilidad de corpus.
- Diseno de puertas de publicacion (release gating): el informe documenta explicitamente que la integridad paso pero el chat y la escalada de emergencia fallaron, sirviendo de plantilla para politicas de publicacion basadas en evaluacion.
- Estudio de evaluacion de modelos pequenos: la evaluacion cero-shot propia y el aviso de no comparabilidad con lm-evaluation-harness son utiles para discutir practicas de evaluacion y normalizacion por longitud.
- Pruebas de infraestructura de inferencia a baja escala: con un presupuesto de memoria medido de 550.810.624 bytes en pico y 11.103 tokens/s en un forward de 256 tokens sobre una RTX 2060, el modelo es adecuado como banco de pruebas de servidores y caches KV.
- Analisis de fallos de post-entrenamiento: los resultados negativos de SFT y PPO en pruebas de chat permiten estudiar por que el refuerzo con un modelo de recompensa del 70 % de precision no se traduce en respuestas utiles.

## Benchmarks y rendimiento

Evaluacion cero-shot propia del autor mediante puntuacion de verosimilitud de candidatos con normalizacion por longitud sobre splits de validacion con revision fijada. El autor advierte que no son puntuaciones comparables con lm-evaluation-harness y que no deben colocarse en tablas de leaderboard sin una reproduccion independiente con arnes equivalente.

| Dataset | Ejemplos | Precision normalizada por longitud |
|---|---:|---:|
| HellaSwag | 10.042 | 26,84 % |
| PIQA | 1.838 | 57,89 % |
| ARC-Easy | 570 | 31,23 % |
| WinoGrande | 1.267 | 49,01 % |
| BoolQ | 3.270 | 45,47 % |
| Media macro | 16.987 total | 42,09 % |

Otros resultados registrados:

| Metrica | Valor |
|---|---:|
| Precision de preferencias por pares (validacion del modelo de recompensa) | 70 % |
| Pruebas directas de chat satisfactorias, SFT | 2/8 |
| Pruebas directas de chat satisfactorias, PPO | 1/8 |
| Escalada de emergencia | fallida en ambos candidatos |
| Entropia cruzada de validacion (paso 78.500) | 3,4824 nats/token |
| Perplejidad aproximada | 32,54 |
| Forward completo de 256 tokens, RTX 2060, batch 1, 20 iteraciones | 23,06 ms por forward |
| Throughput de forward | 11.103 tokens/s |
| Memoria pico asignada | 550.810.624 bytes |

No se han completado benchmarks independientes de aritmetica abierta, correccion de JSON en llamadas a herramientas, programacion ni agentes de horizonte largo para este checkpoint concreto. Los pilotos de razonamiento nativo del autor son evidencia separada y no puntuaciones de Axiom-124M. Los datos de la RTX 2060 corresponden a throughput de forward, no a decodificacion autoregresiva ni a latencia de servidor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en el informe. Con 123.980.544 parametros, en FP16 los pesos ocupan aproximadamente 248 MB; el pico medido durante el forward de 256 tokens fue de 550.810.624 bytes.
- GPU recomendadas: el informe solo documenta una medicion historica sobre RTX 2060. No se han publicado recomendaciones para A100, H100 u otras GPU.
- Cabe en GPU de consumo: si, segun la medicion en RTX 2060 con batch 1 y 256 tokens de forward. No se han publicado mediciones para otras tarjetas de consumo.
- Opciones de despliegue: el informe menciona la pila local de investigacion con entrenamiento en CUDA FP16, checkpointing de activaciones y cache KV en inferencia. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, y no hay pesos publicados para desplegar.
- Latencia y throughput estimados: 23,06 ms por forward de 256 tokens y 11.103 tokens/s en RTX 2060, batch 1, 20 iteraciones. No hay datos de decodificacion autoregresiva ni de latencia de servidor.
- Integridad: se verificaron tres ficheros de pesos identificados por separado, de 495.931.632 bytes cada uno, coincidentes con su manifiesto; permanecen en local y no se han subido.

## Comparativa con modelos similares

No se han publicado datos de modelos comparables en la informacion disponible. El informe no incluye comparaciones con otros modelos de 124M de parametros, y las puntuaciones cero-shot propias no son trasladables a tablas de leaderboard.

## Limitaciones y advertencias

- Estado de publicacion bloqueado: la integridad del checkpoint y la procedencia local pasaron, pero el chat directo, la escalada de emergencia y la promocion de candidatos tecnicos fallaron.
- No hay pesos, datos de entrenamiento ni endpoint ejecutable en el repositorio; el contenido es exclusivamente documental.
- La generacion directa es poco fiable: 2 de 8 casos satisfactorios en SFT y 1 de 8 en PPO, con fallo en las pruebas de escalada de emergencia.
- Contexto de entrenamiento de 1.024 tokens, sin evidencia de razonamiento de un millon de tokens; el propio informe rechaza esa interpretacion.
- Las puntuaciones cero-shot provienen de un arnes local propio con normalizacion por longitud y no son comparables con lm-evaluation-harness; no deben usarse en leaderboards sin reproduccion independiente.
- La perplejidad de validacion (32,54) es una estimacion muestreada, no una evaluacion independiente nueva.
- No se ha completado validacion humana de seguridad; las comprobaciones de chat son pequenas, deterministas y parcialmente basadas en reglas.
- Los filtros de deduplicacion, redaccion y seguridad aplicados al corpus no garantizan una eliminacion completa; los derechos de uso posterior y la revision humana de seguridad siguen pendientes.
- El numero de tokens de entrenamiento incluye posiciones repetidas, no tokens unicos del corpus.
- Licencia no disponible: sin licencia explicita no se puede asumir uso comercial.
- Idiomas soportados no disponibles; el informe no documenta composicion linguistica ni cobertura multilingue.
- Los pilotos de razonamiento nativo previos son evidencia separada y no puntuaciones de este checkpoint.
- Se recupero una rama de SFT de razonamiento sin puntuacion independiente de razonamiento.
- El modelo puede presentar sesgos y alucinaciones habituales en modelos pequenos entrenados sobre datos web, si bien el informe no cuantifica sesgos concretos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/vamskrish/shamverse-axiom-124m-research
- Pilotos de razonamiento nativo del autor (evidencia separada): https://huggingface.co/vamskrish/shamverse-native-reasoning
- Corpus FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Referencia citada (arXiv:2406.17557): https://arxiv.org/abs/2406.17557
- Referencia citada (arXiv:2305.13245): https://arxiv.org/abs/2305.13245
- Referencia citada (arXiv:2104.09864): https://arxiv.org/abs/2104.09864
- Referencia citada (arXiv:2002.05202): https://arxiv.org/abs/2002.05202
- Referencia citada (arXiv:2203.15556): https://arxiv.org/abs/2203.15556
