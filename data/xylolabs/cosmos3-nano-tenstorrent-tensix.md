# Xylolabs/Cosmos3-Nano-Tenstorrent-Tensix

## Resumen

Cosmos3-Nano-Tenstorrent-Tensix es la versión cuantizada del backbone de texto de nvidia/Cosmos3-Nano, empaquetada específicamente para las NPU Tensix de Tenstorrent (Wormhole y Blackhole) por Xylolabs. El paquete convierte los pesos del transformer en "tiles" Tensix con formatos de coma flotante en bloque (bfloat4_b y bfloat8_b), de modo que el modelo pueda ejecutarse directamente sobre hardware TT mediante las pilas tt-metal, TT-NN y TT-Forge sin pasar por una GPU convencional.

El repositorio ofrece dos variantes empaquetadas: text-bfp4-packed (6,409 GB, atención y MLP en bfloat4_b, resto en bf16, KL medio de 0,03028) y text-bfp8-packed (9,881 GB, atención y MLP en bfloat8_b, resto en bf16, KL medio de 0,00078), medidas ambas sobre 16.272 posiciones de WikiText-2 y Wikipedia en coreano. Su relevancia radica en que permite desplegar inferencia de un modelo de la familia Cosmos 3 sobre aceleradores no-GPU con presupuestos térmicos y energéticos muy contenidos (hasta ~250 W en configuración TP4), con métricas de rendimiento y consumo publicadas.

La ficha se centra en la variante cuantizada y su ejecución en Tenstorrent; la arquitectura interna subyacente corresponde al modelo base nvidia/Cosmos3-Nano, cuya información detallada no está incluida en este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (backbone de texto de nvidia/Cosmos3-Nano); pesos empaquetados como tiles Tensix (atención y MLP en bfloat4_b / bfloat8_b, resto en bf16) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b y bfloat8_b (block floating point), empaquetados; conversión de vuelta a bf16 mediante `tensix_bfp.packed unpack` |
| Idiomas soportados | no disponible (la evaluación de KL incluye inglés y coreano) |
| Licencia | openmdw-1.1 (hereda además los términos Apache 2.0 de Qwen3-VL-8B, identificado por NVIDIA como origen de inicialización) |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`text-bfp4-packed/`, `text-bfp8-packed/`) |

## Arquitectura y entrenamiento

El repositorio no contiene información propia sobre el entrenamiento del modelo base. Lo disponible indica que Cosmos3-Nano parte de una inicialización basada en Qwen3-VL-8B (Apache 2.0, según la Tabla 2 de Cosmos 3, arXiv:2606.02800v2), dato que aparece en la licencia. La contribución de Xylolabs es la cuantización post-entrenamiento y el empaquetado para Tensix: los pesos de atención y MLP se convierten a block floating point (bfloat4_b o bfloat8_b) y se reorganizan en tiles compatibles con tt-metal, manteniendo el resto en bf16.

Las métricas de calidad publicadas son de divergencia de distribución (KL) frente a la versión de referencia, calculadas sobre 16.272 posiciones de WikiText-2 (en inglés) y Wikipedia en coreano, con y sin plantilla de chat. Además, el repositorio reporta fidelidad de decodificación: coincidencia greedy de 32/32 tokens con transformers en BFP4 y BFP8 TP4, y 31+1/32 en BFP8 con un chip o TP2, con correlación de Pearson mínima >= 0,999987.

## Capacidades

- Generación de texto autoregresiva en inglés y coreano (evidencia directa de evaluación).
- Ejecución sobre NPU Tenstorrent Tensix Blackhole y Wormhole mediante `tensix-runner`.
- Soporte para plantillas de chat (evaluación realizada también en modo chat-templated).
- Modo de decodificación especulativa MTP disponible en el runtime base, aunque el benchmark reportado es con MTP desactivado.
- Cuantización en ``bfloat4_b`` y ``bfloat8_b`` como opción de compromiso entre memoria y calidad.
- El backbone de Cosmos3-Nano incluye capacidades de visión en el modelo base, pero no está documentado qué partes están preservadas o eliminadas en esta variante de texto.
- No hay información sobre tool calling, function calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Servicio de inferencia en NPUs Tenstorrent sin relevo a GPU: desplegar el modelo en Wormhole o Blackhole usando `tensix-runner`, con la variante BFP4 para maximizar throughput y BFP8 para minimizar deriva de calidad.
- Servidores de bajo consumo: con 83,1 W en configuración de un chip BFP4 y hasta 249,6 W en BFP8 TP4, resulta adecuado para nodos con restricciones eléctricas o térmicas.
- Procesamiento batch en inglés: generación de resúmenes y clasificación textual en pipeline off-line, aprovechando la fidelidad de decodificación verificada frente a transformers.
- Evaluación de cuantización: uso de las métricas de KL y coincidencia greedy como punto de comparación para investigar block floating point en aceleradores.
- Aplicaciones multilingües inglés-coreano: la evaluación sobre Wikipedia en coreano valida el uso en generación de texto controlada en esos idiomas.
- Prototipado de investigación: entorno de pruebas sobre tt-metal/TT-NN para experimentar con cuantización por bloques y esquemas de TP (2 y 4 chips).
- Atención al cliente conversacional (en modo chat con plantillas): interacción multi-turno sobre hardware Tenstorrent con coste energético bajo.

