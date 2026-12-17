# Xylolabs/Nemotron-3-Nano-4B-DEEPX

## Resumen

Nemotron-3-Nano-4B-DEEPX es una adaptación del modelo NVIDIA Nemotron-3-Nano-4B-BF16 empaquetada por Xylolabs como grafos DXNN para la NPU DEEPX DX-M1, ejecutables mediante el runtime dx-open-runtime. No es un modelo entrenado desde cero, sino una cuantización y compilación del modelo base de NVIDIA para hardware de inferencia en el borde: todas las proyecciones y la cabeza de vocabulario se ejecutan en la NPU con pesos GPTQ de 8 bits, mientras que el host ejecuta el scan de Mamba-2, la atención, las normalizaciones y las ocho entradas más grandes de cada token en las proyecciones down y out.

El modelo base emplea una arquitectura híbrida Mamba-2 con atención, con aproximadamente 4.000 millones de parámetros, orientada a generación de texto en entornos con recursos limitados. La relevancia de esta ficha radica en que demuestra un caso real de despliegue de un LLM de 4B en una NPU de bajo consumo (DX-M1 en formato M.2), con métricas de fidelidad frente al modelo BF16 (KL de 0,0030 en WikiText-2 y top-1 del 96,8 % en la compilación principal) y un rendimiento de decodificación de 9,2 tokens/s.

Existen dos compilaciones: la principal, más precisa, y `t6/`, que almacena la mayoría de proyecciones a 6 bits y 14 a 4 bits, decodifica un 13 % más rápido pero con un KL tres o cuatro veces mayor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba-2 + atención (modelo base Nemotron-3-Nano-4B) |
| Parámetros totales | ~4B (según nombre del modelo base; no disponible cifra exacta) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens en la configuración de ejemplo del runtime; no disponible el máximo del modelo base |
| Tipos de cuantización | GPTQ 8 bits (compilación principal); mayoría 6 bits y 14 proyecciones a 4 bits en `t6/` |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Nemotron Open Model License |
| Formato de pesos | Grafos DXNN (dxrt) + `pack/` con tokenizer.json y `outliers_wt.bf16` (2,35 GB en BF16) |

## Arquitectura y entrenamiento

El modelo base NVIDIA-Nemotron-3-Nano-4B-BF16 combina capas Mamba-2 (modelo de espacio de estados) con capas de atención, una arquitectura híbrida diseñada para reducir el coste de atención en contextos largos manteniendo capacidad de recuperación de información. En esta adaptación, las proyecciones lineales y la cabeza de vocabulario se compilan como grafos DXNN y se ejecutan en la NPU DX-M1 con pesos cuantizados GPTQ de 8 bits; el scan de Mamba-2, la atención, las normalizaciones y las ocho entradas de mayor magnitud de cada token en las proyecciones down y out se ejecutan en el host. Esas ocho columnas por token se mantienen en BF16 en `pack/outliers_wt.bf16` (2,35 GB) para preservar la precisión, técnica de protección de valores atípicos habitual en cuantización de LLM.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base, ya que la model card de esta adaptación no los detalla. La innovación destacable de esta ficha es el propio pipeline de compilación: grafos de prefill de 16 y 128 filas que reutilizan los pesos de los grafos de decodificación, reduciendo el tiempo de un prompt de 128 tokens de 12,7 s (token a token) a 2,3 s.

## Capacidades

- Generación de texto autoregresiva con decodificación greedy (los benchmarks usan 128 tokens greedy).
- Razonamiento en modo "thinking": la model card evalúa 7 respuestas con etiquetas think frente a 7 del modelo BF16, con resultado idéntico.
- Capacidad multilingüe: no disponible (los idiomas no están declarados).
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el modo thinking sugiere capacidad de razonamiento extendido.
- Ejecución en NPU de borde (DEEPX DX-M1) con bajo consumo y huella de memoria de 2,53–3,36 GiB en tarjeta.
- Prefill acelerado mediante grafos de 16 y 128 filas.

## Casos de uso

- Asistentes locales en dispositivos de borde: el modelo cabe en una NPU DX-M1 M.2 con 3,36 GiB de memoria en la compilación de 8 bits, lo que permite desplegar un LLM de 4B en equipos embebidos sin GPU dedicada, con 9,2 tokens/s de decodificación.
- Procesamiento de documentos en el dispositivo: con un contexto de 2048 tokens y prefill de 2,3 s para 128 tokens, es adecuado para resumir o extraer información de fragmentos de texto en entornos con conectividad limitada o requisitos de privacidad.
- Clasificación y enrutamiento de consultas: la fidelidad del 96,8 % en top-1 frente al BF16 permite usar el modelo como clasificador de intenciones o etiquetador en pipelines de atención al cliente donde la latencia de 109 ms por token es aceptable.
- Generación de respuestas conversacionales en modo thinking: los 7 casos con etiquetas think replican las respuestas del BF16, útil para asistentes que necesitan razonamiento paso a paso en el borde.
- Prototipado de inferencia en NPU: el runtime dx-open-runtime y los grafos DXNN sirven como referencia para desarrolladores que quieran portar otros modelos a DX-M1.
- Evaluación de cuantización: la comparativa entre la compilación principal (8 bits, KL 0,0030) y `t6/` (6/4 bits, KL 0,0089) permite elegir el equilibrio precisión/velocidad según la aplicación.

