# riley-carter-427103/tron-prescan-ru-revoke-c63c14

## Resumen

Este repositorio de Hugging Face, publicado por el usuario `riley-carter-427103` bajo el identificador `tron-prescan-ru-revoke-c63c14`, no contiene un modelo de inteligencia artificial en el sentido tecnico habitual. Se trata de un espacio documental en ruso que describe un "manual de pre-escaneo" para la red TRON, centrado en la revision y revocacion de aprobaciones (approve) de tokens USDT TRC-20 y en la evaluacion de riesgo AML de direcciones publicas. El contenido es una especificacion de telemetria de solo lectura sobre el registro publico de TRON, con enlaces a un servicio externo (`troncheckhub.com`) que ofrece las comprobaciones descritas.

La ficha se redacta igualmente siguiendo la estructura obligatoria, pero debe quedar claro desde el inicio que no existen parametros, arquitectura ni pesos asociados: el repositorio carece de pipeline declarado, no tiene descargas ni likes, y las etiquetas (`tron`, `trc20`, `usdt`, `wallet-inspector`, `onchain-telemetry`, `public-ledger`) apuntan a contenido de tipo documental o de utilidad on-chain, no a un modelo entrenado. Cualquier uso como "modelo" seria incorrecto; su relevancia practica se limita a la guia operativa que describe para auditar permisos TRC-20 y perfiles AML de direcciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no contiene un modelo; es documentacion de pre-escaneo on-chain) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ru (ruso) |
| Licencia | MIT |
| Formato de pesos | no disponible (no se publican pesos ni artefactos de modelo) |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni proceso de entrenamiento asociado. El repositorio contiene una model card en ruso que describe un procedimiento de pre-escaneo para la red TRON: verificacion de direcciones Base58 con prefijo T (34 caracteres), consulta de recursos de red (Energy, Bandwidth, TRX), cribado AML de USDT TRC-20, listado de permisos `transferFrom` activos de contratos TRC-20 y revision de pesos de claves `owner` y `active` en configuraciones de multifirma.

No se documentan conjuntos de datos, tokens de entrenamiento, tecnicas de alineacion (RLHF, DPO) ni innovaciones tecnicas propias de un modelo. La unica "innovacion" descrita es operativa: un flujo de solo lectura que no solicita claves privadas ni frases semilla, y que separa la fase de diagnostico de la fase de firma en cartera para revocar aprobaciones concretas.

## Capacidades

- No es un modelo generativo: no produce texto, codigo ni razonamiento.
- Documenta una consola de pre-escaneo con cuatro comprobaciones: ADDR (validez Base58, activacion de cuenta, balance TRX, Energy y Bandwidth), AML (riesgo de USDT TRC-20 por historial de transferencias), TRC-20 (permisos `transferFrom` activos, con resaltado de limites ilimitados) y PRE-SCAN (pesos de claves `owner` y `active` para detectar multifirma o suplantacion de permisos).
- No soporta tool calling, function calling ni agentes multi-paso en el sentido de un LLM.
- Capacidad multilingue limitada al ruso en la documentacion.
- No dispone de modo de razonamiento, vision, audio ni etiquetas think.

## Casos de uso

- Auditoria de aprobaciones TRC-20: el flujo descrito permite listar los contratos con permiso `transferFrom` sobre USDT del usuario y localizar aprobaciones ilimitadas, para revocarlas desde la cartera antes de que un contrato comprometido pueda extraer fondos.
- Cribado AML previo a operaciones P2P u OTC: la evaluacion de riesgo de USDT TRC-20 ayuda a descartar contrapartes vinculadas a sanciones, mezcladores, exploits o clusters OTC de alto riesgo antes de aceptar fondos.
- Verificacion de direcciones antes de transferir: la comprobacion de suma de control Base58, activacion de cuenta y recursos disponibles evita envios fallidos o con quema innecesaria de TRX.
- Revision de configuracion de multifirma: la inspeccion de pesos de claves `owner` y `active` sirve para detectar cambios no autorizados en los permisos de firma de una cuenta.
- Formacion y concienciacion de usuarios: el manual en ruso puede usarse como material divulgativo sobre riesgos de las aprobaciones ilimitadas en TRC-20.
- Integracion en flujos de soporte: un equipo de atencion a usuarios de una cartera o exchange puede remitir a este procedimiento para que el usuario diagnostique sus permisos antes de contactar con soporte.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No aplica: el repositorio no contiene pesos ni artefactos de inferencia, por lo que no requiere VRAM ni GPU.
- No hay despliegue posible con vLLM, llama.cpp, Ollama ni TGI, ya que no existe un modelo que servir.
- El unico "requisito" es un navegador para acceder al servicio externo enlazado en la model card (`troncheckhub.com`), cuya infraestructura y disponibilidad no se detallan.
- No se proporcionan datos de latencia ni throughput.

## Comparativa con modelos similares

No disponible. No existe una categoria de "modelos" comparable para este repositorio, ya que no es un modelo de IA. Como referencia de contenido funcional, podria compararse con herramientas de analisis on-chain como Etherscan o Tronscan (exploradores publicos) o con servicios de cribado AML como Chainalysis o TRM Labs, pero no se dispone de datos en la informacion proporcionada para establecer una comparativa tecnica rigurosa.

| Alternativa | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tron-prescan-ru-revoke-c63c14 | Documentacion de pre-escaneo TRON | no disponible | no disponible | MIT | Repositorio HF publico |
| Tronscan | Explorador de bloques TRON | no aplica | no aplica | no disponible | Servicio web publico |
| Etherscan | Explorador de bloques Ethereum | no aplica | no aplica | no disponible | Servicio web publico |
| Chainalysis / TRM Labs | Cribado AML on-chain | no aplica | no aplica | Comercial | Servicio de pago |

## Limitaciones y advertencias

- No es un modelo de IA: no debe evaluarse ni desplegarse como tal; las etiquetas de Hugging Face pueden inducir a confusion.
- El contenido es un manual en ruso que promociona un servicio externo (`troncheckhub.com`); no hay verificacion independiente de la exactitud de sus afirmaciones ni de la seguridad del sitio enlazado.
- Riesgo de phishing o de servicios de terceros: aunque el texto insiste en no introducir frases semilla ni claves privadas, el enlace a un dominio externo debe tratarse con cautela y verificarse antes de usarlo.
- El repositorio no incluye codigo, pesos ni pruebas; su valor tecnico depende enteramente de la documentacion y del servicio referenciado.
- La licencia MIT cubre el contenido del repositorio, pero no necesariamente el servicio externo ni sus datos.
- Sesgos, alucinaciones y limitaciones de contexto no aplican al no existir un modelo generativo; si se usa como fuente de informacion, debe contrastarse con documentacion oficial de TRON y de los proveedores de USDT.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso ni de validacion por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/riley-carter-427103/tron-prescan-ru-revoke-c63c14
- Servicio externo enlazado en la model card: https://troncheckhub.com/ru/?s=hf&c=revoke
