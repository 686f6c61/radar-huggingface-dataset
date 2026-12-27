# Xylolabs/Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix-BFP4-MLP

## Resumen

Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix-BFP4-MLP es un paquete de pesos cuantizados del modelo Mistral AI Ministral-3-14B-Instruct-2512-BF16, preparado por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix (Wormhole y Blackhole). No es un modelo entrenado desde cero, sino una conversión de formato y cuantización: los pesos del decoder de texto se empaquetan en block floating point (bfloat4_b para las capas MLP y bfloat8_b para la atención) en lugar de safetensors estándar, de modo que puedan cargarse directamente en la pila `tt-metal`/`ttnn` mediante el runner propio del autor.

El modelo resuelve un problema muy concreto: llevar un LLM de 14B parámetros, con instrucciones y soporte multilingüe para 11 idiomas, a hardware NPU de Tenstorrent con un runner dedicado (`tensix-runner`) y sin necesidad de un stack GPU. El repositorio ofrece dos carpetas: `text-bfp4-packed` (10,593 GB empaquetados, KL medio 0,01849) y `text-bfp8-packed` (15,627 GB, KL medio 0,00046), donde la métrica KL se calcula sobre 12.104 posiciones de inglés y coreano. Es relevante para quienes evalúan inferencia de LLMs en silicio alternativo a NVIDIA y necesitan comparar fidelidad de cuantización, latencia y consumo energético.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Ministral-3-14B-Instruct-2512-BF16; detalle interno no disponible) |
| Parámetros totales | 14B (según nombre del base model; recuento no verificado) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (no documentada en la ficha del paquete) |
| Tipos de cuantización | Block floating point: `bfloat4_b` en MLP (carpeta bfp4), `bfloat8_b` en atención y MLP (carpeta bfp8); resto de capas en BF16 |
| Idiomas soportados | en, fr, es, de, it, pt, nl, zh, ja, ko, ar (11 idiomas) |
| Licencia | Apache 2.0 (con la restricción adicional del modelo base sobre derechos de terceros) |
| Formato de pesos | safetensors empaquetados en carpeta Tensix (`text-bfp8-packed/`, `text-bfp4-packed/`); unpack a BF16 vía `tenstix_bfp.packed unpack` |

## Arquitectura y entrenamiento

La ficha describe únicamente el paquete de pesos, no el entrenamiento. Se sabe que parte de `mistralai/Ministral-3-14B-Instruct-2512-BF16`, un modelo de 14B parámetros de Mistral AI con pipeline `text-generation` y soporte para 11 idiomas. La conversión realizada por Xylolabs aplica cuantización block floating point (formato `bfloat4_b` / `bfloat8_b` propio de Tensix) sobre las capas MLP y/o de atención, manteniendo el resto en BF16. En la variante `text-bfp4-packed`, las capas MLP usan 4 bits con bloque compartido de exponente y la atención usa `bfloat8_b`. En `text-bfp8-packed`, tanto atención como MLP usan `bfloat8_b`.

La innovación técnica es el empaquetado para Tensix: los pesos se reorganizan en tensores compatibles con `ttnn` y se consumen sin descompresión previa a BF16 (aunque existe utilidad de unpack a BF16). El repositorio incluye una métrica de fidelidad (KL divergence media sobre 12.104 posiciones de WikiText-2 y Wikipedia en coreano) para comparar ambas variantes: 0,01849 en bfp4 frente a 0,00046 en bfp8. No se documentan datos de entrenamiento, número de tokens, composición del dataset ni uso de RLHF/DPO en el base model dentro de esta ficha.

## Capacidades

