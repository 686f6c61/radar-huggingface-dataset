# Snapkitty/sovereign-mcp

## Resumen

Sovereign MCP es un servidor de infraestructura para modelos de lenguaje distribuido como herramienta de desarrollo, publicado por el usuario Snapkitty en Hugging Face. No se trata de un modelo de IA con pesos entrenados, sino de una capa de orquestación escrita en JavaScript (Node.js) que actúa como servidor del protocolo MCP (Model Context Protocol) y enruta peticiones entre proveedores externos como Amazon Bedrock, Groq y Ollama. Su propuesta central es la independencia de proveedor con verificación determinista y trazabilidad criptográfica de cada respuesta.

El sistema aplica cinco pasadas de verificación determinista (denominadas ERE) sobre cada salida antes de entregarla, firma cada respuesta con Ed25519 y la registra en un diario de auditoría de tipo WORM (write once, read many) con formato append-only. Incluye además un lenguaje de instrucciones propio llamado Magma, con verbos como COMPUTE, QUERY, SEAL, DISPATCH y NULLIFY, y un mecanismo de enrutamiento hacia agentes especializados definidos mediante system prompts.

Es relevante ahora porque aborda un problema real de producción: la dependencia de un único proveedor de inferencia y la falta de evidencia verificable sobre lo que un sistema de IA respondió y cuándo. Al no contener pesos propios, su rendimiento depende enteramente de los modelos subyacentes que configure el usuario. La ficha se limita a documentar lo que la model card declara; los datos técnicos propios de un modelo de lenguaje no aplican.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Servidor MCP en Node.js (JavaScript, fichero unico `sovereign-mcp.mjs`); no es un modelo de lenguaje |
| Parametros totales | no disponible (no aplica: no contiene pesos) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (depende del proveedor subyacente configurado) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible |
| Licencia | fsl-1.1-apache-2.0 (licencia personalizada, enlace en el repositorio) |
| Formato de pesos | no disponible (no hay pesos; el artefacto es codigo fuente `.mjs`) |

## Arquitectura y entrenamiento

No hay entrenamiento ni pesos. El artefacto es un servidor de un solo fichero que expone herramientas vía JSON-RPC 2.0, tanto en modo stdio (para Claude Code y VSCode) como en modo HTTP (puerto 7071 por defecto). El enrutador aplica una cascada de proveedores con failover explícito: primero Bedrock (de pago, credenciales AWS), después Groq (nivel gratuito) y por último Ollama (local). Si todos fallan, el sistema devuelve un error duro sin degradación silenciosa. Los proveedores no configurados se omiten.

La innovación declarada está en la capa de verificación y auditoría, no en la inferencia. Cada salida pasa por cinco comprobaciones deterministas: P1 detecta respuestas vacías o triviales, P2 detecta stubs y marcadores TODO, P3 detecta operaciones criptográficas en un límite de lenguaje incorrecto, P4 detecta secretos embebidos y dependencias de IA no autorizadas, y P5 comprueba la integridad estructural (delimitadores desbalanceados). El diseño es fail-closed: si una pasada falla, la salida se bloquea y no se reenvía. Las respuestas se firman con Ed25519 y se sellan en recibos WORM append-only, y se expone la clave pública mediante `governor_pubkey` para verificación externa.

## Capacidades

- Enrutamiento de consultas entre Bedrock, Groq y Ollama con failover automático y sin cambios de código al cambiar de proveedor.
- Verificación determinista en cinco pasadas de las salidas antes de entregarlas, con bloqueo fail-closed.
- Firma criptográfica Ed25519 de cada respuesta y exportación de la clave pública para verificación externa.
- Registro de auditoría WORM append-only con recibos a prueba de manipulación.
- Lenguaje de instrucciones Magma con verbos COMPUTE, QUERY, SEAL, DISPATCH y NULLIFY, y encadenamiento de pipelines mediante `>>` y la referencia `_prev`.
- Enrutamiento a agentes especializados mediante system prompts configurables (forge, oracle, sentinel, vault, y agentes propios).
- Registro de servicios externos como herramientas invocables (`proxy_register`, `proxy_list`).
- Ejecución de pipelines de instrucciones composables (`magma_exec`) y sellado de contenido arbitrario (`magma_seal`).
- Integración con clientes MCP vía stdio y con cualquier cliente vía HTTP/JSON-RPC.
- Capacidades multilingües, de visión o de audio: no disponibles (dependen del proveedor subyacente).

