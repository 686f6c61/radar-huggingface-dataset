# Xylolabs/Llama-3.2-3B-Tenstorrent-Tensix

## Resumen

Llama-3.2-3B-Tenstorrent-Tensix es una cuantizacion del modelo base meta-llama/Llama-3.2-3B realizada por Xylolabs, empaquetada en tiles nativos de las NPU Tenstorrent Tensix (Wormhole y Blackhole) con formato block-floating-point (BFP). El objetivo es ejecutar el modelo de 3.000 millones de parametros directamente sobre aceleradores Tenstorrent mediante el stack tt-metal/ttnn, sin pasar por GPUs convencionales.

El repositorio se distribuye en dos variantes de precision: BFP4 (atención y MLP en bfloat4_b, resto en bf16, 2,383 GB empaquetados) y BFP8 (atención y MLP en bfloat8_b, resto en bf16, 3,792 GB empaquetados). Ambas se empaquetan como tiles Tensix, un formato especifico de hardware que no es directamente cargable en frameworks estandar como transformers o vLLM.

Es relevante porque ofrece una via de despliegue de Llama 3.2 3B en hardware de inferencia alternativo a NVIDIA/AMD, con metricas publicadas de rendimiento y calidad (KL respecto a BF16) por configuracion de chips. El proyecto es una iniciativa comunitaria independiente, no afiliada a Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B), pesos empaquetados en tiles Tensix con block-floating-point |
| Parametros totales | 3.000 millones (heredados del modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (se menciona `d4096` en benchmarks, no el contexto maximo) |
| Tipos de cuantizacion | BFP4 (`bfloat4_b` en atencion y MLP, resto bf16) y BFP8 (`bfloat8_b` en atencion y MLP, resto bf16) |
| Idiomas soportados | Ingles y coreano (`en`, `ko`) |
| Licencia | Llama 3.2 Community License + Acceptable Use Policy |
| Formato de pesos | Tiles Tensix empaquetados (`bfp4-packed/`, `bfp8-packed/`), unpackable a BF16 con tensix-bfp-gptq |

## Arquitectura y entrenamiento

El modelo subyacente es Llama 3.2 3B de Meta: un transformer decoder-only denso con 3.000 millones de parametros, entrenado originalmente por Meta. Xylolabs no reentrena el modelo; aplica cuantizacion post-entrenamiento (GPTQ con calibracion, segun los tags `block-floating-point` y `tensix-bfp-gptq`) y reempaqueta los pesos en tiles Tensix con un unico formato de precision por carpeta.

La innovacion tecnica es el formato BFP (block-floating-point) adaptado a los bloque de tiles de Tensix: `bfloat4_b` y `bfloat8_b` comparten exponente por bloque y mantienen mantisa reducida, con capas de atencion y MLP cuantizadas y el resto en bf16. La calidad se reporta como divergencia KL media frente a BF16: 0,0440 para BFP4 y 0,0009 para BFP8. Se menciona decodificacion con trazado simple ("plain traced decode") con MTP desactivado en los benchmarks, y verificacion greedy-32 contra transformers (32/32 coincidencias, salvo BFP8 en 4 chips con 31+1/32; PCC minimo por capa >= 0,999961).

## Capacidades

- Generacion de texto autoregresiva (pipeline `text-generation`).
- Razonamiento y generacion de codigo heredados de Llama 3.2 3B (capacidades del modelo base).
- Soporte multilingue limitado a ingles y coreano segun la model card.
- Ejecucion en NPU Tenstorrent Tensix (Wormhole, Blackhole) mediante `tensix-runner` y kernels `tensix-kernels` sobre tt-metal/ttnn.
- Desempaquetado a BF16 para inspeccion o reutilizacion con `tensix-bfp-gptq`.
- No se documenta soporte de tool calling, function calling, agentes, vision ni modo de razonamiento extendido en la informacion proporcionada.

## Casos de uso

- Inferencia de bajo consumo en hardware Tenstorrent: desplegar Llama 3.2 3B en TT-QuietBox 2 (Blackhole) con BFP4, que reporta 0,503 J/token con 1 chip, para escenarios donde el consumo energetico por token es critico.
- Servicio de generacion de texto en edge con NPU: usar `bfp4-packed/` (2,383 GB) en un unico chip Wormhole o Blackhole para chatbots ligeros en entornos con espacio de memoria reducido.
- Evaluacion de calidad de cuantizacion: comparar BFP4 (KL 0,0440) frente a BFP8 (KL 0,0009) para decidir el equilibrio precision/rendimiento en una aplicacion concreta.
- Escalado multi-chip: desplegar en configuracion de 2 o 4 chips Blackhole para aumentar throughput (BFP4 en 2 chips: 197,30 tok/s en tg128; 4 chips: 181,65 tok/s) en tareas de generacion por lotes.
- Prototipado de pipelines de inferencia alternativa: integrar `tensix-runner` en flujos de investigacion sobre aceleradores no-GPU para estudiar rendimiento y eficiencia energetica.
- Generacion de texto en ingles y coreano: aprovechar el soporte de ambos idiomas para tareas de traduccion o resumen en esos idiomas sobre hardware Tensix.
- Validacion de equivalencia numerica: usar las comprobaciones greedy-32 contra transformers como referencia para auditar la fidelidad de la cuantizacion antes de pasar a produccion.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c 180 W TDP, batch 1, decodificacion trazada simple, MTP desactivado):

