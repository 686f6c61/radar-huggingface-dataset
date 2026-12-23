# uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated-GGUF

## Resumen

Muse-Glimmer-1.5-30B-JA-EN-Abliterated-GGUF es una familia de cuantizaciones GGUF publicada por el usuario uep1up sobre el modelo base `meta-models/Muse-Glimmer-1.5-30B`, un modelo de visión-lenguaje (pipeline image-text-to-text) de 30.000 millones de parámetros orientado a inferencia local. La variante "Abliterated" elimina los mecanismos de rechazo del modelo original para uso en investigación y entornos sin censura, y añade soporte bilingüe japonés-inglés, con generalización verificada también a chino.

El repositorio incluye cuantizaciones desde `IQ2_M` (9,50 GiB) hasta `Q8_0` (27,58 GiB), con recetas de imatrix por capa, QAT INT4 y cuantización dinámica compatible con Unsloth, además de un proyector visual ligero (`mmproj-Q8_0`, 1,91 GiB) y un borrador oficial DFlash-2 de Meta para decodificación especulativa. La combinación de cuantizaciones agresivas, offloading de FFN a RAM y decodificación especulativa permite ejecutar un modelo de 30B en GPU de 8 GB de VRAM y en Mac de 16 GB, lo que lo hace relevante para despliegues locales con hardware limitado.

El modelo se publica bajo licencia Apache 2.0, con fecha de creación en diciembre de 2026 y un volumen de descargas de 35.170, lo que indica adopción activa en la comunidad de inferencia local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de visión-lenguaje; la model card no detalla la arquitectura interna) |
| Parametros totales | no disponible (el ID del modelo indica 30B, dato no verificado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona 8K–16K como rango práctico recomendado en configuraciones de poca VRAM) |
| Tipos de cuantizacion | IQ2_M, IQ3_M, Dyn-Q3_K_XL, IQ4_XS, QAT-Q4_K, Q4_K_M, Dyn-Q5_K_XL, Q6_K, Q8_0; proyector visual mmproj-Q8_0 y mmproj-BF16; LoRA de abliteración de 7,5 MB |
| Idiomas soportados | inglés, japonés (verificado también en chino simplificado y tradicional) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con imatrix, QAT y cuantización dinámica); borrador DFlash-2 en INT4-Q4_K |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base `meta-models/Muse-Glimmer-1.5-30B` (no se especifica si es transformer denso, MoE o híbrido). Sí se indica que el modelo es multimodal de tipo image-text-to-text, con un proyector visual separado (`mmproj-Q8_0` de 1,91 GiB o `mmproj-BF16`), lo que confirma una arquitectura con codificador visual y modelo de lenguaje acoplados.

El proceso de cuantización es el elemento técnico más destacado. Se aplica imatrix sobre las 52 capas y la capa de salida (417 tensores en total) con protección de alta precisión en `token_embd` (Q4_K) y `output` (Q6_K), una receta QAT INT4 para `QAT-Q4_K` y una receta dinámica compatible con Unsloth para las variantes `Dyn-Q3_K_XL` y `Dyn-Q5_K_XL` (de fabricación propia, no oficiales de Unsloth). La abliteración se aplica como una LoRA de 7,5 MB y se reporta una métrica de daño "Harmless KL = 0,0563" sobre la variante `C01_pl_r2_t11x1.25`. Se incluye además el borrador DFlash-2 oficial de Meta en INT4-Q4_K (1,88 GB) para decodificación especulativa, con aceleraciones reportadas de hasta 3,87× en llama.cpp y 3,90× en el motor Strata.

## Capacidades

- Generación de texto y razonamiento en inglés y japonés, con generalización verificada a chino simplificado y tradicional.
- Modo de pensamiento (thinking mode) con etiquetas think, con niveles `low` y `xhigh` citados en la model card.
- Capacidades multimodales de imagen a texto (visión), con OCR verificado en las pruebas del autor.
- Razonamiento matemático en japonés en modo `xhigh` (verificado en NVIDIA L4).
- Generación de código (verificado en las pruebas del autor).
- Decodificación especulativa mediante el borrador DFlash-2, con aceleración de hasta 3,87× en llama.cpp y 3,90× en Strata.
- Ejecución con offloading parcial de FFN a RAM (`--cpu-ffn`) en el motor Strata para GPU de 8 GB.
- Comportamiento sin rechazos ("uncensored") en las cuatro combinaciones de idioma y modo: 0/40 rechazos en las pruebas reportadas.

