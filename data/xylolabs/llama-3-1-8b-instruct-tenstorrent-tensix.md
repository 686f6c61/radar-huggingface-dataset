# Xylolabs/Llama-3.1-8B-Instruct-Tenstorrent-Tensix

## Resumen

Llama-3.1-8B-Instruct-Tenstorrent-Tensix es una exportación cuantizada en formato de bloque de punto flotante (block-floating-point) de `meta-llama/Llama-3.1-8B-Instruct`, preparada por Xylolabs para su ejecución sobre las NPU Tensix de Tenstorrent. No es un modelo entrenado desde cero: mantiene la arquitectura y los pesos del Llama-3.1-8B-Instruct original, pero reorganiza y comprime las matrices en "tiles" con precisión `bfloat8_b` y `bfloat4_b`, de modo que puedan ejecutarse directamente con el runtime `tensix-runner` y los kernels `tt-metal`/`ttnn`.

La relevancia actual reside en que permite desplegar un modelo de 8B parámetros en hardware alternativo a las GPU de NVIDIA, con un consumo medido en torno a 90 W por chip en inferencia batch 1, y con dos variantes de compromiso entre precisión (KL divergencia) y velocidad/espacio. La versión BFP8 ocupa 9,535 GB y logra una divergencia KL media de 0,00085; la BFP4 ocupa 7,163 GB con KL de 0,02282 y decodifica entre un 17 % y un 23 % más rápido en un solo chip.

El proyecto está dirigido a desarrolladores e investigadores que trabajan con aceleradores Tenstorrent (Blackhole p300c, Wormhole) y necesitan un modelo de chat/listado en inglés y otros siete idiomas con contexto de 131.072 tokens. Es un proyecto comunitario independiente, no afiliado ni patrocinado por Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.1), pesos en tiles block-floating-point para Tensix |
| Parametros totales | 8,03 mil millones (heredados de Llama-3.1-8B-Instruct) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens (heredada de Llama-3.1-8B-Instruct) |
| Tipos de cuantizacion | `bfloat8_b` (BFP8) y `bfloat4_b` (BFP4) en block-floating-point; resto en `bf16` |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th (los ocho declarados en la model card) |
| Licencia | Llama 3.1 Community License (con Acceptable Use Policy) |
| Formato de pesos | safetensors empaquetados en carpetas `bfp8-packed/` y `bfp4-packed/`; convertibles a `bf16` para Transformers |

## Arquitectura y entrenamiento

El modelo base subyacente es un transformer decoder-only denso de 8.032 millones de parámetros con la arquitectura Llama 3.1: atención con RoPE, GQA con 8 cabezas de clave/valor y 32 cabezas de consulta, y capas MLP SwiGLU. El contexto máximo es de 131.072 tokens. El preentrenamiento y el ajuste por instrucciones son los de `meta-llama/Llama-3.1-8B-Instruct`; Xylolabs no aporta entrenamiento nuevo, sino una cuantización post-entrenamiento orientada a los bloques de cálculo de las NPU Tensix.

Las innovaciones técnicas se centran en el formato de datos y el runtime:

- **Block-floating-point (BFP):** las matrices se almacenan en tiles con una escala compartida y mantisa común (`bfloat8_b` de 8 bits y `bfloat4_b` de 4 bits), lo que reduce el ancho de banda de memoria en los Tensix sin requerir dequantización por elemento.
- **Empaquetado por precisiones por sub-bloque:** en `bfp4-packed`, las proyecciones gate/up del MLP usan `bfloat4_b`; atención, proyección down del MLP y LM head usan `bfloat8_b`; el resto queda en `bf16`. En `bfp8-packed`, atención y MLP completos están en `bfloat8_b` y el resto en `bf16`.
- **Kernels dedicados:** la ejecución se realiza mediante `tensix-runner` v0.4.0 o superior y la colección `tensix-kernels`, con `ttnn 0.83.0` como capa de operadores. La primera ejecución compila los kernels y es más lenta.
- **Conversión bidireccional:** un script (`python -m tensix_bfp.packed unpack`) permite deshacer el empaquetado hacia `bf16` para ejecutar con Transformers en GPU/CPU convencional.

## Capacidades

- Generación de texto y respuesta conversacional en el estilo de instrucciones de Llama 3.1 (sistema/usuario/asistente).
- Razonamiento multi-turno con cadenas de contexto largas dentro de la ventana de 131.072 tokens.
- Generación de código, matemáticas y resumen textuales (capacidades heredadas del modelo base; no hay en la model card medición específica de estas tareas).
- Tool calling y function calling (soportado en Llama 3.1-Instruct con plantillas de prompt adecuadas).
- Capacidades de agente multi-paso, siempre que el orquestador manejes el ciclo de observaciones y el historial de herramientas.
- Multilingüe en ocho idiomas declarados: inglés, alemán, francés, italiano, portugués, hindi, español y tailandés.
- Soporte de modo de razonamiento extendido del Llama original mediante las etiquetas think habituales en las plantillas de Llama-Instruct (no es un modelo de tipo "thinking mode" nuevo; no hay confirmación en la model card de un modo específico).
- Ejecución en NPU Tenstorrent con tensor parallel de 1, 2 o 4 chips (TP2/TP4), según las mediciones del autor.
- Conversión a `bf16` para inferencia con Transformers si se quiere salir del ecosistema Tenstorrent.

