# superbolt-labs/Qwen4-35B-A3B-EXL3

## Resumen

`superbolt-labs/Qwen4-35B-A3B-EXL3` es una coleccion de cuantizaciones EXL3 (formato de ExLlamaV3 basado en reticulos QTIP) del modelo `Qwen/Qwen4-35B-A3B`, una arquitectura MoE hibrida con 35B parametros totales y 3B activos, 40 capas, 1M de contexto nativo y capacidad vision. La publica el usuario `superbolt-labs`, que actua como cuantizador (`quantized_by`), no como autor del modelo base.

El repo ofrece nueve ramas verificadas entre 2,00 bpw y 6,00 bpw, con un rango de VRAM activa en GPU de 8,63 a 24,41 GiB, manteniendo la tabla PLE de n-gramas de 20B en 8 bits en RAM de host o SSD con 0,0 GiB de sobrecoste en GPU. La rama principal (`main`) es `4.17bpw_sc_opt_mae`, con 16,86 GiB de VRAM activa y 0,0500 de KLD en dominio respecto a la referencia BF16.

La relevancia practica esta en que permite ejecutar un modelo MoE de 35B con vision y contexto nativo de 1M en GPUs de consumo de 24 GB o incluso menos, con degradacion medida mediante doble verificacion KLD (en dominio y WikiText-2) frente al modelo sin cuantizar, en lugar de depender de estimaciones teoricas de error.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida GDN (gated delta network) + atencion dispersa, 40 capas, con vision y tabla PLE de n-gramas de 20B |
| Parametros totales | 35B (modelo base); metadatos del Hub: 10.097.079.936 parametros en pesos |
| Parametros activos | 3B |
| Longitud de contexto | 1M tokens (nativo del modelo base) |
| Tipos de cuantizacion | EXL3 / EXL3-SC a 2,00-6,00 bpw (ramas: 6.00, 5.00, main 4.17, 4.00, 3.65, 3.50, 3.00, 2.50 bpw); tabla PLE en 8 bits en host |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3, libreria exllamav3) |
| Tamano del repo | 194,3 GB |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base `Qwen4-35B-A3B` combina capas GDN (gated delta network, familia de modelos de estado recurrente) con atencion dispersa dentro de un diseno MoE de 40 capas, 35B parametros totales y 3B activos por token. Ademas incorpora un modulo de vision (el pipeline declarado es `image-text-to-text`) y una tabla PLE de n-gramas de 20B que el cuantizador mantiene fuera de la GPU en 8 bits (modo `ng8`).

Esta ficha corresponde a una cuantizacion, no a un entrenamiento nuevo: no hay informacion disponible sobre tokens de entrenamiento, composicion del dataset ni si se uso RLHF o DPO. La innovacion tecnica del repo es el proceso de cuantizacion EXL3 con calibracion automatica (`self-calibrated`), ajuste dinamico `superbolt-dynamic` y verificacion KLD doble frente a la referencia BF16 (63,67 GiB de VRAM activa). La rama `main` emplea optimizacion MAE (`sc_opt_mae`) con pesos de 4,17 bpw y cabezal de 5,0 bpw.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Razonamiento y matematicas (capacidades inherentes al modelo base; sin benchmarks publicados en esta informacion).
- Generacion y comprension de codigo.
- Vision: el pipeline es `image-text-to-text`; el repo incluye pesos de vision (la tabla de ramas menciona capas de vision protegidas en cuantizaciones hermanas y BF16 en la rama MXFP8).
- Contexto largo: hasta 1M tokens nativos del modelo base.
- Capacidades multilingues: no disponible.
- Tool calling y uso en agentes: no disponible de forma explicita en la informacion proporcionada.
- Modo thinking: no disponible.

## Casos de uso