- Generación de texto condicionada a chat template, con paridad verificada frente a la referencia FP32 en 32/32 pasos greedy sobre Blackhole p300c.
- Modelo instructivo: sigue instrucciones y conversaciones multi-turno (detalle específico de system prompt no disponible en la ficha).
- Multilingüe: 11 idiomas (inglés, francés, español, alemán, italiano, portugués, neerlandés, chino, japonés, coreano y árabe).
- Inferencia sobre NPUs Tenstorrent Wormhole y Blackhole mediante `tensix-runner` (v0.2.0 o superior).
- Ejecución en 1, 2 o 4 chips con tensor paralelo (TP4 usa anillo `FABRIC_1D_RING`).
- Decodificación con caché opcional a 4.096 tokens (`tg128 d=4096`), con caída de throughput de ~1 tok/s por chip respecto a `d=0`.
- Soporte multi-etapa/no verificado: no consta explícitamente tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Inferencia en clústeres Tenstorrent: el paquete permite levantar Ministral-3-14B en placas Wormhole o Blackhole (1 a 4 chips) sin GPU NVIDIA, usando `tensix-runner` como servidor de generación.
- Servicio de chat multilingüe con presupuesto energético ajustado: las cifras medidas indican 70,6-74,8 W en un solo chip p300c para el modo bfp8/bfp4, lo que hace viable desplegar el modelo en entornos con alimentación limitada.
- Evaluación de fidelidad de cuantización en formatos block floating point: el KL medio documentado (0,00046 en bfp8) sirve para comparar `bfloat8_b` frente a `bfloat4_b` antes de fijar una variante para producción.
- Investigación en silicio alternativo: investigadores que comparan rendimiento LLM en NPU Tensix frente a GPU pueden reproducir exactamente las métricas dadas (pp512, tg128, energía por token) con `tensix-runner 0.2.0`.
- Prototipado de agentes de código con `tensix-runner`: el propio repositorio incluye un prompt de quickstart para agentes que descargan la versión `text-bfp8-packed` y la ejecutan con `--chips 4`; útil para orquestar pruebas E2E en pipelines CI.
- Despliegue on-premise sin dependencia de fabricantes GPU: al ser pesos empaquetados y runner propio, el stack solo requiere Hugging Face Hub y el binario/repo `tensix-runner`.
- Unpack a BF16 para reutilización: la utilidad `tenstix_bfp.packed unpack` permite recuperar un checkpoint BF16 y evaluar el mismo modelo en otros frameworks (transformers, vLLM) fuera de Tenstorrent.

## Benchmarks y rendimiento

