# Snapkitty/sacm-optimizer

## Resumen

SACM Optimizer es un componente de software publicado en Hugging Face bajo el identificador `Snapkitty/sacm-optimizer`, desarrollado por el colectivo SnapKitty (SnapKitty Collective × SEIT, Sovereign AI Mesh). No se trata de un modelo de lenguaje ni de una red neuronal entrenada, sino de una pieza de infraestructura: la bifurcación 2 (Fork 2) de un pipeline de migración denominado Project S, que implementa un mecanismo de consenso entre agentes llamado WORM-Causal Consensus Mesh. El repositorio incluye un motor de referencia en TypeScript con validadores (ORACLE, SENTINEL, CIPHER, AXIOM, MNEMEX) y pruebas de cuórum, rechazo y verificación de pruebas criptográficas.

El problema que aborda, según su model card, es el de la coordinación entre agentes sin un protocolo de consenso tradicional ni rondas de votación: cada agente escribe su voto en una cadena WORM (write-once-read-many) y el orden causal de la cadena actúa como mecanismo de coordinación. Cuando se alcanza un cuórum del 60 %, la carga útil se sella criptográficamente mediante HMAC.

Es relevante para desarrolladores que trabajen en sistemas multiagente, pipelines de validación distribuida o arquitecturas de confianza con registro inmutable, aunque conviene advertir que la documentación mezcla terminología técnica con afirmaciones no verificables (el llamado "Quantum Effect") y que no se ha publicado ningún benchmark ni especificación de modelo. La ficha, por tanto, describe el artefacto tal como está documentado, marcando como "no disponible" todo dato ausente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | WORM-Causal Consensus Mesh (sistema multiagente con cadena WORM y sellado HMAC); no es un transformer ni un modelo neuronal |
| Parametros totales | no disponible (no aplica: no es un modelo de parametros) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible |
| Licencia | AGPL-3.0 (las versiones publicadas antes del 2026-10-07 estaban bajo BSD-2-Clause) |
| Formato de pesos | no disponible; el repositorio distribuye codigo TypeScript (motor de referencia en `src/index.ts`) y se instala con npm |

## Arquitectura y entrenamiento

El sistema se describe como una malla de consenso causal: cinco agentes (ORACLE, SENTINEL, CIPHER, AXIOM y MNEMEX) evalúan de forma independiente un proyecto previamente "bridged" (Fork 1) y escriben su voto en una cadena WORM en secuencia. Cada voto se firma con `HMAC(agent:sacmId:vote:ts)` y queda ordenado causalmente por su posición en la cadena, de modo que no existe un coordinador central ni rondas de votación. Al alcanzar el 60 % de cuórum (3 de 5 votos según el ejemplo de respuesta de la API), se genera una prueba de consenso sellada con `wormHash = HMAC(all signatures)` y se devuelve un `consensusId`, `approvalCount` y `sealedAt`.

No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni técnicas de RLHF/DPO, porque no se trata de un modelo entrenado. La innovación técnica declarada es el uso de la propia cadena como protocolo de coordinación, eliminando el fallo del coordinador y los round-trips. El motor de referencia incluye validadores que, según la model card, no aprueban ciegamente: SENTINEL rechaza campos que parezcan credenciales, CIPHER vincula evidencia de digest de la carga útil, AXIOM marca metadatos de vendor lock y MNEMEX verifica la forma del ancla causal. La documentación menciona además dos arquitecturas hermanas (Entangled Partner FSM y Stochastic Resonance Intelligence Layer) que no se implementan en este repositorio.

## Capacidades

- Evaluación multiagente de proyectos con cinco validadores independientes y roles diferenciados.
- Consenso sin coordinador basado en orden causal de una cadena WORM, con umbral de cuórum configurable (60 % en la documentación).
- Sellado criptográfico de la carga útil mediante HMAC y generación de un `wormHash` verificable.
- Validación de seguridad básica: detección de campos tipo credencial, vinculación de digest de payload, marcado de metadatos de vendor lock y comprobación de anclas causales.
- Exposición como servicio HTTP mediante endpoint (`POST /api/gateway/optimizer`) con autenticación por cookie de sesión (next-auth) y parámetro `sacmId`.
- Motor de referencia ejecutable en TypeScript con suite de pruebas (`npm test`) para cuórum, rechazo y verificación de pruebas.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes conversacionales ni multilingüismo en el sentido habitual de un modelo de IA.

## Casos de uso

