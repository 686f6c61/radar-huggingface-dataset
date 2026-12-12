# theideaisthere/Inkling-2-Mini-Unbound-Swift-pi-MLX-Serve-8bit

## Resumen

Inkling-2-Mini-Unbound-Swift-pi-MLX-Serve-8bit es un empaquetado de inferencia para MLX del modelo multimodal Inkling-2-Mini Unbound v3.1, publicado por el usuario theideaisthere. Se trata de una fusión a tres bandas: el modelo base de nokeepai (derivado a su vez de thinkingmachines/Inkling-2-Mini), el delta de eficiencia de razonamiento UkisAI Swift y un adaptador LoRA pi de harness-hub, todo reempaquetado en el formato `inkling2_loop` de mlx-lm. El resultado es un modelo de arquitectura MoE con 33.268 millones de parámetros totales, 24 capas, dimensión oculta de 2304 y capacidades de imagen-texto a texto.

La relevancia de esta variante concreta reside en el delta Swift: una modificación que reduce el número de tokens de razonamiento en torno al 50 % de media (hasta el 59,8 % en IFBench) con una pérdida de precisión inferior al 1 % en la mayoría de benchmarks, e incluso mejoras en C-Eval y DeepSWE. El pack incluye además un cabezal de decodificación especulativa DSpark (`mtp.safetensors` y carpeta `drafter/`) que acelera la generación sin alterar los pesos del modelo principal.

El repo ocupa 21,2 GB y distribuye los pesos en 8 bits, con los expertos enrutados pre-cuantizados en NVFP4 (capas 0-19) y MXFP8 (capas 20-23). Está pensado para ejecutarse con mlx-serve ≥ 26.11.4 sobre hardware Apple Silicon, y su licencia Apache 2.0 permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle (`inkling2_loop`), 24 capas, hidden 2304 |
| Parametros totales | 33.268.353.576 (33,27 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (pack); expertos enrutados en NVFP4 (capas 0-19) y MXFP8 (capas 20-23); tensores densos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), mas `mtp.safetensors` y `drafter/` para decodificacion especulativa |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `inkling2_loop`, un transformer con mezcla de expertos (MoE) y capas recurrentes en bucle, con 24 capas y dimensión oculta de 2304. Los expertos enrutados viajan pre-cuantizados desde el modelo original (NVFP4 en las capas 0-19, MXFP8 en las 20-23), mientras que los tensores densos de atención y proyecciones se mantienen en BF16. El pack incluye un cabezal MTP (multi-token prediction) DSpark idéntico al del modelo base, copiado byte a byte, que actúa como borrador para decodificación especulativa; la aceptación del borrador en GPQA-Diamond sube del 48,7 % al 49,4 % según la model card.

