# Snapkitty/sacm-sovereign

## Resumen

SACM Sovereign (identificado como "Fork 3" del denominado Project S) es un componente de software publicado por Snapkitty Collective en Hugging Face bajo el identificador Snapkitty/sacm-sovereign. A pesar de su alojamiento en un repositorio de modelos, no se trata de un modelo de lenguaje: la model card describe un motor de referencia escrito en TypeScript que implementa la asignación de niveles de certificación SEIT, la eliminación de metadatos de vendor lock-in y la emisión de sellos criptográficos duales sobre un registro inmutable.

El artefacto se presenta como la etapa final de un pipeline de migración de tres fases (Bridge, Optimizer y Sovereign) y su función declarada es transformar un proyecto "probado por consenso" en un "Participant Record" anclado criptográficamente. La arquitectura que menciona el autor, denominada "Entangled Partner FSM", describe dos máquinas de estado cuyos sellos (wormHash y ledgerAnchor) están vinculados mediante un HMAC, no una arquitectura de red neuronal.

Por tanto, esta ficha documenta un componente de infraestructura y no un modelo generativo: no hay parámetros, tokenizador, ventana de contexto ni pesos entrenados. Cualquier evaluación como modelo de IA debe partir de esa premisa, y los apartados habituales de benchmarks, cuantización o VRAM no aplican en sentido estricto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Entangled Partner FSM (maquinas de estado acopladas por HMAC); no es una red neuronal |
| Parametros totales | no disponible (no aplica: no es un modelo de lenguaje) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible (la model card esta redactada en ingles) |
| Licencia | AGPL-3.0 (las releases anteriores al 2026-10-07 eran BSD-2-Clause y conservan esos terminos) |
| Formato de pesos | no disponible; el repositorio incluye codigo TypeScript (`src/index.ts`, `tests/sovereign.test.ts`) y se instala con npm |
| Pipeline declarado en Hugging Face | no disponible |
| Descargas / likes | 0 / 0 |
| Fecha de creacion / actualizacion | 2026-09-03 / 2026-10-07 |

## Arquitectura y entrenamiento

No existe entrenamiento. El artefacto es un motor de referencia en TypeScript que implementa tres funciones descritas en la model card: asignación de nivel de certificación SEIT según quórum (observer con quórum ≥ 60 %, sovereign con quórum ≥ 90 %, igneous reservado para despliegues enterprise), eliminación de claves de vendor lock-in (`_vendor`, `_platform`, `_tracking`, `_analytics`, `google_analytics`, `mixpanel`, `segment_id`, `hubspot`, `salesforce_id`, `datadog`, `newrelic`, `amplitude`, `intercom`, `optimizely`, entre otras) y firma de cada registro con sellos SENTINEL y MNEMEX.

La "Entangled Partner FSM" se describe como dos pipelines independientes (Optimizer y Sovereign) cuyas salidas se vinculan criptográficamente: el `ledgerAnchor` se deriva del `wormHash` de consenso mediante `HMAC(sovereign:sacmId:participantId:wormHash:ts)`. El autor afirma que ninguno de los dos forks gobierna al otro, pero sus sellos quedan ligados. No se documentan conjuntos de datos, número de tokens, RLHF, DPO ni ninguna innovación propia de modelos generativos como decodificación especulativa o atención lineal.

## Capacidades

- Asignación de niveles de certificación (`observer`, `sovereign`, `igneous`) en función de umbrales de quórum verificados antes de emitir registros.
- Eliminación programática de metadatos de seguimiento y de plataformas de terceros del payload antes de su anclaje.
- Emisión de un Participant Record firmado con sellos SENTINEL y MNEMEX y con un `ledgerAnchor` derivado por HMAC.
- Verificación de quórum previa a la emisión, con pruebas de frontera incluidas en `tests/sovereign.test.ts`.
- Exposición de un endpoint HTTP (`POST /api/gateway/sovereign`) que acepta un `sacmId` y devuelve `participantId`, `seitCertification`, `charter`, `ledgerAnchor`, `architecture` y `sovereignAt`.
- No ofrece generación de texto, razonamiento, código, matemáticas, visión, tool calling de LLM, agentes ni capacidades multilingües.

## Casos de uso

