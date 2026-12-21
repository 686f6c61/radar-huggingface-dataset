# Xylolabs/InternVL3.5-8B-Text-Tenstorrent-Tensix-BFP4

## Resumen

InternVL3.5-8B-Text-Tenstorrent-Tensix-BFP4 es una cuantización del backbone de texto del modelo multimodal OpenGVLab/InternVL3_5-8B, empaquetada específicamente para las NPU Tensix de Tenstorrent (Wormhole y Blackhole). El proyecto lo mantiene Xylolabs y redistribuye los pesos en formato de tiles Tensix empaquetados (`text-bfp4-packed/`), aplicando cuantización en bloque de punto flotante (`bfloat4_b`) a las capas de atención y MLP mientras el resto de tensores permanece en `bf16`.

La relevancia de esta ficha radica en que no es un modelo nuevo, sino un artefacto de despliegue: permite ejecutar el backbone de texto de InternVL3.5-8B (que a su vez se construye sobre Qwen3, ambos Apache 2.0) sobre aceleradores Tenstorrent en lugar de GPU. El repositorio ocupa 6,4 GB en formato empaquetado y la model card reporta una divergencia media de KL de 0,04864 frente a BF16 sobre 15.976 posiciones de texto en inglés y coreano.

El modelo está pensado para inferencia de texto en producción sobre hardware Tenstorrent, con métricas de rendimiento y consumo energético publicadas por el autor para configuraciones de 1, 2 y 4 chips Blackhole.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (backbone de texto de InternVL3.5-8B, derivado de Qwen3); cuantización en bloque de punto flotante sobre tiles Tensix |
| Parametros totales | No disponible (la model card no declara el recuento; el nombre comercial indica 8B pero no se confirma en la información proporcionada) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `bfloat4_b` en atención y MLP; `bf16` en el resto de tensores; empaquetado en tiles Tensix |
| Idiomas soportados | Multilingüe (la evaluación KL cubre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`text-bfp4-packed/`); convertible a BF16 mediante `tensix-bfp-gptq`; el repo declara `safetensors` en los tags |

## Arquitectura y entrenamiento

El artefacto es una cuantización post-entrenamiento del backbone de texto de InternVL3.5-8B, no un modelo entrenado desde cero. La model card indica que InternVL3.5 se construye sobre Qwen3 (Apache 2.0) y que las modificaciones respecto al modelo base están documentadas en el fichero `NOTICE`. No se proporcionan datos sobre el corpus de entrenamiento original, el número de tokens, ni si hubo fases de RLHF o DPO.

La innovación técnica del artefacto es el esquema de cuantización: atención y MLP se almacenan en `bfloat4_b` (block floating point de 4 bits) y el resto en `bf16`, con los pesos organizados como tiles Tensix empaquetados para su ejecución directa en NPU mediante `tt-metal`/`ttnn`. El autor reporta una divergencia media de KL de 0,04864 frente a BF16 medida sobre 15.976 posiciones de texto en inglés y coreano, en modo plano y con plantilla de chat. También se documenta que la decodificación greedy de 32 tokens coincide 32/32 con `transformers` en configuraciones de 1, 2 y 4 chips, con un PCC mínimo por capa de 0,999993.

## Capacidades

- Generación de texto en modo plano y con plantilla de chat.
- Capacidad multilingüe declarada; la evaluación de fidelidad de la cuantización cubre inglés y coreano.
- Ejecución sobre NPU Tensix de Tenstorrent (Wormhole y Blackhole) mediante el runner `tensix-runner`.
- Soporte de paralelismo de tensor (TP2 y TP4) con topología `FABRIC_1D_RING`.
- Decodificación trazada (traced decode) con MTP desactivado en las mediciones publicadas.
- No se documentan capacidades de visión en este artefacto: es únicamente el backbone de texto.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Inferencia de texto en servidores Tenstorrent: el artefacto está empaquetado en tiles Tensix y se ejecuta con `tensix-runner`, por lo que encaja en despliegues con NPU Blackhole o Wormhole donde no se quiere depender de GPU.
- Sustitución de BF16 por BFP4 en producción con presupuesto de memoria ajustado: el formato empaquetado ocupa 6,409 GB y la divergencia KL de 0,04864 permite valorar el coste de calidad frente a BF16 antes de desplegar.
- Evaluación de eficiencia energética: la model card publica vatios y julios por token (0,997 J/tok con 1 chip, 1,115 J/tok con 2 chips, 1,852 J/tok con 4 chips), útil para dimensionar coste energético por petición.
- Servicio de chat multilingüe: el modelo se evalúa con plantilla de chat en inglés y coreano, lo que lo hace adecuado para asistentes conversacionales en esos idiomas sobre hardware Tenstorrent.
- Escalado horizontal con paralelismo de tensor: las configuraciones TP2 y TP4 alcanzan 118,38 y 114,95 tok/s en decodificación tg128, lo que permite ajustar el número de chips al throughput objetivo.
- Pipeline de conversión y validación: el flujo `tensix-bfp-gptq` permite desempaquetar a BF16 y comparar salidas frente a `transformers`, útil en procesos de CI que verifiquen la fidelidad de la cuantización antes de publicar un artefacto.
- Prototipado de aplicaciones sobre InternVL3.5-8B en entornos sin GPU: al ser el backbone de texto del modelo multimodal, sirve para desarrollar la capa de lenguaje antes de integrar la parte visual.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c con límite de placa de 180 W, batch 1, decodificación trazada sin MTP, TT-NN 0.83.0):

| Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | tg sostenido (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 4.176,82 | 77,74 | 67,74 | 83,25 | 83,0 | 0,997 |
| 2 | 5.881,91 | 118,38 | 101,30 | 127,12 | 141,8 | 1,115 |
| 4 | 7.892,06 | 114,95 | 101,45 | 123,49 | 228,6 | 1,852 |

Calidad de la cuantización:

| Metrica | Valor |
|---|---|
| Divergencia KL media frente a BF16 | 0,04864 |
| Posiciones evaluadas | 15.976 (inglés y coreano, plano y chat) |
| Coincidencia greedy-32 con `transformers` | 32/32 en 1, 2 y 4 chips |
| PCC mínimo por capa | 0,999993 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tensix de Tenstorrent, familias Wormhole y Blackhole. No es un artefacto para GPU convencional en su formato empaquetado.
- Tamaño en disco: 6,409 GB en el directorio `text-bfp4-packed/`; el repositorio completo ocupa 6,4 GB.
- Configuración mínima medida: 1 chip Blackhole, 83,0 W, 77,74 tok/s en tg128.
- Configuración recomendada por rendimiento: 2 chips Blackhole, 141,8 W, 118,38 tok/s en tg128 y 5.881,91 tok/s en prefill pp512.
- Con 4 chips el rendimiento de decodificación no mejora (114,95 tok/s) y el consumo sube a 228,6 W, con 1,852 J/tok.
- Despliegue: `tensix-runner` (repositorio `XylolabsInc/tensix-runner`) con kernels Tensix; descarga mediante `hf download` incluyendo `text-bfp4-packed/*`.
- Conversión a BF16: `python -m tensix_bfp.packed unpack` desde `tensix-bfp-gptq`.
- VRAM en GPU: no disponible; el artefacto no está orientado a GPU y no se publican requisitos de VRAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/InternVL3.5-8B-Text-Tenstorrent-Tensix-BFP4 | No disponible (nombre comercial 8B) | No disponible | Tiles Tensix BFP4 empaquetados | Apache 2.0 | NPU Tensix (Wormhole, Blackhole) |
| OpenGVLab/InternVL3_5-8B | No disponible | No disponible | Pesos originales del modelo base | Apache 2.0 | GPU/CPU convencional |
| Qwen3 (base arquitectónica de InternVL3.5) | No disponible | No disponible | safetensors y cuantizaciones GGUF | Apache 2.0 | GPU/CPU convencional |

La comparación directa con alternativas cuantizadas para GPU no está disponible en la información proporcionada. La diferencia principal frente al modelo base es el formato de despliegue y la cuantización BFP4, con una divergencia KL de 0,04864.

## Limitaciones y advertencias

- Es un artefacto de cuantización: hereda los sesgos y riesgos de alucinación del modelo base OpenGVLab/InternVL3_5-8B, que no se documentan en la información disponible.
- La evaluación de fidelidad de la cuantización solo cubre inglés y coreano; el comportamiento en otros idiomas del conjunto multilingüe no está verificado.
- El artefacto contiene únicamente el backbone de texto; no incluye la torre visual del modelo multimodal original.
- El formato empaquetado requiere `tensix-runner` y kernels Tensix específicos; no es directamente cargable con `transformers` sin desempaquetar a BF16.
- La coincidencia greedy-32 con `transformers` se midió con MTP desactivado y decodificación trazada; no hay datos sobre modo MTP activo.
- El rendimiento con 4 chips no escala en decodificación respecto a 2 chips y empeora la energía por token.
- La licencia Apache 2.0 permite uso comercial, pero las modificaciones deben reflejarse según lo indicado en `NOTICE`.
- Proyecto comunitario independiente: no está afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir del nombre del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/InternVL3.5-8B-Text-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/OpenGVLab/InternVL3_5-8B
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/internvl3.5-8b-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantización y desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: `BENCHMARKS.md` en el repositorio del modelo
