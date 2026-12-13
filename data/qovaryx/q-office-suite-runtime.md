# Qovaryx/q-office-suite-runtime

## Resumen

Q-Office-Suite runtime es un artefacto de empaquetado historico publicado por Qovaryx (JE Horizon LLC) en Hugging Face. No se trata de un modelo de lenguaje en si, sino de un binario compilado con Nuitka para Windows x86-64 que actua como envoltorio HTTP local alrededor de nueve especialistas de texto Qovaryx de aproximadamente 50 millones de parametros cada uno. El repositorio conserva el ejecutable `q_office_suite.exe`, su fichero de checksum y un `config.json` con la configuracion del build fechado el 2 de junio de 2026.

El artefacto expone (segun la documentacion historica) rutas HTTP en localhost como `/health`, `/specialists`, `/ask` y `/run/{specialist}` sobre el puerto por defecto 8788, y enruta peticiones a especialistas especializados: Q-FinCite, Q-Invoice, Q-CmdSafe, Q-ToolCall, Q-SheetExtract, Q-DocCite, Q-Meeting, Q-Triage y Q-Coder. Los pesos y tokenizadores no se incluyen en este repositorio: deben suministrarse por separado desde los checkpoints correspondientes.

Su relevancia actual es fundamentalmente documental. El autor lo marca explicitamente como archivado a fecha de diciembre de 2026, sin instalador activo, sin SLA de soporte y sin plan de release. Ademas, aclara que la aplicacion Qovaryx distribuida en Microsoft Store (version 3.1.22.0) es un rebalanceador determinista de carteras ETF sin IA y no esta relacionada con este runtime. Cualquier uso en produccion debe considerar que el comportamiento, la seguridad y las dependencias no han sido recertificados para builds modernos de Windows.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Envoltorio HTTP local compilado (Nuitka) sobre nueve especialistas de texto Qovaryx de ~50M; arquitectura interna de los especialistas no disponible |
| Parametros totales | ~50M por especialista (nueve especialistas); total agregado no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 en metadatos; la prosa historica menciona codigo de dispatch propietario; revisar terminos antes de redistribuir |
| Formato de pesos | binario ejecutable Windows x86-64 (`q_office_suite.exe`) mas `config.json`; pesos y tokenizadores no incluidos |
| Tamano del repositorio | 2.0 GB |
| Plataforma | Windows x86-64 (build Nuitka fechado 2026-06-02) |
| Puerto por defecto | 8788 (localhost) |
| Estado | Archivado (referencia historica, sin soporte) |

## Arquitectura y entrenamiento

Este repositorio no contiene un modelo entrenado, sino un artefacto de empaquetado: un ejecutable compilado con Nuitka que envuelve una capa HTTP local y un enrutador de especialistas. Segun `config.json`, el binario registra nueve especialistas (`Q-FinCite`, `Q-Invoice`, `Q-CmdSafe`, `Q-ToolCall`, `Q-SheetExtract`, `Q-DocCite`, `Q-Meeting`, `Q-Triage`, `Q-Coder`) cada uno de aproximadamente 50M de parametros. El codigo fuente del entrypoint y el paquete Python `bleeding_edge.model.decoder` no se incluyen como libreria importable dentro del binario compilado.

No se proporciona informacion sobre la arquitectura interna de los especialistas (tipo de transformer, atencion, tokenizador), el volumen o composicion de los datos de entrenamiento, ni si se aplicaron tecnicas de RLHF, DPO u otras. El checkpoint posterior `Q-RAG-50M-Sovereign` se menciona como release separado y no forma parte de este artefacto. La unica innovacion tecnica documentada es el patron de enrutamiento por especialista estrecho sobre HTTP local, sin detalles adicionales sobre decodificacion especulativa, atencion lineal u otras optimizaciones.

## Capacidades

- Enrutamiento de peticiones a nueve especialistas de texto estrechos via HTTP local en el puerto 8788.
- Extraccion estructurada de datos (Q-SheetExtract para hojas de calculo, Q-Invoice para facturas).
- Citacion y extraccion documental (Q-FinCite, Q-DocCite).
- Clasificacion y triaje (Q-Triage).
- Soporte de tool calling / function calling (Q-ToolCall).
- Verificacion de seguridad de comandos (Q-CmdSafe).
- Generacion de codigo (Q-Coder).
- Procesamiento de reuniones (Q-Meeting).
- Rutas HTTP documentadas historicamente: `/health`, `/specialists`, `/ask`, `/run/{specialist}`.
- Capacidades multilingues: solo ingles declarado.
- Capacidades de vision, audio o thinking mode: no disponibles.

## Casos de uso

