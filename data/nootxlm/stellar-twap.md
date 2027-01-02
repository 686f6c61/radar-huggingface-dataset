# nootxlm/stellar-twap

## Resumen

"Stellar TWAP" (ID `nootxlm/stellar-twap`) no es un modelo de lenguajes ni una red neuronal: es un proyecto de software cuyo artefacto público en Hugging Face es, segun la model card, un vault de Soroban escrito en Rust junto con un keeper, un servicio de relay y el codigo de su web. El sistema divide una orden grande en slices ejecutados a lo largo del tiempo y solo opera cada slice cuando el precio esta cerca del precio medio, de modo que el precio medio de ejecucion se acerque al precio justo y se reduzca el impacto de mercado en intercambios con poca liquidez.

El repositorio indica un tamano de 0,0 GB, por lo que no contiene pesos, tokenizador ni configuracion de inferencia, y la ficha de Hugging Face no declara pipeline, licencia ni idiomas soportados. La version documentada del vault es la 9, con un limite por orden de comision de red (`cap`) contabilizado desde las tarifas reales de las transacciones liquidadas; el keeper soporta ordenes TWAP, iceberg, de participacion y VWAP, y rutas Classic, pools Soroban (Soroswap, Phoenix y una ruta tipo Aquarius en testnet).

Es relevante ahora para desarrolladores del ecosistema Stellar/Soroban porque el proyecto publica su codigo compilado, sus pruebas, el registro de actualizacion en mainnet y un estudio publico de ejecuciones. Para quien evalue modelos de IA, la conclusion es directa: la ficha no describe un modelo y no hay datos de arquitectura, parametros ni contexto que reportar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de IA; el proyecto describe un vault Soroban en Rust y un keeper) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible (no declarada en la ficha de Hugging Face ni en la model card) |
| Formato de pesos | no disponible (tamano del repo: 0,0 GB; sin safetensors, GGUF ni tokenizador) |

## Arquitectura y entrenamiento

La informacion disponible no describe ninguna arquitectura de modelo de IA ni datos de entrenamiento, por lo que no procede hablar de tokens de entrenamiento, composicion del dataset ni fases de RLHF o DPO. El proyecto se presenta como un sistema de ejecucion de ordenes sobre Stellar: un vault de Soroban guarda cada deposito y las reglas de su orden (activo, compra o venta, cantidad total, duracion, numero de slices), y un keeper ejecuta los slices donde mejor se liquida cada uno entre el intercambio Classic, los pools de Soroban y la ruta de relay.

El proyecto si documenta decisiones tecnicas del sistema descrito: un vault actualizable (version 9) con un cap por orden de comision de red cargado desde las tarifas reales de las transacciones que llegan a cadena, reintentos acotados en las lecturas de Soroban, una sola envoltura vinculada a cada slice, conciliacion contra la cadena cuando el aterrizaje de un trade no esta claro, y transporte de relay primero por OpenZeppelin Channels con alternativa directa. La model card describe la ruta tipo Aquarius como parcial: no reproduce el router, el descubrimiento de pools por hash ni el enrutado encadenado o partido, solo la familia de pool volatil, y el slice en un pool real de Aquarius en mainnet queda como una pasada aparte.

## Capacidades

- Ejecucion de ordenes TWAP en slices con precio promedio ponderado en el tiempo; el keeper solo opera un slice cuando el precio esta cerca del precio medio.
- Politicas adicionales de ejecucion: ordenes iceberg (slice visible pequena), ordenes de participacion (cuota del volumen que mueve el mercado) y ordenes VWAP (que siguen la forma de volumen del mercado).
- Gestion del ciclo de vida de la orden: pausa, cancelacion y devolucion del remanente no ejecutado; la parte ya recibida se puede retirar mientras la orden sigue activa.
- Enrutado de ejecucion: intercambio Classic, pools de Soroban mediante el router de Soroswap y el pool de Phoenix, y una ruta tipo Aquarius solo en testnet.
- Contabilidad de comisiones de red por orden: cap en el vault, cargo desde las tarifas reales de las transacciones que llegan a cadena y rechazo de entradas de trading al alcanzar el cap, sin bloquear las salidas del propietario ni las vias de recuperacion.
- Monedero por wallet existente o por passkey sin clave secreta; pago de comisiones de red via relay con OpenZeppelin Channels o a cargo del creador de la orden.
- Comision de servicio del 0,1% sobre lo que recibe la orden completada; una orden cancelada no paga nada.
- No tiene capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni agentes: no es un modelo de IA y no declara pipeline en Hugging Face.

## Casos de uso

