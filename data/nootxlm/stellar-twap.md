# nootxlm/stellar-twap

## Resumen

Stellar TWAP no es un modelo de inteligencia artificial, sino una herramienta de ejecución de órdenes sobre la red Stellar: un contrato Soroban (vault) en Rust, un "keeper" que trocea y ejecuta las órdenes, un servicio de relay y una cartera con passkeys. La publicación en Hugging Face (nootxlm/stellar-twap) contiene el código y la documentación del release, no pesos de red neuronal, por lo que las filas de arquitectura, parámetros y cuantización aparecen como "no disponible".

El problema que resuelve es el slippage de órdenes grandes en libros de poca liquidez: en lugar de enviar una única operación que mueva el precio en contra del operador, divide la orden en rodajas ejecutadas a lo largo del tiempo y solo cuando el precio está cerca del precio medio, de modo que el precio medio de ejecución se mantenga próximo al justo. Soporta TWAP (basado en reloj), iceberg (porción visible reducida), órdenes de participación (porcentaje del volumen del mercado) y VWAP (siguiendo el perfil de volumen del mercado).

Es relevante porque el contrato está desplegado y probado en la red principal de Stellar (versión 8, con migración y autoridad de administración multifirma de dos claves), con tres ejecuciones reales del operador y una primera orden de un usuario externo mediante cartera con passkey. La comisión del servicio es del 0,1 % sobre lo recibido por la orden, configurada en el vault y mostrada en la propia orden.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo de IA: sistema de ejecución de órdenes compuesto por contrato Soroban (Rust), keeper, relay y front-end de cartera |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No aplica; el repositorio contiene código fuente, build desplegado, tests y documentación (tamaño de repo 0,0 GB) |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni datos de entrenamiento que describir. El sistema se compone de: un vault Soroban en Rust que custodia cada depósito y las reglas de su orden (activo a comprar o vender, importe total, duración y número de rodajas); un keeper que ejecuta cada rodaja allí donde la operación sea mejor en ese momento (exchange Classic, pools Soroban), que sopesa rutas, elige la ruta de comisión, reconcilia cualquier ejecución dudosa contra la cadena antes de volver a operar, vincula un sobre a cada rodaja y contabiliza la cuenta de trading común frente al remanente de cada orden en cada ciclo; y un servicio de relay activo en mainnet que transporta órdenes firmadas y paga sus comisiones de red sin autorizar nada por sí mismo.

Entre los detalles de ingeniería destacables: el vault es actualizable, las órdenes se pueden pausar o cancelar en cualquier momento devolviendo al titular lo no ejecutado, y lo ya recibido se puede retirar mientras la orden sigue activa. La versión 8 se sembró con una regla corregida (suma de los saldos de cada orden, nunca la fórmula de contador antigua) y la autoridad de actualización pasó a una cuenta dedicada con dos claves firmantes obligatorias, verificado en mainnet (una firma rechazada, dos aceptadas). Las comisiones de la actualización se pagaron a través de OpenZeppelin Channels, sin coste para la tesorería. Existe un registro completo de pruebas, rondas adversarias y un estudio público de las ejecuciones terminadas, incluidas las partes que fallaron.

## Capacidades

- Ejecución temporal de órdenes: TWAP por reloj, iceberg con porción visible reducida, órdenes de participación por porcentaje del volumen del mercado y VWAP según el perfil de volumen del mercado.
- Duraraciones configurables: desde una hora hasta un día, semana, mes o más.
- Cancelación y pausa en cualquier momento, con devolución del remanente al titular.
- Retirada de lo ya recibido mientras la orden sigue ejecutándose.
- Selección de par arbitario: el usuario elige activo entregado y activo recibido dentro de las rutas disponibles.
- Enrutamiento dinámico entre el exchange Classic y los pools Soroban, con elección de la ruta de comisión.
- Cartera con clave secreta convencional o cartera con passkey sin clave secreta.
- Patrocinio de comisiones de red mediante relay por OpenZeppelin Channels, con opción de que el creador de la orden pague la comisión él mismo (fallback directo).
- Integración con Wallets Kit para el front-end.

## Casos de uso

