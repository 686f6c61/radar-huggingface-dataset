# Xylolabs/Qwen2.5-14B-Instruct-1M-Tensix-BFP8

## Resumen

Xylolabs/Qwen2.5-14B-Instruct-1M-Tensix-BFP8 es una cuantización en bloque de punto flotante (block floating point, BFP) del modelo Qwen/Qwen2.5-14B-Instruct-1M, empaquetada en tiles para su ejecución en aceleradores Tenstorrent Tensix (Wormhole y Blackhole). El modelo base es un transformer denso de 14.000 millones de parámetros con ventana de contexto de 1 millón de tokens, orientado a generación de texto e instrucciones en inglés. Esta variante no cambia la arquitectura, sino el formato de los pesos: atención y MLP en `bfloat8_b` y el resto en `bf16`, con una carpeta alternativa en `bfloat4_b` para el gate/up del MLP.

El interés de esta ficha radica en que es un ejemplo de cuantización específica para hardware (NPU de Tenstorrent) en lugar de GPU convencional, distribuida en formato tile-packed y pensada para el runner `tensix-runner` (v0.4.0 o posterior, con Dual-Chunk Attention). Según la model card, la variante BFP8 mantiene una divergencia media de KL de 0,00197 frente al BF16 original sobre 16.184 posiciones de texto en inglés y coreano, y la BFP4 de 0,07850. El repositorio ocupa 27,8 GB e incluye pesos en `safetensors` con metadatos de Tenstorrent.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen2.5-14B-Instruct-1M), pesos empaquetados en tiles Tensix con block floating point |
| Parametros totales | 14B (heredados del modelo base; no se detalla el desglose en la model card) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M tokens (según el nombre del modelo base) |
| Tipos de cuantizacion | BFP8 (`bfloat8_b` en atención y MLP, resto `bf16`) y BFP4 (`bfloat4_b` en gate/up del MLP, `bfloat8_b` en atención y down, resto `bf16`) |
| Idiomas soportados | Inglés (declarado en la model card; el modelo base Qwen2.5 soporta multilingüe, pero esta ficha solo declara `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` empaquetados en tiles Tensix (`bfp8-packed/` y `bfp4-packed/`) |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-14B-Instruct-1M es un transformer denso de 14B parámetros entrenado por Alibaba Qwen, con ajuste por instrucciones y una ventana de contexto extendida a 1 millón de tokens. Esta variante de Xylolabs no reentrena el modelo: aplica cuantización en bloque de punto flotante (BFP) sobre los pesos y los reorganiza en tiles compatibles con el formato Tensix de Tenstorrent. La cuantización BFP8 usa `bfloat8_b` en las capas de atención y MLP, dejando el resto en `bf16`; la BFP4 reduce además el gate y el up del MLP a `bfloat4_b`. El empaquetado está pensado para `tt-metal`, `ttnn` y `tt-forge`, y se ejecuta con `tensix-runner` v0.4.0 o superior, que introduce Dual-Chunk Attention.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La model card sí reporta métricas de fidelidad de la cuantización: KL media de 0,00197 (BFP8) y 0,07850 (BFP4) frente a BF16, medidas sobre 16.184 posiciones de WikiText-2 y Wikipedia en coreano. También documenta una coincidencia greedy exacta del 32/32 entre ejecución eager y trazada en la medición de velocidad.

## Capacidades

- Generación de texto en inglés con seguimiento de instrucciones (modelo Instruct).
- Razonamiento y matemáticas básicas heredadas del modelo base Qwen2.5-14B-Instruct-1M.
- Generación de código (capacidad del modelo base; no verificada específicamente en esta cuantización).
- Contexto largo de hasta 1M tokens, útil para documentos extensos.
- Ejecución en aceleradores Tenstorrent Wormhole y Blackhole mediante `tensix-runner`.
- Soporte de dos niveles de compresión (BFP8 y BFP4) con distinto equilibrio entre fidelidad y tamaño.
- No se documenta soporte de tool calling, function calling, modo agente, visión ni audio en la información disponible.

## Casos de uso

- Inferencia en NPU Tenstorrent: despliegue en Wormhole o Blackhole usando `tensix-runner` y los kernels de `tensix-kernels` v0.4.0, aprovechando el empaquetado en tiles para evitar conversiones en tiempo de ejecución.
- Evaluación de cuantización BFP: comparar BFP8 y BFP4 frente al BF16 original usando las métricas KL publicadas y reproducir el pipeline de calibración.
- Procesamiento de documentos largos: aprovechar la ventana de 1M tokens del modelo base para resumir o consultar corpus extensos en inglés.
- Generación de texto en entornos con restricciones de memoria: usar `bfp4-packed/` (13,764 GB empaquetados) cuando el presupuesto de memoria es ajustado y la pérdida de fidelidad (KL 0,0785) es aceptable.
- Investigación en hardware alternativo: estudiar el rendimiento de transformers de 14B en Blackhole p300c con las cifras de throughput y energía publicadas.
- Integración en pipelines de agentes de código: la model card incluye un prompt de "quickstart with agents" para que un agente de programación ejecute el modelo en `tensix-runner`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí publica métricas de fidelidad de cuantización y de velocidad en hardware Tenstorrent:

| Metrica | BFP8 (`bfp8-packed/`) | BFP4 (`bfp4-packed/`) |
|---|---|---|
| Tamano empaquetado (GB) | 17,161 | 13,764 |
| KL media a BF16 | 0,00197 | 0,07850 |

Velocidad en un chip Blackhole p300c (QuietBox 2, `tensix-runner` del 2026-12-21, decodificación single-user trazada, mediana de 3 ejecuciones):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | tg512 (tok/s) | Potencia | Energia |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 2.164,56 | 27,75 | 25,73 | 28,39 | 78,1 W | 2,749 J/tok |
| `bfp4-packed/` | 2 | 1.722,49 | 36,61 | 33,21 | - | - | - |

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Wormhole y Blackhole (la medición se hizo en Blackhole p300c, QuietBox 2).
- Memoria: los pesos empaquetados ocupan 17,161 GB (BFP8) y 13,764 GB (BFP4); no se indica VRAM ni memoria total requerida en la model card.
- No está pensado para GPU convencional: el formato es tile-packed Tensix y requiere `tensix-runner`.
- Despliegue: `tensix-runner` v0.4.0 o posterior y `tensix-kernels` v0.4.0; la primera ejecución compila kernels y tarda más.
- Throughput medido: 2.164,56 tok/s en prefill pp512 (1 chip) y 27,75 tok/s en decodificación tg128 d0 (1 chip); con 2 chips, 36,61 tok/s en tg128 d0.
- Eficiencia energética: 2,749 J/tok y 78,1 W de potencia de placa en el caso de 1 chip con BFP4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-14B-Instruct-1M-Tensix-BFP8 | 14B | 1M | BFP8 / BFP4 | Apache 2.0 | Tenstorrent Wormhole/Blackhole |
| Qwen/Qwen2.5-14B-Instruct-1M (base) | 14B | 1M | BF16 | Apache 2.0 | GPU/CPU genéricos |
| Qwen2.5-14B-Instruct (sin 1M) | 14B | 128K (no disponible en esta ficha) | BF16 | Apache 2.0 | GPU/CPU genéricos |

No se dispone de datos de benchmarks de calidad para comparar esta cuantización con alternativas de otros autores.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una divergencia KL de 0,07850 frente a BF16, notablemente mayor que la de BFP8 (0,00197); puede degradar la calidad en tareas sensibles.
- La model card declara únicamente inglés como idioma, aunque el modelo base Qwen2.5 es multilingüe; el soporte multilingüe en esta cuantización no está garantizado.
- Requiere hardware Tenstorrent y `tensix-runner` v0.4.0+; no es directamente ejecutable en GPU estándar ni en llama.cpp, Ollama o vLLM.
- La primera ejecución compila kernels y tiene una latencia inicial mayor.
- No se han publicado benchmarks de calidad (MMLU, HumanEval, etc.) que permitan verificar el rendimiento tras la cuantización.
- El proyecto es independiente y no está afiliado a Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Riesgo de alucinación inherente al modelo base; no se documenta mitigación específica en esta variante.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-1M-Tensix-BFP8
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct-1M
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/qwen2.5-14b-instruct-1m-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
