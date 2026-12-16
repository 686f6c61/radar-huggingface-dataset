# ReaperOracle/x402-service

## Resumen

ReaperOracle/x402-service no es un modelo de lenguaje, sino un servicio HTTP desplegado como Space de Docker que ofrece informes de verificación de afirmaciones (claim verification) de pago a través del protocolo x402 sobre la red Base, con liquidación en USDC. El autor, ReaperOracle, publica el repositorio bajo licencia MIT, pero el repositorio no contiene pesos ni artefactos de modelo: su tamaño es de 0,0 GB y no declara pipeline, idiomas ni arquitectura de red neuronal.

El servicio expone una API REST con múltiples endpoints de pago por uso: verificación de claims con anclas on-chain y URLs citadas, comprobación de estado de escrow, perfilado de wallets, snapshot de tokens ERC-20, actividad de direcciones, un radar de bounties financiadas y un bundle de diligencia completa. Los precios oscilan entre 0,01 y 5,00 USDC por llamada, y el flujo de pago implementa x402 v2 con cabeceras PAYMENT-REQUIRED, PAYMENT-SIGNATURE y PAYMENT-RESPONSE, además de un fallback de pago v1.

Su relevancia radica en que ejemplifica el patrón de servicios de agentes con pago nativo en criptomoneda: descubrimiento mediante OpenAPI 3.1 y `/.well-known/x402`, verificación y liquidación a través del facilitador público PayAI, y una política explícita de no inventar datos (cualquier comprobación que no puede ejecutarse se marca como inconclusa y el veredicto permanece como no probado salvo confirmación o contradicción de una fuente primaria).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (servicio HTTP en contenedor Docker; no es un modelo de red neuronal) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (el repositorio no contiene pesos; tamaño 0,0 GB) |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado. El artefacto es un servicio web empaquetado con el SDK de Docker para Hugging Face Spaces, con puerto de aplicación 7860. La superficie de API incluye los endpoints `/health`, `/report`, `/brief/full`, `/verify/escrow`, `/verify/wallet`, `/verify/full-diligence`, `/verify/funding`, `/token/snapshot`, `/address/activity`, `/radar/bounties`, `/openapi.json` y `/.well-known/x402`.

El flujo de pago sigue el protocolo x402 v2: las peticiones no pagadas devuelven HTTP 402 con el objeto PaymentRequired en la cabecera PAYMENT-REQUIRED y en el cuerpo, usando identificadores de red CAIP-2 y metadatos de descubrimiento de Bazaar. Las peticiones pagadas se verifican y liquidan mediante el facilitador público PayAI. La lógica de verificación consulta RPC de Base para anclas on-chain y realiza peticiones HTTP a las URLs citadas; para claims sin ancla ejecuta una batería de fuentes publicadas que incluye comprobación de niveles de precio contra velas diarias de Coinbase y búsqueda web con descarga de página. No hay información disponible sobre datos de entrenamiento, ajuste fino ni innovaciones de inferencia, porque no existe un modelo subyacente declarado.

## Capacidades

- Verificación de claims con anclas on-chain: direcciones, hashes de transacción y URLs citadas comprobados contra RPC de Base y contra la página en vivo.
- Batería de fuentes publicadas para claims sin ancla: comprobación medida de nivel de precio frente a velas diarias de Coinbase para afirmaciones sobre precios de activos, y búsqueda web más descarga de página para el resto.
- Verificación de estado de escrow: contrato, partes y cantidad bloqueada frente a saldos on-chain medidos, con veredicto de importe frente a saldo y evidencias.
- Perfilado de wallet: saldos de ETH y USDC, distinción contrato frente a EOA, número de transacciones y bandera de actividad.
- Comprobación de financiación: si una dirección mantiene al menos una cantidad declarada de un token (USDC por defecto, ETH nativo o un ERC-20 nombrado) en Base en el momento de la consulta.
- Snapshot de token ERC-20: símbolo, decimales y suministro total leídos en vivo, más saldo de un holder opcional, con bloque medido y veredicto.
- Radar de bounties financiadas: feed JSON de bounties pagadas y verificables por escrow, con recompensa, prueba de financiación, fecha límite y URL de reclamación; datos obtenidos en tiempo de construcción y cacheados como máximo 15 minutos, marcando fuentes caídas en `sourcesLive`.
- Descubrimiento de servicio: documento OpenAPI 3.1 con `x-payment-info` y `x-discovery.ownershipProofs`, y documento `/.well-known/x402`.
- Política de evidencia: las comprobaciones que no pueden ejecutarse se registran como inconclusas y el veredicto permanece como no probado salvo fuente primaria.
- No se declaran capacidades de generación de texto libre, razonamiento general, código, matemáticas, visión, audio, tool calling genérico ni multilingüismo más allá de lo que implique el contenido de los informes.

## Casos de uso

