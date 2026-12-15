# Snapkitty/sacm-bridge

## Resumen

SACM Bridge es un componente de software publicado en Hugging Face bajo el identificador Snapkitty/sacm-bridge. No se trata de un modelo de lenguaje, sino de una capa de compatibilidad (denominada "Fork 1" del denominado Project S) que actúa como punto de entrada para importar proyectos heredados de cualquier formato o plataforma en la malla de cómputo propietaria del autor, la Stochastic Autonomous Compute Mesh (SACM). El repositorio asociado, github.com/SNAPKITTYWEST/sacm-bridge, incluye una implementación de referencia en TypeScript con filtro de seguridad Axiom, recibos firmados y una cadena WORM.

La relevancia del proyecto es limitada en el contexto de evaluación de modelos de IA: la ficha de Hugging Face no declara pipeline, idiomas ni arquitectura de red neuronal alguna, y el contenido de la model card describe una pasarela HTTP (POST /api/gateway/bridge) que devuelve un identificador sacmId y encadena llamadas a los servicios optimizer y sovereign. No hay parámetros, ventana de contexto ni pesos publicados.

Se documenta aquí como ficha técnica para que desarrolladores e investigadores puedan descartarlo rápidamente como candidato a modelo y, en su caso, evaluarlo como utilidad de integración. La licencia es AGPL-3.0 con opción de licencia comercial propietaria, y el proyecto no registra descargas ni "likes" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: pasarela HTTP / capa de compatibilidad; no es un modelo de red neuronal |
| Parametros totales | No disponible (no es un modelo de parametros) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | AGPL-3.0 (con licencia comercial propietaria opcional de Snapkitty Collective LLC) |
| Formato de pesos | No disponible (codigo fuente TypeScript, sin pesos) |

Datos adicionales de la ficha de Hugging Face: autor Snapkitty, etiquetas snapkitty, community, python, region:us; descargas 0; likes 0; pipeline no disponible; creado el 2026-09-03; actualizado el 2026-10-07.

## Arquitectura y entrenamiento

No existe entrenamiento ni arquitectura de modelo. El componente es una pieza de infraestructura descrita como "compatibility layer" que recibe un proyecto heredado mediante una peticion POST a /api/gateway/bridge, aplica un filtro de seguridad llamado Axiom Filter (que rechaza credenciales, secretos, claves de API, tokens bearer, datos PII como SSN o tarjetas de credito y secretos de infraestructura), asigna un identificador sacmId y sella el evento de importacion en una cadena WORM.

El flujo de migracion encadena tres servicios: bridge (importacion), optimizer (WORM-Causal Consensus) y sovereign (SEIT Charter e Immutable Ledger), tras lo cual se emite un registro de participante con certificacion seitCertification en los niveles "observer", "sovereign" o "igneous". El repositorio incluye un motor de referencia en TypeScript, intencionadamente con pocas dependencias y en memoria, con src/index.ts (filtro Axiom, recibos firmados y cadena WORM) y tests/bridge.test.ts (pruebas de importacion, rechazo y verificacion de cadena). La persistencia en produccion se delega en el repositorio DEVFLOW-FINANCE mediante Redis, NATS y almacenamiento WORM.

## Capacidades

- Importacion de proyectos heredados de cualquier formato o plataforma mediante una unica peticion POST, sin reestructurar datos ni reescribir el pipeline.
- Filtrado de seguridad en la entrada (Axiom Filter) con rechazo de credenciales, secretos, PII y secretos de infraestructura.
- Asignacion de identificador sacmId y sellado WORM del evento de importacion.
- Encadenamiento con los servicios optimizer y sovereign del ecosistema SACM.
- Emision de certificacion de participante (observer, sovereign, igneous).
- Endpoint de importacion publico sin autenticacion; los endpoints de auditoria y recuperacion requieren autenticacion.
- No ofrece generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni capacidades multilingues: no es un modelo de IA generativa.

## Casos de uso

