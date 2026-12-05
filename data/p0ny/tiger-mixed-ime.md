# p0ny/tiger-mixed-ime

## Resumen

Tiger Mixed IME es un conjunto de artefactos binarios precompilados para el motor de entrada (IME) de frase completa `tiger-mixed-ime`, escrito en Rust seguro (`#![forbid(unsafe_code)]`) y orientado a la introduccion mixta de codigos Tiger 2/3/4 y texto en ingles sin cambio de modo. El autor es `p0ny` y el repositorio de Hugging Face agrupa los binarios de la etapa 1 (modelos de 5-gramas) y de la etapa 2 (rerankers neuronales cuantizados) que el motor carga en tiempo de ejecucion.

No se trata de un modelo de lenguaje generativo de proposito general, sino de un componente de inferencia especializado en prediccion de la siguiente unidad de entrada para teclados. La etapa 2 incluye pequenos transformadores tipo decoder destilados de la familia Qwen3, con variantes de 8 y 12 capas (aproximadamente 44 y 112 millones de parametros) y variantes caracter-a-caracter de 4 y 6 capas (entre 4 y 8 MB en disco). La etapa 1 son modelos de 5-gramas comprimidos en formato trie o hash ordenado.

Su relevancia actual reside en la eficiencia: consigue precisiones de acierto superiores al 99 % en Chime `std` y cercanas al 92 % en Chime `2code` con un binario de 66,6 MB y latencias `p50` de 0,58 a 1,43 ms en CPU, lo que permite desplegar reranking neuronal en un IME sin GPU y con un consumo de memoria muy contenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Etapa 1: 5-gramas (trie de contexto inverso `TGRLM04` o hash ordenado `TCSKNM03`). Etapa 2: transformer decoder pequeno (`TGRNN02` v2 `e8_l4` y `TGRNN01` v1 `int8`) con `QK-Norm`, embeddings `int8` atados y cabeza `SNLM` de coste `O(d_model)` |
| Parametros totales | `tiger-qwen-bpe-8l`: ~44 M; `tiger-qwen-bpe-12l`: ~112 M; `tiger-micro-6l`: no disponible (binario de 7,94 MB); `tiger-micro-4l`: no disponible (binario de 3,83 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo opera sobre historial de frase; el 5-grama usa contexto de 4+5-gramas) |
| Tipos de cuantizacion | `int8` por fila simetrica (variantes `TGRNN01`); `int4` afin por bloques de grupo 64 combinado con embeddings `int8` (variantes `TGRNN02`); 5-gramas con cuantizacion log-prob de 8 bits (`qbytes=1`) |
| Idiomas soportados | chino (`zh`) e ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | binarios propietarios `.tgrnn` (`TGRNN02` v2, `TGRNN01` v1) y `.bin` (`TGRLM04`, `TCSKNM03` v2); no son safetensors ni GGUF |

## Arquitectura y entrenamiento

La etapa 1 modela la probabilidad de la siguiente unidad mediante 5-gramas almacenados en un trie de contexto inverso (`TGRLM04`, 16.500 palabras de vocabulario, 2,25 M de 4+5-gramas) o en una tabla hash ordenada con sondeo (`TCSKNM03` v2). La etapa 2 es un transformer decoder de dimension reducida: la variante de 8 capas usa `d=512`, 8 cabezas y 4 cabezas KV (`head_dim=64`), `d_ff=1536` y vocabulario de 24.576 tokens BPE byte-level de Qwen3; la de 12 capas usa `d=768`, 12 cabezas y 4 KV, `d_ff=2304` y vocabulario de 32.768. Las variantes micro son modelos caracter-a-caracter de 6 y 4 capas con vocabulario de 10.048.

El entrenamiento combina destilacion por KL online desde `Qwen3-8B-Base` (6.000 pasos, 2 M de filas descontaminadas) y QAT con STE sobre un lattice `Top-16` de `Qwen3-14B-Base` para las variantes `e8_l4`; la variante de 12 capas se inicializa por SVD desde `Qwen3-1.7B-Base`. Los corpus de entrenamiento (Fineweb-Edu-Chinese-V2.1, BelleGroup filtrado, SkyPile-150B, hufu_50k_decontam) se descontaminaron con listas de bloqueo de 5-gramas contra todos los conjuntos de evaluacion, y los parametros de fusion se calibraron exclusivamente sobre `chime_dev.tsv`.

