# nootxlm/stellar-twap

## Resumen

Stellar TWAP es una herramienta de ejecución de órdenes fragmentadas (TWAP, iceberg, VWAP y órdenes de participación) sobre la red Stellar, publicada por el usuario `nootxlm` en el repositorio `nootxlm/stellar-twap`. A diferencia de un modelo de lenguaje o de aprendizaje automático, el artefacto publicado es un sistema de contratos inteligentes en Soroban escritos en Rust, junto con un keeper, un servicio de relay, componentes de billetera y el código del sitio web asociado.

El problema que resuelve es la ejecución de órdenes grandes en mercados poco profundos: un único intercambio desplaza el precio en contra del operador, por lo que la herramienta divide la orden en porciones pequeñas que se ejecutan a lo largo del tiempo y solo cuando el precio se sitúa cerca del precio medio. El depósito y las reglas de la orden (par, dirección, importe total, duración y número de porciones) se custodian en un contrato de bóveda Soroban, y un keeper ejecuta cada porción por la ruta más favorable disponible entre el exchange clásico y los pools de Soroban.

La relevancia del proyecto radica en su estado de despliegue: la bóveda se encuentra en la red principal de Stellar en la versión 7, con ejecuciones reales registradas y auditorías informales documentadas. No se trata de un modelo con pesos, arquitectura neuronal ni tarjeta de modelo en el sentido habitual, y el repositorio de Hugging Face ocupa 0.0 GB, por lo que no contiene parámetros ni artefactos de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el artefacto es un sistema de contratos inteligentes Soroban en Rust con keeper, relay y billetera; no es un modelo neuronal) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la documentación se publica en inglés) |
| Licencia | no disponible (la model card indica "Use it, learn from it, build on it. It is a gift", sin licencia formal especificada) |
| Formato de pesos | no disponible (código fuente Rust, contratos desplegados y pruebas; no hay pesos) |

## Arquitectura y entrenamiento

El sistema se compone de una bóveda Soroban (contrato en Rust, versión 7 en la red principal de Stellar) que almacena cada depósito y las reglas de la orden: activo a intercambiar, dirección de compra o venta, importe total, duración y número de porciones. Un keeper externo ejecuta las porciones seleccionando la mejor ruta disponible en cada momento entre el exchange clásico y los pools de Soroban. La bóveda es actualizable, lo que permite desplegar mejoras sin que los usuarios tengan que mover sus depósitos manualmente.

Además del TWAP basado en tiempo, el keeper implementa órdenes iceberg (que muestran solo una porción visible cada vez), órdenes de participación (que operan como una cuota fija del volumen que ejecuta el mercado) y órdenes VWAP (que siguen la forma de volumen del propio mercado). El keeper incorpora conciliación contra la cadena ante aterrizajes de operaciones ambiguos, vincula un sobre firmado a cada porción y contabiliza la cuenta de trading compartida frente al remanente de cada orden en cada ciclo. El servicio de relay, activo en la red principal, transporta órdenes firmadas y paga sus comisiones de red por medio de OpenZeppelin Channels cuando estos pueden transportarlas, con alternativa directa.

No se describe ningún entrenamiento con datos: no hay corpus, fases de ajuste (RLHF/DPO) ni proceso de optimización de parámetros. El componente de tipo "política" es determinista y se valida con un arnés de pruebas propio contra contratos de token y pool construidos en casa. La comisión del servicio es del 0,1% sobre lo que recibe la orden completada, fijada en la bóveda y visible en la propia orden; una orden cancelada no paga nada.

## Capacidades

- Ejecución fraccionada de órdenes grandes en el tiempo (TWAP) con duraciones desde una hora hasta más de un mes.
- Ejecución iceberg con porción visible reducida, órdenes de participación sobre el volumen del mercado y órdenes VWAP ajustadas a la forma de volumen.
- Selección dinámica de ruta de ejecución entre el exchange clásico y los pools de Soroban.
- Pausa y cancelación de órdenes en cualquier momento, con devolución del remanente no ejecutado al titular.
- Retirada de lo ya recibido mientras la orden sigue en curso, de modo que una orden larga no bloquea los fondos generados.
- Conexión mediante billeteras existentes o billetera con passkey sin clave secreta.
- Pago de comisiones de red mediante un relay sobre OpenZeppelin Channels, con opción de que el creador de la orden pague la comisión directamente.
- Compatibilidad con cualquier par que las rutas puedan soportar, eligiendo el usuario activo y activo recibido.
- Bóveda actualizable por versiones sucesivas sin migración manual de depósitos.

## Casos de uso

