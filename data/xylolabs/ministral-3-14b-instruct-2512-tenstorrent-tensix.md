# Xylolabs/Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix

## Resumen

Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix es un empaquetado de pesos del modelo mistralai/Ministral-3-14B-Instruct-2512-BF16, adaptado y cuantizado por Xylolabs para ejecutarse en aceleradores Tenstorrent Wormhole y Blackhole mediante el stack tt-metal/ttnn. Se trata exclusivamente del decodificador de texto: la parte de visión del modelo base ha sido omitida en este empaquetado.

El modelo base es un transformer de 14.000 millones de parámetros con instrucciones afinadas, orientado a generación de texto multilingüe (11 idiomas declarados: inglés, francés, español, alemán, italiano, portugués, neerlandés, chino, japonés, coreano y árabe). Xylolabs lo distribuye en dos variantes con formato de bloque flotante (block floating point) propietario de Tensix: `text-bfp4-packed` (MLP en bfloat4_b, atención en bfloat8_b, resto en BF16, ~10,6 GB) y `text-bfp8-packed` (atención y MLP en bfloat8_b, resto en BF16, ~15,6 GB).

Su relevancia radica en que permite desplegar un modelo de 14B en hardware NPU de Tenstorrent con cuantización agresiva y métricas de fidelidad publicadas (KL medio de 0,01849 y 0,00046 respectivamente frente a la referencia FP32), además de tablas de rendimiento medidas en chips Blackhole p300c con 1, 2 y 4 chips. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (decodificador de texto; visión omitida en este empaquetado) |
| Parametros totales | 14B (según nombre del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | Block floating point Tensix: bfloat4_b (MLP), bfloat8_b (atención y MLP), BF16 para el resto; empaquetado en dos variantes (bfp4-packed y bfp8-packed) |
| Idiomas soportados | en, fr, es, de, it, pt, nl, zh, ja, ko, ar |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados para Tensix (carpetas `text-bfp4-packed/` y `text-bfp8-packed/`); conversión a BF16 mediante `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

El modelo es un transformer de 14B parámetros del catálogo Ministral de Mistral AI, afinado con instrucciones (Instruct) en la versión 2512. Xylolabs no entrena el modelo desde cero: parte de los pesos BF16 de mistralai/Ministral-3-14B-Instruct-2512-BF16 y aplica una cuantización post-entrenamiento basada en GPTQ con formatos de bloque flotante específicos de la arquitectura Tensix (bfloat4_b y bfloat8_b). El empaquetado conserva el decodificador de texto y descarta el módulo de visión.

La innovación técnica principal es el formato de bloque flotante propio de Tensix, que reduce el tamaño de los pesos a 10,6 GB (bfp4) o 15,6 GB (bfp8) frente a los 23,5 GB del repositorio completo. La fidelidad frente a la referencia FP32 se mide con KL divergence sobre 12.104 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano, en plantilla de chat y en texto plano): 0,01849 para bfp4 y 0,00046 para bfp8. En las pruebas de decodificación greedy de 32 pasos, todas las configuraciones coinciden con la referencia FP32 (PCC mínimo por capa ≥ 0,999968).

## Capacidades

- Generación de texto en 11 idiomas (en, fr, es, de, it, pt, nl, zh, ja, ko, ar).
- Modelo Instruct: sigue instrucciones y mantiene conversaciones multi-turno mediante plantilla de chat.
- Ejecución en NPU Tenstorrent Wormhole y Blackhole con el runtime tensix-runner y el stack tt-metal/ttnn.
- Soporte de paralelismo tensorial (TP2 y TP4) con `FABRIC_1D_RING` en Blackhole.
- Decodificación trazada (traced decode) y modo de decodificación multi-token (MTP) desactivado en las mediciones publicadas.
- No incluye capacidades de visión en este empaquetado (el módulo de visión del modelo base ha sido omitido).
- No se documenta soporte de tool calling, function calling ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Despliegue en infraestructura Tenstorrent: equipos con Wormhole o Blackhole pueden servir un modelo de 14B con la variante bfp4 (10,6 GB) o bfp8 (15,6 GB) usando tensix-runner, sin depender de GPUs NVIDIA.
- Servicio de chat multilingüe en producción: el modelo cubre 11 idiomas y puede atender conversaciones multi-turno con plantilla de chat; la variante bfp8 mantiene KL de 0,00046 frente a FP32, adecuada cuando la fidelidad es prioritaria.
- Evaluación de cuantización en hardware propio: los datos de KL y las tablas de throughput por número de chips permiten comparar bfp4 frente a bfp8 antes de elegir el despliegue.
- Inferencia de bajo consumo energético: en un chip Blackhole p300c con bfp4 se miden 74,8 W y 3,222 J/token en decodificación, útil en entornos con restricciones de potencia.
- Procesamiento por lotes de texto en inglés y coreano: las métricas de fidelidad se validaron específicamente sobre WikiText-2 y Wikipedia en coreano, por lo que son escenarios de referencia para comprobar calidad.
- Integración en pipelines de generación de texto con tt-forge: el empaquetado incluye el tag tt-forge, orientado a compilación y despliegue de grafos en NPU Tenstorrent.
- Investigación en cuantización de bloque flotante: el repositorio tensix-bfp-gptq y las herramientas de unpack a BF16 permiten reproducir y extender el método.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (180 W TDP, relojes de fábrica, batch 1, decodificación trazada, MTP desactivado, ttnn 0.83.0, tensix-runner 2b70968):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Sostenido (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| text-bfp8-packed | 1 | 3.173,27 | 20,77 | 19,78 | 20,66 | 70,6 | 3,420 |
| text-bfp8-packed | 2 | 3.929,34 | 25,03 | 23,65 | 24,90 | 120,2 | 4,826 |
| text-bfp8-packed | 4 | 4.211,81 | 28,72 | 26,89 | 28,55 | 203,3 | 7,123 |
| text-bfp4-packed | 1 | 3.179,01 | 23,32 | 22,07 | 23,23 | 74,8 | 3,222 |
| text-bfp4-packed | 2 | 3.955,53 | 25,42 | 24,00 | 25,27 | 117,9 | 4,665 |
| text-bfp4-packed | 4 | 4.238,19 | 28,86 | 27,01 | 28,67 | 200,6 | 6,997 |

Fidelidad de cuantización:

| Carpeta | Formato | Tamano empaquetado (GB) | KL medio |
|---|---|---:|---:|
| text-bfp4-packed | MLP bfloat4_b; atención bfloat8_b; resto BF16 | 10,593 | 0,01849 |
| text-bfp8-packed | Atención y MLP bfloat8_b; resto BF16 | 15,627 | 0,00046 |

No se han publicado resultados de benchmarks de calidad estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Wormhole y Blackhole (mediciones en Blackhole p300c, 180 W TDP).
- Memoria: la variante bfp4 ocupa 10,593 GB empaquetada y la bfp8 15,627 GB; el repositorio completo pesa 23,5 GB.
- Escalado: configuraciones de 1, 2 y 4 chips; TP4 utiliza `FABRIC_1D_RING`.
- No está diseñado para GPUs de consumo (RTX 4090, etc.): los pesos están empaquetados en formato Tensix y requieren tensix-runner y tt-metal/ttnn.
- Despliegue: `hf download` del repositorio y ejecución con `tensix-runner run <carpeta> "<prompt>" --chips N`; conversión a BF16 con `python -m tensix_bfp.packed unpack` desde tensix-bfp-gptq.
- Throughput: 20,77-28,86 tok/s en tg128 según carpeta y número de chips; pp512 entre 3.173 y 4.238 tok/s.
- Eficiencia: 3,222-7,123 J/token; la configuración de 1 chip con bfp4 es la más eficiente energéticamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix (bfp4/bfp8) | 14B | No disponible | Apache 2.0 | NPU Tenstorrent Wormhole/Blackhole | Hugging Face, 97 descargas |
| mistralai/Ministral-3-14B-Instruct-2512-BF16 (modelo base) | 14B | No disponible | Apache 2.0 | GPU/CPU (BF16) | Hugging Face |
| Otras cuantizaciones del mismo modelo base (GGUF, AWQ, GPTQ) | 14B | No disponible | Apache 2.0 | GPU/CPU | No disponible en la información proporcionada |

La diferencia clave frente al modelo base es el formato: el base usa BF16 y requiere hardware estándar, mientras que este empaquetado usa block floating point Tensix y solo se ejecuta en NPUs Tenstorrent. Frente a cuantizaciones convencionales (GGUF/AWQ/GPTQ) no hay datos comparativos en la información disponible.

## Limitaciones y advertencias

- Solo texto: el módulo de visión del modelo base ha sido omitido; no admite entradas de imagen.
- Requiere hardware Tenstorrent y el runtime tensix-runner (versión 2b70968 o posterior); no es ejecutable en GPUs convencionales sin conversión previa a BF16.
- La cuantización bfp4 introduce una divergencia KL de 0,01849, mayor que la de bfp8 (0,00046); en tareas sensibles a la fidelidad conviene usar bfp8.
- Las métricas de fidelidad se validaron solo en inglés y coreano (12.104 posiciones); no hay validación publicada para el resto de idiomas declarados.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de seguridad o sesgo en la información disponible.
- Licencia Apache 2.0 con la cláusula adicional del modelo base: no usar el modelo de forma que infrinja derechos de terceros, incluidos derechos de propiedad intelectual.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- El repositorio tiene 97 descargas y 0 likes, lo que indica un ecosistema de usuarios muy reducido y poca validación externa.
- No se documenta longitud de contexto, soporte de tool calling ni modo de razonamiento en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Herramientas de cuantización y unpack: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md en el repositorio del modelo
