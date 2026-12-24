# Xylolabs/Llama-3.2-1B-Instruct-Mobilint-ARIES

## Resumen

Llama-3.2-1B-Instruct-Mobilint-ARIES es un paquete de pesos cuantizados en formato `.mxqpack` del modelo meta-llama/Llama-3.2-1B-Instruct, preparado por Xylolabs para ejecutarse sobre la NPU Mobilint ARIES (MLA100). No es un modelo nuevo entrenado desde cero: es una reempaquetadura cuantizada del modelo base de Meta, optimizada por hardware para aceleradores NPU en lugar de GPU convencionales.

El repositorio contiene cinco variantes con distintos esquemas de cuantización: W8A16 con cabecera de salida de 6 bits (Global8), W8A16 Global8, W8A16 con transformada Hadamard, y dos variantes W8A8 (Global8 y 4-core). Los tamaños oscilan entre 1,72 GB y 1,79 GB, con un consumo medido de DRAM en la NPU de entre 1.131 MiB y 1.213 MiB. La variante más pequeña alcanza 46,03 tok/s de generación en MLA100.

Su relevancia radica en que demuestra el despliegue de LLMs de 1B parámetros en hardware NPU de bajo consumo: la variante W8A16 alcanza 91,5% de utilización de la NPU con 24,42 W de consumo y 0,560 J por token, lo que permite inferencia en entornos de borde o embebidos. El modelo está orientado a despliegues en inglés y coreano con fines multilingües.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Llama 3.2 1B Instruct) |
| Parametros totales | 1.000 millones (aproximadamente, modelo base) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | W8A16 (Global8, W6 head, Hadamard) y W8A8 (Global8, 4-core); formato MXQ |
| Idiomas soportados | Ingles, coreano, multilingue |
| Licencia | Llama 3.2 Community License Agreement |
| Formato de pesos | `.mxqpack` (propietario Mobilint ARIES); safetensors no disponible |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer del Llama 3.2 1B Instruct original de Meta, sin modificaciones estructurales. La capa de cuantizacion es la principal intervencion: Xylolabs aplica cuantizacion numérica global (Global8) con activaciones y pesos en 8 bits (W8A8) o pesos en 8 bits con activaciones en 16 bits (W8A16), y en una variante una cabecera de salida en 6 bits y una transformada Hadamard para reducir errores de cuantizacion.

Los datos de entrenamiento no se redefine aquí: el autor no ha publicado datos nuevos de entrenamiento, sino que reempaqueta el modelo base `meta-llama/Llama-3.2-1B-Instruct` (revision `9213176726...`). El proceso de empaquetado se realizó con `aries-open-compiler` en versiones `v0.1.0`, `v0.1.1` y `v0.1.2`. No consta RLHF ni DPO adicionales más allá de los ya presentes en el modelo base de Meta.

La métrica de calidad publicada compara contra BF16 sobre 2.048 tokens de WikiText-2, reportando divergencia KL y top-1 en distintas variantes: desde KL 0,0005 (W8A16 Global8) hasta KL 0,0132 (W8A8 4-core), lo que evidencia la trade-off entre compresión y fidelidad numérica.

## Capacidades

- Generacion de texto autoregresiva con modo chat (`--chat` en aries-rt).
- Instrucciones en inglés y coreano; capacidades multilingües heredadas del modelo base.
- Razonamiento básico y preguntas de sentido común de un modelo de 1B parámetros.
- Ejecución eficiente en NPU MLA100 con cuantización W8A16/W8A8.
- Despliegue mediante runtime `aries-rt` (v0.1.5 o superior) sobre `/dev/aries0`.
- Soporte de prefill y screening con prompt y max-tokens configurables.
- Sin soporte documentado de tool calling, function calling, agentes ni visión en la información disponible.

## Casos de uso

- Inferencia de borde en dispositivos con NPU: el modelo ocupa entre 1.131 y 1.213 MiB de DRAM en la NPU MLA100, lo que permite ejecutarlo en un embebido con 64 GB de RAM DDR5 y un PCIe 4.0 x8, con consumo de 24 W; adecuado para asistentes de voz o texto en local sin GPU.
- Chatbots locales con privacidad de datos: el despliegue en NPU no requiere conexión a la nube; adecuado para entornos sanitarios o industriales donde no se pueden enviar datos sensibles fuera.
- Asistentes en inglés y coreano: la combinación de idiomas en y ko permite cubrir mercados de Asia Oriental con una sola implementación.
- Clasificación y generación de texto corto en bucle cerrado: con 46 tok/s y bajo consumo, sirve para sistemas embebidos que generan respuestas de hasta 32 tokens, como comandos de voz o resúmenes de estados.
- Prototipado de pipelines de cuantización: el repositorio incluye `BENCHMARKS.md` y `accuracy-by-size.csv`, útil a investigadores que evaluaron el impacto de Global8, W6 head o Hadamard sobre la fidelidad de un modelo 1B.
- Evaluación de rendimiento NPU frente a GPU: la comparación publicada con BF16 sobre WikiText-2 permite medir la pérdida de calidad al portar un LLM a NPU en producción.
- Integración en sistemas de inferencia con presupuesto energético: la cifra de 0,56 J por token permite estimar el consumo diario de una aplicación en campo.

