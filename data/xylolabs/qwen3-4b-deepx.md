# Xylolabs/Qwen3-4B-DEEPX

## Resumen

Qwen3-4B-DEEPX es un empaquetado en INT8 (formato DXNN v9) del modelo Qwen/Qwen3-4B, publicado por Xylolabs para su ejecución en aceleradores NPU DEEPX DX-M1 mediante el runtime dx-open-runtime y la librería dxrt. No es un modelo entrenado desde cero: es una cuantización y un paquete de grafos de inferencia optimizados para hardware edge de bajo consumo, orientado a despliegues locales fuera de GPU.

El paquete incluye grafos de prefill y decode, un pack de pesos tokenizado y dos variantes de precisión en memoria (main build en 8 bits y una variante t6 con mayoría de pesos en 6 bits). Según los benchmarks del autor en un DX-M1 M.2 sobre PCIe 3.0 x4 con Ryzen 5 9600X, la build principal alcanza 7,9 tokens/s en decode con 1,4 s hasta el primer token, y la variante t6 sube a 11,1 tokens/s con 1,6 s hasta el primer token.

Es relevante porque muestra el estado actual de la cuantización para NPU específicas: mantiene alta fidelidad respecto al modelo FP32 (KL de 0,0096 en WikiText-2 y 96,5 % de top-1 en la build principal) mientras reduce la memoria de tarjeta a 3,76 GiB. La licencia sigue siendo Apache 2.0 del modelo base, y el proyecto se declara independiente de DEEPX Co., Ltd.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la model card (modelo base Qwen/Qwen3-4B, transformer denso) |
| Parametros totales | no disponible en la model card (4B segun el nombre del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible como limite oficial; los ejemplos de ejecucion usan `--ctx 512` |
| Tipos de cuantizacion | INT8 (DXNN v9); variante `t6/` con mayoria de pesos en 6 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (pesos bajo la licencia upstream; cambios de empaquetado en NOTICE) |
| Formato de pesos | DXNN v9 (pack y grafos para dx-open-runtime), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3-4B, un transformer denso de la familia Qwen3. Sobre él, Xylolabs aplica cuantización a INT8 y compila grafos de inferencia para la NPU DEEPX DX-M1 en formato DXNN v9. El repositorio (16,1 GB) contiene el pack de pesos, los grafos de decode, los grafos de prefill (`prefill_s16`) y una carpeta `t6/` con una variante de menor precisión en memoria.

No se detallan en la información disponible los datos de entrenamiento del modelo base, el número de tokens ni si hubo etapas de RLHF o DPO. Tampoco se describen innovaciones de arquitectura propias de este paquete más allá de la compilación de grafos para NPU, la gestión de memoria de tarjeta (swap tras el primer token en la build principal) y las dos configuraciones de precisión (8 bits frente a mayoritariamente 6 bits en `t6/`).

## Capacidades

- Generación de texto autoregresiva con decodificación greedy en los benchmarks publicados.
- Razonamiento y conversación multimodal de texto a través del formato de chat de Qwen3, con etiquetas think en los prompts de ejemplo.
- Ejecución en NPU edge DEEPX DX-M1 mediante `dx_open_llm`, con modo `--fast` y `--fast-math`.
- Soporte de prefill separado (`--prefill --prefill-dir`) para reducir la latencia del primer token.
- Capacidades multilingües: no disponible (los idiomas no están listados en la model card).
- Tool calling, function calling y uso como agente: no disponible en la información proporcionada.
- Visión y audio: no disponible.

## Casos de uso

- Asistentes locales en dispositivos edge: el modelo puede ejecutarse en una NPU DX-M1 M.2 con 2,8-3,8 GiB de memoria de tarjeta, lo que permite desplegar un chatbot de 4B parámetros en equipos sin GPU dedicada.
- Procesamiento de texto en entornos con restricciones de consumo: al correr sobre NPU y no sobre GPU, encaja en estaciones de trabajo compactas o appliances embebidos con presupuesto térmico limitado (los benchmarks parten de <= 70 °C).
- Clasificación y extracción de información en pipelines batch: con 7,9-11,1 tokens/s y ventanas de 512 tokens en los ejemplos, es adecuado para tareas de resumen corto, etiquetado y extracción estructurada en local.
- Prototipado de aplicaciones de chat en español o multilingües: el formato de chat de Qwen3 con etiquetas think permite integrar un asistente conversacional en una aplicación de escritorio Linux (Ubuntu 26.04 x86-64 es el entorno documentado).
- Evaluación de cuantización para investigación: las métricas KL y top-1 frente a FP32 en WikiText-2 (4.088 filas) y 314 filas de chat permiten estudiar el impacto de la cuantización INT8 y 6 bits en la calidad del modelo.
- Integración en flujos con agentes de código: el quickstart está pensado para que un agente de programación ejecute el modelo siguiendo las instrucciones de la model card, útil para automatizar despliegues reproducibles.

## Benchmarks y rendimiento

Datos publicados por el autor en un DX-M1 M.2 (PCIe 3.0 x4) con Ryzen 5 9600X y `dxm1-open 3.2.2`: prompt de 128 tokens, 128 tokens greedy, temperatura inicial <= 70 °C. KL y top-1 se comparan contra FP32 sobre 4.088 filas de WikiText-2 y 314 filas de chat.

| Metrica | Main build | `t6/` |
|---|---:|---:|
| Decode | 7,9 tokens/s (125,9 ms) | 11,1 tokens/s (89,9 ms) |
| Time to first token | 1,4 s | 1,6 s |
| WikiText-2 KL / top-1 | 0,0096 / 96,5 % | 0,0296 / 93,0 % |
| Chat KL / top-1 | 0,0123 / 95,2 % | 0,0204 / 93,3 % |
| Respuestas correctas (BF16: 29/33) | 29/33 | 29/33 |
| Memoria de tarjeta, grafos de decode | 3,76 GiB, 8 bits | 2,83 GiB, mayoritariamente 6 bits |
| Memoria de tarjeta con grafos de prompt | swap tras primer token, 3,2 s | 2,91 GiB, sin swap |

No se han publicado resultados de benchmarks de calidad del modelo base (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- NPU objetivo: DEEPX DX-M1 (M.2, PCIe 3.0 x4), con firmware 2.7.6 (build principal) o 2.8.1 (variante `t6/`) y `dxm1-open 3.2.2`.
- Memoria de tarjeta: 3,76 GiB en la build principal de 8 bits y 2,83 GiB en `t6/`; con grafos de prompt, la build principal hace swap tras el primer token (3,2 s) y `t6/` no hace swap (2,91 GiB).
- CPU: x86-64 con AVX2/FMA; el entorno documentado es Ubuntu 26.04.
- GPU: no aplica; no es un paquete para CUDA ni para GPU de consumo.
- Opciones de despliegue: `dx-open-runtime` v0.7.4 con `dx_open_llm`, instalación vía script de `install.sh` con `--prebuilt`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 7,9-11,1 tokens/s en decode y 1,4-1,6 s hasta el primer token, según la variante y la configuración descrita.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-DEEPX | 4B (INT8, variante 6 bits) | no disponible (ejemplos a 512) | 7,9-11,1 tokens/s en DX-M1; KL 0,0096 en WikiText-2 | Apache 2.0 | Repo HF con librería dxrt |
| Qwen/Qwen3-4B (original) | 4B | no disponible en esta ficha | no disponible | Apache 2.0 | Hugging Face |
| Otras cuantizaciones de Qwen3-4B (no verificadas) | 4B | no disponible | no disponible | Apache 2.0 | no disponible |

La comparación con alternativas de la misma categoría (cuantizaciones INT8 de Qwen3-4B para GPU o CPU) no está documentada en la información proporcionada; los únicos datos disponibles son los del propio paquete DEEPX frente al modelo base FP32 (métricas KL y top-1).

## Limitaciones y advertencias

- Solo funciona en hardware DEEPX DX-M1 con el runtime dx-open-runtime; no es portable a GPU, CPU convencional ni a otros NPU mediante los formatos habituales.
- El contexto máximo real no está especificado; los ejemplos usan 512 tokens, por lo que ventanas más largas requieren verificación propia.
- La variante `t6/` gana velocidad pero degrada la fidelidad: triplica la KL de WikiText-2 (0,0296 frente a 0,0096) y baja el top-1 del 96,5 % al 93,0 %.
- La build principal necesita swap de memoria tras el primer token cuando se incluyen grafos de prompt, con un coste de 3,2 s adicional asociado.
- Riesgo de alucinación y sesgos: no se documentan análisis específicos para este paquete; al ser una cuantización, el comportamiento hereda los sesgos del modelo base Qwen3-4B.
- Idiomas soportados no listados: no se puede asumir cobertura multilingüe sin validarla.
- Licencia Apache 2.0 permitida para uso comercial, pero los cambios de empaquetado se rigen por el NOTICE; el proyecto no está afiliado, respaldado ni patrocinado por DEEPX Co., Ltd.
- El repositorio muestra 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria amplia ni resultados independientes.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-DEEPX
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B/tree/1cfa9a7208912126459214e8b04321603b3df60c
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-4b-deepx/
- Repositorio dx-open-suite: https://github.com/XylolabsInc/dx-open-suite
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Script de instalación: https://raw.githubusercontent.com/XylolabsInc/dx-open-runtime/v0.7.4/scripts/install.sh
- Documento de benchmarks: https://huggingface.co/Xylolabs/Qwen3-4B-DEEPX/blob/main/BENCHMARKS.md