El entrenamiento parte de thinkingmachines/Inkling-2-Mini y pasa por nokeepai/Inkling-2-Mini-Unbound v3.1. Sobre esa base se aplica un LoRA pi de harness-hub (rango 32, alfa 64, escala 2,0) fusionado en 96 tensores BF16 de atención (wq_du, wk_dv, wv_dv, wo_ud en las 24 capas) mediante la fórmula W + (α/r)·B·A en F32 con redondeo único a BF16. Después se aplica el delta Swift de UkisAI, extraído como diferencia Swift(W) − stock(W): 97 tensores no nulos de 1244, almacenados en float32 y aplicados una sola vez con redondeo a BF16 (nearest even). La verificación reporta 916.144.128 de 916.144.128 elementos bit-exactos tras el redondeo. El delta es exclusivamente de atención más `model.llm.unembed`, con magnitudes RMS entre 4,4e-5 y 1,28e-4; los expertos enrutados quedan bit-idénticos al stock. Finalmente, el repack a formato mlx-lm mapea 1244 tensores origen a 1243 destino sin faltantes ni sobrantes.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento configurable (reasoning effort high recomendado para uso agéntico).
- Comprensión de imagen y texto (pipeline image-text-to-text), orientada a tareas de razonamiento visual como ERQA.
- Razonamiento matemático de competición (AIME, HMMT) y científico (GPQA-Diamond).
- Generación y razonamiento sobre código (LiveCodeBench v6, Terminal-Bench 2.1, DeepSWE v1.1).
- Seguimiento de instrucciones (IFBench) y conocimiento multidisciplinar (MMLU-Pro, C-Eval).
- Decodificación especulativa integrada mediante cabezal MTP DSpark, que acelera la inferencia sin modificar los pesos principales.
- Eficiencia de razonamiento: el delta Swift reduce el consumo de tokens de pensamiento con pérdida mínima de precisión.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Razonamiento científico asistido: el modelo mantiene un 85,45 % en GPQA-Diamond consumiendo un 42,9 % menos de tokens de media, lo que abarata consultas de dominio experto en producción sin degradar sustancialmente la calidad.
- Agentes autónomos de resolución de tareas: con reasoning effort alto y decodificación especulativa DSpark, encaja en bucles agénticos donde la latencia y el coste por paso importan; Terminal-Bench 2.1 al 57,75 % con un 25,2 % menos de tokens medios.
- Generación de código en pipelines de CI/CD: LiveCodeBench v6 al 85,99 % y mejora notable en DeepSWE v1.1 (36,58 % frente a 28,32 % del base) lo hacen útil para tareas de depuración y reparación de repositorios.
- Análisis de documentos con imagen: al ser image-text-to-text, puede procesar capturas, diagramas o formularios junto a texto; ERQA al 61,50 % con un 60 % menos de tokens.
- Tutoría y resolución de problemas matemáticos: AIME 2024-2026 al 97,11 % y HMMT al 64,67 %, con reducción de tokens del 40,3 % y 26,2 % respectivamente, adecuado para plataformas educativas con coste controlado.
- Evaluación de conocimiento multidisciplinar en castellano y otras lenguas: C-Eval mejora al 84,40 % frente al 82,15 % del base con un 51,4 % menos de tokens, útil para clasificación y respuesta en dominios técnicos.
- Despliegue local en Apple Silicon: el pack MLX de 8 bits (21,2 GB) permite servir el modelo en estaciones de trabajo Mac con memoria unificada amplia, sin GPU dedicada.

## Benchmarks y rendimiento

Resultados del delta Swift frente al modelo base Inkling 2 Mini, promediados sobre cinco semillas por modelo en el harness de UkisAI:

| Benchmark | Base | Swift | Tokens medios ↓ | Tokens mediana ↓ |
|---|---|---|---|---|
| GPQA-Diamond | 86,67 % | 85,45 % | 42,9 % | 56,6 % |
| MMLU-Pro | 83,19 % | 82,41 % | 53,9 % | 58,6 % |
| C-Eval | 82,15 % | 84,40 % | 51,4 % | 52,4 % |
| IFBench | 76,07 % | 73,73 % | 59,8 % | 53,5 % |
| AIME 2024-2026 | 99,33 % | 97,11 % | 40,3 % | 44,0 % |
| HMMT (nov 2025) | 66,67 % | 64,67 % | 26,2 % | 40,1 % |
| ERQA | 63,25 % | 61,50 % | 60,0 % | 58,6 % |
| LiveCodeBench v6 | 86,41 % | 85,99 % | 30,3 % | 33,7 % |
| Terminal-Bench 2.1 | 57,98 % | 57,75 % | 25,2 % | 57,0 % |
| DeepSWE v1.1 | 28,32 % | 36,58 % | 38,1 % | 41,1 % |

No se han publicado resultados de benchmarks específicos de este pack MLX de 8 bits (con el LoRA pi fusionado) en la información disponible; los datos anteriores corresponden al delta Swift sobre el modelo base.

## Requisitos de hardware

