# Xylolabs/gemma-4-31B-Tenstorrent-Tensix

## Resumen

`Xylolabs/gemma-4-31B-Tenstorrent-Tensix` es una conversión cuantizada y empaquetada en *tiles* de `google/gemma-4-31B` para aceleradores Tenstorrent Tensix (Wormhole y Blackhole), publicada por Xylolabs. No es un modelo entrenado desde cero: se trata de un artefacto de despliegue que traslada los pesos del modelo base a formatos de bloque en coma flotante (`bfloat8_b` y `bfloat4_b`) con el diseño de memoria nativo de `tt-metal`/`ttnn`, listo para ejecutarse con el runner `tensix-runner`.

El problema que resuelve es la brecha entre un modelo multimodal de 31.000 millones de parámetros y las NPU de Tenstorrent, que no consumen directamente safetensors en BF16 sin una reempaquetación previa. Xylolabs ofrece dos variantes: `bfp4-packed/` (27,537 GB empaquetados, MLP en `bfloat4_b`, atención en `bfloat8_b`) y `bfp8-packed/` (37,941 GB, atención y MLP en `bfloat8_b`), con divergencia KL media frente a BF16 de 0,02813 y 0,00154 respectivamente sobre 8.184 posiciones en inglés y coreano.

Su relevancia es acotada pero concreta: permite servir un modelo de 31B en hardware Blackhole con 1, 2 o 4 chips, con métricas de rendimiento y consumo publicadas, y con licencia Apache 2.0 que facilita el uso comercial. El repositorio tiene 37 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base `google/gemma-4-31B`; pesos en tiles Tensix) |
| Parametros totales | 31B (según el nombre del modelo base) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (la configuración de ejecución medida usa `max_seq=4224`) |
| Tipos de cuantizacion | `bfloat4_b` (MLP en bfp4), `bfloat8_b` (atención y MLP según variante), `bf16` para el resto, block floating point |
| Idiomas soportados | No disponible (la evaluación KL cubre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados en tiles Tensix (`bfp4-packed/`, `bfp8-packed/`); desempaquetado a BF16 con `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

El artefacto no documenta la arquitectura interna del modelo base ni sus datos de entrenamiento; la model card solo indica que se trata de `google/gemma-4-31B` cuantizado. La contribución técnica de Xylolabs es el formato de pesos: cuantización en bloque en coma flotante (block floating point) con tipos `bfloat8_b` y `bfloat4_b`, empaquetados en tiles Tensix para Wormhole y Blackhole. La variante BFP4 mantiene la atención en `bfloat8_b` y baja solo las capas MLP a `bfloat4_b`, mientras que BFP8 lleva atención y MLP a `bfloat8_b` y deja el resto en `bf16`.

La cuantización se valida con divergencia KL frente a BF16 sobre 8.184 posiciones (WikiText-2 test y Wikipedia en coreano): 0,02813 para BFP4 y 0,00154 para BFP8. Además se publica una prueba de paridad de decodificación greedy: 32/32 coincidencias con el modelo de referencia en la mayoría de configuraciones y 31+1/32 en otras, con puntuaciones de 0,999991–0,999993. El modelo se distribuye sin plantilla de chat, es decir, como modelo preentrenado.

## Capacidades

- Pipeline declarado `image-text-to-text`: el modelo base es multimodal de entrada de imagen y texto.
- Generación de texto y decodificación autoregresiva; las pruebas publicadas se ejecutan con decodificación greedy.
- Razonamiento y código: no hay documentación específica en la model card, aunque el modelo base Gemma cubre estas tareas.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no documentadas; la evaluación de cuantización incluye inglés y coreano.
- Ejecución en NPU Tenstorrent Wormhole y Blackhole mediante `tensix-runner`, con soporte de paralelismo tensorial TP2 y TP4.
- Desempaquetado de pesos a BF16 para inspección o conversión posterior.

## Casos de uso

- Inferencia en NPU Tenstorrent Blackhole (TT-QuietBox 2): ejecutar el modelo en 1, 2 o 4 chips `p300c` con `tensix-runner`, con throughput medido de 17,27–44,55 tok/s en generación según configuración y 696–1.444 tok/s en prefill (pp512).
- Despliegue con restricción de memoria: la variante `bfp4-packed/` ocupa 27,537 GB empaquetados frente a 37,941 GB de `bfp8-packed/`, lo que permite correr el modelo en un único chip Blackhole con 83,6 W de consumo medido.
- Escenarios con presupuesto energético: las métricas publicadas (4,585 J/token en 1 chip BFP4, hasta 8,019 J/token en 4 chips BFP8) permiten dimensionar coste energético por token en centros de datos con límites de potencia.
- Evaluación de calidad de cuantización: usar la divergencia KL publicada (0,02813 frente a 0,00154) para decidir entre BFP4 y BFP8 según la tolerancia a degradación en la aplicación.
- Investigación en formatos block floating point: el repositorio sirve como referencia reproducible para estudiar cuantización `bfloat4_b`/`bfloat8_b` en tiles Tensix y comparar con BF16.
- Integración en pipelines propios de Tenstorrent: al estar empaquetado para `tt-metal`/`ttnn` y `tt-forge`, se puede cargar directamente en aplicaciones que ya usan el stack de Tenstorrent sin conversión manual de pesos.
- Procesamiento de entradas imagen-texto: el pipeline `image-text-to-text` habilita tareas de descripción de imágenes o preguntas sobre imágenes, aunque la model card no detalla el rendimiento de la ruta de visión en NPU.

## Benchmarks y rendimiento

Rendimiento medido en Blackhole `p300c` a 180 W TDP, decodificación trazada con `--kernels`, batch 1, `max_seq=4224`, ruta de texto:

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | tg512 sostenido (tok/s) | Potencia (W) | Energía (J/tok) | Paridad greedy |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| `bfp4-packed/` | 1 | 696,48 | 17,27 | 16,22 | 18,23 | 83,6 | 4,585 | 32/32 (0,999993) |
| `bfp4-packed/` | 2 (TP2) | 1.321,09 | 30,07 | 28,04 | 31,08 | 157,1 | 5,055 | 31+1/32 (0,999991) |
| `bfp8-packed/` | 2 (TP2) | 679,21 | 22,39 | 21,36 | 23,27 | 152,6 | 6,559 | 32/32 (0,999992) |
| `bfp4-packed/` | 4 (TP4) | 1.444,11 | 40,57 | 38,88 | 44,55 | 277,1 | 6,221 | 31+1/32 (0,999991) |
| `bfp8-packed/` | 4 (TP4) | 741,92 | 30,13 | 28,30 | 34,78 | 278,9 | 8,019 | 31+1/32 (0,999992) |

Calidad de cuantización (divergencia KL media frente a BF16 sobre 8.184 posiciones):

| Variante | Tamaño empaquetado (GB) | KL media a BF16 |
|---|---:|---:|
| Xylolabs BFP4 (`bfp4-packed/`) | 27,537 | 0,02813 |
| Xylolabs BFP8 (`bfp8-packed/`) | 37,941 | 0,00154 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Wormhole y Blackhole; las mediciones publicadas son sobre Blackhole `p300c` en TT-QuietBox 2.
- Memoria: los pesos empaquetados ocupan 27,537 GB (BFP4) o 37,941 GB (BFP8); el tamaño total del repositorio es de 58,7 GB, ya que incluye ambas variantes.
- Configuraciones soportadas: 1 chip (solo BFP4), 2 chips en TP2 y 4 chips en TP4.
- Consumo medido: 83,6 W con 1 chip BFP4; 152,6–157,1 W con 2 chips; 277,1–278,9 W con 4 chips.
- Throughput de generación: de 17,27 tok/s (1 chip BFP4) a 44,55 tok/s (4 chips BFP4, tg512 sostenido).
- Throughput de prefill (pp512): de 679,21 tok/s (2 chips BFP8) a 1.444,11 tok/s (4 chips BFP4).
- No hay datos de requisitos en GPU convencionales (NVIDIA/AMD) ni de despliegue con vLLM, llama.cpp, Ollama o TGI; el único runtime documentado es `tensix-runner`.
- Latencia: no se publica latencia por token de forma explícita, solo throughput agregado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs gemma-4-31B-Tenstorrent-Tensix (BFP4/BFP8) | 31B | No disponible | Tenstorrent Wormhole/Blackhole | Apache 2.0 | Hugging Face, 37 descargas |
| `google/gemma-4-31B` (modelo base) | 31B | No disponible | GPU/TPU genéricas | No disponible en esta ficha | Hugging Face |
| Otras cuantizaciones de Gemma (GGUF, AWQ, GPTQ) | 31B | No disponible | GPU consumer y servidor | Depende del autor | No disponible |

No se dispone de datos de rendimiento del modelo base ni de otras cuantizaciones en la información proporcionada, por lo que la comparativa cuantitativa se limita a las dos variantes BFP4 y BFP8 de este mismo repositorio.

## Limitaciones y advertencias

- Es un artefacto de cuantización para hardware Tenstorrent; no es utilizable en GPU convencionales sin desempaquetar y reconvertir los pesos.
- El modelo se distribuye sin plantilla de chat: es un modelo preentrenado y requiere plantilla propia para uso conversacional.
- La variante BFP4 introduce una divergencia KL media de 0,02813 frente a BF16, unas 18 veces mayor que BFP8 (0,00154); en tareas sensibles a precisión conviene validar antes de producción.
- La paridad greedy no es perfecta en todas las configuraciones: 31+1/32 coincidencias en 2 chips BFP4, 4 chips BFP4 y 4 chips BFP8.
- No hay datos publicados de sesgos, tasas de alucinación, cobertura de idiomas ni evaluación de la ruta de visión en NPU.
- La licencia Apache 2.0 del repositorio cubre los cambios de Xylolabs; los términos del modelo base `google/gemma-4-31B` no se detallan en la model card y deben verificarse antes de uso comercial.
- Proyecto comunitario independiente: no está afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- La longitud de contexto real del modelo base no se documenta; las mediciones usan `max_seq=4224`, por lo que no hay evidencia de rendimiento en ventanas más largas.
- El repositorio tiene muy poca tracción (37 descargas, 0 likes) y fue creado en noviembre de 2026, por lo que el soporte y la madurez del ecosistema son limitados.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/google/gemma-4-31B
- Runner: https://github.com/XylolabsInc/tensix-runner
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-31b-tenstorrent-tensix/
- Repositorio de cuantización BFP/GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: `BENCHMARKS.md` dentro del repositorio de Hugging Face
