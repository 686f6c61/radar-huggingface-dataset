# wealthville-net/wealthville-solana-yield-intelligence

## Resumen

WealthVille Solana Yield Intelligence es un repositorio publicado en Hugging Face por la organizacion wealthville-net el 24 de diciembre de 2026, asociado a la plataforma WealthVille (wealthville.net). La model card no describe un modelo de lenguaje ni pesos entrenados: presenta un producto de analisis y automatizacion de rendimiento (yield) sobre la red Solana, con puntuacion mediante IA de liquidity pools, bovedas (vaults) no custodiales, senales por Telegram y una API publica de datos de pools. Las etiquetas del repositorio (solana, defi, yield-optimization, liquidity-pools, lp-analytics, non-custodial-vaults) confirman ese enfoque de dominio financiero descentralizado.

El material disponible no aporta arquitectura, numero de parametros, longitud de contexto, regimen de cuantizacion ni datos de entrenamiento, por lo que no es posible evaluar el componente de IA que supuestamente puntua los pools. El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y no declara licencia ni idiomas soportados. La informacion disponible permite documentar el producto y su propuesta funcional, pero no sus caracteristicas tecnicas como modelo.

Es relevante ahora porque aparece como una integracion reciente orientada a agentes (incluye un servidor MCP y un repositorio de integraciones en GitHub) para el ecosistema DeFi de Solana, un area donde la evaluacion de riesgo de liquidity pools exige combinar datos on-chain con analisis automatizado. No obstante, la ausencia total de especificaciones tecnicas y de licencia impide considerarlo un modelo evaluable o desplegable en produccion a partir de esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre arquitectura, datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de ajuste como RLHF o DPO. La model card no menciona pesos, checkpoints ni artefactos de inferencia; el contenido se limita a describir un producto de software con componentes de analisis de pools, senales y vaults.

La unica referencia tecnica concreta es la existencia de un servidor MCP (Model Context Protocol) alojado en wealthville.net/mcp y de integraciones en GitHub (github.com/amitesh-m/wealthville-integrations), lo que sugiere que el producto se expone a agentes o clientes compatibles con MCP, pero no se detalla que modelo subyacente realiza la puntuacion ni como se entrena o despliega.

## Capacidades

- Analisis y clasificacion de liquidity pools de Solana por retorno ajustado a riesgo.
- Puntuacion (scoring) con explicaciones en lenguaje natural de factores como sostenibilidad de comisiones, relacion volumen/TVL, historial de perdida impermanente, decaimiento de recompensas y concentracion de ballenas.
- Senales en tiempo real por Telegram sobre oportunidades de rendimiento, lanzamientos de nuevos pools y salidas por riesgo (risk-off).
- Bovedas inteligentes no custodiales para automatizar entrada, compounding y rebalanceo en Solana, manteniendo el control de las claves por parte del usuario.
- API publica con datos gratuitos de pools.
- Servidor MCP para integracion con agentes y clientes compatibles.
- Aplicacion Android (net.wealthville) y acceso web para consulta de datos.
- Referencia neutral de rendimiento entre cadenas (cross-chain), segun la descripcion del producto.

## Casos de uso

- Seleccion de liquidity pools por parte de un liquidity provider activo: el usuario consulta la puntuacion y las explicaciones de factores de riesgo antes de depositar capital, evitando pools con volumen/TVL bajo o recompensas en decaimiento.
- Automatizacion de compounding y rebalanceo: las bovedas no custodiales ejecutan la entrada, el reinvertido y el rebalanceo sin que el usuario ceda las claves privadas.
- Alertas de salida por riesgo: las senales de Telegram permiten reaccionar ante eventos de riesgo (risk-off) sin monitorizar manualmente cada pool.
- Integracion en flujos de agentes: mediante el servidor MCP, un agente puede consultar la puntuacion de pools y actuar sobre los datos dentro de una plataforma compatible con Model Context Protocol.
- Analitica para desarrolladores: la API publica permite construir paneles, bots u otras aplicaciones con datos de pools sin coste declarado.
- Comparativa de rendimiento entre cadenas: la referencia cross-chain sirve para contextualizar el rendimiento de Solana frente a otras redes antes de asignar capital.
- Evaluacion desde movil: la aplicacion Android permite consultar datos de pools y senales fuera del escritorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio no publica pesos ni modelo).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el acceso al producto es mediante web, aplicacion Android, API publica (wealthville.net/developers), servidor MCP (wealthville.net/mcp) e integraciones en GitHub; no se documenta despliegue local del modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo / solucion | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wealthville-solana-yield-intelligence | no disponible | no disponible | no disponible | no disponible | Hugging Face (0 descargas, 0 likes) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos sobre modelos o soluciones comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No hay datos de arquitectura, parametros, contexto ni entrenamiento: no es posible evaluar tecnicamente el componente de IA.
- Licencia no declarada: no queda claro si se permite uso comercial, redistribucion o modificacion.
- Riesgo de alucinacion en las explicaciones en lenguaje natural de la puntuacion: no se documenta como se generan ni como se verifica su exactitud.
- Las puntuaciones de riesgo y las senales no constituyen asesoramiento financiero; el usuario asume el riesgo de las decisiones de deposito.
- Aunque las bovedas se describen como no custodiales, el riesgo de smart contracts, de perdida impermante y de dependencia de terceros en Solana permanece.
- El repositorio no contiene pesos ni artefactos verificables en la informacion disponible, por lo que no puede reproducirse la inferencia localmente.
- Idiomas no disponibles: no se puede confirmar el soporte multilingue de la interfaz ni de las explicaciones.
- Los datos de adopcion (0 descargas, 0 likes) indican ausencia de validacion de la comunidad en el momento de la consulta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/wealthville-net/wealthville-solana-yield-intelligence
- Web del producto: https://wealthville.net/
- Aplicacion Android: https://play.google.com/store/apps/details?id=net.wealthville
- API publica: https://wealthville.net/developers
- Servidor MCP: https://wealthville.net/mcp
- Integraciones en GitHub: https://github.com/amitesh-m/wealthville-integrations