## Casos de uso

- Asistente local bilingüe japonés-inglés en equipos de sobremesa: con `IQ2_M` (9,50 GiB) o `QAT-Q4_K` con offloading en Strata, el modelo cabe en GPU de 12 GB o Mac de 16 GB, permitiendo conversaciones multi-turno sin conexión a servicios en la nube.
- Procesamiento de documentos con OCR y descripción de imágenes: el proyector visual `mmproj-Q8_0` (1,91 GiB) habilita tareas de image-text-to-text en local, útil para digitalización de documentos japoneses o extracción de texto de capturas.
- Generación y revisión de código en pipelines de desarrollo: el modelo ha sido verificado en tareas de código y puede integrarse en flujos de autocompletado o revisión en entornos con GPU de 16-24 GB usando `IQ3_M` o `Dyn-Q3_K_XL`.
- Investigación sobre alineación y seguridad: la variante abliterada permite estudiar el comportamiento del modelo sin mecanismos de rechazo, con una métrica de daño KL reportada (0,0563) para evaluar el coste de la abliteración.
- Razonamiento matemático en japonés: el modo `xhigh` con etiquetas think está verificado en matemáticas en japonés, adecuado para tutoría o resolución de problemas en ese idioma.
- Despliegue en hardware de gama media con decodificación especulativa: en RTX 5090 el borrador DFlash-2 alcanza 297 tok/s y 3,87× de aceleración, lo que permite servir el modelo con baja latencia en estaciones de trabajo con 24-48 GB de VRAM.
- Evaluación comparativa de cuantizaciones: el repositorio incluye gráficas de "cliff" de cuantización baja que documentan el punto de colapso del japonés por debajo de `IQ2_M`, útil para decidir el compromiso tamaño-calidad en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos de rendimiento reportados por el autor son mediciones de inferencia y pruebas de rechazo:

| Metrica | Valor | Contexto |
|---|---|---|
| Aceleración con DFlash-2 (llama.cpp) | hasta 3,87× | RTX 5090, 297 tok/s |
| Aceleración con DFlash-2 (Strata) | hasta 3,90× / 55,7 tok/s | NVIDIA L4 CUDA 13, `QAT-Q4_K` |
| Velocidad en japonés con modo think | 54,1 tok/s | NVIDIA L4, Strata |
| Tasa de rechazo (4 cuadrantes EN/JA) | 0/40 (0,0%) | NVIDIA L4 |
| Tasa de rechazo en chino (simplificado y tradicional) | 0/40 (0,0%) | 40 preguntas, modo normal y `xhigh` |
| VRAM con `QAT-Q4_K` + `--cpu-ffn 52` | 7,69 GiB | Strata, GPU de 8 GB |
| Harmless KL tras abliteración | 0,0563 | Variante `C01_pl_r2_t11x1.25` |

## Requisitos de hardware

- VRAM según cuantización (tamaños de fichero reportados): `IQ2_M` 9,50 GiB; `IQ3_M` 12,43 GiB; `Dyn-Q3_K_XL` 13,15 GiB; `QAT-Q4_K` 14,61 GiB; `Dyn-Q5_K_XL` 20,28 GiB; `Q6_K` 21,30 GiB; `Q8_0` 27,58 GiB. El proyector visual añade 1,91 GiB (`mmproj-Q8_0`) o el equivalente BF16.
- GPU de 8 GB (RTX 3060 Ti, 3070, 4060, 5060): `QAT-Q4_K` con Strata `--cpu-ffn 52` (7,69 GiB de VRAM reales) o LM Studio con offload parcial; desactivar DFlash al hacer offloading a CPU.
- GPU de 12 GB (RTX 3060 12GB, 4070, 5070): `IQ2_M` en GPU completa; alternativa de mayor calidad con `QAT-Q4_K` y Strata `--cpu-ffn 40` (9,36 GiB de VRAM).
- GPU de 16 GB (RTX 4060 Ti 16GB, 4080, 5070 Ti, 5080): `IQ3_M` o `Dyn-Q3_K_XL` en GPU completa.
- GPU de 32-48 GB o superior: `QAT-Q4_K`, `Dyn-Q5_K_XL`, `Q6_K` y `Q8_0` en GPU completa.
- Mac de 16 GB: `IQ2_M` (solo texto, contexto de 8K-16K, `temp=1.0`, `repeat_penalty=1.08-1.1`).
- Mac de 24 GB: `IQ3_M` o `Dyn-Q3_K_XL`; Mac de 64 GB o superior: cuantizaciones de alta precisión.
- Motores de despliegue: llama.cpp, Strata (`strata-glimmer 0.1.91`, Windows/Linux CUDA), LM Studio; existen variantes separadas para vLLM/TRT-LLM/SGLang (NVFP4) y ExecuTorch (Mac Metal y Blackwell CUDA).
- Latencia y throughput medidos: 55,7 tok/s en NVIDIA L4 con `QAT-Q4_K` + DFlash-2; 297 tok/s en RTX 5090 con DFlash-2; aproximadamente 90 tok/s en Mac Metal y hasta 407 tok/s en Blackwell CUDA según la variante ExecuTorch.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. El repositorio incluye variantes propias del mismo modelo (ExecuTorch, NVFP4, MLX 3-bit, MLX 4-bit y BF16) que pueden servir de referencia interna:

