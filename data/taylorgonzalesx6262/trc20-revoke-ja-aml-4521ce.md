# taylorgonzalesx6262/trc20-revoke-ja-aml-4521ce

## Resumen

El identificador `taylorgonzalesx6262/trc20-revoke-ja-aml-4521ce` no corresponde a un modelo de aprendizaje automatico en sentido estricto: la model card publicada describe una especificacion de herramienta de auditoria de solo lectura para direcciones TRON y aprobaciones de tokens TRC-20 (con enfasis en USDT), orientada a la evaluacion de riesgo AML y a la deteccion de permisos de gasto ilimitados. El autor es el usuario de Hugging Face `taylorgonzalesx6262`, y el contenido esta redactado en japones (etiqueta de idioma `ja`).

No se declara arquitectura neuronal, numero de parametros, ventana de contexto, corpus de entrenamiento ni proceso de alineacion. El repositorio funciona como punto de entrada documental que redirige a un servicio web externo (`trcrevokecheck.com`) para ejecutar los escaneos descritos: validacion de direcciones Base58 con prefijo T, comprobacion de recursos de red (Energy, Bandwidth, TRX), evaluacion de riesgo AML y listado de allowances activos.

Su relevancia practica es acotada: no es un componente desplegable para inferencia, sino material de referencia sobre un flujo de auditoria previa a transacciones en la red TRON. Cualquier evaluacion tecnica debe tratarlo como documentacion de producto, no como un modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (no se declara arquitectura de red neuronal) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Japones (`ja`) |
| Licencia | MIT |
| Formato de pesos | No disponible (no hay artefactos de pesos en la informacion proporcionada) |

## Arquitectura y entrenamiento

La informacion proporcionada no describe ninguna arquitectura de modelo (transformer, MoE, SSM ni hibrida), ni datos de entrenamiento, ni tecnicas de alineacion como RLHF o DPO. La model card se limita a especificar un procedimiento de auditoria sobre datos publicos de la cadena TRON: verificacion de direcciones de 34 caracteres con prefijo T en formato Base58, comprobacion del estado de activacion de la cuenta y de sus saldos de TRX, Energy y Bandwidth, evaluacion de riesgo AML frente a etiquetas de alto riesgo y direcciones sancionadas, y enumeracion de allowances de tokens TRC-20 con deteccion de aprobaciones ilimitadas.

El unico elemento tecnico diferencial declarado es el caracter de solo lectura del analisis: se afirma que no se requieren claves privadas ni frases semilla, y que unicamente se consultan datos on-chain publicos. La model card incluye ademas una advertencia explicita de no introducir frases semilla de 12 o 24 palabras en la herramienta.

## Capacidades

- Validacion de formato y activacion de direcciones TRON (Base58, prefijo T, 34 caracteres).
- Consulta de recursos de red: Energy, Bandwidth y saldo de TRX.
- Evaluacion de riesgo AML con puntuacion de riesgo y deteccion de USDT contaminado segun la descripcion del autor.
- Listado de allowances TRC-20 activos y deteccion de aprobaciones ilimitadas (unlimited approval).
- Comprobacion de ajustes de permisos de cuenta y flags de multifirma (pre-scan).
- Generacion de texto explicativo y seccion de preguntas frecuentes en japones.
- No se declara soporte de tool calling, function calling, razonamiento multi-paso, agentes, vision, audio ni modo de pensamiento.

## Casos de uso

- Revision previa a una transferencia P2P u OTC de USDT: el flujo descrito permite consultar la direccion de la contraparte antes de aceptar fondos, con el objetivo de reducir el riesgo de que el USDT recibido quede bloqueado o restringido en un exchange.
- Auditoria periodica de aprobaciones de tokens: enumerar los contratos con allowance activa sobre una wallet y localizar permisos ilimitados heredados de dApps ya no utilizadas, para proceder despues a su revocacion desde la propia wallet.
- Deteccion temprana de configuraciones de permisos anomales: el pre-scan de flags de multifirma y permisos de cuenta sirve para identificar indicios de secuestro de cuenta o de firmas no autorizadas.
- Verificacion de estado operativo de una cuenta TRON: comprobar activacion, saldo de TRX y disponibilidad de Energy y Bandwidth antes de ejecutar transferencias o interacciones con contratos, para anticipar el coste en comisiones.
- Soporte a equipos de cumplimiento en exchanges o pasarelas de pago: usar la evaluacion de riesgo AML como primera capa de triaje sobre direcciones de deposito, siempre acompanada de herramientas de cumplimiento formales.
- Documentacion interna de procedimientos de seguridad para usuarios japoneses: la model card y su FAQ sirven como material formativo sobre allowances ilimitadas y buenas practicas de revocacion.
- Integracion en un flujo de revision manual: el enlace externo puede incorporarse como paso de comprobacion en un checklist operativo antes de autorizar retiradas o pagos en TRC-20.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; no se distribuyen pesos ni artefactos de modelo.
- GPU recomendadas: no disponible; no aplica al contenido descrito.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponibles; la funcionalidad descrita se ejecuta en un servicio web externo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | Este repositorio | Modelo de lenguaje tipico (referencia generica) | Herramienta de auditoria on-chain (referencia generica) |
|---|---|---|---|
| Parametros | No disponible | Variable | No aplica |
| Contexto | No disponible | Variable | No aplica |
| Pesos descargables | No | Si | No |
| Licencia | MIT | Variable | Variable |
| Ejecucion local | No | Si | No |
| Funcion principal | Documentacion de auditoria TRC-20 y AML | Generacion de texto | Analisis de blockchain |

No se dispone de comparativas concretas con modelos o herramientas equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de aprendizaje automatico: no hay pesos, arquitectura ni proceso de entrenamiento documentados, por lo que no puede evaluarse con metricas de modelos.
- La funcionalidad descrita depende de un servicio web externo (`trcrevokecheck.com`), cuya disponibilidad, precision y politicas de datos no se detallan.
- La evaluacion de riesgo AML descrita es heuristica y no constituye asesoramiento financiero, legal ni de cumplimiento, segun la propia advertencia de la model card.
- Riesgo de alucinacion no aplicable en sentido estricto, pero si riesgo de falsos positivos o negativos en la puntuacion de riesgo y en la deteccion de direcciones sancionadas, al no documentarse las fuentes de las listas utilizadas.
- El contenido esta unicamente en japones (`ja`), lo que limita su uso por parte de equipos no japoneses.
- La licencia MIT permite uso comercial, pero no cubre las condiciones de uso del servicio externo enlazado.
- El repositorio registra 0 descargas y 0 likes, y la fecha de creacion indicada es 2026-12-17, lo que impide verificar su trayectoria o mantenimiento.
- Riesgo de seguridad operativa: cualquier flujo que solicite frases semilla o claves privadas debe considerarse fraudulento; la model card advierte explicitamente de no introducirlas.

## Enlaces

- Hugging Face: https://huggingface.co/taylorgonzalesx6262/trc20-revoke-ja-aml-4521ce
- Servicio externo enlazado en la model card: https://trcrevokecheck.com/ja/?s=hf&c=aml
