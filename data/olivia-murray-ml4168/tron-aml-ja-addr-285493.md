# olivia-murray-ml4168/tron-aml-ja-addr-285493

## Resumen

`olivia-murray-ml4168/tron-aml-ja-addr-285493` es un repositorio de Hugging Face que, pese a su identificador y a su empaquetado como activo de la plataforma, no contiene un modelo de lenguaje: la model card describe una especificación de telemetría de solo lectura para inspeccionar direcciones TRON (formato Base58 con prefijo T), su estado de activación, saldos de TRX, Energy y Bandwidth, así como una puntuación de riesgo AML sobre USDT TRC-20 y las aprobaciones (allowances) vigentes de tokens TRC-20.

El autor publica el material en japonés (`language: ja`) bajo licencia MIT, con etiquetas como `tron`, `trc20`, `usdt`, `wallet-inspector`, `onchain-telemetry` y `public-ledger`. El contenido es fundamentalmente documental y promocional: enlaza a un servicio externo (`tronaddrcheck.com`) donde se ejecutaría la comprobación real, y no incluye pesos, arquitectura de red neuronal ni pipeline de inferencia declarado.

Su relevancia es acotada: resulta útil como referencia de los campos que conviene revisar antes de recibir USDT TRC-20 (activación de cuenta, recursos de red, permisos de gasto ilimitados, configuración de multifirma y etiquetas de riesgo), pero no es un artefacto desplegable para tareas de generación de texto, código o razonamiento. Cualquier evaluación como modelo de IA debe descartarse: no hay parámetros, contexto ni formato de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: el repositorio no contiene un modelo neuronal; es una especificación de telemetría de solo lectura sobre la cadena TRON |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ja (japonés), según el campo `language` de la model card |
| Licencia | MIT |
| Formato de pesos | no disponible (no se publican pesos; el contenido es documental) |

## Arquitectura y entrenamiento

No hay arquitectura de modelo que describir. La model card define un conjunto de comprobaciones sobre datos públicos de la cadena TRON: validación del formato de dirección Base58 con prefijo T (34 caracteres), consulta del estado de activación de la cuenta, saldo de TRX, recursos de Energy y Bandwidth, evaluación de riesgo AML de USDT TRC-20 (etiquetas de alto riesgo, direcciones sancionadas y trazabilidad de fondos sospechosos), listado de allowances de contratos externos sobre tokens TRC-20 (incluidas aprobaciones ilimitadas) y detección de cambios de permisos o configuración de multifirma.

No se documenta ningún proceso de entrenamiento, conjunto de datos, ajuste por RLHF/DPO ni innovación técnica de inferencia. La única garantía operativa declarada es que todas las consultas son de solo lectura sobre el libro público y no requieren clave privada ni frase semilla; la ejecución efectiva del análisis se delega en el sitio externo enlazado en la propia model card.

## Capacidades

- Validación de direcciones TRON en formato Base58 con prefijo T de 34 caracteres.
- Consulta del estado de activación de la cuenta y del saldo de TRX.
- Consulta de recursos de red: Energy y Bandwidth disponibles.
- Puntuación de riesgo AML para USDT TRC-20, con señales de etiquetas de alto riesgo, direcciones sancionadas y rutas de fondos sospechosas.
- Enumeración de allowances de tokens TRC-20 concedidas a contratos externos, incluida la detección de aprobaciones ilimitadas.
- Comprobación previa de configuración de permisos y multifirma de la cuenta.
- Operación de solo lectura: no requiere clave privada ni frase semilla.
- No se declaran capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes.

## Casos de uso

- Verificación previa a una transferencia P2P u OTC de USDT TRC-20: comprobar el riesgo AML de la dirección contraparte antes de aceptar el pago reduce la probabilidad de recibir fondos con historial que provoque bloqueos en exchanges.
- Auditoría de allowances en una wallet propia: revisar qué contratos tienen permiso de gasto sobre USDT y detectar aprobaciones ilimitadas para revocarlas manualmente desde la wallet.
- Diagnóstico de una dirección recién creada: confirmar si la cuenta está activada y si dispone de TRX, Energy y Bandwidth suficientes antes de intentar una transferencia.
- Revisión de seguridad de cuentas de tesorería: detectar cambios de permisos o configuración de multifirma que puedan indicar un compromiso de la cuenta.
- Due diligence en integraciones de pago con criptoactivos: incorporar la lista de comprobaciones (formato, activación, AML, allowances) como checklist en el procedimiento de alta de direcciones de cobro.
- Soporte a equipos de cumplimiento: usar la especificación de campos como base para definir qué señales de riesgo se registran en un informe interno antes de operar con una contraparte.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el repositorio no contiene pesos ni requiere GPU.
- GPU recomendadas: no aplica.
- Ejecución en GPU de consumo: no aplica.
- Opciones de despliegue: no disponibles; la model card remite a un servicio web externo (`tronaddrcheck.com`) para realizar las comprobaciones.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | tron-aml-ja-addr-285493 | Modelos de lenguaje (referencia genérica) | Herramientas de análisis on-chain |
|---|---|---|---|
| Naturaleza | Especificación documental de telemetría TRON | Red neuronal con pesos publicados | Servicios o scripts de consulta de cadena |
| Parámetros | no disponible (no es un modelo) | Variable según familia | No aplica |
| Contexto | no disponible | Variable según familia | No aplica |
| Licencia | MIT | Variable | Variable |
| Despliegue local | No | Sí, según formato de pesos | Depende de la herramienta |

No se identifican en la información proporcionada modelos comparables concretos de la misma categoría; la comparativa se limita a señalar que este repositorio no es equiparable a un modelo de lenguaje desplegable.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni código de inferencia: no puede ejecutarse como modelo.
- Las comprobaciones descritas se realizan en un servicio externo enlazado en la model card; no hay garantía de disponibilidad, exactitud ni independencia de ese servicio.
- La puntuación AML es una señal heurística y no constituye asesoramiento financiero, legal ni de cumplimiento, tal como advierte la propia model card.
- La documentación está únicamente en japonés, lo que limita su uso para equipos no japoneses.
- Riesgo de phishing o de exposición de datos si el usuario introduce frases semilla o claves privadas en herramientas de terceros; la model card insiste en no hacerlo.
- El identificador del repositorio y las etiquetas pueden llevar a confundirlo con un modelo de IA; conviene no incluirlo en catálogos de modelos evaluables.
- Sin descargas ni likes registrados en el momento de la consulta, lo que impide validar su uso real por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/olivia-murray-ml4168/tron-aml-ja-addr-285493
- Servicio externo enlazado en la model card: https://tronaddrcheck.com/ja/?s=hf&c=addr