Medidas oficiales en Blackhole p300c (180 W TDP, relojes de fábrica, batch 1, decode trazado plano, MTP desactivado, `ttnn 0.83.0`, `tensix-runner` del 2026-12-19; TP4 con `FABRIC_1D_RING`). Todos los resultados coinciden con la referencia FP32 en 32/32 pasos greedy con `min layer PCC >= 0,999968`.

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Sostenido (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `text-bfp8-packed/` | 1 | 3.173,27 | 20,77 | 19,78 | 20,66 | 70,6 | 3,420 |
| `text-bfp8-packed/` | 2 | 3.929,34 | 25,03 | 23,65 | 24,90 | 120,2 | 4,826 |
| `text-bfp8-packed/` | 4 | 4.211,81 | 28,72 | 26,89 | 28,55 | 203,3 | 7,123 |
| `text-bfp4-packed/` | 1 | 3.179,01 | 23,32 | 22,07 | 23,23 | 74,8 | 3,222 |
| `text-bfp4-packed/` | 2 | 3.955,53 | 25,42 | 24,00 | 25,27 | 117,9 | 4,665 |
| `text-bfp4-packed/` | 4 | 4.238,19 | 28,86 | 27,01 | 28,67 | 200,6 | 6,997 |

Métricas de cuantización (KL media sobre 12.104 posiciones de WikiText-2 y Wikipedia coreana, en texto plano y dentro del chat template):

| Carpeta | Formatos | Tamaño empaquetado (GB) | KL medio |
|---|---|---:|---:|
| `text-bfp4-packed/` | MLP `bfloat4_b`; atención `bfloat8_b`; resto BF16 | 10,593 | 0,01849 |
| `text-bfp8-packed/` | Atención y MLP `bfloat8_b`; resto BF16 | 15,627 | 0,00046 |

No se han publicado en la información disponible resultados de benchmarks estándar tipo MMLU, HumanEval o GSM8K para esta variante.

## Requisitos de hardware

- Aceleradores soportados: Tenstorrent Wormhole y Blackhole (mediciones sobre p300c con TDP de 180 W, relojes de fábrica).
- Configuraciones probadas: 1, 2 y 4 chips, con paralelismo tensorial (`--chips 4`, TP4 vía `FABRIC_1D_RING`).
- VRAM: no disponible (no aplica en NPU Tensix; no se documenta requisito de memoria por chip).
- Equivalente en GPU: no soportado de forma nativa; los pesos están empaquetados para `ttnn`. Para GPU habría que hacer unpack a BF16.
- Despliegue: `tensix-runner` (v0.2.0 o superior) y, para unpack, `python -m tensix_bfp.packed unpack` desde el repo `tensix-bfp-gptq`.
- Precisión: paridad greedy 32/32 pasos frente a FP32 con `min layer PCC >= 0,999968` en Blackhole.
- Rendimiento medido: prompt processing (`pp512`) entre 3.173 y 4.238 tok/s según chips y formato; generación sostenida entre 20,66 y 28,67 tok/s con batch 1.
- Consumo: 70,6-74,8 W en un chip, 117,9-120,2 W en dos, 200,6-203,3 W en cuatro.
- No cabe en "consumer GPU equivalente": no hay ruta GPU documentada en este paquete.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / cuantización | Hardware objetivo | Licencia | Disponibilidad |
|---|---:|---|---|---|---|---|
| Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix-BFP4-MLP (este) | 14B | no disponible | Block floating point (bfp4/bfp8) + BF16 residual | Tenstorrent Wormhole/Blackhole | Apache 2.0 | Hugging Face, `tensix-runner` |
| mistralai/Ministral-3-14B-Instruct-2512-BF16 | 14B | no disponible | BF16 | GPU / CPU | Apache 2.0 | Hugging Face |
| Otras cuantizaciones (GGUF / AWQ / GPTQ) de Ministral-3-14B | 14B | no disponible | 4-8 bits enteros | GPU / CPU / llama.cpp | Apache 2.0 (según receta) | Hugging Face (no verificado para esta revisión) |

Solo se dispone de datos concretos para el modelo base BF16 y el paquete Tensix descrito; el resto de comparaciones queda fuera de la información proporcionada.

## Limitaciones y advertencias

- Paquete altamente específico: solo se ejecuta en placas Tenstorrent Wormhole/Blackhole con `tensix-runner >= 0.2.0`; no es una conversión utilizable directamente con vLLM, llama.cpp, Ollama o TGI sin unpack previo.
- Fidelidad reducida en `text-bfp4-packed`: KL medio 0,01849 frente a 0,00046 en bfp8 (40x peor). No conviene usar bfp4 si se requiere máxima fidelidad al BF16.
- Advertencia de licencia heredada: aunque es Apache 2.0, el modelo base añade la cláusula de no vulnerar derechos de terceros, incluida propiedad intelectual; el `NOTICE` del repo lista los cambios aplicados.
- Umbral de paridad verificado solo en 32 pasos greedy en inglés; no hay pruebas adicionales en otros idiomas (coreano aparece en KL, pero no en la paridad greedy).
- Sin contexto documentado en la ficha: se desconoce a partir de qué longitud se comporta bien el modelo; la medición de decodificación a `d=4096` no equivale necesariamente al contexto máximo soportado.
- Consumo y rendimiento escalan de forma no trivial: pasar de 1 a 4 chips apenas mejora la generación (de ~20 a ~28 tok/s) mientras casi triplica la potencia (de ~70 W a ~203 W), lo que empeora la eficiencia energética (3,42 → 7,12 J/tok).
- Sin información sobre evaluación de sesgos, alucinación o rendimiento en benchmarks estándar (MMLU, HumanEval, GSM8K) en esta ficha.
- El proyecto es una iniciativa comunitaria independiente y no está afiliado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de esa compañía.
- Riesgo operativo: las métricas están medidas con `ttnn 0.83.0` y `tensix-runner` del 2026-12-19; versiones distintas pueden alterar tiempos y paridad.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Runner: https://github.com/XylolabsInc/tensix-runner
- Cuantización/empaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Guía de uso en Model Zoo: https://modelzoo.xylolabs.com/m/ministral-3-14b-instruct-2512-tenstorrent-tensix/
- Benchmarks del autor: `BENCHMARKS.md` dentro del repositorio de Hugging Face