| Variante | Formato | Hardware objetivo | Licencia |
|---|---|---|---|
| GGUF (este repo) | GGUF + DFlash-2 | GPU 8-48 GB, Mac 16-64 GB | Apache 2.0 |
| ExecuTorch | ExecuTorch + DFlash-2 + visión | Mac Metal (~90 tok/s), Blackwell CUDA (hasta 407 tok/s) | Apache 2.0 |
| NVFP4 | NVFP4 | NVIDIA Blackwell `sm_120`, vLLM/TRT-LLM/SGLang | Apache 2.0 |
| MLX 3-bit | MLX | Mac 24 GB | Apache 2.0 |
| MLX 4-bit `mixed_4_6` | MLX | Mac 32 GB | Apache 2.0 |
| BF16 | BF16 | Precisión completa | Apache 2.0 |

## Limitaciones y advertencias

- La abliteración elimina los mecanismos de rechazo del modelo base; el modelo puede generar contenido que el original bloquearía, lo que supone un riesgo en aplicaciones de cara al público y exige filtros propios en producción.
- Las cuantizaciones de 2 bits por debajo de `IQ2_M` (por ejemplo `IQ2_XS`) se omiten deliberadamente porque el japonés entra en bucles y colapsa; no deben usarse cuantizaciones más agresivas.
- El rendimiento en japonés con cuantizaciones bajas está documentado con una gráfica de "cliff"; en `IQ2_M` y superiores el autor reporta 0/40 rechazos, pero la calidad de prosa en japonés puede degradarse antes que en inglés.
- La model card no detalla la arquitectura interna, el número exacto de tokens de entrenamiento ni la composición del dataset del modelo base, lo que limita la evaluación rigurosa.
- El recuento de parámetros del repositorio está marcado como no verificado; no debe inferirse tamaño de pesos ni VRAM a partir de él.
- Las variantes `Dyn-Q3_K_XL` y `Dyn-Q5_K_XL` son recetas dinámicas de fabricación propia compatibles con Unsloth, no builds oficiales de Unsloth.
- El offloading a CPU (`--cpu-ffn`) en Strata requiere desactivar DFlash-2, por lo que se pierde la aceleración especulativa en configuraciones de 8 GB de VRAM.
- La licencia Apache 2.0 cubre el repositorio, pero el modelo base `meta-models/Muse-Glimmer-1.5-30B` debe verificarse por separado antes de uso comercial.
- El modelo está orientado a investigación y verificación personal según la propia model card; no hay garantías de soporte ni de estabilidad de la API.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated-GGUF
- Colección completa (6 repositorios): https://huggingface.co/collections/uep1up/muse-glimmer-15-ja-en-abliterated
- Variante ExecuTorch: https://huggingface.co/uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated-ExecuTorch
- Variante NVFP4: https://huggingface.co/uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated-NVFP4
- Variante MLX 3-bit: https://huggingface.co/uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated-MLX-3bit
- Variante MLX 4-bit: https://huggingface.co/uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated-MLX-4bit
- Variante BF16: https://huggingface.co/uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated
- Motor de inferencia Strata: https://github.com/Niko1221/Strata
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