- Ejecución de ventas de gran tamaño en mercados con poca liquidez: la orden se divide en porciones y solo se ejecuta cuando el precio se acerca al precio medio, reduciendo el impacto acumulado frente a una sola operación.
- Tesorerías de proyectos que necesitan deshacerse de un importe de token a lo largo de días o semanas sin mover la cotización: la duración, el número de porciones y la cancelación son parámetros del depósito en la bóveda.
- Estrategias de acumulación de posiciones mediante órdenes de participación: la orden ejecuta una cuota fija del volumen que el mercado está haciendo, lo que la aproxima al comportamiento de un inversor institucional.
- Distribución de recompensas o tesorería mediante órdenes VWAP: la ejecución sigue la forma de volumen del mercado, buscando un precio medio coherente con el mercado a lo largo de la operación.
- Operaciones con passkey en dispositivos sin gestión de clave privada: el usuario crea la orden desde una billetera con passkey y el relay paga las comisiones de red por medio de OpenZeppelin Channels.
- Coinhabilitación de rutas entre el exchange clásico y los pools de Soroban: el keeper evalúa qué ruta ofrece mejor precio para cada porción, útil cuando el mejor precio cambia entre mercados.
- Uso educativo o de referencia para construir sistemas de ejecución sobre Soroban: el repositorio incluye la bóveda, el keeper, el relay, el arnés de pruebas y las notas de diseño completas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La documentación registra datos de ejecución real, no de evaluación comparativa:

| Ejecución | Operación | Resultado |
|---|---|---|
| Prueba en red principal 1 | 10.000 AQUA vendidos a XLM en 24 porciones | Precio medio final 0,233% por debajo del precio medio inicial |
| Prueba en red principal 2 | 300 AQUA en 3 porciones a través de la bóveda | Comisión del 0,1% cobrada exactamente en cadena |
| Prueba en red principal 3 | 300 AQUA en 6 porciones a través de la bóveda | Comisión del 0,1% cobrada exactamente en cadena |
| Usuario externo | 500 AQUA a USDC desde una billetera con passkey de un tercero | Orden completada, ejecutada por el keeper en su propia máquina |
| Usuario externo | 500 AQUA a XLM desde la misma billetera | Orden creada desde el sitio web |

## Requisitos de hardware

- VRAM para inferencia: no aplica, el artefacto no contiene un modelo con pesos ni requiere GPU.
- GPU recomendadas: no aplica; el sistema es un conjunto de contratos on-chain y servicios en red.
- Ejecución en consumidor: sí, cualquier máquina capaz de ejecutar un keeper y un nodo o cliente de Stellar.
- Opciones de despliegue: el contrato de bóveda está desplegado en la red principal de Stellar en la versión 7; el keeper y el relay se ejecutan como servicios independientes. El repositorio de Hugging Face ocupa 0.0 GB y no incluye artefactos pesados.
- Latencia y throughput: no disponible. No se proporcionan mediciones de latencia por porción ni de námero de órdenes por ciclo.

## Comparativa con modelos similares

| Sistema | Tipo | Cadena | Estado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Stellar TWAP (nootxlm/stellar-twap) | Ejecución fraccionada TWAP, iceberg, VWAP y participación en Soroban | Stellar | Bóveda en versión 7 en mainnet, ejecuciones registradas | No disponible (documentación abierta) | Repositorio de Hugging Face, sitio y registro público de órdenes |
| Kits de TWAP en DEX de EVM | Ejecución fraccionada on-chain | EVM | no disponible | no disponible | no disponible |
| Herramientas de TWAP centralizadas de brokers | Ejecución fraccionada off-chain | No aplica | no disponible | no disponible | no disponible |

No se han identificado modelos comparables en la información proporcionada; los alternativas de la tabla son descripciones genéricas de la categoría y no cuentan con datos verificados en este repositorio.

## Limitaciones y advertencias

- El elemento publicado en Hugging Face no es un modelo de lenguaje: no tiene pesos, tokenizador, configuración de inferencia ni tarjeta de modelo orientada a evaluación. Cualquier solicitud de inferencia de texto no tiene sentido sobre este repositorio.
- Licencia: no disponible de forma explícita. La card invita a usar, aprender y construir, pero no se indica una licencia formal, por lo que el uso comercial requiere confirmación para el código y para los contratos desplegados.
- Riesgo de fallo operativo del keeper: la documentación registra un fallo del keeper que ejecutó una porción dos veces; el visitante afectado fue resarcido con fondos de la casa y la corrección está incluida en el keeper actual.
- Riesgo de seguridad en contratos: se describe una ronda de seguridad informal en la que cuentas ajenas intentaron mover, modificar y retirar fondos de órdenes de otras personas, sin éxito, y un escaneo posterior que encontró una brecha adicional entre órdenes; las correcciones se probaron en red de test y se llevaron a la versión 7. No se menciona una auditoría formal de terceros.
- Concentración de la ejecución: depende de que el keeper opere correctamente en el momento previsto; las órdenes son de ejecución temporal y no una garantía de precio.
- Comisión: el servicio retiene un 0,1% sobre lo que recibe la orden completa; las órdenes canceladas no pagan nada.
- Idiomas: la documentación está en inglés; el sistema no tiene capacidades lingüísticas como tales.
- Estado de las órdenes de tipos avanzados: las formas iceberg, de participación y VWAP están probadas de extremo a extremo en red de test, no en red principal según la documentación.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nootxlm/stellar-twap
- Registro público de órdenes: https://aemb.pro/twap/orders
- Sitio del proyecto: https://aemb.pro
