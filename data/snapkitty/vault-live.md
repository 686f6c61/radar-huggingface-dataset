# Snapkitty/vault-live

## Resumen

vault-live es un repositorio de software publicado en Hugging Face por el usuario Snapkitty (atribuido en la model card a Ahmad Ali Parr y SnapKitty). No es un modelo de lenguaje ni una red neuronal: es una implementacion en Python de un proveedor y consumidor SAML 2.0 (SP/IdP) que incorpora una capa de validacion de aserciones basada en una puerta logica NAND programable mediante un arbol de restricciones escrito en XML. El objetivo declarado es que toda asercion SAML entrante pase por ese arbol booleano antes de que se confie en cualquier atributo, con un limite de entropia de Shannon de 0,20 nats sobre el conjunto de atributos.

La pieza central es el fichero `nand/constraints.xml`, que actua como programa de politica de confianza: se evalua contra el mapa de atributos de la asercion y produce un resultado booleano. La idea de diseno es que un atacante con maximos privilegios satisface simultaneamente todas las ramas "de atacante", haciendo que la NAND devuelva falso y bloquee la sesion, mientras que un usuario legitimo falla al menos una de esas ramas y mantiene la NAND en verdadero. El resultado de la puerta se combina con el identificador de asercion, el emisor, el instante de emision y los atributos ordenados para calcular un hash SHA-256 ("Semantic Hash") que ancla una cadena de auditoria WORM.

El proyecto se apoya unicamente en la libreria `cryptography` de Python, sin lxml, xmlsec ni ninguna libreria SAML externa, y declara 31 tests en pytest. Su relevancia es acotada: no compite con modelos de IA, sino que es una propuesta de implementacion criptografica y de politica de acceso para equipos que integren SAML y quieran una validacion determinista y auditable. La licencia es una licencia propia (SnapKitty Tri-License) con AGPL-3.0 para uso abierto y una licencia comercial propietaria separada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo de IA; libreria Python de SAML 2.0 SP/IdP con puerta logica NAND y arbol de restricciones en XML |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible |
| Licencia | snapkitty-tri-license (AGPL-3.0 para uso open source; licencia comercial propietaria de Snapkitty Collective LLC) |
| Formato de pesos | no disponible (no hay pesos; codigo Python, XML y ficheros PEM) |

## Arquitectura y entrenamiento

No hay entrenamiento ni pesos. La arquitectura del software se organiza en cuatro modulos: `crypto/` (generacion de claves RSA, X.509 autofirmado, firma y verificacion XML-DSig RSA-SHA256 con Exclusive C14N, y cifrado XML con AES-256-GCM y envoltura de clave RSA-OAEP), `nand/` (el DSL de restricciones en `constraints.xml` con espacio de nombres `vl:` y el evaluador `gate.py`), `saml/` (metadatos SP e IdP, construccion de AuthnRequest con codificacion HTTP-Redirect, Assertion Consumer Service con la cadena completa de validacion, y constructor de Response y Assertion firmada) y `audit/` (cadena SHA-256 append-only en `worm.py` y almacen de replay con backend de fichero en `replay.py`).

El flujo de validacion es secuencial: decodificacion Base64 y parseo XML, verificacion de firma RSA-SHA256 enveloped usando el certificado del IdP como raiz de confianza, comprobacion de `NotBefore`/`NotOnOrAfter`, `SubjectConfirmationData` (Recipient y expiracion) y restriccion de Audience contra el EntityID del SP, proteccion anti-replay mediante el ID de asercion con expiracion, evaluacion de la puerta NAND con calculo de entropia de Shannon en nats y limite de 0,20, y finalmente anexado de un `AuditRecord` a la cadena WORM donde `entry_hash = SHA256(prev_hash + record_json)`, de modo que cualquier manipulacion de un registro rompe la verificacion de la cadena. La innovacion declarada es usar XML como lenguaje de politica, argumentando que SAML, las aserciones y los metadatos ya son XML y que las mismas herramientas (XPath, validadores, diff) sirven para auditar la politica.

## Capacidades

- Implementacion de SAML 2.0 en ambos roles: Service Provider (AuthnRequest, ACS) e Identity Provider (Response y Assertion firmada).
- Firma y verificacion XML-DSig con RSA-SHA256 y canonicalizacion Exclusive C14N.
- Cifrado XML: payload AES-256-GCM con envoltura de clave RSA-OAEP.
- Generacion de claves RSA, certificados X.509 autofirmados y carga/guardado en PEM.
- Validacion de aserciones: condiciones temporales, SubjectConfirmationData, Audience y Recipient.
- Proteccion anti-replay con almacen de IDs de asercion vistos y expiracion.
- Evaluacion de politicas de confianza mediante arbol booleano NAND programable en XML.
- Calculo de entropia de Shannon sobre valores de atributos con umbral configurable (0,20 nats en el ejemplo).
- Generacion de Semantic Hash SHA-256 determinista y cadena de auditoria WORM con deteccion de manipulacion.
- No ofrece generacion de texto, razonamiento, codigo generativo, vision ni tool calling: no es un modelo de IA.

## Casos de uso

