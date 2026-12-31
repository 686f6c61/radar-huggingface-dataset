# Qovaryx/q-office-suite-runtime

## Resumen

Qovaryx/q-office-suite-runtime es un repositorio de empaquetado historico de JE Horizon LLC (Thomas D. Jarvis) publicado en Hugging Face bajo la organizacion Qovaryx. No es un modelo de pesos en si, sino un artefacto compilado con Nuitka para Windows x86-64 que envuelve en un servidor HTTP local (puerto 8788 por defecto) a nueve especialistas textuales Qovaryx de 50M de parametros: Q-FinCite, Q-Invoice, Q-CmdSafe, Q-ToolCall, Q-SheetExtract, Q-DocCite, Q-Meeting, Q-Triage y Q-Coder. La build registrada en la configuracion data del 2 de junio de 2026.

El objetivo original era ofrecer inferencia local en escritorio Windows con enrutado por especialista, de modo que cada tarea concreta (extraccion de facturas, citas documentales, seguridad de comandos, triage, generacion de codigo) se resolviera con un modelo pequeno y acotado en lugar de uno generalista. Los pesos y tokenizadores deben aportarse por separado: el binario no los incluye ni expone la libreria Python `bleeding_edge.model.decoder` como modulo importable.

A fecha de diciembre de 2026 el runtime esta archivado como referencia historica de investigacion, sin instalador activo, sin SLA de soporte ni plan de release. Su relevancia actual es documental: muestra un patron de despliegue de especialistas de 50M empaquetados en un binario Windows, pero no debe tratarse como componente listo para produccion. El repo ocupa 2,0 GB, registra 113 descargas y ningun like.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (nueve especialistas textuales de 50M; el paquete Python referenciado es `bleeding_edge.model.decoder`) |
| Parametros totales | 50M por especialista (nueve especialistas); total agregado no disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos no incluidos en el repositorio) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 en metadatos; la prosa historica menciona codigo de dispatch propietario, por lo que conviene revisar los terminos antes de redistribuir |
| Formato de pesos | No disponible: el repo contiene `q_office_suite.exe`, su fichero de checksum y `config.json`; los pesos y tokenizadores se suministran aparte |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna de los especialistas mas alla de calificarlos como modelos textuales de 50M de parametros y de referenciar el paquete Python `bleeding_edge.model.decoder`. No se detallan el tipo de transformer, el numero de capas, la dimension oculta, el mecanismo de atencion ni si se emplea alguna innovacion como atencion lineal o decodificacion especulativa. Tampoco se indican tokens de entrenamiento, composicion del dataset, ni si hubo RLHF, DPO u otro ajuste por preferencias.

El componente diferencial documentado es el runtime: un binario Windows x86-64 compilado con Nuitka que expone un wrapper HTTP local y enruta peticiones hacia uno de los nueve especialistas. La configuracion registra los nombres de los especialistas y el puerto local 8788. El checkpoint posterior `Q-RAG-50M-Sovereign` es un release separado y no forma parte de este paquete. Las rutas HTTP descritas historicamente eran `/health`, `/specialists`, `/ask` y `/run/{specialist}` sobre localhost, aunque el autor advierte que su comportamiento, seguridad, instalacion y dependencias no han sido recertificados para builds modernos de Windows.

## Capacidades

- Enrutado por especialista hacia nueve tareas acotadas: citas financieras (Q-FinCite), extraccion de facturas (Q-Invoice), comprobacion de seguridad de comandos (Q-CmdSafe), llamada a herramientas (Q-ToolCall), extraccion de hojas de calculo (Q-SheetExtract), citas documentales (Q-DocCite), resumen o actas de reunion (Q-Meeting), triage (Q-Triage) y generacion de codigo (Q-Coder).
- Generacion de texto y extraccion estructurada dentro del dominio estrecho de cada especialista.
- Exposicion como servicio HTTP local en `localhost:8788` con rutas de salud, listado de especialistas y ejecucion por especialista.
- Capacidad de function calling unicamente en el especialista Q-ToolCall y sin detalles tecnicos publicados sobre el esquema soportado.
- Capacidades de agente multi-paso: no disponibles.
- Multilingue: solo ingles declarado.
- Capacidades de vision, audio o modo de razonamiento extendido: no disponibles.

## Casos de uso

- Extraccion estructurada de facturas en un flujo contable local: Q-Invoice procesaria documentos para devolver campos normalizados sin salir del equipo, lo que encaja en entornos con requisitos de privacidad; el limitado tamano de 50M reduce el coste de ejecucion en CPU.
- Triage de tickets o incidencias: Q-Triage clasificaria entradas entrantes en categorias predefinidas antes de derivarlas a un sistema mayor, actuando como primer filtro de bajo coste.
- Generacion asistida de codigo en scripts internos: Q-Coder podria resolver completados o fragmentos acotados dentro de una herramienta de escritorio; su utilidad queda restringida a tareas pequenas y no sustituye a un modelo generalista.
- Validacion de comandos antes de ejecutarlos: Q-CmdSafe permitiria revisar lineas de shell y marcar patrones peligrosos en un entorno de automatizacion local, como capa adicional antes de invocar un interprete.
- Extraccion de tablas desde hojas de calculo: Q-SheetExtract convertiria rangos o celdas en registros estructurados para pipelines de ingestion ligeros.
- Citacion y trazabilidad documental: Q-DocCite y Q-FinCite generarian referencias a fragmentos concretos en flujos de revision de informes, siempre que se asuma que sus salidas de clasificacion o extraccion no constituyen asesoramiento financiero.
- Resumen de reuniones transcritas: Q-Meeting condensaria transcripciones en puntos y acciones dentro de una aplicacion de escritorio Windows sin conexion a servicios externos.
- Integracion en un wrapper HTTP local para prototipos: el binario expone endpoints en el puerto 8788, lo que facilita conectar una interfaz de escritorio o un script con los especialistas mediante peticiones locales.