- Ejecucion de ventas grandes en un DEX de liquidez reducida: un usuario divide la venta de un activo en slices repartidos en horas o dias y solo autoriza cada slice si el precio esta cerca del medio, lo que reduce el impacto sobre el precio y evita ejecutar contra extremos de libro en un mercado coupling.
- Tesoreria de proyectos Stellar: la model card incluye una lista de proyectos cuyas tesorerias on-chain podrian usar el servicio; el uso seria recolocar un activo de tesoreria en varias semanas con ordenes VWAP que sigan la forma de volumen del mercado en lugar de una orden a mercado unica.
- Estrategia de participacion en mercado: una orden configurada como porcentaje del volumen que mueve el propio mercado permite acumular o deshacer posicion sin superar una cuota fija de la actividad real, util para market makers y fondos con posiciones de las que no quieren ser la mayor parte del libro.
- Acumulacion discrecional con iceberg: un comprador con una tesis de largo plazo puede mantener visible solo una slice pequena a la vez, de modo que el resto de la orden no queda expuesto en el intercambio.
- Pago de comisiones de red para usuarios sin saldo del token nativo: las ordenes creadas con passkey pueden enviar las comisiones por el relay de OpenZeppelin Channels, lo que permite onboarding de usuarios que no tienen fondos para gas, con el limite por orden actuando como control de gasto.
- Integracion custodial y tesoreria automatizada: como el vault es actualizable y la orden admite pausa, cancelacion y retirada parcial, un operador puede automatizar politicas de ejecucion y recuperar remanentes sin rehacer los depositos.
- Auditoria y verificacion de builds: el release publica el codigo compilado optimizado junto al registro de actualizacion en mainnet, lo que permite a un equipo de seguridad reconstruir el binario y compararlo con el desplegado en cadena antes de depositar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card si menciona dos cifras operativas en mainnet: una orden propia con cap de 500.000 stroops fijado antes de su primer slice acumulo 70.002 stroops de comisiones de red reales y no fue rechazada, y una venta anterior a esa orden acumulo 92.677 stroops sin cap. No hay metricas de calidad de ejecucion, slippage, latencia del keeper ni throughput publicadas.

## Requisitos de hardware

- VRAM para inferencia: no aplica; el proyecto no distribuye pesos ni ejecuta inferencia de modelos.
- GPU recomendadas: no aplica. El codigo es Rust y despliega como contrato Soroban en la red Stellar, por lo que los recursos relevantes son los de la cadena (CPU y almacenamiento en los nodos validadores) y los de los servidores que ejecuten el keeper.
- Ejecucion en GPU de consumo: no aplica.
- Opciones de despliegue: contrato Soroban en mainnet (version 9) y en testnet; keeper y servicio de relay como procesos propios; el cliente web y las piezas de monedero (Wallets Kit y passkey) se sirven como paginas web.
- Latencia y throughput: no disponibles. La model card solo describe limites de politica (el slice solo se ejecuta cuando el precio esta cerca del medio, con reintentos acotados en las lecturas y conciliacion contra la cadena cuando el aterrizaje no esta claro).

## Comparativa con modelos similares

No disponible en lo que respecta a modelos de IA: la ficha no contiene parametros, contexto ni rendimiento evaluable, de modo que no hay comparativa posible con modelos de misma categoria o tamano. Como referencia del mismo dominio, la model card situa rutas alternativas de ejecucion, no modelos: el router de Soroswap y el pool de Phoenix en Soroban, y una ruta tipo Aquarius en testnet. No se indican cifras comparativas entre ellas.

## Limitaciones y advertencias

- No es un modelo de IA: no hay pesos, tokenizador ni pipeline declarados en Hugging Face, y el repo ocupa 0,0 GB. Cualquier evaluacion como modelo de lenguajes carece de sentido con esta informacion.
- Licencia no declarada: la ficha no indica licencia y la model card tampoco la menciona; antes de uso comercial hay que obtenerla del autor, porque sin licencia no se concede derecho de uso.
- Cifras de despliegue no verificables por terceros con la informacion disponible: la model card afirma actividad en mainnet (cap,вода comisiones, upgrade de version 9) pero la ficha no aporta direccion de contrato, red ni registro enlazado.
- Cobertura de rutas incompleta: la ruta tipo Aquarius esta probada solo en testnet contra un pool construido por el propio proyecto y no reproduce el router, el descubrimiento de pools por hash ni el enrutado encadenado o partido; solo cubre la familia de pool volatil.
- Dependencia de infraestructura: el keeper, el relay y los proveedores de liquidez son componentes criticos; la model card describe reintentos acotados y parada ante discrepancia entre los contadores del vault y el espejo del keeper, lo que implica que el servicio puede detenerse.
- Riesgo de ejecucion: el diseno depende de que el precio se acerque al medio para ejecutar cada slice; en mercados unidireccionales o con volatilidad alta la orden puede tardar mas de lo previsto o quedar parcialmente sin ejecutar, y su remanente solo se recupera cancelando.
- Comision de servicio: 0,1% sobre lo que recibe la orden completada; a considerar frente a ordenes a mercado con comisiones por transaccion.
- Compatibilidad comunitaria: etiqueta `region:us` en Hugging Face, sin declaracion de idiomas ni de usuarios; no hay descargas ni likes ni soporte documentado mas alla de la model card.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/nootxlm/stellar-twap
- Repositorio, release, documentacion de diseno, registro de pruebas y pagina del estudio: no se han proporcionado enlaces adicionales en la informacion disponible. La model card menciona un vault Soroban en Rust, un keeper, un servicio de relay en mainnet, piezas de monedero (Wallets Kit y passkey), su web con pagina de estudio y pruebas de harness, pero sin URL publicadas en el material recibido.
