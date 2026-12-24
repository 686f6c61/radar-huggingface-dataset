# nootxlm/stellar-twap

## Resumen

Stellar TWAP no es un modelo de inteligencia artificial, sino un componente de infraestructura financiera descentralizada publicado en el repositorio `nootxlm/stellar-twap` de Hugging Face. Se trata de una bóveda (vault) escrita en Soroban, el entorno de contratos inteligentes de la red Stellar, junto con un keeper que ejecuta órdenes de compra o venta fraccionadas en el tiempo para obtener un precio medio ponderado temporal (TWAP, *time-weighted average price*).

El problema que resuelve es el impacto de mercado: una orden grande en un libro de órdenes poco profundo desplaza el precio en contra del operador. La solución propuesta divide la orden total en porciones pequeñas que se ejecutan únicamente cuando el precio de mercado está cerca del precio medio, de modo que el precio medio de ejecución se mantiene próximo al valor razonable.

El paquete incluye el contrato de bóveda en Rust con sus pruebas, el keeper con sus pruebas, el sitio web, notas de diseño, un diseño de patrocinio de comisiones y un registro completo de pruebas con los fallos documentados. El autor lo publica como regalo para uso y aprendizaje, sin que se haya especificado licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (no es un modelo de IA; es un contrato inteligente Soroban en Rust mas un keeper) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible (el autor indica "Use it, learn from it, build on it. It is a gift", sin licencia explicita) |
| Formato de pesos | No aplica (codigo fuente Rust y artefactos de contrato Soroban) |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni proceso de entrenamiento asociado. El sistema se compone de dos piezas: una bóveda Soroban que custodia cada deposito y almacena las reglas de la orden (activo a operar, direccion compra o venta, importe total, duracion y numero de porciones), y un keeper que ejecuta las porciones en el mercado que ofrezca mejores condiciones en cada momento, ya sea el intercambio Classic de Stellar o los pools de Soroban.

La bóveda es actualizable (*upgradeable*), lo que permite mejorar la logica sin que los usuarios tengan que mover manualmente sus depositos. Las ordenes pueden durar una hora, un dia, una semana, un mes o mas, y pueden pausarse o cancelarse en cualquier momento, devolviendo al propietario la parte no ejecutada. El diseño incluye un mecanismo de patrocinio de comisiones (*fee sponsorship*) documentado en las notas de diseño.

## Capacidades

- Ejecucion de ordenes TWAP: divide una orden en porciones y las ejecuta solo cuando el precio esta cerca del precio medio.
- Custodia de depositos mediante boveda Soroban con reglas de orden persistidas on-chain.
- Ejecucion multi-venue: el keeper elige entre el intercambio Classic de Stellar y los pools de Soroban segun las condiciones del momento.
- Ordenes de larga duracion: desde una hora hasta un mes o mas.
- Pausa y cancelacion en cualquier momento, con devolucion del remanente al propietario.
- Actualizacion del contrato sin migracion manual de depositos.
- Patrocinio de comisiones para terceros.
- Verificacion on-chain de version del contrato.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, vision, audio, tool calling ni agentes, al no ser un modelo de IA.

## Casos de uso

- Ejecucion de ordenes grandes en libros poco profundos: el keeper trocea la orden y solo opera cuando el precio esta cerca del precio medio, reduciendo el impacto de mercado frente a una ejecucion unica.
- Tesoreria institucional en Stellar: una tesoreria que necesita convertir una posicion relevante en un plazo de dias o semanas puede programar la orden con un numero de porciones y una duracion determinados.
- Market making pasivo para usuarios finales: cualquier depositante puede colocar una orden de compra o venta con reglas de ejecucion claras y pausarla si cambian las condiciones.
- Automatizacion de DCA (*dollar cost averaging*): la division en porciones a lo largo del tiempo reproduce de forma nativa una estrategia de compra periodica.
- Integracion en agregadores y routers: el keeper puede consultar multiples venues (Classic y pools Soroban) y enrutar cada porcion al mejor precio disponible.
- Gestion de riesgo operativo: la posibilidad de pausar o cancelar en cualquier momento y recuperar el remanente permite abortar la ejecucion ante eventos de mercado.
- Prototipado y auditoria de contratos Soroban: el repositorio incluye pruebas, notas de diseño y un registro de fallos documentado, util como referencia para desarrolladores que construyan sobre Soroban.
- Patrocinio de comisiones para usuarios sin saldo: el diseño de *fee sponsorship* permite que un tercero pague las comisiones de red del usuario que opera la orden.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor documenta en el paquete un registro de pruebas con las partes que funcionaron y las que no, indicando donde falla cada una, pero no se han proporcionado metricas numericas de rendimiento en la informacion disponible.

## Requisitos de hardware

- No aplica: no es un modelo de IA y no requiere GPU ni VRAM para inferencia.
- El contrato de boveda se ejecuta en la red Stellar (testnet y mainnet) como contrato Soroban.
- El keeper es un proceso cliente que se ejecuta en un servidor convencional; no se especifican requisitos minimos de CPU, memoria o red en la informacion disponible.
- Opciones de despliegue: despliegue del contrato Soroban en la red Stellar y ejecucion del keeper como servicio; no se detallan imagenes Docker, binarios precompilados ni plataformas de despliegue concretas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de otros sistemas TWAP comparables en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo de IA: no debe evaluarse con criterios de LLM (parametros, contexto, benchmarks de lenguaje). Publicarlo en Hugging Face no lo convierte en un modelo.
- Licencia no especificada: el autor lo describe como un regalo para usar y aprender, pero no hay licencia explicita, lo que genera incertidumbre juridica para uso comercial en produccion.
- Estado de despliegue: la boveda esta desplegada en la red de pruebas de Stellar (testnet); el keeper ha operado porciones en vivo en el intercambio de testnet y la regla de trading se ha practicado en mainnet solo con cotizaciones reales, sin enviar ordenes.
- No hay evidencia de ejecucion en produccion con fondos reales en mainnet segun la informacion disponible.
- El registro de pruebas documenta explicitamente partes que no funcionan y donde se rompen; conviene revisarlo antes de integrar.
- Contrato actualizable: la capacidad de upgrade introduce un riesgo de gobernanza y de confianza en el administrador del contrato.
- Dependencia de terceros: el keeper depende de la disponibilidad y liquidez de los venues de Stellar (Classic y pools Soroban) y de la correcta lectura de precios.
- No se dispone de informacion sobre auditorias de seguridad externas.
- No se dispone de informacion sobre sesgos, alucinacion ni limitaciones de idioma, por no tratarse de un modelo de lenguaje.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nootxlm/stellar-twap
- No se han encontrado otros enlaces (paper, blog, repositorio de codigo, demo) en la informacion disponible.
