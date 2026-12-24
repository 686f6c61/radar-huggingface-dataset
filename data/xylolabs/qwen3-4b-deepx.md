# Xylolabs/Qwen3-4B-DEEPX

## Resumen

Qwen3-4B-DEEPX es un empaquetado en formato DXNN v9 con cuantización INT8 del modelo Qwen3-4B de Qwen (Alibaba), distribuido por Xylolabs. El paquete está preparado para la NPU DEEPX DX-M1 y se ejecuta con el runtime `dx-open-runtime` a través de la librería `dxrt`. El repositorio ocupa 16,1 GB e incluye el paquete de pesos, grafos de ejecución y directorios de prefill.

El problema que resuelve es la ejecución de un LLM de 4.000 millones de parámetros en una NPU de borde con aceleradores específicos, fuera del circuito habitual de CUDA, ROCm o GGML. Xylolabs publica dos variantes: la compilación principal, más precisa, orientada a INT8 con grafos de 8 bits, y el subdirectorio `t6/`, con una mezcla cercana a 6 bits que alcanza una decodificación un 40 % más rápida.

Es relevante porque demuestra el flujo de despliegue de Qwen3 en hardware NPU de gama de borde con métricas de fidelidad frente al modelo FP32, algo poco común en cuantizaciones alternativas. La información disponible se limita a la model card y al repositorio de origen; no se han publicado datos sobre composición de datos de entrenamiento ni sobre ajustes adicionales, porque el modelo es únicamente una cuantización del base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformador decoder-only de Qwen3, empaquetado como grafo DXNN v9 |
| Parametros totales | 4B (modelo base Qwen/Qwen3-4B) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la model card; los ejemplos de uso emplean `--ctx 512` |
| Tipos de cuantizacion | INT8 (build principal); mezcla mayoritariamente de 6 bits en `t6/` |
| Idiomas soportados | No disponible; hereda los del modelo base Qwen3-4B (no listado en la ficha) |
| Licencia | Apache 2.0 (pesos heredados del base; cambios de empaquetado en NOTICE) |
| Formato de pesos | DXNN v9 (paquete propietario de Xylolabs) + tokenizer.json |

## Arquitectura y entrenamiento

El paquete actúa sobre Qwen/Qwen3-4B (revisión `1cfa9a720891`) y lo recompila para la NPU DEEPX DX-M1 en formato DXNN v9. La cuantización es INT8 en la build principal y una mezcla mayoritariamente de 6 bits en `t6/`. No se han documentado innovaciones de arquitectura propias de Xylolabs más allá del proceso de conversión y compilación; el trabajo técnico está en la conversión al grafo DXNN y en la ejecución en el runtime `dx-open-runtime`.

No hay información pública en la model card sobre el dataset usado en la cuantización, ni sobre RLHF, DPO o post-entrenamiento aplicado por Xylolabs. Toda la cadena de formación proviene del modelo base Qwen3-4B, publicado por Qwen. En el repositorio se incluyen ficheros `BENCHMARKS.md`, `LICENSE` y `NOTICE`, y los grafos se empaquetan en `graphs/`, `prefill_s16/` y `t6/`.

## Capacidades

- Generación de texto autoregresiva con decodificación greedy, validada por el autor sobre 33 preguntas de chat (29/33 correctas en BF16 y en ambas builds).
- Razonamiento y conocimiento general, medido a través de perplejidad (KL) y top-1 sobre WikiText-2 y un conjunto de 314 filas de chat.
- Aceptación de plantillas de chat: la model card recomienda aplicar el chat template de Qwen3 antes de codificar la entrada.
- Contexto configurable por bandera `--ctx`; el ejemplo documenta 512 tokens, aunque la longitud máxima del base no se especifica.
- No se documentan tool calling, function calling, agentes, visión, audio ni modo thinking explícito en la ficha; son capacidades que podrían heredarse de Qwen3-4B, pero no están verificadas en este paquete.

## Casos de uso

- Clasificación y resumen de documentos cortos en dispositivos embebidos con NPU DX-M1: la latencia de primer token (1,4 s) y la decodificación (7,9–11,1 tok/s) son compatibles con cargas de trabajo por lotes en un dispositivo sin GPU.
- Asistente de texto en un equipo industrial o de escritorio con Ryzen 5 9600X y tarjeta M.2 DX-M1: la memoria de tarjeta de 3,76 GiB (o 2,83 GiB en `t6/`) cabe en el acelerador y no exige GPU dedicada.
- Prototipado y evaluación de cuantizaciones INT8 frente a FP32: el repositorio incluye métricas KL y top-1 frente al modelo no cuantizado, útil para comparar estrategias de empaquetado en pipelines de despliegue.
- Inferencia de bajo consumo con firmware 2.7.6 y `dx_open_llm` v0.5.0: los grafos de prompt y decodificación se ejecutan con la temperatura objetivo por debajo de 70 °C.
- Evaluación reproducible: el script de la model card descarga el paquete, compila el runtime y ejecuta una cadena token a token, apto como base para benchmarks internos.
- Despliegue de un chatbot básico mediante la plantilla de chat de Qwen3 y el runtime `dx_open_llm` con el prompt codificado en un fichero `.ids` (requiere `tokenizers<1`).

## Benchmarks y rendimiento