## Benchmarks y rendimiento

Los resultados publicados por el autor comparan las variantes del paquete frente a BF16 sobre 2.048 tokens de WikiText-2. No se han publicado benchmarks externos adicionales en la información disponible.

| Variante | Precision | Tamano | DRAM NPU | KL (vs BF16) | Top-1 | MMLU | Prefill / tg128 (MLA100) | Consumo |
|---|---|---:|---:|---:|---:|---:|---|---|
| W8A16, W6 head, Global8 | W8A16 | 1,72 GB | 1.131 MiB | 0,0011 (0,0014 live) | 97,66% | 48,8% | 94 ms / 46,03 tok/s | 24,53 W, 0,533 J/tok |
| W8A16, Global8 | W8A16 | 1,79 GB | 1.194 MiB | 0,0005 (0,0008 live) | 98,34% | 48,6% | 94 ms / 43,58 tok/s | 24,42 W, 0,560 J/tok, 91,5% NPU |
| W8A16, Hadamard | W8A16 | 1,79 GB | 1.213 MiB | 0,0014 (0,0019 live) | 97,85% | — | 1.637 ms / 35,09 tok/s | 0,655 J/tok |
| W8A8, Global8 | W8A8 | 1,79 GB | 1.192 MiB | 0,0105 (0,0134 live) | 92,29% | — | 74 ms / 42,72 tok/s | 0,568 J/tok, 91,3% NPU |
| W8A8, 4-core | W8A8 | 1,78 GB | 1.196 MiB | 0,0132 | 92,58% | — | 1.570 ms / 36,88 tok/s | 90,9% NPU |

## Requisitos de hardware

- Hardware objetivo: NPU Mobilint ARIES MLA100 vía `/dev/aries0`; no se ejecuta en GPU convencional.
- DRAM NPU necesaria: entre 1.131 MiB y 1.213 MiB según variante (según los datos publicados).
- Equipo de referencia: Ryzen 5 9600X, B850, 64 GB DDR5-5200, Ubuntu 26.04.1 LTS, PCIe 4.0 x8.
- GPU consumer: no aplica; no se describe compatibilidad con GPU.
- Opciones de despliegue: `aries-rt` (v0.1.5 o superior) y `aries-open-driver` sobre `/dev/aries0`; la variante 4-core exige `v0.1.4` o superior por un error de DDR de 56 MiB por banco.
- Rendimiento estimado: 46,03 tok/s (W6 head) como máximo y 35,09 tok/s en la variante Hadamard; latencias de prefill de 74 ms a 1.637 ms en los casos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | Licencia | Despliegue |
|---|---|---|---|---|---|
| Llama-3.2-1B-Instruct-Mobilint-ARIES (W8A16) | 1B aprox. | No disponible | 48,6% | Llama 3.2 Community License | NPU MLA100 |
| Llama-3.2-1B-Instruct (base BF16) | 1B aprox. | No disponible | No disponible | Llama 3.2 Community License | GPU, CPU, NPU en BF16 |
| Otras variantes cuantizadas del mismo modelo (p. ej. GGUF Q4/Q8) | 1B aprox. | No disponible | No disponible | Llama 3.2 Community License | CPU, GPU consumer |

No se dispone en la información proporcionada de comparativas frente a modelos equivalentes de otros fabricantes con datos de MMLU o throughput en NPU.

## Limitaciones y advertencias

- Dependencia total del hardware Mobilint ARIES MLA100 y del runtime propietario `aries-rt`; no es portable a GPU o CPU sin reconversión.
- Calidad relativa al modelo base BF16: la KL de cuantización es pequeña pero no nula (hasta KL 0,0132 en W8A8 4-core y caída de top-1 al 92,29%).
- MMLU 48,6% en la variante W8A16: el rendimiento absoluto es el de un modelo de 1B parámetros, no adecuado para razonamiento complejo.
- Versiones de runtime antiguas (anteriores a `aries-rt` v0.1.5) tokenizan incorrectamente escrituras como tailandés o hindi; la información no detalla más idiomas afectados.
- La licencia es Llama 3.2 Community License; existen restricciones de uso comercial y debe cumplirse la Acceptable Use Policy.
- Es un proyecto comunitario independiente, no afiliado ni patrocinado por Mobilint, Inc.; las marcas Mobilint y ARIES pertenecen a Mobilint, Inc.
- El repositorio no publica contexto máximo ni resultados de pruebas de razonamiento (HumanEval, GSM8K) en la información disponible.
- Riesgos de alucinación propios de un modelo 1B; no se recomienda para tareas críticas sin supervisión humana.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-1B-Instruct-Mobilint-ARIES
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Runtime ARIES: https://github.com/XylolabsInc/aries-open-runtime
- Repositorio npu-benchmarks: https://github.com/XylolabsInc/npu-benchmarks
- Compilador tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación interna: `BENCHMARKS.md`, `accuracy-by-size.csv`, `MANIFEST`, `LICENSE.txt`, `USE_POLICY.md`, `NOTICE` (en el mismo repositorio).
