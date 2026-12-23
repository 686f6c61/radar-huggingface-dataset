# Xylolabs/Phi-4-reasoning-Tensix-BFP4-MLP

## Resumen

Phi-4-reasoning-Tensix-BFP4-MLP es una cuantización de los pesos de microsoft/Phi-4-reasoning empaquetados específicamente para las NPU Tensix de Tenstorrent (Wormhole y Blackhole). El modelo lo publica Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc., y su propósito es habilitar la inferencia del modelo de razonamiento Phi-4 sobre aceleradores Tensix usando formatos de block floating point (BFP) propietarios de bajo bit-width.

La cuantización aplica `bfloat4_b` a las capas MLP, `bfloat8_b` a la atención y mantiene el resto en `bf16`, produciendo un repositorio de 11,0 GB con una divergencia media de KL frente a BF16 de 0,01581 medida sobre 14.528 posiciones de texto en inglés y coreano. Es relevante porque demuestra que es posible ejecutar un modelo de razonamiento de la familia Phi-4 en hardware alternativo a GPU con una pérdida de fidelidad muy contenida y con métricas de rendimiento y consumo energético publicadas por el autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Phi-4-reasoning), cuantizado en formato Tensix BFP |
| Parámetros totales | No disponible (el recuento de parámetros del repo no está verificado; no se infiere del tamaño de pesos) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | `bfloat4_b` (MLP), `bfloat8_b` (atención), `bf16` (resto); block floating point |
| Idiomas soportados | Inglés (según la model card); la evaluación de KL incluye también coreano |
| Licencia | MIT |
| Formato de pesos | Tiles Tensix empaquetados en `bfp4-packed/` (safetensors); desempaquetables a BF16 |
| Modelo base | microsoft/Phi-4-reasoning |
| Tamaño del repositorio | 11,0 GB |

## Arquitectura y entrenamiento

El modelo es una cuantización post-entrenamiento (GPTQ con block floating point) del modelo microsoft/Phi-4-reasoning. La arquitectura subyacente es la del transformer Phi-4-reasoning; sobre ella, Xylolabs aplica cuantización selectiva por bloques: las capas MLP se comprimen a `bfloat4_b`, las capas de atención a `bfloat8_b` y el resto de componentes permanecen en `bf16`. Los pesos resultantes se reorganizan en tiles Tensix empaquetados para su ejecución directa sobre NPU Wormhole y Blackhole mediante el stack tt-metal, tt-NN y tt-forge.

No se dispone de información sobre el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la información proporcionada. La innovación técnica destacable de esta versión es el formato de cuantización BFP empaquetado para Tensix y la herramienta `tensix-bfp-gptq` que permite desempaquetar los pesos a BF16 para inspección o conversión.

## Capacidades

