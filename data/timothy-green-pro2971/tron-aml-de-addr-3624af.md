# timothy-green-pro2971/tron-aml-de-addr-3624af

## Resumen

`tron-aml-de-addr-3624af` es un artefacto publicado en Hugging Face por el usuario `timothy-green-pro2971` que, pese a estar registrado como repositorio de modelo, no contiene un modelo de inteligencia artificial: su model card describe una guía de referencia en alemán para la inspección de solo lectura de direcciones TRON (formato Base58 con prefijo T), sus recursos de red (TRX, Energy y Bandwidth) y señales de riesgo AML sobre USDT TRC-20. No se declara arquitectura, número de parámetros, ventana de contexto ni formato de pesos.

El contenido se orienta a la verificación previa a una transacción: validación del formato de dirección, estado de activación en cadena, permisos de gasto (allowances) de contratos TRC-20 y configuración de multi-firma. La model card remite a un servicio externo, `tronaddrcheck.com`, para ejecutar el escaneo, y reitera que la consulta es de solo lectura y no requiere claves privadas ni frases semilla.

Su relevancia es limitada desde el punto de vista de IA open source: no hay pesos, no hay pipeline declarado y el repositorio tiene 0 descargas y 0 likes en el momento de la consulta. Debe tratarse como documentación de una herramienta de análisis on-chain, no como un modelo evaluable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no contiene un modelo de IA; es una guía de referencia) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | de (alemán) |
| Licencia | MIT |
| Formato de pesos | no disponible (no se publican pesos) |

## Arquitectura y entrenamiento

No se ha publicado ninguna arquitectura de red neuronal ni proceso de entrenamiento en la información disponible. El repositorio se limita a un README en alemán con etiquetas (`tron`, `trc20`, `usdt`, `onchain-telemetry`, `public-ledger`, `defi-safety`) y una especificación funcional de parámetros de escaneo: formato de dirección Base58 de 34 caracteres con prefijo T, recursos de red (Energy, Bandwidth, TRX), puntuación de riesgo AML y permisos de gasto TRC-20.

La única "innovación" descrita es operativa, no algorítmica: la consulta se realiza contra el libro público de TRON sin firma ni claves, y el flujo propuesto consta de tres pasos (introducir la dirección T, revisar recursos y señales AML, decidir o revocar allowances desde la propia wallet). No hay datos sobre tokens de entrenamiento, composición del dataset ni técnicas de alineación como RLHF o DPO.

## Capacidades

- Validación del formato de dirección TRON: comprobación de Base58 con prefijo T y longitud de 34 caracteres.
- Consulta del estado de activación de la cuenta en la cadena.
- Lectura de saldos y recursos: TRX, Energy y Bandwidth.
- Evaluación de riesgo AML sobre USDT TRC-20: historial de la dirección, vínculos con direcciones sancionadas, flujos de pago atípicos y USDT previamente marcado.
- Listado de allowances TRC-20 activas o ilimitadas concedidas a contratos inteligentes y direcciones externas.
- Comprobación de permisos de cuenta: owner y active permissions, detección de configuraciones multi-firma inesperadas o derechos de firma transferidos.
- No se declara soporte de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes, modo de pensamiento ni capacidades multilingües más allá del alemán.

## Casos de uso

- Verificación previa a una transferencia P2P u OTC: antes de aceptar un pago en USDT TRC-20, se introduce la dirección del contraparte para revisar su estado de activación, sus recursos y su puntuación de riesgo AML, y así evitar recibir fondos vinculados a direcciones sancionadas.
- Auditoría de allowances en una wallet propia: se listan las autorizaciones de gasto TRC-20 activas o ilimitadas concedidas a contratos y se identifican las que conviene revocar para reducir la superficie de ataque.
- Due diligence de contrapartes en tesorería: un equipo financiero puede comprobar el historial de una dirección T antes de emitir pagos recurrentes, usando las señales de flujos atípicos y vínculos con direcciones sancionadas.
- Revisión de configuración multi-firma: se consultan las owner y active permissions para detectar si los derechos de firma se han compartido o modificado sin autorización.
- Formación y documentación interna: el README sirve como guía en alemán para explicar al equipo qué parámetros revisar antes de operar con TRC-20 y qué significa una allowance ilimitada.
- Integración en un flujo de cumplimiento normativo: el escaneo de solo lectura puede incorporarse como paso previo documentado en procedimientos KYC/AML, dado que no requiere claves privadas ni firma.
- Monitorización de recursos de red: la lectura de Energy y Bandwidth permite estimar si una dirección dispone de recursos suficientes para cubrir las comisiones de una transacción antes de enviarla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el repositorio no contiene pesos ni modelo ejecutable.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no aplica.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponibles; el escaneo descrito se realiza mediante el servicio externo `tronaddrcheck.com`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría, y el artefacto no es un modelo de IA sino una guía de referencia sobre análisis on-chain de TRON.

## Limitaciones y advertencias

- El repositorio no contiene un modelo de IA: no hay pesos, arquitectura ni pipeline declarado, por lo que no puede evaluarse como modelo.
- El contenido está únicamente en alemán (`de`); no se declara soporte de otros idiomas.
- La funcionalidad real depende de un servicio externo (`tronaddrcheck.com`), no del repositorio de Hugging Face; la disponibilidad y el comportamiento del escaneo no están garantizados por el artefacto.
- La model card incluye avisos explícitos de no introducir frases semilla de 12/24 palabras ni claves privadas; cualquier uso que las solicite debe considerarse sospechoso.
- Se declara que el análisis es de solo lectura y sin asesoramiento de inversión, pero no se documentan metodología, fuentes de datos ni umbrales del riesgo AML, lo que impide verificar la fiabilidad de la puntuación.
- Licencia MIT: permite uso comercial y modificación, pero el repositorio no incluye código ni datos sobre los que ejercer esos derechos.
- Riesgo de alucinación y sesgos: no aplica en el sentido habitual al no existir un modelo generativo; el riesgo relevante es la posible inexactitud de las señales AML y de los datos on-chain mostrados por el servicio externo.
- El repositorio registra 0 descargas y 0 likes, sin historial de mantenimiento ni actualizaciones posteriores a su creación.

## Enlaces

- Hugging Face: https://huggingface.co/timothy-green-pro2971/tron-aml-de-addr-3624af
- Servicio externo referenciado en la model card: https://tronaddrcheck.com/de/?s=hf&c=addr