- Extraccion de datos de facturas: usar Q-Invoice para convertir documentos de facturacion en campos estructurados dentro de un pipeline contable local, aprovechando el enrutamiento HTTP del runtime.
- Triaje de tickets de soporte: Q-Triage puede clasificar y enrutar incidencias entrantes a colas adecuadas, con el runtime actuando como servicio local sin dependencia de la nube.
- Verificacion de comandos en automatizacion: Q-CmdSafe permite validar comandos antes de ejecutarlos en scripts de operaciones, reduciendo el riesgo de ejecuciones destructivas.
- Asistencia en generacion de codigo: Q-Coder puede generar fragmentos de codigo en flujos de desarrollo internos, siempre que se suministren los pesos del checkpoint correspondiente.
- Extraccion de hojas de calculo: Q-SheetExtract permite extraer tablas y campos de hojas de calculo para integracion en bases de datos o informes.
- Citacion documental: Q-DocCite y Q-FinCite pueden generar referencias y extraer citas de documentos para revisiones internas o auditorias.
- Integracion de tool calling en agentes locales: Q-ToolCall permite construir agentes que invoquen funciones externas desde un servicio HTTP en localhost.
- Referencia historica de investigacion: el artefacto sirve como registro reproducible de un patron de empaquetado Nuitka para despliegue de especialistas en Windows.

## Benchmarks y rendimiento

La model card no publica benchmarks estandar (MMLU, HumanEval, GSM8K u otros). Solo se documentan evaluaciones internas sobre fixtures estrechos por especialista, con intervalos de confianza exactos de Clopper-Pearson bilaterales al 95%:

| Especialista | Tamano de muestra (n) | IC 95% exacto |
|---|---|---|
| Q-SheetExtract | 37 | [0.905, 1.000] |
| Q-Coder | 53 | [0.933, 1.000] |
| Resto (siete especialistas) | 60 cada uno | [0.940, 1.000] |

El autor advierte explicitamente que estos fixtures pequenos no establecen fiabilidad de extremo a extremo ni preparacion para produccion, y que el campo `"ci_lower": 1.0` en los recibos historicos `release.json` proviene de un bootstrap de varianza cero sobre `k = n` y debe ignorarse. No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El runtime no incluye pesos; los requisitos dependen de los checkpoints Q-* suministrados por separado (cada especialista es de ~50M de parametros, lo que en teoria cabria en GPU consumer, pero no se confirma en la documentacion).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: no confirmada; el artefacto esta compilado para Windows x86-64 y no especifica backend de inferencia.
- Opciones de despliegue: el binario `q_office_suite.exe` se ejecuta directamente en Windows x86-64; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: las afirmaciones historicas de "menos de un segundo en hardware arbitrario" y "menos de 1 GB de RAM para toda la suite" fueron retiradas por el autor y no deben citarse.
- Estado de soporte: archivado, sin instalador activo ni SLA.

## Comparativa con modelos similares

No disponible. Este artefacto no es un modelo de lenguaje comparable directamente con LLMs estandar; es un runtime de enrutamiento sobre especialistas estrechos de ~50M. No se han identificado en la informacion proporcionada alternativas equivalentes de empaquetado Nuitka con enrutamiento multi-especialista.

## Limitaciones y advertencias

- Artefacto archivado: sin instalador activo, sin SLA de soporte y sin plan de release; no apto para produccion.
- El comportamiento de los endpoints, la seguridad y las dependencias no han sido recertificados para builds modernos de Windows.
- Los pesos y tokenizadores no estan incluidos; deben obtenerse por separado desde los checkpoints bajo `tjarvis91`.
- Inconsistencia de licencia: metadatos Apache-2.0 frente a prosa historica que menciona codigo de dispatch propietario; revisar terminos antes de redistribuir.
- Solo ingles declarado; sin soporte multilingue documentado.
- Riesgo de alucinacion inherente a los especialistas de texto, no mitigado en la documentacion.
- Las salidas de clasificacion o extraccion de cualquier checkpoint Q-* no constituyen asesoramiento financiero, recomendacion de inversion ni senal de trading.
- Las evaluaciones internas usan muestras muy pequenas (n entre 37 y 60) con intervalos de confianza amplios; no extrapolables a fiabilidad de aplicacion.
- El campo `"ci_lower": 1.0` en `release.json` historicos es artefacto de bootstrap de varianza cero y debe ignorarse.
- La aplicacion Qovaryx 3.1.22.0 de Microsoft Store es un rebalanceador ETF determinista sin IA y no guarda relacion con este runtime.
- El checkpoint `Q-RAG-50M-Sovereign` es un release separado y no forma parte de este artefacto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Qovaryx/q-office-suite-runtime
- Revision archivada: https://huggingface.co/Qovaryx/q-office-suite-runtime/tree/6079a3837348454ddcd8f5606435d764a5ed1222
- Checkpoints de especialistas: https://huggingface.co/tjarvis91
- Coleccion JE Horizon Research: https://huggingface.co/collections/Qovaryx/je-horizon-research-6b1c996092de2f0b69077b48
- Papers de investigacion JE Horizon: https://jehorizon.com/research/
- Resumenes y citas en GitHub: https://github.com/jarvist0254/research
- Notas de investigacion exploratoria: https://github.com/thron-j/qovaryx-ai-research
- Registro de superficies y autoridad: https://jehorizon.com/status/
- Rebalanceador ETF Qovaryx (no relacionado): https://jehorizon.com/qovaryx/
- Metodologia del rebalanceador: https://jehorizon.com/qovaryx/methodology/
- Informacion de la empresa: https://jehorizon.com/llms.txt
- Comunidad Discord (best-effort, sin soporte): https://discord.gg/PtuHZDv5ju
- Soporte oficial: support@jehorizon.com