- Atencion al cliente multi-turno: la ventana nativa de 1M tokens permite mantener historicos conversacionales extensos sin resumir; con la rama de 3,00 bpw (12,61 GiB de VRAM activa) cabe en una RTX 4090 junto con hasta 9,9G de KV cache en Q8, suficiente para unas 953K posiciones de contexto.
- Analisis de documentos extensos con imagen y texto: el pipeline `image-text-to-text` permite procesar informes, facturas o articulos con tablas y figuras en un unico pase.
- Asistentes de codigo en local: los 3B parametros activos reducen el coste de inferencia por token, lo que hace viable servir completions en una GPU de consumo con la rama `main` (16,86 GiB de VRAM activa).
- Descripcion y extraccion de informacion de imagenes en pipelines internos: la rama de 4,00 bpw (16,58 GiB) deja 5,9G / 13,9G de KV cache en GPUs de 24G / 32G, adecuada para lotes moderados de imagenes.
- Despliegue con ExLlamaV3 y TabbyAPI: el repo incluye scripts de arranque (`exllamav3-tabbyapi.sh`) en `superbolt-labs/recipes` para servir el modelo como endpoint compatible con API de chat.
- Evaluacion de impacto de cuantizacion: las nueve ramas con KLD y PPL medidos permiten a un equipo elegir la relacion calidad/memoria concreta (por ejemplo, 4,00 bpw con KLD 0,0436 frente a 2,50 bpw con KLD 0,1694) segun presupuesto de VRAM.
- Investigacion en contexto largo: la rama de 4,17 bpw deja 13,6G de KV cache en 32G, hasta 1,35M posiciones en Q8, util para experimentos de razonamiento sobre corpus extensos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card si publica metricas de fidelidad de cuantizacion frente a BF16 (KLD y PPL, medidas con `exllamav3/eval/qbench.py`; ruido de base en dominio 0,0132 KLD y WikiText-2 0,0315 KLD; PPL de referencia 1,493 en dominio y 7,009 en WikiText-2):

| Rama | Weight BPW | VRAM activa | KLD en dominio | Top-1% match | PPL en dominio | KLD WikiText-2 | PPL WikiText-2 | Tier |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| `6.00bpw` | 6,00 | 24,41 GiB | 0,0185 | 95,96% | 1,481 | 0,0375 | 7,027 | PLATINUM |
| `5.00bpw` | 5,00 | 20,50 GiB | 0,0261 | 95,00% | 1,507 | 0,0478 | 7,005 | PLATINUM |
| `main` (4.17bpw_sc_opt_mae) | 4,17 | 16,86 GiB | 0,0500 | 93,36% | 1,547 | no disponible | no disponible | PLATINUM |
| `4.00bpw` | 4,00 | 16,58 GiB | 0,0436 | 93,52% | 1,533 | 0,0692 | 7,046 | PLATINUM |
| `3.65bpw` | 3,65 | ~14,81 GiB | no disponible | no disponible | no disponible | no disponible | no disponible | GOLD |
| `3.50bpw` | 3,50 | 14,48 GiB | 0,0685 | 92,05% | 1,572 | 0,0976 | 7,033 | GOLD |
| `3.00bpw` | 3,00 | 12,61 GiB | 0,1025 | 89,84% | 1,631 | 0,1361 | 7,080 | GOLD |
| `2.50bpw` | 2,50 | 10,51 GiB | 0,1694 | 86,72% | 1,748 | 0,2127 | 7,033 | GOLD |

## Requisitos de hardware

