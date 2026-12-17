# samuelramirezpro2402/trc20-revoke-zh-addr-b4038d

## Resumen

`samuelramirezpro2402/trc20-revoke-zh-addr-b4038d` no es un modelo de lenguaje en el sentido habitual: es un repositorio de Hugging Face cuyo contenido es una model card en chino (zh) que documenta un servicio de auditoría de solo lectura para direcciones TRON. El autor, `samuelramirezpro2402`, publica una especificación y guía de verificación de direcciones Base58 con prefijo T, orientada a comprobar activación de cuenta, saldo de TRX, energía y ancho de banda, así como permisos de gasto (allowance) de tokens TRC-20 como USDT y detección de autorizaciones infinitas.

El repositorio no contiene pesos, tokenizador, configuración de arquitectura ni código de inferencia; los metadatos de la ficha de Hugging Face no indican pipeline, y las etiquetas son temáticas (`tron`, `trc20`, `usdt`, `blockchain-analytics`, `aml-screening`, `trc20-explorer`). La licencia declarada es MIT y el único idioma indicado es chino. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

Su relevancia es documental y operativa más que técnica: sirve como material de referencia sobre comprobaciones previas a transacciones en TRON (formato de dirección, riesgo AML, allowances TRC-20 y estructuras de multisig), pero no debe evaluarse como un modelo desplegable ni como un componente de IA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio no contiene un modelo; es una model card descriptiva) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Chino (zh) |
| Licencia | MIT |
| Formato de pesos | No disponible (no se publican pesos) |

## Arquitectura y entrenamiento

No se describe ninguna arquitectura de red neuronal ni proceso de entrenamiento en la información disponible. El contenido del repositorio es una guía en Markdown sobre verificación de direcciones TRON y auditoría de permisos TRC-20, con una tabla de parámetros de escaneo (formato de dirección Base58 de 34 caracteres con prefijo T, recursos de red Energía/Bandwidth/TRX, puntuación de riesgo AML y allowance TRC-20 vigente) y una descripción de cuatro dimensiones de comprobación: ADDR (formato y estado de activación), AML (riesgo de USDT TRC-20), TRC-20 (allowances de contratos) y PRE-SCAN (estructura de multisig y cambios de permisos).

No hay datos de tokens de entrenamiento, composición de dataset, RLHF, DPO ni innovaciones técnicas de inferencia. La única "técnica" descrita es la consulta de solo lectura al libro mayor público de TRON, sin firma ni claves privadas.

## Capacidades

- Verificación del formato de direcciones Base58 con prefijo T (34 caracteres).
- Lectura de estado de activación de cuenta, saldo de TRX y recursos disponibles (energía y ancho de banda).
- Screening AML de direcciones con puntuación de riesgo y detección de vínculos con entidades sancionadas o flujos anómalos, según la descripción de la model card.
- Enumeración de allowances TRC-20 vigentes (por ejemplo, USDT) y marcado de permisos infinitos.
- Detección de estructuras de multisig y cambios de permisos activos en la cuenta.
- Generación de listas de auditoría y revocación de permisos en modo solo lectura.
- No se declara soporte de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni modo thinking.

## Casos de uso

- Comprobación previa a una transferencia P2P u OTC: verificar el formato y la activación de la dirección del counterparty y consultar su saldo de TRX y recursos antes de enviar USDT, reduciendo el riesgo de envío a direcciones inválidas o inactivas.
- Screening AML antes de aceptar un pago: consultar la puntuación de riesgo de la dirección remitente para detectar vínculos con entidades sancionadas o flujos sospechosos y evitar bloqueos posteriores en exchanges.
- Auditoría de allowances TRC-20: enumerar los contratos con permiso de gasto sobre USDT del usuario y localizar autorizaciones infinitas residuales para su revocación.
- Revisión de seguridad de dApps: identificar permisos concedidos a contratos de dApp que ya no se utilizan y reducir la superficie de ataque sobre el monedero.
- Detección de secuestro de permisos: comprobar si la cuenta ha pasado a control multisig o si existen cambios de permisos no reconocidos antes de operar.
- Verificación de recursos antes de una llamada a contrato: confirmar que la cuenta dispone de energía y ancho de banda suficientes para evitar consumo innecesario de TRX en comisiones.
- Documentación de cumplimiento: generar un listado de solo lectura de permisos y estado de cuenta como evidencia interna en procesos de compliance cripto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- No aplica: el repositorio no contiene pesos ni código de inferencia, por lo que no requiere VRAM ni GPU.
- No es desplegable en vLLM, llama.cpp, Ollama ni TGI, ya que no existe un modelo que servir.
- El servicio descrito en la model card se ejecuta como consulta a un sitio web externo (trcrevokecheck.com) y al libro mayor público de TRON, con requisitos de cliente ligeros (navegador).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No existen modelos comparables en la misma categoría porque el repositorio no publica un modelo de machine learning, sino una guía de verificación de direcciones TRON. Como referencia funcional, las comprobaciones descritas son las que ofrecen exploradores de bloques de TRON (Tronscan y similares) y herramientas de screening AML de proveedores de análisis on-chain; no se dispone de datos comparativos de rendimiento en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene un modelo entrenado: no hay pesos, tokenizador ni pipeline; no puede evaluarse como modelo de IA ni integrarse en un pipeline de inferencia.
- La model card incluye enlaces promocionales a un sitio externo (trcrevokecheck.com) con parámetros de seguimiento (`?s=hf&c=addr`); conviene tratarlos como contenido promocional y no como parte técnica del artefacto.
- La información está únicamente en chino, lo que limita su uso para lectores que no dominen el idioma.
- Las afirmaciones sobre screening AML, puntuaciones de riesgo y detección de entidades sancionadas no están respaldadas por documentación técnica ni por una metodología publicada en el repositorio.
- La licencia MIT cubre el contenido del repositorio, pero no aclara derechos sobre el servicio externo enlazado ni sobre los datos de terceros que este pudiera utilizar.
- Riesgo de alucinación no aplica en sentido estricto al no haber modelo generativo, pero sí existe riesgo de confiar en afirmaciones de seguridad no verificadas.
- La fecha de creación indicada (2026-12-17) es posterior a la fecha habitual de consulta; debe verificarse la coherencia temporal de los metadatos antes de citar el repositorio.
- No se debe introducir en ninguna herramienta de este tipo frases mnemónicas ni claves privadas, tal como advierte la propia model card.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/samuelramirezpro2402/trc20-revoke-zh-addr-b4038d
- Sitio externo enlazado en la model card: https://trcrevokecheck.com/zh/?s=hf&c=addr
