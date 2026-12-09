# SENTYMENTINEL/AIONS-MiMi-35B-A3B-256k-GGUF

## Resumen

AIONS-MiMi-35B-A3B-256k-GGUF es una distribucion cuantizada en formato GGUF de un modelo de mezcla de expertos (MoE) de aproximadamente 35 000 millones de parametros totales y unos 3000 millones de parametros activos por token (de ahi la denominacion A3B). El autor identificado en el repositorio es SENTYMENTINEL, y la licencia declarada es Apache 2.0. El modelo se publica como pesos GGUF listos para inferencia con llama.cpp, con un enfoque declarado en el despliegue sobre GPU de gama profesional antigua (una Tesla P40 de 24 GB) y en ventanas de contexto de hasta 256 000 tokens mediante cache KV unificada.

La propuesta tecnica del autor gira en torno a un arnes propio, denominado AIONS Terminator, escrito en Rust, que se apoya en un servidor llama-server local y en un complemento de navegador (Page Assist). Ademas se distribuyen pesos de borrador de 1,6 GB para decodificacion especulativa mediante prediccion multi-token (MTP), y se describe un componente externo de recuperacion en RAM llamado AIONS-Engram que no consume VRAM. El modelo se presenta como apto para conversacion y para el uso disciplinado de herramientas, con verificacion estricta de las salidas de herramientas.

Es relevante ahora porque combina tres piezas que suelen aparecer por separado: una arquitectura MoE de ratio de activacion bajo (que abarata la inferencia por token), un contexto muy largo (256k) y un mecanismo de decodificacion especulativa empaquetado junto con los pesos. No obstante, conviene senalar que el repositorio no incluye model card detallada sobre datos de entrenamiento, evaluaciones estandar ni composicion del corpus, y que el modelo no cuenta con descargas ni valoraciones en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer; parametros activos ~3B por token (A3B) |
| Parametros totales | 34 660 610 688 (~34,7 B) |
| Parametros activos | ~3 B (segun la denominacion A3B del autor; no se detalla el numero exacto de expertos ni el top-k) |
| Longitud de contexto | 256 000 tokens (configuracion `-c 262144` con cache KV unificada) |
| Tipos de cuantizacion | Q4_K_M (pesos principales, ~17 GB); pesos de borrador MTP en Q4_K_M (~1,6 GB); uso de imatrix |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria `gguf`) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos con aproximadamente 34,7 mil millones de parametros totales y alrededor de 3000 millones activos por token. Esta relacion de activacion (cerca de un 9 % de los parametros) es la que permite que la inferencia resulte viable en una unica GPU de 24 GB con cuantizacion Q4_K_M. El autor no documenta el numero de expertos, la funcion de enrutamiento ni el mecanismo de atencion empleado; tampoco se especifica si la atencion es completa o hibrida.

En cuanto al entrenamiento, la informacion disponible es practicamente nula: no se indica el volumen de tokens, la composicion del corpus, ni si hubo etapas de ajuste supervisado, RLHF o DPO. Lo que si se documenta es un experimento de posentrenamiento propio, etiquetado EXP-NS-02, en el que una cirugia permanente de pesos LoRA hizo colapsar la precision en una prueba interna (Gauntlet) hasta 5/25, mientras que conservar los pesos base limpios y emparejarlos con el componente externo AIONS-Engram alcanzo 26/32 con 0 MiB de VRAM adicional. Este resultado, aunque no es un benchmark publico y procede de la propia organizacion, sugiere que el autor prioriza no alterar los pesos base y delegar el conocimiento factual en un mecanismo de recuperacion externo. Tambien se menciona una disciplina anti-fabricacion (D51-B) orientada a verificar las salidas de herramientas, y se incluyen pesos de borrador MTP para decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional multi-turno, segun la etiqueta `conversational` del repositorio.
- Razonamiento y respuesta con contexto muy largo: ventana configurada de 256 000 tokens con cache KV unificada para multiples slots.
- Uso de herramientas (tool calling) con un modo declarado de verificacion estricta de las salidas de herramientas (D51-B).
- Decodificacion especulativa mediante pesos de borrador MTP separados, pensada para acelerar la generacion.
- Recuperacion externa de conocimiento mediante AIONS-Engram, con latencias declaradas de 19 a 52 microsegundos por consulta en RAM y sin consumo de VRAM.
- Integracion con un arnes de agente (AIONS Terminator) y un panel de navegador (Page Assist) para flujos de asistencia en el navegador.
- Capacidades multilingues: no disponible.
- Vision, audio o modo de razonamiento explicito: no disponible.

## Casos de uso

