# Qovaryx/q-office-suite-runtime

## Resumen

Q-Office-Suite runtime es un artefacto de empaquetado historico publicado por Qovaryx (J.E. Herizon LLC, que opera como JE Horizon) en Hugging Face. No se trata de un modelo de pesos, sino de un binario compilado con Nuitka para Windows x86-64 que actuaba como envoltorio HTTP local alrededor de nueve especialistas de texto Qovaryx de 50 millones de parametros cada uno: Q-FinCite, Q-Invoice, Q-CmdSafe, Q-ToolCall, Q-SheetExtract, Q-DocCite, Q-Meeting, Q-Triage y Q-Coder. El repositorio conserva el ejecutable `q_office_suite.exe`, su fichero de checksums y un `config.json` con la configuracion del build.

El proposito original era ofrecer una interfaz local (por defecto en el puerto 8788) con rutas HTTP tipo `/health`, `/specialists`, `/ask` y `/run/{specialist}` para invocar tareas estrechas de extraccion, clasificacion y citacion documental sin depender de la nube. Los pesos y tokenizadores no se incluyen en este repositorio y deben obtenerse por separado de los checkpoints correspondientes.

Es relevante ahora unicamente como referencia de investigacion archivada: el propio autor indica que el runtime esta archivado desde el 9 de diciembre de 2026, sin instalador activo, sin SLA de soporte ni plan de publicacion. Ademas, aclara de forma explicita que la aplicacion Qovaryx 3.1.22.0 distribuida en Microsoft Store es un rebalanceador determinista de carteras de ETF sin IA y no tiene relacion con este runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (runtime HTTP compilado con Nuitka; los especialistas subyacentes son modelos de texto de 50M, arquitectura no especificada) |
| Parametros totales | No disponible como conjunto; nueve especialistas de 50M cada uno (aproximadamente 450M en total, aunque no se ejecutan como un unico modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 en los metadatos del repositorio; la prosa historica menciona codigo de dispatch propietario, por lo que conviene revisar los terminos del artefacto antes de redistribuirlo |
| Formato de pesos | No aplica al runtime (binario `.exe` compilado); los pesos de los especialistas se distribuyen aparte, formato no disponible |

## Arquitectura y entrenamiento

Este repositorio no contiene un modelo entrenado, sino un artefacto de empaquetado. El binario `q_office_suite.exe` se compilo con Nuitka para Windows x86-64 con fecha del 2 de junio de 2026 y expone un servidor HTTP local que enruta peticiones hacia nueve especialistas Qovaryx de 50 millones de parametros. El paquete Python `bleeding_edge.model.decoder` y el codigo fuente del entrypoint no se incluyen como biblioteca importable dentro del binario compilado, y los pesos y tokenizadores deben suministrarse por separado.

No se dispone de informacion sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en los especialistas. La model card unicamente documenta el alcance de evaluacion: pequenos conjuntos internos de holdout por especialista (n = 37 en Q-SheetExtract, con intervalo de confianza Clopper-Pearson bilateral exacto del 95% de [0.905, 1.000]; n = 53 en Q-Coder, IC 95% [0.933, 1.000]; n = 60 en los siete especialistas restantes, IC 95% [0.940, 1.000]). El autor advierte que estos conjuntos pequenos y estrechos no establecen fiabilidad de extremo a extremo ni preparacion para produccion, y que el valor `"ci_lower": 1.0` de los recibos historicos `release.json` provenia de un bootstrap de varianza cero sobre k = n y debe ignorarse.

## Capacidades

- Generacion de texto y clasificacion estrecha mediante especialistas dedicados: citacion financiera (Q-FinCite), extraccion de facturas (Q-Invoice), validacion de comandos (Q-CmdSafe), invocacion de herramientas (Q-ToolCall), extraccion de hojas de calculo (Q-SheetExtract), citacion documental (Q-DocCite), actas de reunion (Q-Meeting), triaje (Q-Triage) y generacion de codigo (Q-Coder).
- Enrutamiento HTTP local mediante las rutas `/health`, `/specialists`, `/ask` y `/run/{specialist}` sobre el puerto 8788, segun la interfaz historica documentada.
- Soporte de tool calling: existe un especialista dedicado (Q-ToolCall), aunque no se detalla el formato ni el protocolo.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Vision, audio y modo thinking: no disponibles.

## Casos de uso

- Extraccion de datos de facturas en un flujo contable local: el especialista Q-Invoice permitiria procesar documentos y devolver campos estructurados sin salir del equipo, adecuado para entornos con requisitos de residencia de datos.
- Citacion documental en revisiones internas: Q-DocCite y Q-FinCite generarian referencias trazables sobre textos de origen, util para auditoria de afirmaciones en informes.
- Validacion de comandos en automatizacion de sistemas: Q-CmdSafe actuaria como filtro previo antes de ejecutar ordenes generadas por otros componentes.
- Invocacion de herramientas en asistentes locales: Q-ToolCall enrutaria peticiones a funciones externas en un pipeline de agentes de alcance limitado.
- Extraccion de tablas desde hojas de calculo: Q-SheetExtract convertiria rangos en estructuras de datos para su carga en bases de datos o ETL.
- Generacion de borradores de codigo acotados: Q-Coder asistiria en tareas de programacion pequenas dentro de un IDE o pipeline de CI/CD, siempre con revision humana.
- Resumen de reuniones y triaje de incidencias: Q-Meeting y Q-Triage clasificarian transcripciones y tickets en colas de atencion.

En todos los casos, el estado archivado del runtime y la ausencia de recertificacion en Windows modernos obligan a tratar estos escenarios como referencia historica, no como despliegue listo para produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La unica evaluacion documentada son los conjuntos internos de holdout por especialista descritos en la seccion de arquitectura, con tamanos de muestra de 37 a 60 ejemplos y sin comparacion con modelos de referencia.

## Requisitos de hardware

- VRAM estimada: no disponible. El autor retiro las afirmaciones anteriores de que la suite completa cabia en menos de 1 GB de RAM.
- GPU recomendadas: no disponible; no se documenta aceleracion por GPU.
- Compatibilidad con GPU de consumo: no confirmada.
- Plataforma: binario Windows x86-64 compilado con Nuitka; el comportamiento, la seguridad, la instalacion y las dependencias no han sido recertificados para versiones modernas de Windows.
- Opciones de despliegue: ejecucion directa del binario `q_office_suite.exe` con los pesos y tokenizadores suministrados por separado; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; las afirmaciones anteriores de ejecucion en menos de un segundo en hardware arbitrario fueron eliminadas por el autor.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (suites de especialistas de 50M empaquetadas como runtime HTTP local), ni se dispone de datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Runtime archivado: sin instalador activo, sin SLA de soporte y sin plan de publicacion; no debe considerarse un producto.
- Evaluacion insuficiente: los conjuntos de holdout por especialista tienen entre 37 y 60 ejemplos y no establecen fiabilidad de extremo a extremo ni preparacion para produccion.
- Ambiguedad de licencia: los metadatos indican Apache-2.0, pero la prosa historica menciona codigo de dispatch propietario; es necesario revisar los terminos del artefacto antes de redistribuirlo. Las licencias de los pesos de cada especialista se registran en sus checkpoints bajo `tjarvis91`.
- Idioma: solo ingles documentado, lo que limita su uso en castellano.
- Riesgo de alucinacion: inherente a los modelos de texto de 50M; no se documentan mecanismos de mitigacion.
- Seguridad y dependencias no recertificadas para Windows modernos; los endpoints historicos no han sido auditados.
- Los resultados de extraccion, citacion o clasificacion de cualquier checkpoint Q-* no constituyen asesoramiento financiero, recomendacion de inversion ni senal de trading.
- La aplicacion Qovaryx 3.1.22.0 de Microsoft Store es un rebalanceador determinista de ETF sin IA y no esta relacionada con este runtime ni llama a `q_office_suite.exe`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Qovaryx/q-office-suite-runtime
- Checkpoints de especialistas: https://huggingface.co/tjarvis91
- Registro canonico de superficie y autoridad: https://jehorizon.com/status/
- Aplicacion Qovaryx ETF rebalancer: https://jehorizon.com/qovaryx/
- Metodologia del rebalanceador: https://jehorizon.com/qovaryx/methodology/
- Notas de investigacion: https://github.com/thron-j/qovaryx-ai-research
- Informacion de la empresa: https://jehorizon.com/llms.txt
- Discord de la comunidad (best-effort, sin soporte): https://discord.gg/PtuHZDv5ju
- Soporte oficial: support@jehorizon.com