## Casos de uso

- **Despliegue en infraestructura Tenstorrent sin GPU NVIDIA:** Xylolabs publica rendimientos en Blackhole p300c (TT-QuietBox 2). Un equipo con un solo chip obtiene 49,35 tokens/s en `bfp8-packed` y 60,67 tokens/s en `bfp4-packed` en batch 1, con 88-91 W, lo que permite construir nodos de inferencia de bajo consumo para generar texto.
- **Chat interno o asistente de documentación:** la ventana de 131.072 tokens permite adjuntar manuales extensos o varios documentos de referencia en un mismo prompt sin trocear. Es adecuado para equipos que ya operan hardware Tenstorrent y quieren un asistente de búsqueda documental on-premise.
- **Servicio multilingüe para cinco idiomas europeos más hindi y tailandés:** según la model card, el modelo está etiquetado para en, de, fr, it, pt, hi, es y th. Se puede usar como endpoint de generación de texto y respuestas en soporte o contenido, con la ventaja de no requerir GPU NVIDIA.
- **Prototipado de agentes de código con tool calling:** en la guía se muestra invocación con el prompt de un agente de código, y los pesos en `bfp8-packed` pueden integrarse como backend de un pipeline de un solo paso (tools, edición de archivos, consultas a APIs) usando el formato de plantilla de Llama 3.1.
- **Investigación en cuantización block-floating-point:** el proyecto expone la conversión pack/unpack y los kernels, de modo que un investigador puede medir el impacto de `bfloat4_b` frente a `bfloat8_b` en la calidad de un modelo concreto mediante la divergencia KL reportada (0,02282 frente a 0,00085 sobre 16.056 tokens de WikiText-2 e Wikipedia coreana).
- **Ejecución en Tensor Parallel con TP2/TP4 para mayor throughput:** con dos chips en TP2 se alcanzan 83,80 tokens/s (BFP4) y 77,30 (BFP8); con cuatro chips en TP4 se alcanzan 114,31 y 104,48 tokens/s respectivamente. Es un buen punto para lotes pequeños de servicio.
- **Benchmarking energético y de eficiencia (J/token):** los datos del autor (1,325 J/tok en BFP4 y 1,568 J/tok en BFP8 con un chip) permiten usar el modelo en estudios de eficiencia energética para inferencia de LLM en NPU.

## Benchmarks y rendimiento

El autor no publica resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K; solo proporciona divergencia KL de cuantización y métricas de rendimiento en Blackhole p300c.

**Calidad de cuantización (divergencia KL media frente a `bf16`):**

| Variante | Tamaño | KL media | Conjunto evaluado |
|---|---:|---:|---|
| `bfp4-packed` | 7,163 GB | 0,02282 | 16.056 posiciones de WikiText-2 e Wikipedia coreana |
| `bfp8-packed` | 9,535 GB | 0,00085 | 16.056 posiciones de WikiText-2 e Wikipedia coreana |

**Rendimiento en Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decode plano, kernels trazados con `ttnn 0.83.0`):**

| Variante | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | d4096 (tok/s) | Consumo (W) | Eficiencia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| `bfp4-packed` | 1 | 3.689 | 60,67 | 57,86 | 91,2 | 1,325 |
| `bfp4-packed` | 2 (TP2) | 3.630 | 83,80 | 80,26 | 148,3 | 1,420 |
| `bfp4-packed` | 4 (TP4) | 8.335 | 114,31 | 102,41 | 245,8 | 2,019 |
| `bfp8-packed` | 1 | 3.153 | 49,35 | 49,31 | 88,7 | 1,568 |
| `bfp8-packed` | 2 (TP2) | 3.848 | 77,30 | 66,96 | 150,6 | 1,710 |
| `bfp8-packed` | 4 (TP4) | 7.035 | 104,48 | 94,34 | 246,9 | 2,242 |

Según el autor, `bfp4-packed` ahorra 2,4 GB y decodifica entre un 17 % y un 23 % más rápido en un solo chip, a cambio de una KL claramente superior.

## Requisitos de hardware