- Ejecución de ventas grandes sin impacto en el precio: una orden de 10 000 AQUA vendida en 24 rodajas durante 24 horas se ejecutó a un precio medio un 0,233 % por debajo del precio medio inicial; el mismo esquema aplica a cualquier tamaño que excedería la profundidad del libro.
- Tesorerías de proyectos Stellar: el repositorio incluye una lista de siete proyectos con tesorerías on-chain susceptibles de usar la herramienta, con evidencia leída en primera persona y notas enviadas a cada uno; el caso típico es convertir ingresos recurrentes de un token nativo a XLM o USDC sin mover el mercado.
- Órdenes iceberg para posiciones persistentes: muestra solo una rodaja pequeña a la vez, útil para no revelar el tamaño total de la posición en mercados con formadores que detectan tamaños.
- Órdenes de participación: ejecutar un porcentaje fijado del volumen que el propio mercado genera, adecuado para fondos que quieren alinearse con la liquidez real y no superarla.
- VWAP para seguimiento de un índice de referencia: replicar el perfil de volumen del mercado para comparar el precio de ejecución contra el VWAP del periodo.
- Integración en flujos con passkeys y patrocinio de gas: usuarios sin conocimiento de claves secretas pueden crear órdenes desde una cartera con passkey y pagar cero comisiones de red, con el coste asumido por el relay o por el creador de la orden.
- Custodia de tesorería con control multifirma: el vault admite upgrades in situ sin que los depositantes muevan fondos, y la autoridad de administración exige dos firmas, lo que permite gobernar la configuración sin un único punto de fallo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos datos de rendimiento proporcionados son ejecuciones en mainnet: la primera venta de 10 000 AQUA en 24 rodajas terminó un 0,233 % por debajo del precio medio inicial; las ejecuciones segunda y tercera operaron a través del vault (300 AQUA cada una, en 3 y 6 rodajas) con la comisión del 0,1 % cargada exactamente en cadena.

## Requisitos de hardware

- No aplica cómputo de GPU: no hay pesos ni inferencia de modelos de IA.
- Para operar el keeper se requiere un nodo/endpoint de la red Stellar y la capacidad de firmar transacciones; se desconoce el coste o los requisitos mínimos de máquina a partir de la información disponible.
- Opciones de despliegue: el contrato se despliega en Soroban (Stellar mainnet, ya activo en versión 8), el keeper y el relay son servicios independientes, y el front-end se sirve como página web con Wallets Kit y cartera de passkeys.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otras herramientas de ejecución de órdenes o contratos TWAP equivalentes en Stellar ni en otras cadenas.

## Limitaciones y advertencias

- No es un modelo de IA ni un LLM: cualquier uso que busque inferencia, generación de texto u otras capacidades de machine learning es inapropiado.
- La licencia no está declarada en la información disponible; debe verificarse antes de cualquier uso comercial o redistribución.
- El depósito y el uso implican custodia de fondos reales en mainnet; el contrato permite upgrades por la autoridad administradora, por lo que los usuarios dependen de la higiene de esa gobernanza multifirma.
- El servicio cobra un 0,1 % sobre lo recibido por cada orden completada; las órdenes canceladas no pagan nada.
- El patrocinio de comisiones por relay depende de que la red Channels pueda transportar la orden; existe fallback directo, pero en ese caso la comisión la paga el creador de la orden.
- El propio registro documenta un intento inicial detenido limpiamente antes de mover nada en el vault, por falta de fondos de la cartera de la tesorería para la reserva de la nueva cuenta administradora; conviene planificar la financiación previa a cualquier migración.
- Se documenta un estudio público de partes que no funcionaron y de dónde se rompen; conviene leerlo antes de operar con importes relevantes.
- El repositorio tiene 0 descargas y 0 likes, sin pipeline declarado y con tamaño de 0,0 GB; la evidencia de uso se limita a tres ejecuciones del propio operador y una orden inicial de un usuario externo.

## Enlaces

- [Hugging Face: nootxlm/stellar-twap](https://huggingface.co/nootxlm/stellar-twap)
- No se han proporcionado en la búsqueda web otros enlaces (paper, blog, repositorio de código o demo) que verificar.