| Carpeta | Chips | pp512 | tg128 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 4.354,96 | 136,73 | 113,53 | 161,29 | 81,0 | 0,503 |
| `bfp4-packed/` | 2 | 10.316,53 | 197,30 | 163,06 | 220,50 | 129,1 | 0,585 |
| `bfp4-packed/` | 4 | 10.880,26 | 181,65 | 155,59 | 201,38 | 200,3 | 0,994 |
| `bfp8-packed/` | 1 | 3.437,27 | 90,25 | 81,56 | 112,12 | 74,7 | 0,667 |
| `bfp8-packed/` | 2 | 8.596,69 | 164,77 | 139,00 | 176,90 | 139,0 | 0,786 |
| `bfp8-packed/` | 4 | 11.718,49 | 165,49 | 143,26 | 179,63 | 223,5 | 1,244 |

Calidad frente a BF16 (KL media):

| Variante | Tamano empaquetado (GB) | KL media a BF16 |
|---|---:|---:|
| BFP4 | 2,383 | 0,0440 |
| BFP8 | 3,792 | 0,0009 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix (Wormhole y Blackhole); no se documenta ejecucion en GPU convencional con los pesos empaquetados.
- Memoria: BFP4 empaquetado ocupa 2,383 GB; BFP8, 3,792 GB (tamano del repo completo: 5,4 GB).
- Configuraciones medidas: 1, 2 y 4 chips Blackhole (TT-QuietBox 2, p300c de 180 W TDP).
- Consumo: entre 74,7 W (BFP8, 1 chip) y 223,5 W (BFP8, 4 chips) segun la tabla de benchmarks.
- Eficiencia: 0,503 J/tok en la mejor configuracion (BFP4, 1 chip).
- Despliegue: `tensix-runner` (repositorio XylolabsInc/tensix-runner) con `tensix-kernels`, sobre TT-NN 0.83.0; descarga con `hf download`.
- Desempaquetado a BF16: `python -m tensix_bfp.packed unpack` desde `tensix-bfp-gptq`.
- No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Hardware objetivo | Licencia |
|---|---|---|---|---|---|
| Llama-3.2-3B-Tenstorrent-Tensix (BFP4/BFP8) | 3.000 M | No disponible | Tiles Tensix empaquetados | NPU Tenstorrent Wormhole/Blackhole | Llama 3.2 Community |
| meta-llama/Llama-3.2-3B (original) | 3.000 M | 128.000 tokens (modelo base) | safetensors BF16 | GPU/CPU | Llama 3.2 Community |
| Cuantizaciones GGUF de Llama 3.2 3B (Q4/Q8) | 3.000 M | 128.000 tokens (modelo base) | GGUF | CPU/GPU | Llama 3.2 Community |

La diferencia clave frente a las alternativas es el hardware: esta version solo es utilizable en NPU Tenstorrent, mientras que el modelo original y sus cuantizaciones GGUF se ejecutan en GPU y CPU. La calidad BFP4 (KL 0,0440) y BFP8 (KL 0,0009) se mide contra el BF16 del propio modelo base, no contra otros modelos.

## Limitaciones y advertencias

- Los pesos estan en formato propietario de tiles Tensix; no son cargables directamente en transformers, vLLM, llama.cpp u Ollama sin desempaquetar a BF16.
- Requiere hardware Tenstorrent (Wormhole o Blackhole) y el stack tt-metal/ttnn 0.83.0; no hay soporte documentado en GPU.
- La cuantizacion BFP4 introduce una divergencia KL media de 0,0440 frente a BF16, mayor que la de BFP8 (0,0009); en BFP8 con 4 chips se reporta 31+1/32 coincidencias greedy-32, lo que indica pequenas diferencias numericas.
- Idiomas soportados limitados a ingles y coreano segun la model card.
- Licencia Llama 3.2 Community License con Acceptable Use Policy: existen restricciones de uso comercial y de redistribucion que deben revisarse antes de produccion.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Riesgo de alucinacion inherente al modelo base Llama 3.2 3B; no se documentan mitigaciones adicionales.
- No se documenta soporte de tool calling, agentes ni vision; no asumir estas capacidades.
- El rendimiento medido corresponde a batch 1 y decodificacion trazada simple con MTP desactivado; el throughput en otros escenarios puede diferir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/llama-3.2-3b-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Herramienta de cuantizacion/desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: ./BENCHMARKS.md (en el repositorio del modelo)
