# stevengonzales235878/trc20-revoke-id-addr-4bc57c

## Resumen

El repositorio `stevengonzales235878/trc20-revoke-id-addr-4bc57c` no contiene un modelo de inteligencia artificial en el sentido habitual (pesos, arquitectura de red neuronal o pipeline de inferencia). Se trata de una model card publicada en Hugging Face que documenta una especificación de telemetría y una herramienta web externa de auditoría de permisos TRC-20 en la red TRON, orientada a validar direcciones Base58, revisar saldos de TRX, Energy y Bandwidth, y detectar aprobaciones ilimitadas de tokens USDT/TRC-20.

El contenido esta redactado en indonesio (`language: id`) y se presenta como material de referencia para inspección previa a transacciones, con enlaces a un dominio externo (`trcrevokecheck.com`) que actúa como interfaz de la herramienta. El repositorio no incluye pesos, tokenizador, configuración de modelo ni código de inferencia; los campos de pipeline y descargas aparecen vacíos o a cero.

Su relevancia actual es limitada desde el punto de vista de IA open source: se trata de un artefacto de documentación asociado a un servicio de análisis on-chain, no de un modelo evaluable con benchmarks, cuantizaciones o requisitos de hardware. La ficha se completa a continuación con los datos disponibles y se marcan explícitamente como "no disponible" todos los parámetros propios de un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no contiene un modelo de IA; es una especificación de telemetría y auditoría TRC-20) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | indonesio (`id`) en la documentación |
| Licencia | MIT |
| Formato de pesos | no disponible (no se publican pesos; el repositorio contiene únicamente la model card) |

## Arquitectura y entrenamiento

No se ha publicado información sobre arquitectura de red neuronal, datos de entrenamiento, número de tokens, composición del dataset ni procesos de ajuste como RLHF o DPO. El repositorio no contiene ficheros de pesos, configuración de modelo ni scripts de entrenamiento o inferencia.

La documentación describe una especificación funcional de auditoría de direcciones TRON: validación de formato Base58 con prefijo `T` (34 caracteres), consulta de estado de activación on-chain, saldos de TRX, Energy y Bandwidth, evaluación de riesgo AML sobre USDT TRC-20, listado de aprobaciones de spender activas y detección de cambios en flags multi-firma. Estas comprobaciones se presentan como operaciones de solo lectura sobre el libro mayor público, sin requerir clave privada ni firma.

## Capacidades

- Validación de formato de direcciones TRON Base58 con prefijo `T` y longitud de 34 caracteres.
- Consulta de estado de activación on-chain de una dirección.
- Lectura de saldos de TRX, Energy y Bandwidth asociados a una dirección.
- Identificación de aprobaciones TRC-20 activas, incluidas aprobaciones ilimitadas concedidas a contratos o spender de terceros.
- Evaluación de riesgo AML sobre fondos USDT TRC-20, con detección de vínculos con direcciones de alto riesgo o USDT contaminado.
- Detección de cambios en permisos de propietario y flags multi-firma.
- Operación en modo de solo lectura, sin manejo de seed phrase ni clave privada.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes, al no tratarse de un modelo de lenguaje.

## Casos de uso

- Auditoría previa a una transferencia P2P u OTC de USDT TRC-20: la herramienta permite revisar el score AML de la contraparte y el historial de riesgo antes de aceptar fondos, reduciendo el riesgo de recibir USDT vinculado a fraude o sanciones.
- Revisión periódica de aprobaciones de tokens: un usuario puede listar los spender con permisos activos sobre su dirección y revocar aquellos concedidos a dApps obsoletas o sospechosas, limitando la exposición ante contratos comprometidos.
- Verificación de suficiencia de recursos de red: antes de enviar tokens TRC-20, la consulta de Energy y Bandwidth permite estimar si será necesario adquirir o delegar recursos para evitar quemar TRX en comisiones.
- Detección de cambios no autorizados en la configuración de la cuenta: la comprobación de flags multi-firma y permisos de propietario sirve para identificar posibles intentos de toma de control de la dirección.
- Integración en flujos de cumplimiento o KYC cripto: equipos de compliance pueden usar la lectura AML como paso previo en procesos de onboarding de contrapartes en operaciones con USDT TRC-20.
- Educación y concienciación de usuarios: la especificación y el flujo de tres pasos (pegar dirección, revisar informe, actuar) sirven como guía para explicar a usuarios no técnicos los riesgos de las aprobaciones ilimitadas.
- Monitorización de direcciones propias: un operador puede automatizar consultas periódicas sobre sus direcciones para detectar nuevas aprobaciones o cambios de estado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio no contiene un modelo evaluable con métricas como MMLU, HumanEval o GSM8K, ni datos de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el repositorio no contiene pesos ni requiere GPU.
- GPU recomendadas: no aplica.
- Ejecución en GPU de consumo: no aplica.
- Opciones de despliegue: no aplica (no hay artefacto de modelo que servir con vLLM, llama.cpp, Ollama o TGI). La funcionalidad descrita se ofrece a través del sitio externo `trcrevokecheck.com`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo de IA y no existen alternativas comparables en la misma categoría dentro de Hugging Face con parámetros, contexto o benchmarks equiparables. Como referencia cualitativa, otras herramientas de auditoría de aprobaciones TRC-20 existen en el ecosistema TRON (por ejemplo, exploradores de bloques con funciones de revocación), pero no se dispone de datos verificables en la información proporcionada para establecer una comparativa técnica.

## Limitaciones y advertencias

- El repositorio no contiene un modelo de IA: no hay pesos, tokenizador ni código de inferencia, por lo que no puede evaluarse ni desplegarse como tal.
- La model card actúa como material promocional de un dominio externo (`trcrevokecheck.com`); conviene verificar la legitimidad y reputación del servicio antes de interactuar con él.
- La documentación está en indonesio, lo que limita su accesibilidad para usuarios hispanohablantes.
- Las afirmaciones sobre capacidades AML y detección de USDT contaminado no vienen acompañadas de metodología, fuentes de datos ni validación independiente en la información disponible.
- La licencia MIT se aplica al contenido del repositorio, pero no queda claro qué cobertura legal tiene el servicio externo enlazado.
- El propio autor advierte de que la herramienta es de solo lectura y no constituye asesoramiento financiero ni legal; cualquier acción de revocación debe ejecutarse desde una wallet de confianza.
- No se debe introducir seed phrase ni clave privada en herramientas de terceros, tal como recuerda la propia documentación.
- El identificador del repositorio incluye un sufijo hexadecimal (`4bc57c`) y la fecha de creación es posterior a la actual, lo que sugiere un artefacto generado automáticamente o de procedencia incierta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/stevengonzales235878/trc20-revoke-id-addr-4bc57c
- Herramienta externa enlazada desde la model card: https://trcrevokecheck.com/id/?s=hf&c=addr
