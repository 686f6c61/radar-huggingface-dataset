# rcrla/pocchito-context-model-research

## Resumen

Pocchito Context Model es un repositorio de Hugging Face publicado por rcrla (mantenido por 株式会社レシートローラー) que, a fecha de su ultima actualizacion (10 de diciembre de 2026), constituye un placeholder de investigacion y no un modelo entrenado. La model card lo declara explicitamente: no existen pesos entrenados, adaptadores, endpoint de inferencia ni mejoras de fine-tuning demostradas. Se trata, por tanto, de un artefacto de documentacion de un proyecto de investigacion en curso, no de un modelo desplegable.

El objetivo declarado del proyecto es investigar como un modelo de lenguaje pequeno puede estructurar, para peticiones en japones, la intencion, las condiciones, la memoria relevante y la politica de confirmacion. El candidato de base es Qwen/Qwen3-1.7B (revision de tokenizer 70d244cc86ccca08cf5af4e1e306ecf908b1ad5e), sobre el que se contempla un futuro ajuste con LoRA, sin que se haya ejecutado ningun entrenamiento. El autor no reclama un modelo fundacional preentrenado desde cero.

La relevancia actual del repositorio es metodologica mas que de rendimiento: documenta un marco de evaluacion con datos sinteticos (400 casos, 100 familias, 10 clases), separacion entre datos de desarrollo, validacion, evaluacion no publicada y regresion, y pruebas de aplicacion (1.418 tests de regresion local sin fallos). Toda la informacion disponible corresponde a infrastructura y validacion de aplicacion, no a capacidades medidas del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (candidato de base: Qwen3-1.7B, sin ajuste) |
| Parametros totales | no disponible (candidato de base: 1,7 mil millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se menciona preparacion en fp16 local) |
| Idiomas soportados | japones (ja) |
| Licencia | no disponible (no declarada en metadatos) |
| Formato de pesos | no disponible (no hay pesos publicados) |

## Arquitectura y entrenamiento

No hay arquitectura propia definida: el repositorio no contiene pesos ni adaptadores. El unico candidato de base mencionado es Qwen3-1.7B, sobre el que se preve un ajuste mediante LoRA; la model card indica que se verifico la construccion de LoRA en fp16 en local, pero no se ejecuto entrenamiento ni se publico ningun artefacto. El autor afirma explicitamente que no reclama un modelo fundacional preentrenado desde cero y que no se ha realizado ningun calculo de gradientes sobre datos reales mas alla de comprobaciones de entorno con entradas sinteticas.

En cuanto a datos, se describe un conjunto de evaluacion sintetico denominado `pcm-candidates-v0.3`: 400 casos, 100 familias, 10 clases, con cuatro condiciones por familia (peticion original, formulacion cortes, memoria de otro propietario y memoria borrada). Los 400 casos no son escenarios independientes; se dividen en 120 de desarrollo, 80 de validacion, 160 candidatos de evaluacion no publicada y 40 de regresion. Dos agentes de IA distintos etiquetaron los 400 casos sin acceso a las respuestas del autor ni a las del otro agente, con una coincidencia inicial de 372/400 y 28 discrepancias arbitradas. Se menciona ademas un conjunto separado de 104 candidatos sinteticos de entrenamiento, revisados por IA independiente, pero sin aprobacion para su inclusion en entrenamiento. No se han usado conversaciones ni memorias de usuarios reales.

## Capacidades

- No hay capacidades de modelo verificadas ni medidas: el repositorio no contiene pesos entrenados ni endpoint de inferencia.
- La model card no documenta generacion de texto, razonamiento, codigo, matematicas ni vision para este artefacto.
- No se documenta soporte de tool calling ni function calling a nivel de modelo.
- No se documenta soporte de agentes ni razonamiento multi-paso a nivel de modelo.
- Capacidad multilingue: solo japones declarado en metadatos; no hay evaluacion de otras lenguas.
- El proyecto describe, a nivel de aplicacion (no de modelo), rutas de recuperacion de contexto conversacional, verificacion de aprobaciones concurrentes de calendario y monitorizacion de recursos; estas funciones residen en la aplicacion y no son capacidades aprendidas por el modelo.

## Casos de uso

