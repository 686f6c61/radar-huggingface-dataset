# Popcomanescuvasile123/kangaroo-puzzle-solver

## Resumen

KangarooPy es un solver de ECDLP (problema del logaritmo discreto sobre curvas elípticas) implementado en Python puro que aplica el algoritmo de Pollard's Kangaroo (también conocido como método lambda) sobre la curva secp256k1. El modelo, publicado por el usuario Popcomanescuvasile123 en Hugging Face, no es un modelo de lenguaje ni una red neuronal: es una herramienta de criptoanálisis empaquetada como repositorio, orientada a resolver puzzles públicos de Bitcoin en los que el creador ha publicado deliberadamente el intervalo y la clave pública.

La relevancia de la pieza es acotada y muy específica. No sirve para generación de texto, razonamiento, código, visión ni ninguna tarea de IA. Su utilidad práctica se limita a la resolución de retos criptográficos sancionados, como las Bitcoin Puzzle Transactions, donde el rango de búsqueda y la clave pública son datos públicos por diseño. El autor insiste en la model card en que el solver no puede descubrir claves privadas de monederos ajenos a partir de una dirección, algo que califica de matemáticamente imposible y de robo.

El repositorio incluye un núcleo criptográfico con verificación contra cuatro vectores reales on-chain (puzzles #85, #105, #110 y #115), un autotest end-to-end y una interfaz de línea de comandos con subcomandos `verify`, `selftest`, `solve`, `puzzles` y `fetchpub`. No se dispone de información sobre arquitectura de modelo, parámetros, contexto ni licencia, por lo que los apartados propios de una ficha de modelo de IA se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (herramienta de criptoanálisis, no red neuronal); algoritmo Pollard's Kangaroo sobre secp256k1 en Python puro |
| Parametros totales | No disponible (no es un modelo de parámetros) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No aplica (no hay pesos que cuantizar) |
| Idiomas soportados | No disponible (la documentación está en rumano; la CLI usa identificadores en inglés) |
| Licencia | No disponible |
| Formato de pesos | No aplica (código Python, no pesos) |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni proceso de entrenamiento. El núcleo implementa el algoritmo de Pollard's Kangaroo siguiendo el pseudocódigo de JeanLucPons/Kangaroo. Utiliza dos manadas: una tame que recorre `d·G` con `d ∈ [a, b)` y una wild que recorre `P + d·G` con `d ∈ [−W/2, W/2)`, donde `W` es la anchura del intervalo. Cada manada ejecuta 256 saltos con distribución geométrica y media aproximada de `√W/2`, elegidos de forma determinista a partir de la coordenada `x`.

Los puntos distinguidos (`x % 2^dp == 0`) se comparten entre procesos, y la inversión modular se realiza por lotes mediante el truco de Montgomery, con una sola inversión por paso de manada. Cuando se produce una colisión entre tame y wild, se calculan los candidatos `k ∈ {±(d_t−d_w), ±(d_t+d_w)}`, se filtra por intervalo y se verifica con `k·G == pubkey`. El paralelismo se apoya en multiprocessing (un proceso por núcleo) y opcionalmente en gmpy2 para acelerar la aritmética modular.

## Capacidades

- Resolución de ECDLP sobre secp256k1 para intervalos con clave pública conocida y rango publicado.
- Verificación de soluciones contra claves públicas on-chain (puzzles #85, #105, #110 y #115 reproducidos correctamente).
- Autotest end-to-end con claves sintéticas de 32, 36 y 40 bits, recuperadas exactamente.
- Subcomando `puzzles` para listar retos conocidos.
- Subcomando `fetchpub` para consultar el estado de un puzzle y obtener su clave pública a partir de una dirección.
- Cálculo de candidatos a clave privada mediante colisión tame/wild y filtrado por intervalo.
- Ejecución multiproceso con un proceso por núcleo.
- No dispone de tool calling, razonamiento multi-paso, capacidades multilingües, visión, audio ni modo thinking, al no ser un modelo de IA.

## Casos de uso

- Resolución de puzzles públicos de Bitcoin: con el intervalo y la clave pública publicados por el creador, el solver ejecuta la búsqueda y verifica el resultado con `k·G == pubkey`. Adecuado para retos de hasta 40-48 bits en CPU.
- Verificación de soluciones conocidas: el subcomando `verify` reproduce las claves públicas de puzzles ya resueltos (#85, #105, #110, #115) y confirma que el núcleo secp256k1 y el parseo de claves funcionan contra datos reales.
- Validación de implementaciones propias: el autotest con claves sintéticas de 32, 36 y 40 bits permite comprobar de extremo a extremo que una variante o modificación del algoritmo recupera la clave exacta.
- Docencia y estudio de criptografía de curvas elípticas: el código ilustra el algoritmo de Pollard's Kangaroo, los puntos distinguidos, el truco de Montgomery y la verificación de colisiones en un caso concreto y reproducible.
- Análisis de viabilidad de retos: la tabla de tiempos estimados por anchura de intervalo (de 2^36 en segundos a 2^84 o más en años) permite decidir si un objetivo es abordable en CPU o requiere GPU.
- Monitorización de nuevos retos comunitarios: el flujo `fetchpub` seguido de `solve` permite comprobar el estado de un puzzle y lanzar la búsqueda cuando aparece un objetivo de 40-70 bits con premio.
- Pruebas de estrés de infraestructura CPU: el solver sirve como carga de trabajo intensiva en aritmética modular para medir rendimiento de máquinas y contenedores.

## Benchmarks y rendimiento

Los datos publicados en la model card son medidas del propio autor en un sandbox `cpu-basic` con 2 núcleos:

| Prueba | Resultado |
|---|---|
| `verify` con 4 vectores reales (#85, #105, #110, #115) | PASS |
| `selftest` 32 bits | PASS, clave recuperada exactamente |
| `selftest` 36 bits | PASS, clave recuperada exactamente |
| `selftest` 40 bits | PASS en 8 s, 2,6 M pasos (teoría: 2,1·√W ≈ 1,5 M) |
| Velocidad | ~315 000 pasos/s en 2 núcleos |

Estimaciones de tiempo por núcleo según la anchura del intervalo `W`:

| Anchura W | Tiempo estimado por núcleo |
|---|---|
| 2^36 | segundos |
| 2^40 | ~10 s |
| 2^44 | ~1 min |
| 2^48 | ~3 min |
| 2^52 | ~11 min |
| 2^60 | ~3 horas |
| 2^84 o más | años, requiere CUDA (RCKangaroo) |

No se han publicado resultados de benchmarks frente a otros modelos de IA en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; la herramienta se ejecuta en CPU.
- GPU recomendadas: no aplica para esta implementación en Python puro; para intervalos de 2^84 o más el autor remite a RCKangaroo con CUDA.
- Cabe en cualquier CPU consumer: el autor reporta ejecución en un sandbox con 2 núcleos.
- Opciones de despliegue: ejecución directa con Python (`python kangaroo_solver.py`), con gmpy2 opcional para acelerar la aritmética modular y multiprocessing para escalar por núcleo.
- Latencia y throughput: ~315 000 pasos/s en 2 núcleos; el tiempo total escala con `√W` y con el número de núcleos disponibles.

## Comparativa con modelos similares

| Herramienta | Tipo | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| KangarooPy (este repositorio) | Python puro, CPU | Pollard's Kangaroo sobre secp256k1 | No disponible | Hugging Face |
| JeanLucPons/Kangaroo | C++ con soporte GPU | Pollard's Kangaroo sobre secp256k1 | No disponible en la información | Repositorio público citado en la model card |
| RCKangaroo | CUDA | Pollard's Kangaroo sobre secp256k1 | No disponible en la información | Repositorio público citado en la model card |
| keyhunt | CPU/GPU | Búsqueda de claves para BTC y Ethereum | No disponible en la información | Repositorio público citado en la model card |

La comparación con modelos de IA no aplica: no es un modelo de lenguaje ni una red neuronal, por lo que no procede contrastar parámetros, contexto o benchmarks con alternativas de esa categoría.

## Limitaciones y advertencias

- No es un modelo de IA: no genera texto, no razona, no escribe código ni procesa imágenes; cualquier uso en ese sentido es inviable.
- Solo resuelve intervalos con clave pública conocida y rango publicado o autorizado; el autor afirma que descubrir claves privadas a partir de una dirección es matemáticamente imposible y constituye robo.
- Las direcciones que no son múltiplo de 5 no tienen clave pública asociada y no son resolubles con este método.
- La complejidad crece como `√W`: los objetivos oficiales pendientes (#140 a #160) requieren del orden de 1,6·10^21 operaciones y son inviables en un portátil; el autor los sitúa en el terreno de granjas de GPU en pool.
- El rendimiento en Python puro es muy inferior al de implementaciones en C++ o CUDA; para intervalos de 2^84 o más el propio autor remite a RCKangaroo.
- La licencia no está disponible, por lo que no puede confirmarse el uso comercial ni la redistribución.
- La documentación está en rumano, lo que puede dificultar su adopción por parte de lectores no familiarizados con el idioma.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, sin señales de validación por parte de la comunidad más allá de las pruebas del propio autor.
- No se dispone de información sobre sesgos, alucinaciones ni limitaciones de contexto o idioma propias de modelos de lenguaje, porque no aplican a esta herramienta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Popcomanescuvasile123/kangaroo-puzzle-solver
- Hilo de Bitcointalk 5517607 (RCKangaroo): https://bitcointalk.org/index.php?topic=5517607
- Hilo de Bitcointalk 5244940 (JeanLucPons Kangaroo): https://bitcointalk.org/index.php?topic=5244940
- Hilo de Bitcointalk 5322040 (keyhunt): https://bitcointalk.org/index.php?topic=5322040
- Repositorio JeanLucPons/Kangaroo: https://github.com/JeanLucPons/Kangaroo
- Bitcoin Puzzle Transactions: no disponible en la información proporcionada
