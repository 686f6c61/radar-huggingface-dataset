# Snapkitty/ledge

## Resumen

Ledge es una biblioteca de cadena de auditoría soberana (sovereign audit chain) desarrollada por Snapkitty, publicada en Hugging Face bajo el identificador `Snapkitty/ledge`. No se trata de un modelo de inteligencia artificial en el sentido estricto: es una herramienta de desarrollador escrita en Rust con bindings para TypeScript/JavaScript (WASM) y Rust, cuyo propósito es sellar criptográficamente cada evento de un sistema —incluidas decisiones tomadas por agentes de IA— de forma que cualquier manipulación posterior sea matemáticamente detectable mediante hashes SHA-256 encadenados y un árbol de Merkle.

El problema que resuelve es la falta de prueba de integridad en los registros de auditoría convencionales: una fila de base de datos, un fichero de log o un objeto en S3 pueden modificarse sin dejar rastro verificable. Ledge construye una cadena donde cada sello depende del anterior, de modo que alterar un solo byte invalida todos los sellos posteriores y cambia la raíz de Merkle. La verificación es independiente y no requiere confiar en el operador del sistema.

La relevancia actual del proyecto, según su propia model card, se enmarca en el auge de la gobernanza de IA, el cumplimiento del RGPD, la entrada en vigor de MiCA en el primer trimestre de 2027 y el mercado de cumplimiento SOX. El repositorio no contiene pesos de modelo, tokenizador ni pipeline de inferencia; la información disponible no permite clasificarlo como modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (biblioteca de cadena de hashes SHA-256 con árbol de Merkle; no es un modelo neuronal) |
| Parametros totales | No disponible (no es un modelo de IA) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | No disponible (la documentación y la API están en inglés) |
| Licencia | AGPL-3.0 (la model card menciona también MIT en el banner y en el texto, lo que constituye una contradicción) |
| Formato de pesos | No aplica (código fuente Rust, paquete npm y crate de Rust; sin safetensors ni GGUF) |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni proceso de entrenamiento. Ledge implementa una cadena de sellos criptográficos: el sello de cada evento se calcula como `SHA256(prev_seal_bytes || payload_json || timestamp_ms || index)`, con un hash génesis constante `SHA256("LEDGE_GENESIS:SOVEREIGN_CHAIN_INIT")`. Sobre el conjunto de sellos se construye un árbol binario de Merkle cuyo nodo raíz actúa como huella única de toda la historia de eventos. La verificación recorre la cadena y reporta todos los enlaces rotos, no solo el primero.

La implementación principal está en Rust, con una capa WASM que expone funciones sin estado (`ledge_genesis`, `ledge_seal`, `ledge_verify`, `ledge_merkle_root`) para su uso desde JavaScript y TypeScript. El protocolo es abierto y sin secretos: cualquier tercero puede verificar una cadena de forma independiente. No consta información sobre datasets, RLHF, DPO ni innovaciones de inferencia, porque no aplican.

## Capacidades

