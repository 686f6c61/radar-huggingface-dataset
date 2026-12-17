# oliviaflores917286/tron-aml-zh-revoke-5e4253

## Resumen

El repositorio `oliviaflores917286/tron-aml-zh-revoke-5e4253` no contiene un modelo de lenguaje entrenado, sino una ficha descriptiva en chino (zh) que documenta un servicio web de consulta de solo lectura sobre la cadena de bloques TRON. El contenido describe una herramienta alojada en `tronaddrcheck.com` que permite verificar direcciones TRON (formato Base58 de 34 caracteres que empieza por T), consultar saldo de TRX, energia y ancho de banda, listar autorizaciones de gasto de contratos TRC-20 (incluidas las de importe ilimitado) y obtener una puntuacion de riesgo AML para direcciones asociadas a USDT TRC-20.

El repositorio se etiqueta con `tron`, `trc20`, `usdt`, `onchain-telemetry`, `public-ledger`, `defi-safety`, `zh` y licencia MIT, con 0 descargas y 0 likes en el momento de la consulta. No existe informacion sobre arquitectura de red neuronal, parametros, contexto, cuantizacion ni pesos, por lo que la ficha se completa indicando "no disponible" en todos los campos propios de un modelo de IA.

Su relevancia es limitada desde el punto de vista de IA open source: se trata de documentacion de una utilidad de analisis on-chain, no de un modelo descargable. Se incluye aqui por aparecer indexado en Hugging Face con el formato de model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de IA; es documentacion de una herramienta de consulta on-chain) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | zh (chino) |
| Licencia | MIT |
| Formato de pesos | no disponible (no se publican pesos) |

## Arquitectura y entrenamiento

No aplica. El repositorio no describe ninguna arquitectura de red neuronal, corpus de entrenamiento, proceso de ajuste (RLHF, DPO u otros) ni innovacion tecnica de inferencia. El contenido es una guia en chino sobre verificacion de direcciones TRON y revocacion de autorizaciones TRC-20, con una tabla de parametros de escaneo (formato de direccion Base58, recursos de red energia/ancho de banda/TRX, puntuacion AML y limites de autorizacion TRC-20).

La unica "arquitectura" descrita es la del servicio web: consultas de solo lectura contra el libro publico de TRON, sin solicitud de clave privada ni frase mnemotecnica, y con cuatro dimensiones de analisis etiquetadas como ADDR (formato y activacion de la direccion), AML (puntuacion de riesgo de USDT TRC-20), TRC-20 (autorizaciones de gasto vigentes) y PRE-SCAN (estructura de multisig y permisos de cuenta).

## Capacidades

- Consulta de solo lectura de direcciones publicas TRON en formato Base58 de 34 caracteres que empieza por T.
- Verificacion del estado de activacion de la cuenta, saldo de TRX y cuotas disponibles de energia y ancho de banda.
- Listado de autorizaciones de gasto de contratos TRC-20 vigentes para una direccion, con marcado de permisos de importe ilimitado.
- Puntuacion de riesgo AML para direcciones, basada en asociacion con etiquetas de alto riesgo, entidades sancionadas y flujos de fondos anomalos.
- Deteccion de estructuras de multisig y cambios de permisos activos en la cuenta.
- No se documenta generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, soporte de agentes ni modo de pensamiento.

## Casos de uso

- Comprobacion previa a una transferencia P2P u OTC: el usuario pega la direccion publica del counterparty y revisa el estado de activacion, el saldo y la puntuacion AML antes de enviar o recibir USDT TRC-20, reduciendo el riesgo de que los fondos queden bloqueados por controles de riesgo en un exchange.
- Auditoria de autorizaciones TRC-20: el propietario de una wallet lista los contratos con permiso de gasto sobre sus tokens USDT y detecta autorizaciones ilimitadas residuales de dApps que ya no utiliza, para revocarlas desde su propia wallet.
- Revision de recursos de red antes de operar: se consultan energia y ancho de banda disponibles para estimar el consumo de TRX en una transferencia o llamada a contrato y evitar transacciones fallidas por falta de recursos.
- Deteccion de cambios de permisos y multisig: un equipo que custodia fondos en una direccion TRON verifica periodicamente que la cuenta no ha sido reconfigurada a multisig o con permisos activos anadidos por terceros.
- Analisis de contrapartes en mesas de compliance: un analista revisa la asociacion de una direccion con etiquetas de sanciones o flujos sospechosos como paso previo a la aprobacion de una operacion.
- Formacion y concienciacion de usuarios: el material en chino sirve como guia didactica sobre por que conviene revocar autorizaciones ilimitadas y por que nunca hay que introducir la frase mnemotecnica en herramientas de terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No aplica: el repositorio no publica pesos ni artefactos de inferencia, por lo que no hay requisitos de VRAM.
- El servicio descrito es una aplicacion web accesible desde navegador; no requiere GPU.
- No hay soporte documentado para vLLM, llama.cpp, Ollama, TGI ni ningun runtime de inferencia.
- No se dispone de datos de latencia ni throughput.

## Comparativa con modelos similares

No disponible. No se identifican modelos de IA comparables porque el repositorio no contiene un modelo de lenguaje. Como referencia funcional, la herramienta descrita se situa en la categoria de exploradores y analiticos de cadena (por ejemplo, exploradores de bloques de TRON o servicios de analisis AML on-chain), pero no se dispone en la informacion proporcionada de comparaciones con productos concretos.

## Limitaciones y advertencias

- El repositorio no contiene un modelo descargable: quien busque pesos, tokenizador o configuracion de inferencia no los encontrara.
- El contenido es una guia promocional de un servicio externo (`tronaddrcheck.com`); la ficha no verifica la exactitud, la metodologia ni la vigencia de las puntuaciones AML que ofrece.
- Las puntuaciones de riesgo AML son heuristicas y pueden generar falsos positivos o falsos negativos; no constituyen asesoramiento legal, financiero ni de cumplimiento, segun la propia advertencia de la model card.
- El material esta unicamente en chino (zh), lo que limita su uso a lectores de ese idioma.
- La licencia MIT cubre el contenido del repositorio, no necesariamente el servicio web enlazado ni sus datos.
- Riesgo de phishing y suplantacion: la model card insiste en no introducir frases mnemotecnicas de 12 o 24 palabras ni claves privadas; cualquier herramienta que las solicite debe considerarse sospechosa.
- La fecha de creacion y actualizacion indicada (diciembre de 2026) y la ausencia total de descargas y likes no permiten evaluar la madurez ni el mantenimiento del proyecto.
- No se documenta ningun sesgo de modelo porque no hay modelo; los sesgos relevantes serian los de las listas de etiquetado de riesgo utilizadas por el servicio, que no se detallan.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/oliviaflores917286/tron-aml-zh-revoke-5e4253
- Servicio enlazado en la model card (version en chino): https://tronaddrcheck.com/zh/?s=hf&c=revoke