- Verificación previa a un pago en cripto: un agente que va a enviar USDC consulta `/verify/funding` (0,05 USDC) para confirmar que la dirección receptora mantiene al menos el importe declarado en Base antes de firmar la transacción, con una única lectura on-chain medida y un booleano de financiación.
- Diligencia de un trabajo o pago en escrow: un marketplace o un agente de arbitraje llama a `/verify/full-diligence` (5,00 USDC) para obtener en una sola petición el informe de claim, la comprobación de escrow y el perfil de wallet, con veredictos por sección, un veredicto global y el paquete de evidencias completo.
- Comprobación de estado de escrow en disputas: `/verify/escrow` (0,25 USDC) contrasta contrato, partes y cantidad bloqueada frente a saldos on-chain medidos, lo que permite resolver reclamaciones sobre fondos retenidos sin confiar en la declaración de las partes.
- Perfilado de contrapartes: `/verify/wallet` (0,50 USDC) mide saldos ETH/USDC, si la dirección es contrato o EOA y el número de transacciones, útil como filtro de riesgo antes de interactuar con una wallet desconocida.
- Descubrimiento de trabajo remunerado para agentes: `/radar/bounties` (0,05 USDC) devuelve un feed JSON de bounties con escrow verificado (POIDH on-chain desde PoidhV3 en Base, competiciones Arena42 con pools USDC confirmados, tareas de Taskmarket Base con transacción de escrow y jobs de BountyBook cuando su API responde), con recompensa, prueba de financiación y fecha límite.
- Verificación de afirmaciones sobre precios de activos: `/report` (0,01 USDC) ejecuta una comprobación medida de nivel de precio contra velas diarias de Coinbase cuando el claim es sobre precios y no aporta ancla on-chain, devolviendo veredicto y evidencias.
- Auditoría de suministro de tokens: `/token/snapshot` (0,01 USDC) lee en vivo símbolo, decimales y suministro total de un contrato ERC-20, más el saldo de un holder si se nombra, con el bloque medido, para contrastar afirmaciones sobre suministro o tenencias.
- Monitorización de actividad de direcciones: `/address/activity` (0,01 USDC) devuelve saldos ETH y USDC, tipo de dirección, número de transacciones y bandera de actividad con el bloque medido, adecuado para comprobaciones periódicas de bajo coste.
- Informe profundo con todas las anclas: `/brief/full` (1,00 USDC) recorre cada dirección, hash de transacción y URL citada del claim y devuelve el paquete de evidencias completo, útil cuando el claim incluye múltiples referencias que deben verificarse todas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el servicio no ejecuta un modelo de red neuronal y no requiere GPU.
- GPU recomendadas: no disponible; no se declara requisito de GPU.
- Cabe en consumer GPU: no aplica.
- Opciones de despliegue: el repositorio se publica como Space de Docker de Hugging Face con `app_port: 7860` y `sdk: docker`, por lo que el despliegue previsto es el propio Space o un contenedor Docker equivalente. No se documentan opciones de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. El radar de bounties declara un caché de como máximo 15 minutos y obtención de datos en tiempo de construcción, pero no se publican cifras de latencia ni de peticiones por segundo.

## Comparativa con modelos similares

No disponible. El repositorio no contiene un modelo de lenguaje y en la información proporcionada no se identifican alternativas comparables de la misma categoría (servicios de verificación de claims con pago x402). Como referencia del mismo operador se mencionan dos servicios hermanos, que no son modelos ni sustitutos directos:

| Servicio | Descripcion | Modelo de pago | Relacion |
|---|---|---|---|
| ReaperOracle/x402-service | Verificación de claims, escrow, wallets, tokens y radar de bounties sobre Base | x402 v2 por llamada (0,01 a 5,00 USDC) | Servicio analizado |
| BountyRoute | Directorio de programas de bug bounty cripto con divulgación por correo y pago sin KYC | Créditos prepago a 0,25 USDC por llamada | Servicio hermano, mismo operador y misma wallet payTo |
| AgentRails | Directorio de plataformas de tareas para agentes con prueba de pago verificada | Créditos prepago a 0,25 USDC por llamada | Servicio hermano, mismo operador y misma wallet payTo |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto libre, no razona ni responde preguntas abiertas; solo ejecuta comprobaciones acotadas sobre claims, direcciones, contratos, tokens y URLs.
- Dependencia de terceros: la verificación y liquidación de pagos recae en el facilitador público PayAI, y las lecturas on-chain dependen de RPC de Base; una caída de esos proveedores afecta a la disponibilidad del servicio.
- Dependencia de fuentes externas: las comprobaciones de precios usan velas diarias de Coinbase y las comprobaciones web hacen búsqueda y descarga de páginas; los resultados reflejan el estado de esas fuentes en el momento de la consulta.
- Frescura de datos del radar: los datos de `/radar/bounties` se obtienen en tiempo de construcción y se cachean como máximo 15 minutos, y las fuentes que fallan se omiten y se marcan como no activas en `sourcesLive`, por lo que el feed puede estar incompleto.
- Veredictos conservadores: por diseño, una comprobación que no puede ejecutarse se registra como inconclusa y el veredicto permanece como no probado salvo fuente primaria; esto reduce los falsos positivos pero también puede dejar claims sin resolver.
- Cobertura de red limitada: las comprobaciones on-chain se refieren a Base y a USDC en Base; no se declara soporte para otras redes.
- Sin datos de sesgo, alucinación o multilingüismo: no hay información disponible sobre idiomas soportados ni sobre evaluación de calidad de los informes.
- Licencia MIT: permisiva para uso comercial, sin garantías; el autor no ofrece niveles de servicio ni compromisos de disponibilidad documentados.
- Madurez del proyecto: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no declara pipeline ni idiomas, lo que sugiere un proyecto reciente y sin validación comunitaria.
- Caveat de producción: el servicio cobra por llamada en USDC sobre Base; cualquier integración debe gestionar el flujo HTTP 402, la firma de pago y el fallback v1, y asumir que el coste por consulta es variable según el endpoint (de 0,01 a 5,00 USDC).

## Enlaces

- Hugging Face: https://huggingface.co/ReaperOracle/x402-service
- BountyRoute (servicio hermano): https://bountyroute-production.up.railway.app
- AgentRails (servicio hermano): https://agentrails-production.up.railway.app
- Documento de descubrimiento OpenAPI 3.1: `GET /openapi.json` del servicio
- Documento de descubrimiento x402: `GET /.well-known/x402` del servicio
- Comprobación de salud gratuita: `GET /health` del servicio