## Benchmarks y rendimiento

Resultados publicados para Blackhole p300c (180 W TDP), batch 1, decodificación trazada sin MTP, TT-NN 0.83.0:

| Configuración | Chips | pp512 | tg128 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| text-bfp4-packed | 1 | 4.247,49 | 80,96 | 69,32 | 84,71 | 83,1 | 0,981 |
| text-bfp4-packed | 2 | 5.872,43 | 118,33 | 100,89 | 126,35 | 149,7 | 1,185 |
| text-bfp4-packed | 4 | 7.570,38 | 114,91 | 101,43 | 123,76 | 228,8 | 1,848 |
| text-bfp8-packed | 1 | 3.492,79 | 51,16 | 44,94 | 53,98 | 80,1 | 1,483 |
| text-bfp8-packed | 2 | 4.918,79 | 83,99 | 74,93 | 89,48 | 154,5 | 1,727 |
| text-bfp8-packed | 4 | 7.020,36 | 97,80 | 87,86 | 102,54 | 249,6 | 2,435 |

Métricas de calidad de cuantización:

| Variante | Tamaño (GB, empaquetado) | KL medio |
|---|---:|---:|
| text-bfp4-packed | 6,409 | 0,03028 |
| text-bfp8-packed | 9,881 | 0,00078 |

Fidelidad de decodificación: coincidencia greedy-32 con transformers en todos los casos BFP4 TP4 y BFP8 TP4, y 31+1 de 32 en BFP8 con un chip o TP2, con correlación de Pearson >= 0,999987. No hay datos de benchmarks tipo MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- NPU Tensix de Tenstorrent: Blackhole (p300c, 180 W TDP) y Wormhole. No requiere GPU convencional.
- Espacio en disco: 6,409 GB para text-bfp4-packed y 9,881 GB para text-bfp8-packed (tamaño del repo: 13,8 GB).
- Configuraciones TP1, TP2 y TP4 (TT-QuietBox 2 para 1-4 chips).
- Consumo energético documentado: entre 80,1 W y 249,6 W según variante y número de chips; eficiencia de 0,981 a 2,435 J/token.
- Software: TT-NN 0.83.0, tt-metal, TT-Forge y `tensix-runner` (fuente del 15-12-2026 para un chip y del 17-12 al 18-12-2026 para TP2/TP4 con `FABRIC_1D_RING`).
- No cabe en consumer GPU convencionales; no hay información de despliegue en vLLM, llama.cpp ni Ollama.
- Latencia/throughput: 118,33 tokens/s en tg128 con BFP4 TP2 y 100,89 tokens/s en d4096 BFP4 TP2; decayendo a 114,91 y 101,43 en TP4 BFP4 (menor throughput por chip al escalar).

## Comparativa con modelos similares

No hay información sobre modelos comparables en el repositorio. Como referencia directa está el propio modelo base nvidia/Cosmos3-Nano (sin cuantización), y como antecedente de inicialización Qwen3-VL-8B (Apache 2.0), pero no se dispone de comparativas cuantitativas publicadas en la documentación disponible.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xylolabs/Cosmos3-Nano-Tenstorrent-Tensix | no disponible | no disponible | openmdw-1.1 (con términos Apache 2.0 heredados) | HF, 35 descargas |
| nvidia/Cosmos3-Nano (base) | no disponible | no disponible | openmdw-1.1 | HF |
| Qwen3-VL-8B | no disponible en esta ficha | no disponible | Apache 2.0 | HF |

## Limitaciones y advertencias

- Solo se distribuyen pesos empaquetados para NPU Tenstorrent; no es directamente ejecutable en GPU ni CPU sin conversión.
- La variante BFP4 introduce una deriva de calidad no trivial (KL 0,03028 frente a 0,00078 de BFP8); debe evaluarse por caso de uso antes de producción.
- El rendimiento no escala linealmente con TP: de 1 a 4 chips el throughput por chip cae (118,33 → 114,91 toks/s en tg128 BFP4).
- No se documentan detalles sobre sesgos, alucinaciones, idiomas fuera de inglés/coreano ni límites de contexto; el modelo base está inicializado en Qwen3-VL-8B, cuya procedencia implica posibles sesgos heredados.
- La licencia OpenMDW-1.1 añade términos Apache 2.0 del upstream; es necesario revisar `LICENSE`, `NOTICE` y `UPSTREAM_QWEN_LICENSE` antes de uso comercial.
- Proyecto comunitario independiente: no está afiliado ni patrocinado por Tenstorrent, cuyas marcas se mencionan solo como referencia.
- Susceptibilidad a errores en la decodificación en BFP8 con 1 chip o TP2 (1 token discrepante de 32) — asumible en la mayoría de casos pero relevante en aplicaciones sensibles.
- No hay información sobre capacidades de visión, tool calling ni agentes en esta variante.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Cosmos3-Nano-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Nano
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/cosmos3-nano-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper Cosmos 3: https://arxiv.org/html/2606.02800v2#S2.T2
- Licencia upstream Qwen: https://huggingface.co/Xylolabs/Cosmos3-Nano-Tenstorrent-Tensix/blob/main/UPSTREAM_QWEN_LICENSE
- Licencia Qwen3-VL-8B: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