## Capacidades

- Prediccion de la siguiente unidad de entrada para IME de frase completa en chino e ingles mezclados.
- Reranking neuronal de candidatos generados por el modelo de 5-gramas.
- Entrada mixta de codigos Tiger 2/3/4 y texto en ingles sin cambio explicito de modo.
- Modo compacto con modelos caracter-a-caracter para entornos con poca memoria.
- Inferencia en CPU pura, sin dependencia de GPU ni de frameworks de deep learning en tiempo de ejecucion.
- Carga automatica de artefactos desde un directorio `data/` mediante `Engine::load_from_dir`.
- No soporta generacion de texto libre, tool calling, agentes, vision ni audio.

## Casos de uso

- Teclado de escritorio en Rust: integrar `tiger-mixed-ime` como motor de entrada con los binarios por defecto (`TGRLM04` + `Tiger-Qwen-BPE-8L`, 66,6 MB) para obtener un acierto del 99,11 % en Chime `std` con latencia `p50` inferior a 1,5 ms.
- Entrada de codigos Tiger en produccion: el modelo mixto permite escribir codigos de 2, 3 y 4 caracteres intercalados con palabras en ingles sin cambiar de modo, con un 92,48 % de acierto en Chime `2code`.
- Despliegue en equipos de bajos recursos: la variante `Tiger-Micro-6L` (45,7 MB en total) mantiene un 98,81 % en Chime `std` y un 90,79 % en `2code`, adecuada para portatiles sin GPU.
- Entornos embebidos o de memoria restringida: `tiger-micro-4l.tgrnn` (3,83 MB) y `tiger-micro-6l.tgrnn` (7,94 MB) permiten reranking neuronal en dispositivos con menos de 10 MB de presupuesto.
- Investigacion en IMEs neuronales: los scripts de destilacion y QAT publicados en `tools/` permiten reproducir el pipeline y sustituir el corpus por uno propio.
- Evaluacion de tecnicas de cuantizacion: la combinacion de `int4` por grupos de 64 con embeddings `int8` y cabeza `SNLM` sirve como referencia para comprimir transformers pequenos sin perdida apreciable de acierto.

## Benchmarks y rendimiento

Resultados en holdout ciego con `AppProfile::General` y `NOLEARN`:

| Regimen | Chime `std` (N=1010) | Chime `2code` (N=1010) | Wanxiang (N=399) | Hufu 100 (N=99) | ZH/EN integrado (N=91) | CPU `key_p50` (std / 2code) |
|---|---:|---:|---:|---:|---:|---:|
| 3-grama integrado (11 MB) | 96,53 % (99,60 % Hit@5) | 71,29 % (88,91 % Hit@5) | 95,99 % | 91,92 % | 93,41 % | 0,32–0,42 ms / 1,41 ms |
| `TGRLM04` + `Tiger-Qwen-BPE-8L` (66,6 MB, por defecto) | 99,11 % (100 % Hit@5) | 92,48 % (97,92 % Hit@5) | 98,25 % | 95,96 % | 97,80 % | 0,58–1,43 ms / 2,99 ms |
| 3-grama + `Tiger-Qwen-BPE-8L` (39,8 MB) | 98,51 % | 84,16 % | 98,75 % | 96,97 % | 97,80 % | 0,48–1,34 ms / 2,95 ms |
| 3-grama + `Tiger-Qwen-BPE-12L` (88,4 MB) | 98,81 % | 84,95 % | 99,00 % | 97,98 % | 97,80 % | 0,57–0,88 ms / 5,76 ms |
| `TGRLM04` + `Tiger-Micro-6L` (45,7 MB, compacto) | 98,81 % (100 % Hit@5) | 90,79 % (97,82 % Hit@5) | 98,25 % | 95,96 % | 97,80 % | 0,55–0,74 ms / 3,08 ms |