- Sellado criptográfico de eventos arbitrarios serializables en JSON, con marca temporal en milisegundos e índice de posición.
- Verificación completa de integridad de la cadena, con informe de todos los fallos detectados.
- Cálculo de raíz de Merkle hexadecimal que resume toda la historia de eventos.
- Detección instantánea de manipulación: modificar el payload de un evento invalida ese sello y todos los posteriores.
- API dual: objetos con estado en Rust (`LedgeChain`) y funciones sin estado en WASM/JavaScript.
- Distribución mediante npm (`@snapkitty/ledge`) y crate de Rust (`ledge = "0.1"`).
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Auditoría de decisiones de agentes de IA: cada decisión (por ejemplo, aprobación de un pago) se sella con su payload y marca temporal, de modo que un auditor externo puede verificar que el registro no se ha alterado desde su creación.
- Trazabilidad de despliegues en producción: sellar referencias de commit, entorno y agente responsable permite reconstruir y probar la secuencia exacta de despliegues ante una investigación post-incidente.
- Cumplimiento normativo financiero: la cadena de sellos proporciona evidencia verificable de integridad para requisitos tipo SOX o MiCA, sin depender de la buena fe del operador del sistema.
- Registro de transacciones de alto valor: en plataformas de pagos, sellar importe, proveedor y motivo de aprobación permite demostrar que los datos originales no fueron reescritos.
- Verificación por terceros: al ser un protocolo abierto sin secretos, un regulador o cliente puede recalcular los hashes y la raíz de Merkle con las funciones WASM sin acceso al sistema original.
- Integración en pipelines de CI/CD: el paquete npm permite incorporar el sellado en flujos de TypeScript/JavaScript existentes, y el crate en servicios backend Rust, sin introducir infraestructura adicional.
- Detección de manipulación en registros existentes: la función `ledge_verify` puede ejecutarse periódicamente sobre cadenas almacenadas y alertar de cualquier enlace roto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No requiere GPU: es una biblioteca de hashing SHA-256 y construcción de árboles de Merkle, ejecutable en CPU.
- VRAM estimada: no aplica.
- GPU recomendadas: no aplica.
- Cabe en cualquier equipo de desarrollo convencional; el coste dominante es el hashing SHA-256, proporcional al número y tamaño de los eventos.
- Opciones de despliegue: como dependencia Rust (`cargo`), como paquete npm con WASM en navegador o Node.js, o embebido en servicios backend.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del volumen de eventos y del hardware.

## Comparativa con modelos similares

| Herramienta | Enfoque | Estructura de integridad | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ledge | Cadena de auditoría para decisiones de IA y sistemas | SHA-256 encadenado + árbol de Merkle | AGPL-3.0 (con mención contradictoria a MIT) | npm y crates.io |
| Trillian (Google) | Log de transparencia verificable | Árbol de Merkle | Apache-2.0 | Open source |
| Immudb | Base de datos inmutable con verificación criptográfica | Árbol de Merkle con pruebas de inclusión | BSL 1.1 | Open source |
| Amazon QLDB | Libro mayor gestionado con historial verificable | Cadena de hashes y digest | Servicio propietario | Servicio en la nube |

La comparación se ofrece a título orientativo por categoría funcional; no se dispone de datos de rendimiento comparativos de Ledge en la información proporcionada.

## Limitaciones y advertencias

- La licencia es ambigua: el campo de licencia y el badge indican AGPL-3.0, mientras que el banner y el texto de la model card mencionan MIT. Debe aclararse antes de cualquier uso comercial, dado que AGPL-3.0 impone obligaciones de copyleft sobre el software que se distribuya o se ofrezca como servicio en red.
- El proyecto se publica en Hugging Face pero no contiene pesos, tokenizador ni pipeline; quien busque un modelo de lenguaje no encontrará aquí un modelo utilizable.
- Las cifras de mercado de la model card (crecimiento de búsquedas, multas, tamaño de mercado) son afirmaciones del autor sin fuente verificable; no deben citarse como datos contrastados.
- La cadena de sellos garantiza integridad y orden, pero no confidencialidad: los payloads se almacenan en claro dentro de los eventos y son visibles para quien tenga acceso a la cadena.
- No consta gestión de claves, firma asimétrica ni autenticación de autor; la verificación prueba que los datos no cambiaron, no quién los creó.
- No hay información sobre auditorías de seguridad externas del código criptográfico.
- El proyecto tiene cero descargas y cero likes en el momento de la consulta, y la versión publicada es 0.1, lo que sugiere un estado temprano y sin validación comunitaria.
- No se dispone de información sobre sesgos, alucinaciones ni limitaciones de idioma, al no ser un modelo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/Snapkitty/ledge
- Crate de Rust: https://crates.io/crates/ledge
- Paquete npm: https://www.npmjs.com/package/@snapkitty/ledge
- Repositorio y CI: https://github.com/SNAPKITTYWEST/ledge/actions
- Repositorio GitHub: https://github.com/SNAPKITTYWEST/ledge