- Validación de pipelines de migración: el sistema recibe un proyecto bridged identificado por `sacmId` y devuelve un veredicto sellado con cuórum, lo que permite auditar cada migración con una prueba criptográfica reproducible.
- Registro de auditoría inmutable: al escribir cada voto en una cadena WORM con firma HMAC, se obtiene un rastro verificable del orden de evaluación, útil en entornos con requisitos de trazabilidad.
- Sistemas multiagente sin coordinador: sirve como referencia de diseño para equipos que quieran eliminar el punto único de fallo de un coordinador central en flujos de decisión distribuida.
- Puerta de aprobación en CI/CD: el endpoint puede integrarse como paso de validación previo a un despliegue, bloqueando la promoción si no se alcanza el cuórum o si SENTINEL detecta credenciales en la carga útil.
- Detección de vendor lock-in en revisiones de dependencias: el validador AXIOM marca metadatos de bloqueo de proveedor, lo que permite incorporar esta comprobación a procesos de revisión de arquitectura.
- Verificación de integridad de payloads: CIPHER vincula el digest del payload a la prueba de consenso, lo que permite comprobar a posteriori que la carga evaluada no se ha alterado.
- Prototipado de protocolos de consenso ligeros: el motor TypeScript y sus pruebas sirven como base para experimentar con umbrales de cuórum y reglas de validación propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de latencia, throughput, precisión de validación ni comparaciones cuantitativas con otros sistemas.

## Requisitos de hardware

- No aplica VRAM de GPU: el artefacto es código TypeScript ejecutable con Node.js y npm, sin pesos ni inferencia neuronal.
- Requisitos de ejecución: entorno Node.js con `npm install` y `npm test`; el endpoint de referencia se documenta contra `https://collectivekitty.com/api/gateway/optimizer`, por lo que el uso en producción depende de un servicio externo.
- GPU recomendadas: no disponible (no requiere GPU).
- Cabe en cualquier equipo de desarrollo convencional; no se especifican requisitos mínimos de CPU ni memoria.
- Opciones de despliegue: ejecución local con npm, o consumo del endpoint HTTP documentado con autenticación por cookie de sesión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada sistemas comparables de la misma categoría (mallas de consenso multiagente con cadena WORM) ni se ofrecen datos de rendimiento que permitan una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no escribe código ni procesa imágenes; cualquier expectativa en ese sentido es incorrecta.
- La documentación incluye afirmaciones no verificables (el "Quantum Effect" observado el 2026-05-20, arquitecturas "novel" sin publicación revisada) que deben tratarse con escepticismo.
- El repositorio registra 0 descargas y 0 likes en Hugging Face, sin pipeline definido ni idiomas declarados; no hay evidencia de uso en producción.
- La licencia AGPL-3.0 impone obligaciones de compartición de código fuente, incluido el uso en red; para uso comercial propietario se requiere una licencia comercial separada del proveedor.
- Las versiones anteriores al 2026-10-07 se publicaron bajo BSD-2-Clause; las copias obtenidas bajo esos términos conservan esa licencia, lo que genera una situación de licencias mixtas que conviene revisar.
- El endpoint de ejemplo depende de un servicio externo y de autenticación por cookie de sesión; no se documenta un despliegue autónomo completo del servicio.
- El umbral de cuórum aparece como 60 % en el texto pero como 3 de 5 en el ejemplo de respuesta; conviene verificar la implementación antes de confiar en él.
- Riesgo de alucinación y sesgos: no aplica en el sentido de un modelo generativo, pero sí existe riesgo de que la terminología grandilocuente induzca a sobreestimar la madurez del proyecto.
- No se especifican garantías de seguridad criptográfica más allá del uso de HMAC, ni auditorías externas del código.

## Enlaces

- Hugging Face: https://huggingface.co/Snapkitty/sacm-optimizer
- Repositorio fuente: https://github.com/SNAPKITTYWEST/sacm-optimizer
- Implementación completa: https://github.com/SNAPKITTYWEST/DEVFLOW-FINANCE
- Fork 1 (sacm-bridge): https://github.com/SNAPKITTY-COLLECTIVE-LIMITED-FLP/sacm-bridge
- Fork 3 (sacm-sovereign): https://github.com/SNAPKITTY-COLLECTIVE-LIMITED-FLP/sacm-sovereign
- Caso de estudio (Quantum Effect): https://github.com/SNAPKITTY-COLLECTIVE-LIMITED-FLP/seit-institute/blob/main/QUANTUM_EFFECT_CASE_STUDY.md
- Contacto para licencia comercial: A.parr@belespritdaccord.uk
