# Xylolabs/gemma-4-E2B-Tensix-BFP4-MLP

## Resumen

`Xylolabs/gemma-4-E2B-Tensix-BFP4-MLP` es una exportación cuantizada de `google/gemma-4-E2B` preparada específicamente para las NPU Tensix de Tenstorrent. El modelo aplica block floating point (`bfloat4_b` en las capas MLP y `bfloat8_b` en la atención) con pesos empaquetados en tiles Tensix, de modo que la inferencia se ejecuta mediante el runtime `tensix-runner` (versión 0.2.0 o posterior) sobre hardware Blackhole o Wormhole.

El repositorio ocupa 10,6 GB y publica dos variantes: `bfp4-packed/` (8,585 GB) y `bfp8-packed/` (9,364 GB). Frente a la variante BFP8, la BFP4 reduce el tamaño en 0,8 GB y decodifica entre un 2 y un 8 % más rápido en un solo chip, pero aumenta la divergencia respecto a BF16 (KL media de 0,03708 frente a 0,00151 sobre 8.176 posiciones de texto en inglés y coreano).

Su relevancia práctica radica en que demuestra una ruta de despliegue de Gemma 4 sobre aceleradores de bajo consumo alternativos a GPU: en Blackhole p300c, la variante BFP8 alcanza 101,80 tok/s de generación con dos chips (TP2) y 55,6 W en un solo chip, manteniendo coincidencia token a token con `transformers` en 32 de 32 tokens greedy y PCC mínimo por capa de 0,999972.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de `google/gemma-4-E2B`; el repositorio no detalla la arquitectura interna del base |
| Parametros totales | No disponible (el recuento de parámetros del repositorio figura como no verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Block floating point: MLP en `bfloat4_b` y atención en `bfloat8_b` (variante BFP4); atención y MLP en `bfloat8_b` (variante BFP8); resto de capas en `bf16`; pesos empaquetados en tiles Tensix |
| Idiomas soportados | No disponibles en la ficha; la evaluación KL de los autores cubre inglés y coreano |
| Licencia | Apache 2.0 (cambios documentados en `NOTICE`) |
| Formato de pesos | Safetensors empaquetados en tiles Tensix (`bfp4-packed/`, `bfp8-packed/`), con utilidad `tensix_bfp.packed unpack` para desempaquetar a `bf16` |

## Arquitectura y entrenamiento

El repositorio no incluye información sobre el entrenamiento del modelo base ni sobre la composición de su dataset; las etiquetas indican únicamente que se trata de una cuantización de `google/gemma-4-E2B` en relación `quantized`. La innovación técnica documentada es el proceso de cuantización y empaquetado: los pesos se convierten a formatos de bloque `bfloat4_b` y `bfloat8_b` y se organizan en tiles nativos de la arquitectura Tensix, lo que permite ejecutarlos directamente en las unidades matriciales de la NPU sin descomprimir a punto flotante de 16 bits.

Los autores reportan métricas de fidelidad de la cuantización sobre 8.176 posiciones de texto plano en inglés (WikiText-2 test) y coreano (Wikipedia en coreano): KL media de 0,03708 para BFP4 y 0,00151 para BFP8. Además, verifican que todas las configuraciones evaluadas coinciden con `transformers` en 32 de 32 tokens greedy y alcanzan un PCC mínimo por capa de 0,999972 en blackhole p300c. El flujo de ejecución se apoya en `tt-metal`, `ttnn` (0.83.0 en las pruebas publicadas), `tt-forge` y el runtime `tensix-runner`, con soporte de tensor parallel (TP2 y TP4) mediante `FABRIC_1D_RING`.

## Capacidades

- La ficha declara el pipeline `any-to-any`, lo que implica que el modelo base puede manejar más de una modalidad de entrada y salida, aunque las capacidades concretas (visión, audio, etc.) no se detallan en el repositorio.
- Generación de texto autoregresiva en decodificación plain (sin optimizaciones especulativas documentadas).
- Inferencia sobre TPU/NPU Tensix mediante `tensix-runner`, con soporte de ejecución traced y kernels precompilados (`--kernels`).
- Escalado multi-chip con tensor parallel (TP2 y TP4) sobre TT-QuietBox 2.
- Compatibilidad de referencia con `transformers` a través de la librería del autor (`tensix_bfp`) para desempaquetar y validar pesos.
- Processamento de prompts largos: la variante pública de benchmarks mide prefill en pp512 y generación con ventanas de 128 tokens en posiciones 0 y 4096.
- No se documentan en el repositorio capacidades de tool calling, agentes, modo de razonamiento o soporte multilingüe explícito.

## Casos de uso

- **Despliegue en hardware Tenstorrent de bajo consumo**: uso directo con `tensix-runner` sobre Blackhole p300c (55,6 W en un solo chip con BFP8) en escenarios donde se prefiere una NPU de bajo consumo a una GPU.
- **Inferencia en borde o entornos embebidos**: la variante BFP4 ocupa 8,585 GB y decodifica a 86,74 tok/s en un chip, adecuada para aplicaciones de generación de texto local con restricciones de memoria.
- **Evaluación de cuantización block floating point**: el par BFP4/BFP8 permite comparar precisión (KL 0,03708 frente a 0,00151) y rendimiento (98,48 frente a 97,95 tok/s en TP2) en la misma integración, útil para investigar cuantización en NPU.
- **Servido multiusuario con tensor parallel**: en TP4 sobre TT-QuietBox 2 se obtienen 4.285 tok/s de prefill y 98,05 tok/s de generación en BFP4, con 174,1 W, lo que permite atender varias sesiones concurrentes con una latencia estable.
- **Procesamiento de prompts de 512 tokens**: el prefill pp512 alcanza 5.229 tok/s en BFP8 con TP4, adecuado para tareas de resumen o clasificación de documentos medianos.
- **Validación y reproducibilidad de exportaciones**: la coincidencia token a token con `transformers` (32/32 greedy, PCC mínimo 0,999972) facilita integrar el modelo en pipelines de verificación de cuantizaciones dentro de proyectos de infraestructura.
- **Investigación en formatos Tensix**: el repositorio y `tensix-bfp-gptq` permiten desempaquetar a `bf16` y estudiar el impacto de `bfloat4_b` y `bfloat8_b` en capas específicas (MLP frente a atención).

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (TT-QuietBox 2, batch 1, plain decode, traced, `ttnn 0.83.0`, `tensix-runner` del 17 al 18 de diciembre de 2026):

| Variante | Modo | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1c traced | 3.572 | 86,74 | 88,40 | 60,8 | 0,566 |
| `bfp4-packed/` | 2c TP2 traced | 4.726 | 98,48 | 96,24 | 99,6 | 0,833 |
| `bfp4-packed/` | 4c TP4 traced | 4.285 | 98,05 | 97,92 | 174,1 | 1,447 |
| `bfp8-packed/` | 1c traced | 5.122 | 85,16 | 82,19 | 55,6 | 0,556 |
| `bfp8-packed/` | 2c TP2 traced | 5.045 | 97,95 | 92,62 | 105,1 | 0,937 |
| `bfp8-packed/` | 4c TP4 traced | 5.229 | 101,80 | 98,01 | 186,0 | 1,573 |

Métricas de fidelidad de la cuantización:

| Variante | Tamaño (GB) | KL media a BF16 |
|---|---:|---:|
| `bfp4-packed/` | 8,585 | 0,03708 |
| `bfp8-packed/` | 9,364 | 0,00151 |

No se publican resultados de benchmarks de calidad de tarea (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- **Acelerador objetivo**: NPU Tensix de Tenstorrent (Blackhole p300c en los benchmarks; el repositorio menciona también Wormhole). No existe soporte documentado para GPU NVIDIA o AMD.
- **Memoria**: los pesos empaquetados ocupan 8,585 GB (BFP4) y 9,364 GB (BFP8), más las capas en `bf16` no cuantizadas; no se indica la VRAM/HBM total necesaria.
- **Escalado**: ejecución en 1 chip, 2 chips (TP2) y 4 chips (TP4) sobre TT-QuietBox 2.
- **Software**: `tensix-runner` v0.2.0 o posterior, `ttnn` 0.83.0 en las pruebas publicadas, `tt-metal` y `tt-forge` como dependencias.
- **Rendimiento**: 85-102 tok/s de generación por chip o conjunto según configuración; prefill de 3.572 a 5.229 tok/s sobre 512 tokens; consumo de 55,6 W (1 chip BFP8) hasta 186,0 W (4 chips BFP8).
- **Latencia/eficiencia**: 0,556 a 0,566 J/tok en configuración de un solo chip; 1,447 a 1,573 J/tok en TP4.
- **No cabe en GPU de consumo**: no se ha publicado ruta de ejecución para CUDA, ROCm, llama.cpp, vLLM o Ollama.

## Comparativa con modelos similares

| Modelo | Formato | Tamaño | Contexto | Hardware | Licencia | Estado |
|---|---|---|---|---|---|---|
| `Xylolabs/gemma-4-E2B-Tensix-BFP4-MLP` | BFP4/BFP8 empaquetado Tensix | 8,585 / 9,364 GB | No disponible | Tenstorrent Tensix | Apache 2.0 | Disponible en HF (29 descargas) |
| `google/gemma-4-E2B` (modelo base) | BF16 | No disponible | No disponible | GPU estándar | No disponible en la información | Disponible en HF |
| Otras cuantizaciones de Gemma 4 (GGUF, AWQ, etc.) | No disponible | No disponible | No disponible | GPU/CPU | No disponible | No evaluadas en esta ficha |

No se dispone de resultados comparativos frente a alternativas de la misma categoría; el repositorio solo compara internamente BFP4 y BFP8.

## Limitaciones y advertencias

- **Sesgos**: no se documentan análisis de sesgo; por herencia del modelo base se aplican los sesgos de `google/gemma-4-E2B`, no evaluados aquí.
- **Alucinación**: no hay evaluación de tasas de alucinación en el repositorio; la pérdida de precisión de BFP4 (KL 0,03708) es 24 veces mayor que la de BFP8 (0,00151) y puede degradar tareas sensibles a la fidelidad.
- **Compatibilidad restringida**: requiere hardware Tenstorrent y `tensix-runner` v0.2.0 o posterior; no funciona en GPU CUDA/ROCm ni en los runtimes convencionales (vLLM, llama.cpp, Ollama, TGI).
- **Licencia**: el repositorio declara Apache 2.0, pero el uso comercial del modelo base puede estar sujeto a la licencia de `google/gemma-4-E2B`, no incluida en la información disponible.
- **Idiomas**: la ficha no enumera idiomas soportados; la evaluación de cuantización solo cubre inglés y coreano.
- **Contexto**: no se publica la longitud máxima de contexto del modelo base ni del export.
- **Caveat de producción**: las métricas proceden de un runtime de fuente fechado en diciembre de 2026 sobre TT-QuietBox 2; los resultados pueden variar según versión de `ttnn`/`tensix-runner` y firmware.
- **Marcas**: proyecto comunitario independiente, no afiliado a Tenstorrent Inc.
- **Recuento de parámetros**: la plataforma marca el recuento como no verificado; no debe usarse para estimar tamaño de pesos ni requisitos de memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-e2b-tenstorrent-tensix/
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Informe de benchmarks del autor: `BENCHMARKS.md` en el repositorio de Hugging Face
- Variante BFP8 referenciada en el quickstart: https://huggingface.co/Xylolabs/gemma-4-E2B-Tenstorrent-Tensix
