# SZLHOLDINGS/estate-receipt-kernel

## Resumen

El repositorio `SZLHOLDINGS/estate-receipt-kernel` no contiene un modelo de inteligencia artificial: es un espejo en Hugging Face de un repositorio de código y documentación alojado en GitHub, sin pesos ni artefactos de inferencia. El proyecto original implementa un kernel de verificación de recibos (receipts) estricto y *fail-closed* para el denominado "estate" de SZL Holdings, escrito en Python y publicado bajo licencia Apache-2.0.

El kernel se centra en la integridad de registros mediante HMAC-SHA256, con verificación de envolturas bajo un perfil propio llamado `estate-dsse-v1`, declaraciones tipadas (`estate-statement/v1`) con un conjunto de predicados permitidos y una cadena de hashes `ESTATEv1`. El repositorio está congelado desde el commit `9b28a0453184792c4b2605721c0aebaae44bb983`; la implementación canónica se trasladó al módulo `estate_kernel.py` dentro del repositorio `governed-receipt-spec`.

Su relevancia es acotada y de nicho: sirve como referencia auditable para verificación de integridad de registros en un sistema interno concreto, no como modelo generativo. No hay parámetros, contexto, cuantizaciones ni capacidades de lenguaje que evaluar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no aplica (repositorio de codigo, no es un modelo de IA) |
| Parametros totales | no disponible (no contiene pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (el repositorio declara explicitamente que no contiene pesos) |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni proceso de entrenamiento. El contenido es código Python (`kernel.py`) que implementa un verificador de recibos con las siguientes piezas: verificación de envoltura bajo el perfil `estate-dsse-v1` (inspirado en DSSE, especificado íntegramente en `kernel.py` y fijado con vectores de test dorados), declaraciones tipadas `estate-statement/v1` con un conjunto de predicados en lista blanca al estilo de in-toto, vinculación de sujetos direccionada por contenido (el digest del sujeto es el SHA-256 del contenido nombrado) y una cadena de hashes `ESTATEv1` definida como `h_i = H("ESTATEv1" || h_{i-1} || canonical(event_i))`.

La doctrina del proyecto es *fail-closed*: cualquier defecto lanza `Deny` con una razón legible por máquina y el kernel nunca pasa en silencio. El verificador incorporado es HMAC-SHA256 (un MAC, no una firma asimétrica); los verificadores asimétricos Ed25519 o ECDSA se conectan mediante el parámetro `verify_signature=`. Es una referencia para CPU y el propio repositorio declara que no hace ninguna afirmación de rendimiento. El proyecto se originó en el programa de auditoría OUROBOROS (LAP176) a partir del lever F5-T1+T2.

## Capacidades

- Verificación de integridad de registros mediante HMAC-SHA256 con comportamiento *fail-closed*.
- Verificación de envolturas bajo el perfil `estate-dsse-v1`, fijado por vectores de test dorados.
- Soporte de declaraciones tipadas `estate-statement/v1` con predicados en lista blanca.
- Vinculación de sujetos direccionada por contenido (SHA-256 del contenido nombrado).
- Cadena de hashes `ESTATEv1` sobre eventos canónicos.
- Punto de extensión para verificadores asimétricos (Ed25519, ECDSA) vía `verify_signature=`.
- No ofrece generación de texto, razonamiento, código generativo, visión, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Auditoría de integridad de registros internos: el kernel permite comprobar que una secuencia de eventos no ha sido alterada mediante la cadena `ESTATEv1` y el verificador HMAC-SHA256, con denegación explícita ante cualquier defecto.
- Referencia de implementación para verificación *fail-closed*: equipos que diseñan sus propios verificadores de recibos pueden estudiar el patrón de `Deny` con razón legible por máquina y los vectores de test dorados.
- Integración de firmas asimétricas: proyectos que necesitan Ed25519 o ECDSA pueden reutilizar el kernel conectando su verificador mediante `verify_signature=`, manteniendo la lógica de envoltura y cadena de hashes.
- Cumplimiento y trazabilidad en pipelines internos: la vinculación de sujetos por SHA-256 del contenido permite asociar un recibo a un artefacto concreto de forma verificable.
- Revisión de seguridad y auditoría de código: al estar congelado y ser público, el repositorio sirve como evidencia auditable de un estado concreto del sistema (commit `9b28a0453184792c4b2605721c0aebaae44bb983`).
- Migración a la implementación canónica: el repositorio documenta la equivalencia byte a byte entre `kernel.py` (blob `b6c2fcca514f6dca092c67c62018ffc76d7f42b1`) y `estate_kernel.py` en `governed-receipt-spec`, lo que facilita la transición de consumidores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El propio repositorio indica que es una referencia para CPU y que no realiza ninguna afirmación de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; no hay pesos ni inferencia de modelo.
- GPU recomendadas: no aplica; el kernel es una referencia para CPU.
- Cabe en GPU consumer: no aplica.
- Opciones de despliegue: ejecución directa como módulo Python (`import kernel`); los tests se lanzan con `python -m unittest discover -s tests -v`.
- Latencia y throughput estimados: no disponible; el repositorio declara explícitamente que no hace afirmaciones de rendimiento.

## Comparativa con modelos similares

No disponible. No es un modelo de IA y no se han identificado alternativas comparables en la información proporcionada. Como referencia conceptual, el propio repositorio cita DSSE y in-toto como inspiraciones de formato, pero declara que no hay afirmación de interoperabilidad a nivel de bytes con `securesystemslib` DSSE.

## Limitaciones y advertencias

- El repositorio no contiene pesos de modelo; no debe tratarse como un modelo desplegable.
- El repositorio está congelado: no se admiten cambios de comportamiento, nuevas funcionalidades, refactorizaciones, actualizaciones semánticas de dependencias, eliminación de código ni relicenciamiento.
- El verificador incorporado es HMAC-SHA256, un MAC, no una firma digital asimétrica.
- El kernel establece únicamente integridad de registros; no establece la verdad semántica de ningún predicado.
- No declara interoperabilidad de formato de cable DSSE/in-toto ni interoperabilidad a nivel de bytes con `securesystemslib` DSSE.
- No proporciona autorización de despliegue ni atestación de consumidor.
- El uso clínico y el manejo de datos clínicos figuran como UNKNOWN; el extracto no indica que el repositorio sea no clínico ni solo sintético, y no establece política sobre datos de pacientes ni PHI.
- Es un espejo de GitHub tomado el 2026-12-14 y puede estar desactualizado respecto al repositorio fuente.
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/estate-receipt-kernel
- Repositorio fuente en GitHub: https://github.com/szl-holdings/estate-receipt-kernel
- Commit del espejo: https://github.com/szl-holdings/estate-receipt-kernel/commit/0671155964625fa9a50edbd06017812406ee72ce
- Implementación canónica en `governed-receipt-spec`: https://github.com/szl-holdings/governed-receipt-spec/blob/edb06f7ecd007ea46da96dcc7ae53aae7dc741da/estate_kernel.py
- Pull request de la migración: https://github.com/szl-holdings/governed-receipt-spec/pull/80
