# Xylolabs/Llama-3.2-3B-Tenstorrent-Tensix

## Resumen

Llama-3.2-3B-Tenstorrent-Tensix es una redistribucion cuantizada del modelo meta-llama/Llama-3.2-3B de Meta, preparada por Xylolabs para ejecutarse sobre las NPU Tensix de Tenstorrent (Wormhole y Blackhole). No es un modelo nuevo: los pesos son los de Llama 3.2 3B transformados a formato block-floating-point (BFP) y empaquetados como tiles Tensix, de modo que la inferencia se realice con `tt-metal`/`ttnn` en lugar de CUDA.

El repositorio ofrece dos precisiones en carpetas separadas: BFP4 (attention y MLP en `bfloat4_b`, resto en `bf16`, 2,383 GB empaquetados, KL medio de 0,0440 frente a BF16) y BFP8 (attention y MLP en `bfloat8_b`, resto en `bf16`, 3,792 GB, KL medio de 0,0009). El repo ocupa 5,4 GB en total.

Es relevante para equipos que despliegan LLMs sobre hardware no-GPU de Tenstorrent: la model card publica cifras de pp512, tg128 y energia por token en Blackhole p300c, con verificacion greedy de 32 tokens frente a `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B), cuantizado a block-floating-point Tensix |
| Parametros totales | 3B (base); en BFP4/BFP8 los parametros activos de attention y MLP pasan a 4/8 bits |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Llama 3.2 3B) |
| Tipos de cuantizacion | `bfloat4_b` (BFP4), `bfloat8_b` (BFP8), `bf16` para capas no cuantizadas |
| Idiomas soportados | en, ko (segun la model card) |
| Licencia | Llama 3.2 Community License + Acceptable Use Policy |
| Formato de pesos | safetensors empaquetados como tiles Tensix (carpetas `bfp4-packed/` y `bfp8-packed/`) |

## Arquitectura y entrenamiento

Arquitectura subyacente: Llama 3.2 3B de Meta (transformer decoder-only denso). Xylolabs no ha reentrenado el modelo; aplica cuantizacion block-floating-point (BFP) guiada por calibracion GPTQ (el repo de herramientas se llama `tensix-bfp-gptq`) y reempaqueta los tensores como tiles Tensix para su ejecucion en `tt-metal`/`ttnn`.

Segun la model card, se cuantizan attention y MLP a `bfloat4_b` o `bfloat8_b` y el resto de capas permanecen en `bf16`. La fidelidad declarada se mide como KL medio frente a BF16 (0,0440 para BFP4, 0,0009 para BFP8) y como coincidencia greedy de 32 tokens frente a `transformers` (32/32 en todos los casos salvo BFP8 4 chips, 31+1/32, con PCC minimo por capa >= 0,999961). No se describe la composicion del dataset ni el proceso de alineacion, porque provienen del modelo base.

## Capacidades

- Generacion de texto autoregresiva, heredada de Llama 3.2 3B.
- Razonamiento y respuesta a instrucciones segun el comportamiento del modelo base.
- Soporte multilingue limitado a los idiomas declarados en la model card (en, ko).
- Ejecucion en NPU Tensix (Wormhole y Blackhole) mediante `tt-metal`/`ttnn`.
- Verificacion greedy limitada documentada (32 tokens frente a transformers) para validar la fidelidad de la cuantizacion.
- No se declara soporte de tool calling, agentes, vision ni modo thinking en la informacion proporcionada.
- Utilidades adicionales: desempaquetado a BF16 con `tensix_bfp.packed unpack`.

## Casos de uso

- Despliegue sobre Tenstorrent Blackhole/TT-QuietBox 2: cargar `bfp4-packed/` en 1, 2 o 4 chips para servicio de generacion de texto con throughput documentado (hasta 197,30 tok/s tg128 con 2 chips en BFP4).
- Optimizacion energetica en inferencia: usar BFP4 para reducir consumo (0,503 J/tok en 1 chip Blackhole p300c) frente a BFP8 (0,667 J/tok) en escenarios donde el presupuesto energetico es critico.
- Evaluacion de fidelidad de cuantizacion: comparar BFP4 y BFP8 frente a BF16 usando KL y coincidencia greedy de 32 tokens para decidir la precision a desplegar.
- Prototipado en hardware Wormhole/Blackhole en entornos de investigacion sin GPU: permite correr Llama 3.2 3B con `tensix-runner` sobre NPU Tenstorrent.
- Generacion de texto en ingles y coreano con contexto de chat, aprovechando que Llama 3.2 3B soporta ambos idiomas.
- Validacion de pipelines `tt-metal`: usar este modelo como referencia para comprobar kernels `tensix-kernels` y versiones de TT-NN (documentado con TT-NN 0.83.0).
- Recuperacion de pesos BF16: desempaquetar los tiles cuantizados con `tensix-bfp-gptq` para reutilizarlos en otros runtimes que acepten BF16.

## Benchmarks y rendimiento

Rendimiento publicado en Blackhole p300c (180 W TDP), batch 1, decodificacion trazada simple (MTP off), `tensix-runner` de 2026-12-15 a 2026-12-18, `tensix-kernels` de 2026-12-14 a 2026-12-17, TT-NN 0.83.0.

| Carpeta | Chips | pp512 | tg128 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| bfp4-packed | 1 | 4.354,96 | 136,73 | 113,53 | 161,29 | 81,0 | 0,503 |
| bfp4-packed | 2 | 10.316,53 | 197,30 | 163,06 | 220,50 | 129,1 | 0,585 |
| bfp4-packed | 4 | 10.880,26 | 181,65 | 155,59 | 201,38 | 200,3 | 0,994 |
| bfp8-packed | 1 | 3.437,27 | 90,25 | 81,56 | 112,12 | 74,7 | 0,667 |
| bfp8-packed | 2 | 8.596,69 | 164,77 | 139,00 | 176,90 | 139,0 | 0,786 |
| bfp8-packed | 4 | 11.718,49 | 165,49 | 143,26 | 179,63 | 223,5 | 1,244 |

Metricas de fidelidad: KL medio frente a BF16 de 0,0440 (BFP4) y 0,0009 (BFP8); coincidencia greedy de 32 tokens frente a `transformers` de 32/32 en todos los casos salvo BFP8 con 4 chips (31+1/32); PCC minimo por capa >= 0,999961.

No se han publicado resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tensix de Tenstorrent (Wormhole y Blackhole). No es un modelo para GPU CUDA; la model card no documenta despliegue en GPU.
- Tamano empaquetado: 2,383 GB (bfp4-packed) y 3,792 GB (bfp8-packed).
- Configuraciones medidas: Blackhole p300c con 1, 2 y 4 chips; la model card cita TT-QuietBox 2.
- VRAM en GPU: no disponible (no aplicable al formato empaquetado Tensix).
- Rendimiento observado: hasta 11.718,49 tok/s en pp512 (BFP8, 4 chips) y 197,30 tok/s en tg128 (BFP4, 2 chips).
- Eficiencia energetica observada: entre 0,503 y 1,244 J/tok segun configuracion y precision.
- Opciones de despliegue: `tensix-runner` (repositorio XylolabsInc/tensix-runner) y utilidades `tensix-bfp-gptq`; no se mencionan vLLM, llama.cpp, Ollama ni TGI porque los pesos estan empaquetados para Tensix.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Llama-3.2-3B-Tenstorrent-Tensix | 3B | Tensix BFP4/BFP8 empaquetado | no disponible | Llama 3.2 Community License | repo HF de 5,4 GB, 20 descargas |
| meta-llama/Llama-3.2-3B | 3B | safetensors BF16 | no disponible | Llama 3.2 Community License | modelo base oficial en HF |
| Otras cuantizaciones de Llama 3.2 3B (GGUF, AWQ, GPTQ para GPU) | 3B | GGUF / AWQ / GPTQ | no disponible | segun variante | ecosistema HF / llama.cpp |

Comparativa de rendimiento frente a alternativas: no disponible, ya que las cifras publicadas (pp512, tg128, d4096, J/tok) son especificas de Tenstorrent Blackhole y no son directamente comparables con resultados en GPU.

## Limitaciones y advertencias

- Restriccion de hardware: solo ejecutable en NPU Tensix de Tenstorrent con `tt-metal`/`ttnn`; no hay soporte documentado para GPU o CPU convencionales sin desempaquetar a BF16.
- Cuantizacion agresiva: BFP4 introduce un KL medio de 0,0440 frente a BF16, muy superior al 0,0009 de BFP8; para tareas sensibles conviene evaluar BFP8 o BF16.
- Verificacion limitada: la coincidencia greedy solo se ha comprobado en 32 tokens, insuficiente para garantizar equivalencia en generaciones largas o con muestreo.
- Idiomas: solo en y ko segun la model card; el comportamiento en castellano no esta documentado.
- Riesgo de alucinacion y sesgos: heredados del modelo base Llama 3.2 3B; no se documenta mitigacion adicional.
- Licencia: Llama 3.2 Community License con Acceptable Use Policy; uso comercial condicionado a dichos terminos. Proyecto comunitario independiente, no afiliado ni patrocinado por Tenstorrent.
- Dependencias de version: rendimiento medido con TT-NN 0.83.0 y fechas concretas de `tensix-runner` y `tensix-kernels`; otras versiones pueden cambiar resultados.
- Repositorio con poca traccion (20 descargas, 0 likes), lo que reduce la evidencia comunitaria de soporte.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B
- Runner: https://github.com/XylolabsInc/tensix-runner
- Herramientas de cuantizacion/empaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/llama-3.2-3b-tenstorrent-tensix/
- Detalles adicionales de calibracion y comparativas: BENCHMARKS.md dentro del repositorio de HF