- Generación de texto y razonamiento (hereda las capacidades de Phi-4-reasoning, orientado a tareas de razonamiento).
- Ejecución sobre NPU Tensix de Tenstorrent (Wormhole y Blackhole) mediante `tensix-runner`.
- Desempaquetado a BF16 para uso en otros entornos.
- Coincidencia de decodificación greedy con transformers verificada (32/32 tokens, PCC por capa >= 0,999992).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: el modelo base está etiquetado solo en inglés; la evaluación de KL incluye coreano, pero no se documenta soporte multilingüe oficial.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Inferencia de razonamiento en NPU Tenstorrent: desplegar Phi-4-reasoning en Wormhole o Blackhole usando `tensix-runner` para escenarios donde no hay GPU disponible o se busca eficiencia energética (2,19 J/token en 1 chip Blackhole).
- Evaluación de hardware alternativo: servir como referencia para medir throughput y consumo energético de cargas LLM en aceleradores Tensix con métricas publicadas (prefill pp512, decode tg128, d4096).
- Prototipado de cuantización BFP: usar el modelo y `tensix-bfp-gptq` para estudiar el impacto de `bfloat4_b`/`bfloat8_b` en la fidelidad de un modelo de razonamiento (KL media de 0,01581 frente a BF16).
- Despliegue en entornos con restricciones de memoria: el empaquetado de 11,0 GB permite cargar el modelo en configuraciones de NPU con memoria limitada frente a los pesos BF16 completos.
- Investigación en decodificación de bajo bit-width: analizar la coincidencia greedy con transformers y la PCC por capa para validar kernels Tensix personalizados.
- Integración en pipelines de generación de texto en inglés: usar el modelo como generador de texto con la licencia MIT, que permite uso comercial sin restricciones adicionales.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c, límite de placa 180 W, batch 1, decode trazado sin MTP):

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | tg sostenido (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 1.587,08 | 38,85 | 35,96 | 41,60 | 91,2 | 2,194 |
| `bfp4-packed/` | 2 | 3.425,86 | 65,48 | 58,80 | 70,28 | 165,2 | 2,351 |
| `bfp4-packed/` | 4 | 4.198,00 | 78,86 | 65,37 | 75,80 | 248,9 | 3,285 |

Fidelidad de la cuantización:

| Métrica | Valor |
|---|---|
| KL media frente a BF16 | 0,01581 |
| Posiciones evaluadas | 14.528 (WikiText-2 test y Wikipedia en coreano) |
| Coincidencia greedy-32 con transformers | 32/32 |
| PCC por capa | >= 0,999992 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix (Wormhole y Blackhole), no GPU convencional.
- VRAM: no aplica; el modelo está empaquetado para memoria de NPU Tensix. El repositorio ocupa 11,0 GB.
- Configuraciones medidas: 1, 2 y 4 chips Blackhole p300c (límite de placa 180 W).
- Consumo energético: 91,2 W (1 chip), 165,2 W (2 chips), 248,9 W (4 chips).
- Despliegue: `tensix-runner` con `tensix-kernels` sobre TT-NN 0.83.0; descarga con `hf download`.
- Desempaquetado a BF16: `python -m tensix_bfp.packed unpack` con `tensix-bfp-gptq`.
- Latencia y throughput: ver tabla de benchmarks (prefill pp512 de 1.587 a 4.198 tok/s; decode tg128 de 38,85 a 78,86 tok/s según número de chips).
- Compatibilidad con GPU consumer: no disponible; el formato empaquetado está pensado para Tensix.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/Phi-4-reasoning-Tensix-BFP4-MLP | No disponible | No disponible | Tiles Tensix BFP empaquetados | MIT | NPU Tensix (Wormhole, Blackhole) |
| microsoft/Phi-4-reasoning | No disponible | No disponible | BF16 (safetensors) | MIT | GPU/CPU convencionales |
| Otras cuantizaciones de Phi-4-reasoning (GGUF, AWQ, etc.) | No disponible | No disponible | GGUF / cuantizaciones estándar | MIT | GPU/CPU |

La comparativa se limita a señalar que esta versión es específica para Tensix y que el modelo base y otras cuantizaciones estándar no están documentados en la información proporcionada con cifras de parámetros o contexto.

## Limitaciones y advertencias

- El modelo está pensado exclusivamente para NPU Tensix; no es directamente ejecutable en GPU o CPU sin desempaquetar a BF16.
- La cuantización introduce una divergencia frente a BF16 (KL media de 0,01581); puede afectar a tareas sensibles a precisión.
- Idioma: etiquetado solo en inglés; no se garantiza rendimiento en otros idiomas.
- Riesgo de alucinación: inherente al modelo base; no se documentan mitigaciones específicas.
- Sesgos: no se documentan sesgos conocidos en la información disponible.
- Licencia MIT: permite uso comercial, pero se debe citar microsoft/Phi-4-reasoning y respetar el NOTICE de modificaciones.
- Proyecto comunitario independiente: no está afiliado ni respaldado por Tenstorrent Inc.; las marcas Tensix, Blackhole y Wormhole pertenecen a Tenstorrent.
- Los datos de rendimiento provienen de versiones concretas de `tensix-runner` y `tensix-kernels` (diciembre de 2026) y pueden variar con otras versiones.
- El recuento de parámetros del repositorio no está verificado; no se debe inferir el tamaño del modelo a partir del tamaño de los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/phi-4-reasoning-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Phi-4-reasoning-Tensix-BFP4-MLP/blob/main/BENCHMARKS.md