- VRAM activa en GPU: de 8,63 GiB (rama de 2,00 bpw) a 24,41 GiB (rama de 6,00 bpw); la rama `main` requiere 16,86 GiB.
- La tabla PLE de n-gramas (`ng8`, 20B) se mantiene en RAM de host o SSD, con 0,0 GiB de VRAM adicional.
- Tamanos en disco: de unos 33 GiB (2,50 bpw) a unos 47 GiB (6,00 bpw), incluyendo el PLE en `ng8`.
- GPUs recomendadas: la rama de 6,00 bpw cabe en A100 40GB o H100; las ramas de 4,00-4,17 bpw caben en GPUs de 24 GB como RTX 4090 o RTX 3090; las ramas de 2,00-3,50 bpw caben en GPUs de consumo de 12-16 GB (RTX 4080, RTX 4070 Ti, RTX 5070/5080 segun VRAM disponible).
- KV cache disponible (Q8) por rama y GPU: por ejemplo, 4,17 bpw deja 5,6G (543K posiciones) en 24G y 13,6G (1,35M) en 32G; 3,00 bpw deja 9,9G (953K) en 24G y 17,9G (1,77M) en 32G.
- Opciones de despliegue: ExLlamaV3 y TabbyAPI (libreria declarada `exllamav3`); el repo incluye el script `exllamav3-tabbyapi.sh`. Existen formatos hermanos del mismo autor: GGUF para llama.cpp/Ollama/LM Studio, NVFP4 para vLLM/TensorRT-LLM en Blackwell y MXFP8 para vLLM/SGLang.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| `superbolt-labs/Qwen4-35B-A3B-EXL3` | 35B totales / 3B activos | 1M | EXL3 2,00-6,00 bpw | Apache 2.0 | Rama `main` 4,17 bpw, 16,86 GiB; KLD verificado |
| `Qwen/Qwen4-35B-A3B` (BF16) | 35B / 3B | 1M | BF16 | Apache 2.0 | Referencia: 63,67 GiB VRAM activa |
| `superbolt-labs/Qwen4-35B-A3B-GGUF` | 35B / 3B | 1M | GGUF Q2_K_XL-Q8_0 | Apache 2.0 | 24,0-55,9 GiB, llama.cpp/Ollama |
| `superbolt-labs/Qwen4-35B-A3B-NVFP4` | 35B / 3B | 1M | NVFP4 (4 perfiles) | Apache 2.0 | 25-28 GiB, vLLM/TensorRT-LLM Blackwell |

No hay datos de benchmarks estandar para comparar frente a otros modelos de la misma categoria.

## Limitaciones y advertencias

- Es una cuantizacion: la calidad depende de la rama elegida; la rama de 2,50 bpw eleva el KLD en dominio a 0,1694 (frente a 0,0185 en 6,00 bpw) y reduce el Top-1% match al 86,72%, con riesgo claro de degradacion en tareas sensibles.
- La rama `main` (4,17 bpw) no tiene KLD de WikiText-2 publicado; la rama `3.65bpw` no tiene ninguna metrica KLD publicada. Para entornos donde el error fuera de dominio importe, conviene usar 4,00 o 5,00 bpw.
- Riesgo de alucinacion inherente al modelo base, agravado por cuantizaciones por debajo de 4 bpw.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingue sin probarla.
- Licencia Apache 2.0, permisiva para uso comercial, pero debe respetarse tambien la licencia y condiciones del modelo base `Qwen/Qwen4-35B-A3B`.
- El repo es grande (194,3 GB) porque contiene las nueve ramas; al descargar hay que seleccionar `--revision` para obtener solo una.
- La ejecucion requiere ExLlamaV3 con soporte del formato EXL3 y del modo `ng8` de PLE; otros motores no cargan estos pesos.
- No se han publicado resultados de benchmarks estandar ni datos de latencia/throughput, por lo que las decisiones de despliegue deben validarse en el entorno objetivo.
- Sesgos conocidos: no disponible en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/superbolt-labs/Qwen4-35B-A3B-EXL3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Coleccion SuperBolt Labs Qwen4-35B-A3B: https://huggingface.co/collections/superbolt-labs/qwen4-35b-a3b-6b227bb4564af6bdbb6ea5bd
- GGUF hermano: https://huggingface.co/superbolt-labs/Qwen4-35B-A3B-GGUF
- NVFP4 hermano: https://huggingface.co/superbolt-labs/Qwen4-35B-A3B-NVFP4
- MXFP8 hermano: https://huggingface.co/superbolt-labs/Qwen4-35B-A3B-MXFP8
- Recetas de despliegue: https://github.com/superbolt-labs/recipes/tree/main/models/qwen/qwen4-35b-a3b
- Script TabbyAPI: https://github.com/superbolt-labs/recipes/blob/main/models/qwen/qwen4-35b-a3b/exllamav3-tabbyapi.sh