- Federacion de identidad interna: desplegar el SP y el IdP de referencia para autenticar empleados contra un directorio corporativo, aprovechando la validacion completa de aserciones y la proteccion anti-replay.
- Politica de acceso con separacion de privilegios: modelar en `constraints.xml` reglas que bloqueen roles de maximo privilegio (el ejemplo `SuperAdmin`) y permitan roles operativos, de forma que la politica sea revisable con herramientas XML.
- Auditoria con evidencia inalterable: usar la cadena WORM para registrar cada autenticacion con su Semantic Hash, assertion ID, resultado de la puerta y entropia, de modo que un auditor pueda verificar la integridad del historico.
- Cumplimiento y trazabilidad en entornos regulados: mantener un registro append-only que detecte manipulaciones, util en revisiones de control de acceso donde se exige demostrar que no se han alterado los logs.
- Deteccion de aserciones anomalas: el limite de entropia rechaza aserciones con multiples valores distintos por atributo, lo que sirve para filtrar respuestas malformadas o manipuladas antes de confiar en los atributos.
- Pruebas de integracion SAML en CI: ejecutar los 31 tests de pytest contra cambios en el arbol de restricciones o en el flujo criptografico para evitar regresiones en la politica de confianza.
- Base para prototipos de validacion criptografica: reutilizar los modulos `crypto/` y `audit/` en otros flujos que necesiten firma XML y registro encadenado, dado que no dependen de lxml ni xmlsec.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica declarada es que la suite de tests consta de 31 pruebas que pasan con `pytest tests/ -v`; no hay datos de latencia, throughput ni comparaciones de rendimiento.

## Requisitos de hardware

- VRAM: no aplica; es codigo Python que se ejecuta en CPU.
- GPU recomendadas: no aplica; no requiere aceleracion por hardware.
- Compatibilidad con GPU de consumo: no aplica.
- Dependencias: Python con las librerias `cryptography` y `pytest` (instalacion mediante `pip install cryptography pytest`).
- Opciones de despliegue: ejecucion directa como libreria Python dentro de un servicio SP o IdP; no se documentan contenedores, orquestadores ni servidores de aplicaciones.
- Latencia y throughput: no disponibles; el coste dominante esperado es la criptografia RSA-SHA256 y el acceso a disco del almacen de replay y de la cadena WORM, pero no se aportan cifras.

## Comparativa con modelos similares

| Proyecto | Tipo | Dependencias | Politica de confianza | Auditoria | Licencia |
|---|---|---|---|---|---|
| Snapkitty vault-live | SAML 2.0 SP/IdP en Python | `cryptography` (sin lxml, xmlsec ni libreria SAML) | Arbol NAND en XML con limite de entropia | Cadena WORM SHA-256 | SnapKitty Tri-License (AGPL-3.0 + comercial) |
| python3-saml (OneLogin) | Toolkit SAML en Python | xmlsec, lxml | Basada en configuracion, sin arbol booleano | Logs de aplicacion | MIT |
| pysaml2 | Implementacion SAML 2.0 en Python | xmlsec, pyOpenSSL | Configuracion y validacion estandar | Logs de aplicacion | Apache 2.0 |
| Shibboleth SP | SP SAML en C++ | OpenSSL, Xerces | Filtros de atributos por XML | Logs del sistema | Apache 2.0 |

La comparativa se limita a proyectos SAML de proposito general; no se dispone de datos de rendimiento comparado ni de resultados de pruebas cruzadas, por lo que la evaluacion cualitativa se basa solo en lo declarado en la model card.

## Limitaciones y advertencias

- No es un modelo de IA: no genera texto, no razona y no procesa lenguaje natural; cualquier expectativa de uso como LLM es incorrecta.
- El repositorio declara 0 descargas y 0 likes, y no hay evidencia de uso en produccion ni de revision independiente del codigo.
- La propiedad de seguridad de la puerta NAND depende por completo de que el arbol `constraints.xml` describa correctamente las ramas de atacante; una politica mal escrita puede bloquear usuarios legitimos o permitir accesos indebidos.
- El umbral de entropia de 0,20 nats es muy restrictivo y puede rechazar aserciones legitimas con atributos de multiples valores (por ejemplo, varios roles o grupos), lo que exige calibracion por despliegue.
- La validacion de firma se apoya en el certificado del IdP como raiz de confianza; no se documenta rotacion de certificados, validacion de cadena completa ni revocacion.
- El almacen de replay usa backend de fichero segun la documentacion; no se detallan garantias de concurrencia, persistencia distribuida ni escalado horizontal.
- La cadena WORM es una cadena SHA-256 local sin anclaje externo ni sellado de tiempo, por lo que un atacante con control total del almacen podria reescribir la cadena completa desde el origen.
- No se declaran idiomas soportados ni cobertura de perfiles SAML (por ejemplo, Single Logout, artefactos, WebSSO POST frente a Redirect) mas alla de lo descrito.
- La licencia SnapKitty Tri-License impone AGPL-3.0 con obligaciones de red para uso abierto y exige una licencia comercial propietaria para productos de pago; conviene revisar el texto completo antes de integrarlo.
- No hay datos de benchmarks, latencia ni pruebas de seguridad externas; la afirmacion de 31 tests correctos procede unicamente del autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Snapkitty/vault-live
- Codigo fuente en GitHub: https://github.com/SNAPKITTYWEST/vault-live
- Texto de la licencia: https://huggingface.co/Snapkitty/vault-live/blob/main/LICENSE.tri
- Contacto para licencia comercial: mailto:A.parr@belespritdaccord.uk
- Papers, blogs y demos: no disponibles en la informacion proporcionada.