- VRAM/memoria unificada: el repo ocupa 21,2 GB, por lo que se necesita al menos ~24 GB de memoria unificada para cargar el pack completo en 8 bits; con el drafter y overhead de inferencia, se recomienda 32 GB o más.
- Hardware objetivo: Apple Silicon (MLX). No está pensado para GPU NVIDIA/AMD con CUDA o ROCm; requiere mlx-serve ≥ 26.11.4.
- Cabe en equipos Mac con memoria unificada de 32 GB o superior (M2 Pro/Max, M3 Pro/Max, M4 Pro/Max y superiores). En configuraciones de 24 GB puede ser ajustado.
- Opciones de despliegue: `mlx-serve --model theideaisthere/Inkling-2-Mini-Unbound-Swift-pi-MLX-Serve-8bit --serve`. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Parámetros de muestreo recomendados por el autor: temperature 0,6, top_p 1,0, reasoning effort high para uso agéntico.
- Latencia y throughput: no disponibles de forma numérica; la decodificación especulativa DSpark y el delta Swift (2,4× de aceleración reportada en varias tareas) reducen el coste por respuesta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Unbound-Swift-pi-MLX-Serve-8bit (este) | 33,27 mil M | no disponible | Apache 2.0 | safetensors MLX 8-bit | Delta Swift + LoRA pi, drafter DSpark |
| Inkling-2-Mini-Unbound-v3.1-Fast-pi-MLX-Serve-8bit | 33,27 mil M (mismo base) | no disponible | Apache 2.0 | safetensors MLX 8-bit | Mismo base y LoRA, delta Lucebox Fast (24 tensores) en lugar de Swift (97 tensores) |
| nokeepai/Inkling-2-Mini-Unbound v3.1 | 33,27 mil M | no disponible | no disponible | safetensors | Modelo base sin deltas de eficiencia |
| thinkingmachines/Inkling-2-Mini | 33,27 mil M | no disponible | no disponible | safetensors (NVFP4/MXFP8 expertos, BF16 densos) | Modelo original |

La diferencia clave frente al hermano Fast es el delta aplicado: Lucebox Fast afecta solo a `attn.wo_ud` en 24 capas, mientras que Swift afecta a 97 tensores incluyendo `attn.wv_dv`, `attn.wk_dv` y `model.llm.unembed`, siendo aproximadamente cuatro veces más amplio. Ambos comparten base, adaptador pi, anchura y drafter.

## Limitaciones y advertencias

- El delta Swift sacrifica precisión en varios benchmarks (AIME cae de 99,33 % a 97,11 %; HMMT de 66,67 % a 64,67 %; IFBench de 76,07 % a 73,73 %) a cambio de eficiencia; no es adecuado si se requiere el máximo absoluto de precisión.
- Riesgo de alucinación inherente a modelos de razonamiento de este tamaño; no hay datos específicos de tasas de alucinación en la información disponible.
- Idiomas soportados no documentados; el rendimiento en castellano no está verificado.
- Longitud de contexto no especificada; no se puede garantizar el comportamiento en contextos largos.
- Restricción de plataforma: el pack está en formato MLX y solo se ejecuta en Apple Silicon con mlx-serve ≥ 26.11.4; no es portable a CUDA sin reconversión.
- El LoRA pi está entrenado para reasoning effort alto y temperature 0,6; usarlo con otros parámetros puede degradar el rendimiento.
- Las mediciones de benchmarks provienen del harness de UkisAI sobre el modelo base, no de este pack MLX de 8 bits con el LoRA fusionado; pueden no reproducirse exactamente.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria independiente.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los componentes fusionados (modelo base, delta Swift y LoRA pi) antes de desplegar en producción.

## Enlaces

- Hugging Face (este pack): https://huggingface.co/theideaisthere/Inkling-2-Mini-Unbound-Swift-pi-MLX-Serve-8bit
- Modelo base: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Hermano Fast (delta Lucebox): https://huggingface.co/theideaisthere/Inkling-2-Mini-Unbound-v3.1-Fast-pi-MLX-Serve-8bit
- Delta Swift: https://huggingface.co/theideaisthere/Inkling-2-Mini-Swift-Delta
- Modelo Swift de UkisAI: https://huggingface.co/ukisai/Swift-Inkling-2-Mini
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