- Asistencia conversacional de largo alcance: el modelo puede mantener conversaciones multi-turno con documentos extensos en contexto gracias a su ventana de 256 000 tokens, lo que resulta util para revision de contratos, expedientes o bases de codigo completas sin trocear.
- Agente con uso de herramientas verificado: su disciplina anti-fabricacion declarada encaja en pipelines donde el modelo debe invocar APIs y contrastar la salida antes de responder, por ejemplo en automatizacion de soporte tecnico con acceso a sistemas internos.
- Despliegue en hardware de gama profesional antigua: con cuantizacion Q4_K_M y unos 17 GB de pesos, cabe en una Tesla P40 de 24 GB, lo que permite reutilizar infraestructura de segunda mano en entornos con presupuesto limitado.
- Generacion aumentada por recuperacion (RAG) con componente externo: el emparejamiento con AIONS-Engram permite consultar un indice en RAM sin cargar el indice en VRAM, adecuado para asistentes documentales sobre corpus internos.
- Aceleracion de inferencia en produccion: el borrador MTP de 1,6 GB permite activar decodificacion especulativa y reducir la latencia por token en servicios interactivos.
- Asistente integrado en navegador: mediante el panel Page Assist del arnes, el modelo puede resumir, extraer y responder sobre el contenido de la pagina activa, util para investigacion y lectura asistida.
- Prototipado de agentes multi-paso: el arnes en Rust y el servidor local en `127.0.0.1:4097` facilitan montar entornos de prueba de agentes sin depender de servicios en la nube.

## Benchmarks y rendimiento

El unico dato de rendimiento publicado en la informacion disponible es el throughput declarado por el autor: aproximadamente 30,8 tokens por segundo sobre una unica Tesla P40 de 24 GB con cuantizacion Q4_K_M. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

| Metrica | Valor | Condiciones |
|---|---|---|
| Throughput | ~30,8 tok/s | Tesla P40 24 GB, Q4_K_M, configuracion del autor |
| Prueba interna Gauntlet (EXP-NS-02) | 26/32 PASS | Pesos base + AIONS-Engram, 0 MiB VRAM extra |
| Prueba interna Gauntlet (EXP-NS-02) | 5/25 | Tras cirugia de pesos LoRA permanente |

## Requisitos de hardware

- VRAM estimada: unos 17 GB para los pesos Q4_K_M, mas la cache KV correspondiente al contexto configurado; con 256k tokens la cache KV crece de forma significativa y exige ajuste fino de slots.
- GPU recomendadas: Tesla P40 de 24 GB (validada por el autor); por capacidad, tambien resultan candidatas RTX 3090, RTX 4090, A100 y H100, aunque no hay validacion publicada para ellas.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas de VRAM con la cuantizacion Q4_K_M; en tarjetas de 16 GB requeriria cuantizaciones mas agresivas no publicadas en el repositorio.
- Opciones de despliegue: llama.cpp mediante `llama-server` (script `run-llama-server-256k.sh`), arnes AIONS Terminator en Rust, y en principio cualquier runtime compatible con GGUF (vLLM, Ollama o TGI) siempre que soporte arquitectura MoE y decodificacion especulativa con borrador MTP.
- Latencia y throughput: ~30,8 tok/s declarados en Tesla P40; no hay mediciones de latencia por peticion ni de throughput agregado con multiples slots.

## Comparativa con modelos similares

La informacion disponible no permite una comparativa rigurosa con alternativas concretas, ya que no se publican evaluaciones estandar del modelo. A modo orientativo por categoria (MoE de ~30-35B con pocos parametros activos y licencia permisiva), podrian considerarse familias como Mixtral 8x7B, Qwen MoE o DeepSeek MoE, pero no se dispone de datos verificables para establecer una comparacion de rendimiento.

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AIONS-MiMi-35B-A3B | ~34,7 B | ~3 B | 256k | Apache 2.0 | GGUF en HF |
| Alternativas MoE comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Ausencia de evaluaciones publicas: no hay resultados de benchmarks estandar ni comparaciones independientes; el unico dato de rendimiento procede del autor.
- Opacidad del entrenamiento: se desconoce el corpus, el volumen de tokens y las etapas de alineacion, lo que dificulta estimar sesgos y calidad en dominios concretos.
- Riesgo de alucinacion: aunque el autor declara una disciplina anti-fabricacion, no hay evidencia externa que la respalde; en tareas factuales conviene mantener verificacion y RAG.
- Dependencia del ecosistema del autor: el rendimiento declarado se obtiene dentro del arnes AIONS Terminator y con AIONS-Engram; fuera de ese entorno los resultados pueden diferir.
- Contexto muy largo y cache KV: 256k tokens exigen ajuste cuidadoso para no agotar la VRAM en tarjetas de 24 GB; la configuracion unificada es especifica del script del autor.
- Idiomas: no se documenta el soporte multilingue, por lo que el comportamiento en castellano no esta garantizado.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los componentes auxiliares (borrador MTP, arnes y Engram) distribuidos por separado.
- Madurez: repositorio sin descargas ni valoraciones y con fecha de creacion muy reciente; no hay historial de mantenimiento ni comunidad que valide su estabilidad en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SENTYMENTINEL/AIONS-MiMi-35B-A3B-256k-GGUF
- Descarga del companero AIONS: https://aions.lore-arc.org/#download
- Release de GitHub AIONS Terminator Office v0.5.0: https://github.com/Marcin-Szul/aions-terminator-office/releases/tag/v0.5.0
- Verificador y benchmarks AIONS Cortex: https://github.com/Marcin-Szul/aions-cortex-benchmarks