Resultados publicados por el autor en DX-M1 M.2 (PCIe 3.0 x4) con Ryzen 5 9600X, firmware 2.7.6 (build principal) y 2.8.1 (`t6/`), `dx_open_llm` v0.6.0 en `t6/`, 128 tokens de prompt y 128 tokens greedy:

| Métrica | Build principal | `t6/` |
|---|---:|---:|
| Decode | 7,9 tokens/s (125,9 ms) | 11,1 tokens/s (89,9 ms) |
| Time to first token | 1,4 s | 1,6 s |
| WikiText-2 KL / top-1 | 0,0096 / 96,5 % | 0,0296 / 93,0 % |
| Chat KL / top-1 | 0,0123 / 95,2 % | 0,0204 / 93,3 % |
| Respuestas (BF16: 29/33) | 29/33 | 29/33 |
| Memoria de tarjeta, grafos de decodificación | 3,76 GiB, 8 bits | 2,83 GiB, mayoritariamente 6 bits |
| Memoria con grafos de prompt | Swap tras el primer token, 3,2 s | 2,91 GiB, sin swap |

Comparativa frente a FP32 sobre 4.088 filas de WikiText-2 y 314 filas de chat. No hay números publicados para MMLU, HumanEval, GSM8K ni otros benchmarks estándar.

## Requisitos de hardware

- Acelerador obligatorio: NPU DEEPX DX-M1 (formato M.2); el paquete no es portable a CUDA, ROCm ni Metal sin reconversión.
- Memoria de tarjeta: 3,76 GiB en la build principal (INT8) y 2,83 GiB en `t6/`; el host debe reservar memoria para el runtime `dx_open_runtime` (Rust) y el buffer de tokens.
- GPU recomendadas: no aplica, no hay soporte GPU documentado; el runtime asume la NPU DX-M1.
- CPU de referencia: Ryzen 5 9600X; los benchmarks usan `--threads 6` (build principal) y `--threads 4 --spin-us 2000` (`t6/`).
- Versiones: firmware 2.7.6 (principal) y 2.8.1 (`t6/`); `dx_open_llm` v0.5.0 para la principal y v0.6.0 o superior para `t6/` (v0.1.2 a v0.5.0 pueden generar texto incorrecto en `t6/`).
- Requisito Python: `tokenizers<1` para tokenizar el prompt.
- Latencia y throughput medidos: TTFT 1,4 s y 7,9 tok/s en la principal; TTFT 1,6 s y 11,1 tok/s en `t6/` con 128 tokens de prompt y 128 de salida.
- Opciones de despliegue: binario `dx_open_llm` compilado con Cargo (`runtime/Cargo.toml`) o `dx-open-runtime` v0.6.0; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Qwen3-4B-DEEPX (Xylolabs) | 4B | No disponible (ejemplo 512) | INT8 / 6 bits | Apache 2.0 | DXNN v9 para DX-M1 |
| Qwen/Qwen3-4B (base) | 4B | No disponible | FP16/BF16 | Apache 2.0 | PyTorch/HF Transformers |
| Quantizaciones GGUF de Qwen3-4B | 4B | No disponible | Q4-Q8 | Apache 2.0 (heredada) | llama.cpp, Ollama |

No se han encontrado empaquetados DXNN públicos de otros modelos comparables en la información disponible.

## Limitaciones y advertencias

- Es una cuantización, no un entrenamiento adicional: cualquier sesgo, error factual o alucinación del modelo base Qwen3-4B se conserva y puede amplificarse con pérdida de precisión en algunas capas.
- Las pérdidas medidas (KL 0,0096 en WikiText-2 en la build principal y 0,0296 en `t6/`) implican que, en `t6/`, la salida puede divergir del modelo FP32 en tareas sensibles a tokens exactos.
- La versión `t6/` requiere `dx_open_llm` v0.6.0 o superior: las versiones v0.1.2 a v0.5.0 pueden escribir texto incorrecto.
- El paquete está acoplado a la NPU DEEPX DX-M1, al firmware indicado (2.7.6 / 2.8.1) y al formato DXNN v9; no es portable a GPU convencional sin reconversión.
- La memoria de tarjeta con grafos de prompt en la build principal fuerza swap tras el primer token (3,2 s), lo que penaliza contextos largos.
- La ficha no enumera los idiomas soportados ni una longitud de contexto máxima verificada; conviene comprobarla en el modelo base Qwen3-4B antes de uso en producción.
- La licencia de los pesos sigue la del upstream (Apache 2.0); los cambios de empaquetado están en `NOTICE`. No se documentan cláusulas restrictivas adicionales.
- El proyecto no está afiliado, respaldado ni patrocinado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas registradas de DEEPX.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-DEEPX
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B (revisión `1cfa9a720891`)
- Guía de ejecución (model zoo): https://modelzoo.xylolabs.com/m/qwen3-4b-deepx/
- Repositorio `dx-open-runtime`: https://github.com/XylolabsInc/dx-open-runtime
- Proyecto `dx-open-suite`: https://github.com/XylolabsInc/dx-open-suite
- Repositorio con imágenes del autor (README): https://github.com/XylolabsInc/tensix-bfp-gptq
- Fichero `BENCHMARKS.md`: incluido en el propio repositorio de Hugging Face (ruta relativa)