## Requisitos de hardware

- VRAM: no requiere GPU; la inferencia es en CPU.
- Memoria RAM: entre 4 y 90 MB para los binarios de etapa 2, mas entre 28 y 40 MB para los de etapa 1; el conjunto por defecto ocupa 66,6 MB en disco.
- GPU recomendadas: no aplica; el motor no usa aceleracion grafica.
- Cabe en cualquier CPU de consumo; las latencias `p50` medidas van de 0,32 a 1,43 ms por pulsacion en los regimenes evaluados.
- Despliegue: motor `tiger-mixed-ime` en Rust; carga mediante `Engine::load_from_dir` o la variable `TIGER_FIVEGRAM_BIN`; descarga con `huggingface_hub`.
- Throughput: no se han publicado cifras de pulsaciones por segundo mas alla de las latencias `p50` indicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tiger Mixed IME (este) | ~44 M / ~112 M (etapa 2) | no disponible | Chime `std` 99,11 %; `2code` 92,48 % | Apache-2.0 | Hugging Face y GitHub |
| Qwen3-0.6B-Base | 0,6 B | no disponible en la informacion | no disponible | Apache-2.0 | Hugging Face |
| Qwen3-1.7B-Base | 1,7 B | no disponible en la informacion | no disponible | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks de los modelos Qwen3 de referencia en la informacion proporcionada, por lo que la comparacion cuantitativa de rendimiento no es posible. La comparacion relevante es de proposito: Tiger Mixed IME esta especializado en prediccion de entrada y no compite en generacion de texto general.

## Limitaciones y advertencias

- Solo cubre chino e ingles; no hay soporte de otros idiomas.
- No es un modelo generativo: no debe usarse para chat, codigo, matematicas ni tareas de razonamiento abierto.
- Los formatos `.tgrnn` y `.bin` son propietarios y solo los lee el motor `tiger-mixed-ime`; no son compatibles con vLLM, llama.cpp, Ollama ni TGI.
- Las metricas de acierto dependen del perfil de aplicacion (`AppProfile::General`) y de la configuracion de fusion calibrada sobre `chime_dev.tsv`; otros dominios pueden degradar el rendimiento.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion externa de la comunidad.
- Riesgo de sesgo y alucinacion: no evaluado en la informacion disponible; al ser un reranker de candidatos, el riesgo se limita a la seleccion de la unidad siguiente.
- La licencia Apache-2.0 permite uso comercial, pero los modelos derivan de Qwen3-0.6B/1.7B/8B/14B-Base, tambien Apache-2.0; conviene conservar los avisos de atribucion.
- El tamano del repositorio (0,2 GB) incluye todos los artefactos; verificar los SHA-256 publicados antes de desplegar en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/p0ny/tiger-mixed-ime
- Repositorio del motor: https://github.com/RainbowDashy/tiger-mixed-ime
- Lector neuronal: https://github.com/RainbowDashy/tiger-mixed-ime/blob/main/crates/tiger-core/src/neural.rs
- Lector de 5-gramas: https://github.com/RainbowDashy/tiger-mixed-ime/blob/main/crates/tiger-core/src/fivegram.rs
- Script de destilacion 8L: https://github.com/RainbowDashy/tiger-mixed-ime/blob/main/tools/colab_train_tgrnn02_qwen_bpe.py
- Script de destilacion 12L: https://github.com/RainbowDashy/tiger-mixed-ime/blob/main/tools/colab_train_tgrnn02_12l.py
- Metodologia: https://github.com/RainbowDashy/tiger-mixed-ime/blob/main/docs/METHODOLOGY.md
- Entrenamiento: https://github.com/RainbowDashy/tiger-mixed-ime/blob/main/docs/TRAINING.md
- Qwen3-0.6B-Base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Qwen3-1.7B-Base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Qwen3-8B-Base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Qwen3-14B-Base: https://huggingface.co/Qwen/Qwen3-14B-Base