- Auditoría de procedencia de datos: el motor puede registrar la cadena Bridge → Optimizer → Sovereign y emitir un ancla verificable para cada proyecto migrado, lo que facilita reconstruir el origen de un payload.
- Cumplimiento y privacidad: la eliminación sistemática de claves de analítica y CRM (HubSpot, Salesforce, Segment, Mixpanel) sirve como paso de saneamiento previo a la exportación de datos a un tercero.
- Integración en pipelines CI/CD: al ser un paquete npm con tests, puede ejecutarse como etapa de validación que bloquee despliegues si el quórum no alcanza el umbral configurado.
- Gestión de identidad de participantes: la emisión de `participantId` con certificación SEIT permite construir un directorio verificable de participantes en una malla federada.
- Prototipado de registros con integridad criptográfica: el esquema HMAC de doble sello puede reutilizarse como referencia para diseñar mecanismos de atestación entre servicios independientes.
- Verificación de releases y licencias: la distinción entre versiones BSD-2-Clause y AGPL-3.0 permite clasificar artefactos históricos y aplicar obligaciones de licencia distintas según la fecha de obtención.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de latencia, throughput ni comparaciones cuantitativas con otras implementaciones.

## Requisitos de hardware

- No requiere GPU ni VRAM: es código TypeScript ejecutado sobre Node.js.
- Entorno de ejecución: Node.js con gestor npm (`npm install`, `npm test`).
- Huella de memoria: no disponible; al ser un motor de referencia sin dependencias de cómputo intensivo, se espera un consumo propio de un proceso Node convencional, pero no se documenta.
- Opciones de despliegue: ejecución local, contenedor Node o despliegue como endpoint serverless detrás de `collectivekitty.com/api/gateway/sovereign` según la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada alternativas comparables de la misma categoría (motores de certificación y anclaje de registros), y el artefacto no es equiparable a modelos de lenguaje en parámetros, contexto o rendimiento.

| Criterio | SACM Sovereign | Alternativas |
|---|---|---|
| Categoria | Motor de certificacion y sellado TypeScript | no disponible |
| Parametros | no aplica | no disponible |
| Contexto | no aplica | no disponible |
| Licencia | AGPL-3.0 (BSD-2-Clause en releases antiguas) | no disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni admite prompts; cualquier expectativa de inferencia es incorrecta.
- La model card incluye afirmaciones no verificables de forma independiente (por ejemplo, que SEIT es "el primer organismo de certificación independiente del mundo" para IA soberana, o la existencia de una "Quantum Effect" fechada en 2026-05-20). Deben tratarse como marketing del autor.
- El repositorio registra 0 descargas y 0 likes, sin pipeline declarado, lo que sugiere ausencia de validación por parte de la comunidad.
- El endpoint de ejemplo depende de una cookie de sesión de NextAuth y de un dominio externo; no se documenta autenticación, límites de tasa ni modelo de amenaza del servicio.
- El esquema HMAC descrito requiere gestión segura de secretos; la model card no detalla rotación de claves ni algoritmo de hash concreto.
- Licencia AGPL-3.0: el uso en red obliga a compartir el código fuente; existe una licencia comercial propietaria alternativa de pago.
- Riesgo de confusión de nombres: el identificador "sacm-sovereign" puede llevar a clasificarlo erróneamente como modelo dentro de catálogos automáticos de Hugging Face.
- Idiomas y sesgos: no disponibles; al no haber modelo ni dataset, no aplican sesgos lingüísticos, pero sí posibles sesgos de diseño en los umbrales de quórum y en la lista de claves eliminadas.

## Enlaces

- Hugging Face: https://huggingface.co/Snapkitty/sacm-sovereign
- Repositorio fuente: https://github.com/SNAPKITTYWEST/sacm-sovereign
- Implementación completa: https://github.com/SNAPKITTYWEST/DEVFLOW-FINANCE
- Fork 1 (Bridge): https://github.com/SNAPKITTY-COLLECTIVE-LIMITED-FLP/sacm-bridge
- Fork 2 (Optimizer): https://github.com/SNAPKITTY-COLLECTIVE-LIMITED-FLP/sacm-optimizer
- SEIT Institute: https://github.com/SNAPKITTY-COLLECTIVE-LIMITED-FLP/seit-institute
- Contacto para licencia comercial: mailto:A.parr@belespritdaccord.uk