- **Hardware objetivo nativo:** NPU Tensix de Tenstorrent en configuración Blackhole p300c (TT-QuietBox 2) con 1, 2 o 4 chips en TP1/TP2/TP4. La model card menciona también disponibles Kernels y soporte general para Tensix, pero los números medidos son los de Blackhole p300c.
- **VRAM/consumo:** no es memoria GDDR/HBM; el modelo se ejecuta en la memoria local del chip. Los consumos medidos son 88-91 W con un chip, 148-151 W con dos y 246-247 W con cuatro.
- **Cabe en GPU de consumidor****:** no aplica como despliegue nativo. No obstante, el repositorio incluye proceso de desempaquetado a `bf16` (`python -m tensix_bfp.packed unpack`) que permitiría cargar el modelo en una GPU de consumo (una RTX 4090 con 24 GB sería suficiente en `bf16` para 8B), pero no hay métricas publicadas de ese modo de ejecución.
- **Software:** `tensix-runner` v0.4.0 o superior, `tensix-kernels` (rama v0.4.0), `ttnn 0.83.0`, repo `tensix-bfp-gptq` para pack/unpack, o el proyecto `oTensix` (nombre corto `llama3.1:8b`).
- **Latencia/throughput estimados:** 49-61 tok/s de decode en un chip, 77-84 en TP2, 104-114 en TP4 en batch 1; prefill pp512 entre 3.153 y 8.335 tok/s.
- **Primer arranque:** requiere compilación de kernels, por lo que la primera carga es más lenta que las siguientes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/hardware | Licencia | Calidad/rendimiento reportado |
|---|---|---|---:|---|---|
| Llama-3.1-8B-Instruct-Tenstorrent-Tensix (BFP8) | 8,03B | 131.072 | `safetensors` BFP, NPU Tensix | Llama 3.1 | KL 0,00085; 49,35 tok/s en 1 chip Blackhole p300c |
| Llama-3.1-8B-Instruct-Tenstorrent-Tensix (BFP4) | 8,03B | 131.072 | `safetensors` BFP, NPU Tensix | Llama 3.1 | KL 0,02282; 60,67 tok/s en 1 chip Blackhole p300c |
| meta-llama/Llama-3.1-8B-Instruct (bf16) | 8,03B | 131.072 | `safetensors` bf16, GPU/CPU | Llama 3.1 | Sin cuantización; referencia del modelo base |
| Llama-3.1-8B-Instruct en GGUF (Q4_K_M) | 8,03B | 131.072 | GGUF, llama.cpp/CPU/GPU | Llama 3.1 | No hay datos publicados en la información proporcionada |

Las dos variantes BFP de Xylolabs comparten arquitectura y licencia con el modelo base; la diferencia es el hardware objetivo y la compresión. Frente a una cuantización GGUF convencional, la propuesta de Xylolabs no está pensada para ejecutarse en CPU/GPU, sino en Tensix, y la model card no aporta comparación directa de calidad con cuantizaciones GGUF.

## Limitaciones y advertencias

- **Proyecto comunitario:** la model card indica expresamente que es un proyecto independiente, no afiliado, avalado ni patrocinado por Tenstorrent Inc. Los nombres Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent.
- **Hardware no estándar:** el modelo no se ejecuta de forma nativa con vLLM, TGI, llama.cpp u Ollama; está orientado a `tensix-runner`, `ttnn` y los kernels de Tenstorrent. La alternativa es desempaquetar a `bf16` y usarlo con Transformers.
- **Pérdida de calidad en BFP4:** la KL media de 0,02282 (sobre 16.056 posiciones) indica degradación no trivial frente al `bf16` y frente a BFP8 (0,00085); en producción conviene evaluar la tarea concreta antes de elegir BFP4.
- **Riesgo de alucinación:** heredado de Llama 3.1-Instruct. No hay datos de evaluación de alucinaciones específicos para esta exportación.
- **Idiomas:** la model card lista ocho idiomas, pero la calidad fuera del inglés no se respalda con benchmarks en la información disponible; la evaluación KL solo cubrió inglés y coreano (y el coreano no está en la lista de idiomas declarada).
- **Licencia y uso comercial:** la Llama 3.1 Community License y la Acceptable Use Policy de Meta restringen ciertos usos y exigen el cumplimiento de sus términos, incluida la atribución. Hay que conservar `LICENSE`, `USE_POLICY.md` y `NOTICE`.
- **Dependencia de versiones:** requiere `tensix-runner` v0.4.0 o superior y `ttnn 0.83.0` para las cifras reportadas; cambios de versión pueden alterar el rendimiento o requerir recompilación de kernels.
- **Almacenamiento:** el repositorio ocupa 15,6 GB por incluir ambas variantes empaquetadas; hay que descargar solo la carpeta necesaria.
- **Trazabilidad:** no se describe la metodología completa de la cuantización GPTQ/BFP más allá de los sub-bloques indicados; los datos de calidad se limitan a la KL publicada.
- **Sin datos de seguridad:** no se han publicado evaluaciones de sesgos ni de contenido dañino en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Model Zoo y guía de ejecución: https://modelzoo.xylolabs.com/m/llama-3.1-8b-instruct-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Cuantización BFP y pack/unpack: https://github.com/XylolabsInc/tensix-bfp-gptq
- oTensix (nombre corto `llama3.1:8b`): https://github.com/XylolabsInc/oTensix
- Benchmarks completos del repositorio: BENCHMARKS.md (citado en la model card, ruta dentro del repositorio del modelo)
