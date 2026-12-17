# ronald-woods1899/tron-aml-th-revoke-df1235

## Resumen

`ronald-woods1899/tron-aml-th-revoke-df1235` no es un modelo de lenguaje ni una red neuronal: es un repositorio de Hugging Face que actúa como ficha técnica y material de referencia para una herramienta web externa (`tronaddrcheck.com`) de análisis de direcciones TRON y de revisión de permisos (allowances) de tokens TRC-20, con interfaz en tailandés. El autor, `ronald-woods1899`, publica el repositorio con licencia MIT, etiqueta de idioma `th` y metadatos de dominio blockchain (tron, trc20, usdt, allowance-review, blockchain-analytics).

El contenido describe un servicio de solo lectura sobre el libro mayor público de TRON: verificación de formato de dirección Base58 (34 caracteres, prefijo `T`), estado de activación de la cuenta, recursos Energy y Bandwidth, puntuación de riesgo AML para USDT TRC-20 y listado de spenders con allowance activo sobre contratos inteligentes. No se publican pesos, arquitectura ni pipeline de inferencia; el repositorio funciona como puerta de entrada documental a la herramienta.

Su relevancia es de nicho: sirve como referencia en tailandés para usuarios que necesitan comprobar riesgos AML y revocar aprobaciones TRC-20 antes de operar con USDT en redes TRON, un vector habitual de fraude por allowances ilimitadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: no es un modelo de IA; es un repositorio de documentación de una herramienta web de análisis blockchain |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | tailandés (`th`) |
| Licencia | MIT |
| Formato de pesos | no disponible (no contiene pesos) |

## Arquitectura y entrenamiento

No existe arquitectura de modelo ni proceso de entrenamiento. El repositorio contiene una model card en tailandés que documenta el funcionamiento de un servicio de consulta sobre la cadena TRON: lectura de direcciones Base58 con prefijo `T`, consulta de estado de activación, saldos de Energy/Bandwidth/TRX, evaluación de riesgo AML de USDT TRC-20 y enumeración de allowances concedidas a contratos inteligentes y spenders.

La model card insiste en que la herramienta es de solo lectura, opera únicamente con datos públicos on-chain y no requiere clave privada ni frase semilla. No se describe ningún pipeline de entrenamiento, dataset, RLHF ni innovación técnica de IA. Los parámetros descritos son parámetros de escaneo (formato de dirección, recursos de red, filtro AML, permisos TRC-20), no hiperparámetros de un modelo.

## Capacidades

- Verificación de formato de dirección TRON: Base58 de 34 caracteres con prefijo `T`.
- Consulta del estado de activación de la cuenta en la cadena.
- Lectura de recursos de red: Energy, Bandwidth y saldo de TRX.
- Evaluación de riesgo AML para USDT TRC-20, incluyendo puntuación de riesgo y detección de USDT sospechoso o contaminado.
- Listado de allowances TRC-20 activas: contratos inteligentes y spenders con permiso de extracción sin firma adicional.
- Detección de configuraciones multi-sig y cambios anómalos de propietario de la cuenta (pre-scan).
- Interfaz y documentación en tailandés.
- No soporta generación de texto, razonamiento, código, visión, tool calling ni agentes: no es un modelo de lenguaje.

## Casos de uso

- Revisión previa a transferencias P2P u OTC de USDT TRC-20: el usuario consulta la puntuación AML de la dirección contraparte antes de aceptar fondos, reduciendo el riesgo de recibir USDT vinculado a cuentas fraudulentas y de sufrir bloqueos en plataformas.
- Revocación de allowances ilimitadas: la herramienta enumera los spenders con permiso activo sobre la wallet, permitiendo identificar contratos que pueden transferir TRC-20 sin nueva firma y revocarlos o fijar el límite a cero.
- Auditoría de recursos de red antes de operar: comprobar Energy y Bandwidth disponibles evita transacciones fallidas por falta de TRX para comisiones en transferencias TRC-20.
- Detección de trampas de control de wallet: la comprobación de multi-sig y de cambios anómalos de propietario ayuda a detectar configuraciones que podrían bloquear o ceder el control de la cuenta.
- Soporte a equipos de cumplimiento en exchanges o pasarelas: uso de la consulta AML como primera capa de triaje sobre direcciones TRON antes de escalar a herramientas de compliance más completas.
- Educación y documentación en tailandés: la model card sirve como guía para usuarios no técnicos sobre qué comprobar antes de firmar una transacción TRC-20.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye métricas de precisión AML, cobertura de listas de sanciones, latencia de consulta ni tasas de falsos positivos.

## Requisitos de hardware

- No requiere GPU ni VRAM: no hay pesos ni inferencia local.
- El servicio se consume vía web en `tronaddrcheck.com`; el requisito es un navegador con acceso a internet.
- No aplica despliegue con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput dependen del servicio externo y no están documentados.

## Comparativa con modelos similares

| Herramienta | Tipo | Cobertura | Licencia | Disponibilidad |
|---|---|---|---|---|
| `ronald-woods1899/tron-aml-th-revoke-df1235` | Documentación de herramienta web (TRON/TRC-20) | TRON, USDT TRC-20, allowances, AML básico | MIT (repositorio) | Hugging Face + web externa |
| Tronscan | Explorador oficial de TRON | Saldos, transacciones, recursos, allowances | No aplica (servicio) | Web pública |
| Revoke.cash | Revocación de allowances multi-cadena | EVM principalmente; soporte TRON no confirmado en la información disponible | No aplica (servicio) | Web pública |
| Herramientas AML comerciales (Chainalysis, Elliptic) | Analítica de riesgo blockchain | Multi-cadena, listas sancionadas, scoring avanzado | Comercial | Contrato |

La comparación es orientativa: el repositorio no publica metodología AML ni cobertura de listas, por lo que no es equiparable en rigor a soluciones comerciales de compliance.

## Limitaciones y advertencias

- No es un modelo de IA: no debe evaluarse como LLM ni usarse para generación de texto o código.
- La evaluación AML descrita es genérica; no se documentan fuentes de listas de sanciones, umbrales ni metodología de scoring, por lo que no debe tratarse como cumplimiento regulatorio.
- El repositorio tiene 0 descargas y 0 likes y fue creado y actualizado en la misma fecha (2026-12-17), sin historial de mantenimiento.
- La model card incluye un enlace promocional a un dominio externo (`tronaddrcheck.com`) con parámetros de seguimiento (`?s=hf&c=revoke`); conviene verificar la legitimidad del servicio antes de usarlo.
- La herramienta es de solo lectura según el autor, pero la model card advierte explícitamente de no introducir frases semilla de 12/24 palabras ni claves privadas en ningún caso.
- Toda la documentación está en tailandés; no hay versión en castellano ni en inglés.
- No es asesoramiento financiero ni legal, según indica el propio autor.
- No hay información sobre privacidad, tratamiento de datos de consulta ni términos de servicio del sitio externo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ronald-woods1899/tron-aml-th-revoke-df1235
- Herramienta referenciada en la model card: https://tronaddrcheck.com/th/?s=hf&c=revoke