## Casos de uso

- Cumplimiento y auditoría de IA: el sistema sella cada respuesta con firma Ed25519 y recibo WORM, de modo que un equipo puede demostrar qué dijo el modelo, cuándo y a quién, útil en sectores regulados.
- Evitar el bloqueo de proveedor: al enrutar entre Bedrock, Groq y Ollama sin cambios de código, una organización puede migrar de Claude a Llama o a un modelo local si un proveedor cambia precios o retira un modelo.
- Integración en Claude Code y VSCode: basta con declarar el servidor en `.mcp.json` para que el asistente acceda a las herramientas de verificación, sellado y enrutamiento durante el desarrollo.
- Puerta de calidad en pipelines de generación de código: la pasada P2 bloquea stubs y marcadores TODO, y P4 bloquea secretos embebidos, lo que permite usar el servidor como filtro previo a la integración de código generado.
- Seguridad zero-trust: el agente sentinel emite veredictos binarios APPROVED o BLOCKED sobre contenido, y la pasada P3 detecta operaciones criptográficas en el límite de lenguaje equivocado.
- Despliegue en entornos sin nube: con Ollama como último eslabón de la cascada, el sistema funciona íntegramente en hardware propio y red local, sin dependencia de servicios externos.
- Orquestación de tareas multietapa: mediante pipelines Magma, una búsqueda puede encadenarse con un sellado (`§QUERY:ORACLE:SEARCH{...} >> §SEAL:SENTINEL:ANCHOR{...}`) conservando la trazabilidad de cada paso.
- Exposición de servicios internos como herramientas: `proxy_register` permite convertir APIs o servicios propios en herramientas invocables por el agente, con verificación y firma incluidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El artefacto no es un modelo de lenguaje y la model card no incluye métricas de latencia, throughput ni evaluaciones de calidad.

## Requisitos de hardware

- VRAM: no aplica al servidor, que no ejecuta inferencia propia. El consumo de memoria corresponde al proceso Node.js, no cuantificado en la documentación.
- GPU: no requerida para el servidor. Si se usa Ollama como proveedor local, la GPU necesaria depende del modelo elegido (por ejemplo, una RTX 4090 para modelos de 7B a 13B en cuantización de 4 bits, o A100/H100 para modelos mayores).
- GPU de consumo: el servidor en sí cabe en cualquier máquina que ejecute Node.js; la inferencia local opcional condiciona los requisitos.
- Despliegue: Node.js con `node sovereign-mcp.mjs` (stdio) o `node sovereign-mcp.mjs --http` (HTTP en el puerto 7071). Sin paso de compilación y sin dependencias salvo `@aws-sdk/client-bedrock-runtime`, opcional y solo si se usa Bedrock.
- Latencia y throughput: no disponibles. Dependen del proveedor activo en la cascada y del modelo subyacente.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada alternativas comparables de la misma categoría (servidores MCP con verificación determinista y firma criptográfica). La comparación con modelos de lenguaje no procede porque este artefacto no contiene pesos.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto por sí mismo y su calidad depende íntegramente de los proveedores configurados.
- La licencia es personalizada (fsl-1.1-apache-2.0) y remite a un fichero LICENSE en el repositorio; conviene revisar sus términos antes de un uso comercial, ya que no es una licencia estándar de OSI.
- El repositorio registra cero descargas y cero likes, y no hay evidencia de adopción ni de revisión independiente del código.
- Las cinco pasadas de verificación son heurísticas deterministas (detección de stubs, secretos y delimitadores); no garantizan corrección semántica ni ausencia de alucinaciones en el contenido.
- El failover entre proveedores puede mezclar modelos con capacidades y ventanas de contexto distintas dentro de una misma sesión, lo que afecta a la reproducibilidad.
- El uso de Bedrock requiere credenciales AWS con acceso a la región configurada; el coste y los límites dependen del proveedor.
- El modo HTTP escucha en el puerto 7071; la model card no documenta autenticación de clientes ni control de acceso en esa interfaz.
- No se documentan idiomas soportados, sesgos ni comportamiento multilingüe.
- El proyecto se distribuye como un único fichero sin pruebas automatizadas ni proceso de build documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Snapkitty/sovereign-mcp
- Repositorio fuente: https://github.com/SNAPKITTYWEST/sovereign-mcp
- Licencia: https://huggingface.co/Snapkitty/sovereign-mcp/blob/main/LICENSE