## Benchmarks y rendimiento

Medidos en una tarjeta DX-M1 M.2 (PCIe 3.0 x4) con host Ryzen 5 9600X y `dxm1-open 3.2.2`: prompt de WikiText-2 y 128 tokens greedy, media de 5 ejecuciones iniciando a 70 °C o menos. KL y top-1 frente al modelo BF16 en 6 ventanas de WikiText-2 y 12 respuestas de chat.

| Métrica | Compilación principal | `t6/` |
|---|---:|---:|
| Decodificación | 9,2 tokens/s (109,2 ms) | 10,5 tokens/s (95,0 ms) |
| Tiempo al primer token, prompt de 128 / 512 tokens | 2,27 / 9,46 s | 2,23 / 9,38 s |
| WikiText-2 KL / top-1 | 0,0030 / 96,8 % | 0,0089 / 95,4 % |
| Chat KL / top-1 | 0,0021 / 98,7 % | 0,0082 / 96,6 % |
| Respuestas, 33 simples + 7 con thinking (BF16: 29, 7) | 29, 7 | 29, 7 |
| Memoria en tarjeta, con grafos de prompt | 3,36 GiB, 8 bits | 2,53 GiB, mayoritariamente 6 bits |

## Requisitos de hardware

- NPU DEEPX DX-M1 en formato M.2 (PCIe 3.0 x4), con driver dxm1-open.
- Memoria en tarjeta: 3,36 GiB en la compilación principal (8 bits) y 2,53 GiB en `t6/`.
- Memoria del host: 2,35 GB de pesos BF16 mapeados desde `pack/outliers_wt.bf16` para `--outliers`.
- Host de referencia: Ryzen 5 9600X, 6 hilos (`--threads 6`).
- No requiere GPU; el despliegue es específico para NPU DX-M1 mediante dx-open-runtime (build `6c6da74` o posterior, Rust, Linux).
- No es compatible con vLLM, llama.cpp, Ollama ni TGI: el formato son grafos DXNN propietarios y el runtime dx_open_vlm.
- Latencia y throughput: 109,2 ms/token (principal) y 95,0 ms/token (`t6/`); primer token en 2,27 s para 128 tokens con grafos de prefill.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-3-Nano-4B-DEEPX | ~4B | 2048 (config. de ejemplo) | 9,2 tok/s en DX-M1; KL 0,0030 vs BF16 | NVIDIA Nemotron Open Model License | Hugging Face, runtime dx-open-runtime |
| NVIDIA-Nemotron-3-Nano-4B-BF16 | ~4B | no disponible | Referencia BF16 | NVIDIA Nemotron Open Model License | Hugging Face |
| Compilación `t6/` (misma ficha) | ~4B | 2048 | 10,5 tok/s; KL 0,0089 | NVIDIA Nemotron Open Model License | Incluida en el repo |

No se dispone de datos de benchmarks de otros modelos de 4B en NPU DX-M1 para una comparativa más amplia.

## Limitaciones y advertencias

- La cuantización introduce degradación medible: KL de 0,0030 en la compilación principal y 0,0089 en `t6/` frente al BF16; el top-1 baja al 95,4 % en WikiText-2 para `t6/`.
- El contexto de ejemplo es de 2048 tokens; no se declara el máximo del modelo base.
- Los idiomas soportados no están declarados; no se garantiza cobertura multilingüe.
- El despliegue está atado al hardware DX-M1 y al runtime dx-open-runtime; no hay soporte para ecosistemas estándar (vLLM, llama.cpp, Ollama, TGI).
- La licencia NVIDIA Nemotron Open Model License es "other" con condiciones específicas; hay que revisar LICENSE y NOTICE antes de uso comercial.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por DEEPX Co., Ltd. ni por NVIDIA Corporation.
- Riesgo de alucinación inherente a un modelo de 4B; no se han publicado evaluaciones de sesgo ni de seguridad en la información disponible.
- El repo ocupa 20,4 GB, muy por encima de la memoria en tarjeta, debido a los artefactos de compilación y pesos BF16 de outliers.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-DEEPX
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16/tree/dfaf35de3e30f1867dd8dbc38a7fc9fb52d3914f
- Runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver: https://github.com/XylolabsInc/dx-open-driver
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (en el repositorio de Hugging Face)