## Benchmarks y rendimiento

Los unicos datos publicados corresponden a fixtures internos de holdout por especialista, no a benchmarks estandar:

| Especialista | Tamano de muestra (n) | IC 95% exacto (Clopper-Pearson bilateral) |
|---|---|---|
| Q-SheetExtract | 37 | [0,905; 1,000] |
| Q-Coder | 53 | [0,933; 1,000] |
| Resto de especialistas (siete) | 60 | [0,940; 1,000] |

El autor advierte de que los valores `"ci_lower": 1.0` que aparecen en los recibos historicos `release.json` provienen de un bootstrap de varianza cero sobre `k = n` y deben ignorarse. Asimismo, senala que estas muestras pequenas no acreditan fiabilidad de extremo a extremo ni aptitud para produccion. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al tratarse de especialistas de 50M, la huella seria reducida, pero el autor no publica cifras y ha retirado afirmaciones anteriores sobre que el conjunto cupiera en menos de 1 GB de RAM.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada en la documentacion.
- Opciones de despliegue: el artefacto es un ejecutable Nuitka para Windows x86-64 que sirve un wrapper HTTP local en el puerto 8788. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Las afirmaciones previas de ejecucion en menos de un segundo en hardware arbitrario fueron eliminadas por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qovaryx/q-office-suite-runtime | 50M por especialista (nueve) | No disponible | Solo fixtures internos (n = 37 a 60) | Apache-2.0 con dudas sobre el codigo de dispatch | Repo archivado, sin instalador activo |
| Qovaryx Q-RAG-50M-Sovereign | 50M | No disponible | No disponible | No disponible | Release separado del mismo autor |
| Alternativas generalistas de 50M a 100M | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con modelos comparables de la misma categoria.

## Limitaciones y advertencias

- Artefacto archivado: no hay instalador activo, SLA de soporte ni plan de release; las rutas HTTP y el binario no han sido recertificados para builds modernos de Windows.
- Los pesos y tokenizadores no se incluyen en el repositorio y deben obtenerse por separado; los pesos de cada especialista se registran en repositorios bajo la cuenta `tjarvis91`.
- La libreria `bleeding_edge.model.decoder` no se distribuye como modulo importable dentro del binario compilado, lo que impide reutilizar el decoder desde Python.
- Ambiguedad de licencia: los metadatos declaran Apache-2.0 pero la documentacion menciona codigo de dispatch propietario; es necesario revisar los terminos del artefacto antes de redistribuirlo.
- Evaluacion muy debil: los intervalos de confianza proceden de fixtures de 37 a 60 ejemplos por especialista y no demuestran fiabilidad en aplicaciones reales.
- Solo ingles declarado; no hay datos sobre comportamiento en otros idiomas.
- Riesgo de alucinacion no evaluado publicamente; el modelo tampoco publica metricas de calibracion.
- Las salidas de clasificacion o extraccion de cualquier checkpoint Q-* no constituyen asesoramiento financiero, recomendacion de inversion ni senal de trading.
- La aplicacion de escritorio Qovaryx 3.1.22.0 de Microsoft Store no es de IA ni invoca `q_office_suite.exe`; no debe confundirse con este runtime.
- El proyecto figura como investigacion de JE Horizon LLC (J.E. Herizon LLC, d.b.a. JE Horizon); el soporte se limita a la direccion de correo indicada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Qovaryx/q-office-suite-runtime
- Revision archivada: https://huggingface.co/Qovaryx/q-office-suite-runtime/tree/6079a3837348454ddcd8f5606435d764a5ed1222
- Coleccion JE Horizon Research: https://huggingface.co/collections/Qovaryx/je-horizon-research-6b1c996092de2f0b69077b48
- Perfil de checkpoints de especialistas: https://huggingface.co/tjarvis91
- Articulos de investigacion: https://jehorizon.com/research/
- Notas exploratorias en GitHub: https://github.com/thron-j/qovaryx-ai-research
- Resumenes y citas en GitHub: https://github.com/jarvist0254/research
- Registro de superficie y autoridad: https://jehorizon.com/status/
- Aplicacion Qovaryx (rebalanceador ETF, no IA): https://jehorizon.com/qovaryx/
- Metodologia del rebalanceador: https://jehorizon.com/qovaryx/methodology/
- Informacion de la empresa: https://jehorizon.com/llms.txt
- Discord de la comunidad: https://discord.gg/PtuHZDv5ju
- Soporte: support@jehorizon.com