- Migracion de proyectos heredados a una infraestructura unificada: un equipo envia el identificador, nombre, origen y datos de su proyecto a POST /api/gateway/bridge y recibe un sacmId con estado "imported" y el siguiente paso (optimizer). Es adecuado porque elimina la reescritura del pipeline y reduce el coste de cambio.
- Incorporacion de repositorios de GitHub a un flujo de auditoria: al declarar source: "github" y adjuntar los datos del proyecto, el evento queda sellado en la cadena WORM, lo que facilita la trazabilidad posterior mediante los endpoints de auditoria autenticados.
- Filtrado previo de secretos antes de ingestar datos: el Axiom Filter rechaza credenciales, tokens bearer y datos PII en la puerta, por lo que puede usarse como control de seguridad en pipelines de importacion de proyectos de terceros.
- Prototipado local de la capa de compatibilidad: el repositorio incluye un motor TypeScript en memoria con pruebas (npm install, npm test) que permite validar el flujo de importacion, rechazo y verificacion de cadena sin desplegar infraestructura.
- Integracion en una arquitectura de microservicios propia: el codigo de referencia (src/index.ts) puede servir de base para implementar un gateway de importacion con recibos firmados y cadena WORM sobre Redis, NATS o almacenamiento WORM en produccion.
- Evaluacion de proveedores de infraestructura soberana: el flujo de tres pasos y la certificacion de participante permiten a un equipo probar el ecosistema SACM antes de comprometerse con la licencia comercial propietaria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al no tratarse de un modelo de lenguaje, no aplican metricas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el componente no ejecuta inferencia de red neuronal.
- GPU recomendadas: no aplica.
- Cabe en GPU consumer: no aplica.
- Opciones de despliegue: ejecucion local del motor de referencia TypeScript con Node.js (npm install, npm test); despliegue como endpoint HTTP en produccion a traves del repositorio DEVFLOW-FINANCE con Redis, NATS y almacenamiento WORM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se identifican en la informacion proporcionada modelos comparables de la misma categoria; el componente es una capa de compatibilidad e importacion, no un modelo de lenguaje.

## Limitaciones y advertencias

- No es un modelo de IA: no genera texto, no razona y no soporta tool calling ni agentes. Cualquier evaluacion como modelo de lenguaje carece de sentido.
- La ficha de Hugging Face no declara pipeline, idiomas ni pesos; el contenido tecnico proviene unicamente de la model card y del repositorio enlazado.
- El endpoint de importacion es publico y no requiere autenticacion, lo que debe tenerse en cuenta en despliegues expuestos a Internet.
- La licencia AGPL-3.0 impone obligaciones de comparticion de codigo fuente y de uso en red; para productos comerciales propietarios se requiere una licencia comercial de Snapkitty Collective LLC (contacto indicado en la model card).
- Las versiones publicadas antes del 2026-10-07 estaban bajo BSD-2-Clause y conservan esos terminos.
- El motor incluido es intencionadamente en memoria y con pocas dependencias; no esta pensado para persistencia en produccion, que se delega en DEVFLOW-FINANCE.
- Riesgo de alucinacion y sesgos conocidos: no aplica al no ser un modelo generativo; no se documentan sesgos.
- El ecosistema descrito (SACM, SEIT Charter, certificaciones observer/sovereign/igneous) no cuenta con documentacion independiente en la informacion proporcionada, por lo que su comportamiento en produccion no puede verificarse.

## Enlaces

- Hugging Face: https://huggingface.co/Snapkitty/sacm-bridge
- Repositorio principal: https://github.com/SNAPKITTYWEST/sacm-bridge
- Implementacion completa: https://github.com/SNAPKITTYWEST/DEVFLOW-FINANCE
- Fork 2 (sacm-optimizer): https://github.com/SNAPKITTY-COLLECTIVE-LIMITED-FLP/sacm-optimizer
- Fork 3 (sacm-sovereign): https://github.com/SNAPKITTY-COLLECTIVE-LIMITED-FLP/sacm-sovereign
- Endpoint publico de importacion: https://collectivekitty.com/api/gateway/bridge
- Contacto para licencia comercial: A.parr@belespritdaccord.uk
