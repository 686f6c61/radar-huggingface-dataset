# stevenevans918179/tron-aml-es-aml-2fdb90

## Resumen

La ficha corresponde al repositorio `stevenevans918179/tron-aml-es-aml-2fdb90`, publicado en Hugging Face con licencia MIT y etiquetado para el idioma espanol. A pesar de su identificador de modelo, la model card no describe un modelo de lenguaje ni una red neuronal: se trata de una especificacion de verificacion de solo lectura para direcciones TRON y analisis AML de tokens USDT TRC-20, con enlace a una herramienta web externa (`tronaddrcheck.com`) que realiza el escaneo.

El contenido cubre cuatro areas de inspeccion sobre la blockchain publica de TRON: validacion de direcciones Base58 con prefijo T, estado de activacion y recursos de red (Energy, Bandwidth, TRX), puntuacion de riesgo AML sobre USDT TRC-20 y enumeracion de permisos de gasto (allowances) concedidos a contratos inteligentes. La model card insiste en que la verificacion es de solo lectura y no solicita claves privadas ni frases semilla.

El repositorio no contiene pesos, configuracion de arquitectura, tokenizador ni artefactos de inferencia. Su relevancia es documental y operativa: actua como punto de entrada en Hugging Face hacia una herramienta externa de pre-escaneo de direcciones TRON, no como un modelo ejecutable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de lenguaje; es una especificacion de verificacion de solo lectura) |
| Parametros totales | no disponible |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | es |
| Licencia | MIT |
| Formato de pesos | no disponible (el repositorio no publica pesos) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre arquitectura de red neuronal, datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF o DPO. El repositorio no contiene ficheros de pesos, configuracion de modelo, tokenizador ni scripts de inferencia. El contenido funcional de la model card se limita a una especificacion de parametros de escaneo de direcciones TRON:

| Parametro de escaneo | Especificacion |
|---|---|
| Formato de direccion | Base58 con prefijo T, 34 caracteres |
| Recursos de red | Energy / Bandwidth / TRX |
| Analisis AML | Puntuacion de riesgo y USDT contaminado |
| Permisos TRC-20 | Autorizaciones activas de gasto (allowances) |

La model card describe tambien una comprobacion PRE-SCAN de indicadores multi-firma y permisos de cuenta, orientada a detectar configuraciones multifirma inesperadas.

## Capacidades

- Validacion del formato de direccion TRON Base58 con prefijo T y 34 caracteres.
- Comprobacion del estado de activacion en cadena de una direccion.
- Consulta de saldos disponibles de TRX, Energy y Bandwidth.
- Evaluacion de exposicion historica a entidades sancionadas y flujos ilicitos en USDT TRC-20, con puntuacion de riesgo.
- Enumeracion de aprobaciones activas o ilimitadas de TRC-20 concedidas a contratos inteligentes y direcciones autorizadas.
- Deteccion de indicadores multi-firma y permisos de cuenta.
- Verificacion de solo lectura: no solicita claves privadas, frases semilla de 12/24 palabras ni firmas.
- No se declaran capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni agentes.

## Casos de uso

- Pre-escaneo de contrapartes en operaciones P2P u OTC: antes de aceptar una transferencia de USDT TRC-20, se consulta la puntuacion AML de la direccion emisora para reducir el riesgo de recibir fondos vinculados a entidades sancionadas y evitar bloqueos posteriores en plataformas de intercambio.
- Auditoria de permisos de gasto en billeteras propias: la enumeracion de allowances activas o ilimitadas permite identificar aprobaciones antiguas concedidas a contratos inteligentes y revocarlas desde la propia billetera.
- Revision de configuracion multifirma: la comprobacion PRE-SCAN de indicadores multi-firma y permisos de cuenta ayuda a detectar modificaciones inesperadas en el control de firma de una cuenta TRON.
- Verificacion previa a la interaccion con contratos inteligentes: la consulta de Energy y Bandwidth disponibles permite estimar si la cuenta cubre el coste de la transaccion antes de firmar.
- Diagnostico de direcciones recien creadas: la comprobacion del estado de activacion en cadena permite distinguir direcciones activas de direcciones nunca usadas antes de enviar fondos.
- Documentacion de cumplimiento interno: la especificacion de parametros de escaneo (formato de direccion, recursos, AML, allowances) sirve como referencia para definir procedimientos de verificacion en equipos que operan con TRC-20.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el repositorio no publica pesos ni artefactos ejecutables.
- GPU recomendadas: no aplica.
- Compatibilidad con GPU de consumo: no aplica.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no aplica; la funcionalidad descrita se presta mediante la herramienta web externa enlazada en la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio no describe un modelo de lenguaje y no se han identificado alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni codigo de inferencia; no puede desplegarse como modelo.
- La model card remite a un dominio externo (`tronaddrcheck.com`) para realizar el escaneo; la disponibilidad y el comportamiento de ese servicio no estan verificados en la informacion proporcionada.
- La propia model card indica que la herramienta es informativa y no constituye asesoramiento financiero.
- La puntuacion AML se basa en datos publicos de la red TRON; no se detalla la metodologia, las fuentes de listas de sanciones ni la fecha de actualizacion de las mismas.
- No se especifica el tratamiento de datos enviados a la herramienta externa ni posibles registros de consultas.
- El repositorio registra 0 descargas y 0 likes, sin historial de mantenimiento ni versionado documentado.
- La licencia MIT cubre el contenido del repositorio, pero no necesariamente el uso del servicio web externo enlazado.
- No se declaran sesgos, riesgos de alucinacion ni limitaciones de contexto o idioma propias de un modelo de lenguaje, al no tratarse de uno.

## Enlaces

- Hugging Face: https://huggingface.co/stevenevans918179/tron-aml-es-aml-2fdb90
- Herramienta de escaneo enlazada en la model card: https://tronaddrcheck.com/es/?s=hf&c=aml