- Evaluacion offline de comprension de contexto en japones: el conjunto sintetico `pcm-candidates-v0.3` permite medir, con particiones separadas de desarrollo, validacion y evaluacion no publicada, como un modelo candidato estructura intencion, condiciones y politica de confirmacion en peticiones japonesas.
- Investigacion sobre memoria externa verificable: el diseno separa estado a corto plazo, memoria confirmada, preferencias y misiones continuas, con correccion y olvido por parte del usuario; sirve como banco de pruebas para arquitecturas de memoria que no embeben datos personales en los pesos.
- Estudio de recuperacion de contexto con confirmacion: la aplicacion implementa una busqueda escalonada (misma conversacion, luego otras conversaciones del mismo usuario, ultimos 7 dias, maximo 3 candidatos) que el usuario debe confirmar; es un caso de referencia para disenar flujos de recuperacion auditables.
- Validacion de idempotencia en operaciones con efectos externos: las pruebas de aprobaciones concurrentes de calendario sobre SQLite comparten base de datos y verifican que cada aprobacion produce una sola escritura y que el reenvio no genera escrituras adicionales; util como patron para integraciones con proveedores de calendario.
- Monitorizacion de recursos previa a la carga del modelo: el mecanismo de job objects de Windows con limite de memoria comprometida (192 MiB de limite rechazan una asignacion de 384 MiB) y herencia a procesos hijos sirve como referencia para despliegues que deben abortar antes de cargar pesos.
- Marco de evaluacion reproducible: el runner comun con esquemas de entrada para estado de recuperacion, estado temporal, eventos, valores e historial de confirmacion permite comparar variantes de modelo bajo condiciones fijas y registrar revision, prompt, ajustes y coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se han realizado mediciones de inferencia, entrenamiento ni benchmark del modelo de investigacion, y que las cifras de tests (29 pruebas relacionadas, 1.418 tests de regresion local, 163 tests de recursos con 162 exitos y 1 skip) corresponden a validacion de la aplicacion, no a precision del modelo. La tabla de verificaciones de aplicacion (por ejemplo, 6/6 ejecuciones y 360/360 comprobaciones en la API de identidad, correccion y olvido; 24/24 y 1.581/1.581 en la ruta de calendario) mide condiciones internas de tests sinteticos, no escenarios independientes ni aciertos del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para este artefacto (sin pesos publicados). Como referencia del candidato de base Qwen3-1.7B, la inferencia en fp16 requeriria del orden de 3,4 GB solo para pesos, sin contar cache KV ni overhead, pero esta cifra no ha sido validada por el autor.
- GPU recomendadas: no disponible; la model card solo menciona comprobacion de construccion de LoRA en fp16 en local y monitorizacion de memoria de GPU, sin especificar modelos de tarjeta.
- Compatibilidad con GPU de consumo: no confirmada; no se ha probado la asignacion del modelo a GPU.
- Opciones de despliegue: no disponible; no se documenta vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput: no disponibles; la model card senala que la eficacia, el coste y la latencia en usuarios reales requieren una evaluacion separada que no se ha realizado.

## Comparativa con modelos similares

No disponible. El repositorio no publica pesos ni resultados que permitan una comparacion de rendimiento con alternativas. El unico punto de referencia identificable es el modelo de base candidato, Qwen3-1.7B, del que no se ofrece en esta informacion ninguna tabla comparativa de parametros, contexto, rendimiento o licencia frente a otros modelos.

## Limitaciones y advertencias

- No es un modelo entrenado: no hay pesos, adaptadores, endpoint ni mejoras de fine-tuning demostradas; no debe citarse como modelo desplegable.
- La licencia no esta declarada en los metadatos de Hugging Face, por lo que el uso comercial no esta autorizado de forma explicita y requiere consulta previa con el autor.
- Solo se declara japones; no hay evidencia de calidad en otras lenguas.
- Los datos de evaluacion son sinteticos y generados con IA; el propio autor advierte que no garantiza la ausencia de derechos de terceros y que el etiquetado por agentes de IA puede correlacionar errores, sin que haya habido revision humana.
- El conjunto local de 160 casos de evaluacion no esta sellado: es un candidato de trabajo visto por el autor, no una evaluacion ciega definitiva.
- Las cifras de tests (1.418 regresiones, 29 pruebas relacionadas, 162/163 en recursos) no son medidas de precision del modelo y no deben presentarse como tales.
- La busqueda de contexto no es semantica ni vectorial: se limita a registros guardados en servidor de los ultimos 7 dias y a un maximo de 3 candidatos, con confirmacion del usuario.
- El control de recursos en GPU es por muestreo periodico, no un limite estricto de uso instantaneo; la validacion en Azure SQL de produccion y la seleccion del modelo final estan pendientes.
- Riesgo de alucinacion y sesgos: no evaluados ni documentados para este artefacto.
- La model card advierte que las salidas del modelo no constituyen aprobacion de operaciones externas; permisos, propiedad y estado de conexion deben revalidarse en la aplicacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/rcrla/pocchito-context-model-research
- Pagina de investigacion: https://pocchito.com/ja/research
- Detalle de progreso (2026-12-10): https://pocchito.com/research/progress-2026-12-10.md
- Modelo de base candidato: https://huggingface.co/Qwen/Qwen3-1.7B
