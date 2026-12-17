# sandra-griffin-426685/tron-prescan-vi-addr-1f338e

## Resumen

El repositorio `sandra-griffin-426685/tron-prescan-vi-addr-1f338e` no contiene un modelo de inteligencia artificial en el sentido habitual (no hay pesos, arquitectura de red neuronal ni pipeline de inferencia). Se trata de una model card en vietnamita que documenta una especificación de lectura de la cadena de bloques TRON: validación de direcciones Base58 con prefijo T, consulta de recursos Energy/Bandwidth/TRX, puntuación de riesgo AML sobre USDT TRC-20 y listado de autorizaciones (allowances) activas de contratos inteligentes.

El contenido es esencialmente material promocional y de documentación de un servicio web externo (`troncheckhub.com`) orientado a la inspección previa de direcciones TRON antes de realizar transferencias. No se describe ningún proceso de entrenamiento, dataset, tokenizador ni formato de pesos.

Por tanto, esta ficha documenta lo que el repositorio contiene realmente y marca como "no disponible" todos los parámetros propios de un modelo de lenguaje, para evitar atribuir capacidades inexistentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no contiene un modelo de IA; es documentación de una herramienta de inspección de cadena TRON) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | vietnamita (vi), según el campo `language` de la model card |
| Licencia | MIT |
| Formato de pesos | no disponible (no se publican pesos ni artefactos de inferencia) |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni proceso de entrenamiento documentado. La model card describe una especificación funcional de una herramienta de solo lectura sobre el libro mayor público de TRON, con cuatro bloques de comprobación: formato de dirección Base58 con prefijo T (34 caracteres), estado de activación de la cuenta y recursos Energy/Bandwidth, puntuación de riesgo AML para USDT TRC-20 y detección de autorizaciones abiertas de contratos inteligentes o spender.

Tampoco se documentan datasets, número de tokens, técnicas de alineación (RLHF, DPO) ni innovaciones de inferencia como decodificación especulativa o atención lineal. El campo `pipeline` aparece como no disponible y el repositorio registra 0 descargas y 0 likes en el momento de la consulta.

## Capacidades

- Ninguna capacidad de generación de texto, razonamiento, código, matemáticas o visión: el repositorio no incluye un modelo ejecutable.
- La model card enumera funcionalidades de la herramienta referenciada, no del repositorio: validación de direcciones TRON, consulta de Energy/Bandwidth, evaluación de riesgo AML sobre USDT TRC-20 y listado de autorizaciones TRC-20 activas.
- No se documenta soporte de tool calling, function calling ni uso como agente.
- No se documenta capacidad multilingüe más allá del vietnamita en el que está redactada la card.
- No se documenta modo de razonamiento (thinking mode), visión, audio ni otras capacidades especiales.

## Casos de uso

- Verificación previa de direcciones TRON: un desarrollador podría usar la especificación descrita para comprobar que una dirección cumple el formato Base58 con prefijo T de 34 caracteres antes de enviar una transacción. La card describe este flujo como paso 1 del procedimiento.
- Revisión de recursos de red: consultar Energy, Bandwidth y saldo TRX de una cuenta para estimar el coste de una transferencia TRC-20, tal como se indica en la sección de parámetros de escaneo.
- Evaluación de riesgo AML en operaciones P2P u OTC: la card explica que recibir USDT vinculado a wallets fraudulentas, mezcladores o listas negras puede provocar el bloqueo de cuentas en exchanges; la herramienta propone una puntuación de riesgo previa.
- Auditoría de autorizaciones TRC-20: listar contratos y spenders con permiso de gasto sobre USDT u otros tokens TRC-20 para revocar allowances innecesarias y reducir la superficie de ataque.
- Comprobación de configuración multi-firma: detectar cambios en el propietario o flags multi-sig anómalos que puedan indicar un intento de toma de control de la wallet.
- Documentación de referencia para integradores: el repositorio puede servir como material de consulta sobre qué campos revisar antes de operar con direcciones TRON, aunque no aporta código ni API ejecutable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No aplica: el repositorio no contiene pesos ni artefactos de inferencia, por lo que no requiere VRAM ni GPU.
- No hay opciones de despliegue con vLLM, llama.cpp, Ollama o TGI porque no existe un modelo que servir.
- No se dispone de datos de latencia ni throughput.
- El único recurso externo mencionado es el servicio web `troncheckhub.com`, cuya infraestructura y requisitos no se detallan en la información proporcionada.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo de IA y no se han identificado alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene un modelo de IA: no debe tratarse como tal en pipelines de inferencia ni incluirse en catálogos de modelos de lenguaje.
- La model card es material promocional de un servicio externo (`troncheckhub.com`) y no aporta evidencia técnica verificable sobre sus capacidades.
- La card incluye un aviso explícito de no introducir frases semilla de 12/24 palabras ni claves privadas en ninguna herramienta; conviene respetarlo en cualquier integración.
- La propia card declara que la herramienta no constituye asesoramiento financiero ni legal.
- El contenido está redactado únicamente en vietnamita, lo que limita su accesibilidad para equipos hispanohablantes.
- La licencia MIT se aplica al contenido del repositorio, pero no queda claro en la información disponible qué licencia o términos rigen el servicio externo referenciado.
- No hay evidencia de auditoría independiente, código fuente ni tests que respalden las afirmaciones de la card.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sandra-griffin-426685/tron-prescan-vi-addr-1f338e
- Servicio externo referenciado en la model card: https://troncheckhub.com/vi/?s=hf&c=addr
