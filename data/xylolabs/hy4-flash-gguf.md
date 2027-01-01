# Xylolabs/Hy4-flash-GGUF

## Resumen

Hy4-flash-GGUF es la versión cuantizada en formato GGUF de Hy4-flash, un modelo multimodal de tipo image-text-to-text con arquitectura MoE desarrollado por Tencent. Esta variante, publicada por Xylolabs, empaqueta los pesos en distintos niveles de cuantización (desde IQ2_XXS hasta Q8_0) para su uso con llama.cpp, incluyendo proyectores multimodales (mmproj) y una matriz de importancia (imatrix) para mejorar la fidelidad de las cuantizaciones bajas.

El modelo base, tencent/Hy4-flash-FP8, cuenta con 218.938.353.741 parámetros totales según los metadatos del Hub y está orientado a conversación y procesamiento de imagen y texto. Su relevancia actual radica en que permite desplegar un modelo multimodal MoE de gran tamaño en GPUs de consumo, estaciones de trabajo con memoria unificada y servidores de gama alta, gracias a los rangos de cuantización que van de 83 GB a 229 GB y a las opciones de reparto de capas entre GPU y RAM del host.

El repo suma más de 110.000 descargas y se actualiza con regularidad (última actualización el 2026-12-31), con una changelog que documenta nuevos niveles de cuantización y correcciones de compatibilidad con versiones concretas de llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (image-text-to-text), pesos GGUF para llama.cpp |
| Parametros totales | 218.938.353.741 (218,9 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la guía de ejemplo usa `-c 8192`) |
| Tipos de cuantizacion | IQ2_XXS-E4, IQ2_M-E4, IQ3_XXS-E4, IQ3_M-E4, Q3_K_M-E4, IQ4_XS-E4, Q4_K_M-E4, Q4_K_M-E5, Q5_K_M-E4, Q5_K_M-E5, Q5_K_M, Q6_K, Q8_0, NVFP4 |
| Idiomas soportados | en, zh |
| Licencia | tencent-hy-license (Tencent Hy License, Version 1.0) |
| Formato de pesos | GGUF (llama.cpp); sidecars mmproj en BF16 y Q8_0, imatrix GGUF |

## Arquitectura y entrenamiento

Hy4-flash emplea una arquitectura MoE (Mixture of Experts) multimodal, según las etiquetas del repositorio y la model card. Los pesos GGUF se derivan del checkpoint FP8 `tencent/Hy4-flash-FP8` mediante cuantización, con una matriz de importancia (`Hy4-flash.imatrix.gguf`, 809,74 MB) que se utiliza para calibrar los niveles de cuantización reducidos. Los sidecars multimodales `mmproj-Hy4-flash-Q8_0.gguf` (784,52 MB) y `mmproj-Hy4-flash-BF16.gguf` (1,04 GB) permiten procesar imágenes junto al texto.

La model card menciona de forma indirecta una arquitectura denominada "Engram" en las notas de colocación de memoria (H100: Engram en RAM del host) y hace referencia a "per_layer_token_embd.weight", un tensor de embedding por capa que se recomienda mantener en CPU en la configuración rápida. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detalla en la información disponible si existe decodificación especulativa u otras optimizaciones de inferencia específicas.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `image-text-to-text`, tag `conversational`).
- Procesamiento multimodal de imagen y texto mediante los proyectores mmproj (Q8_0 y BF16).
- Razonamiento y generación de código compatibles con el formato de plantilla Jinja (`--jinja`).
- Soporte de cuantizaciones con matrix de importancia (imatrix) para preservar calidad en niveles bajos.
- Idiomas soportados: inglés y chino.
- Compatible con endpoints (tag `endpoints_compatible`) y con llama.cpp/llama-server.
- Configuración recomendada de un solo slot (`-np 1`) para maximizar rendimiento en un único usuario; la card reporta un aumento de 57 a 77 tokens/s con Hy4.1-flash (misma arquitectura).

## Casos de uso

- Despliegue de un modelo multimodal MoE de 218,9 B en un servidor con una H200 (141 GB) o B200 (180 GB): con `Q4_K_M-E4` (133,45 GB) o `Q5_K_M-E5` (156,93 GB) cabe en una sola GPU, lo que evita sharding y simplifica la operación.
- Asistente de imagen-texto en estación de trabajo con memoria unificada: en un Mac Studio de 128-256 GB se pueden ejecutar cuantizaciones Q3_K_M-E4 (114,22 GB), Q5_K_M-E5 (156,93 GB) o Q6_K (193,25 GB) usando memoria unificada, sin GPU dedicada.
- Atención al cliente automatizada en inglés o chino: la combinación de multimodalidad y modo conversacional permite gestionar consultas con imágenes adjuntas (capturas, fotos de producto) además de texto.
- Generación de código asistida en local: el modelo acepta `--jinja` para plantillas de chat, lo que facilita su integración en agentes de programación (la propia card incluye un prompt de arranque para agentes de código).
- Investigación en cuantización: la tabla de Mean KL frente a BF16 (de 0,1228 en Q6_K a 0,7312 en IQ2_XXS-E4) y el CSV `accuracy-by-size.csv` sirven para estudiar el compromiso precisión-tamaño en modelos MoE multimodales.
- Evaluación de capacidad multimodal en hardware modesto: con una GPU de 24 GB (IQ2_XXS-E4, 83,07 GB) o 32 GB (IQ2_M-E4, 91,90 GB) y 96 GB de RAM del host, se puede ejecutar el modelo con reparto parcial de capas (`-ngl 16` / `-ngl 20`).
- Servidor de inferencia multiusuario: aunque la configuración de referencia usa `-np 1`, se puede omitir ese parámetro para atender varias peticiones concurrentes, según indica la card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card publica únicamente métricas de fidelidad de cuantización: Mean KL frente a BF16 sobre WikiText-2 y texto reservado.

| Cuantización | Tamaño | Mean KL |
|---|---:|---:|
| Xylolabs Q8_0 | 228,9 GB | 0,1250 |
| Xylolabs Q6_K | 193,3 GB | 0,1228 |
| Xylolabs Q5_K_M | 176,7 GB | 0,1395 |
| Xylolabs NVFP4 | 158,9 GB | 0,2162 |
| Xylolabs Q5_K_M-E5 | 156,9 GB | 0,1428 |
| Xylolabs Q5_K_M-E4 | 149,0 GB | 0,1602 |
| Xylolabs Q4_K_M-E5 | 141,4 GB | 0,1825 |
| Xylolabs Q4_K_M-E4 | 133,5 GB | 0,1944 |
| Xylolabs IQ4_XS-E4 | 122,6 GB | 0,2034 |
| Xylolabs Q3_K_M-E4 | 114,2 GB | 0,2920 |
| Xylolabs IQ3_M-E4 | 108,1 GB | 0,3567 |
| Xylolabs IQ3_XXS-E4 | 100,5 GB | 0,4043 |
| Xylolabs IQ2_M-E4 | 91,9 GB | 0,5555 |
| Xylolabs IQ2_XXS-E4 | 83,1 GB | 0,7312 |

Rendimiento declarado: de 57 a 77 tokens/s con `-np 1` en Hy4.1-flash (misma arquitectura), según la model card. El resto de cifras de latencia y throughput no está disponible.

## Requisitos de hardware

- VRAM/RAM estimada: desde 83,07 GB (IQ2_XXS-E4) hasta 228,86 GB (Q8_0) para los pesos de texto a 8K de contexto. La memoria total necesaria incluye además los proyectores mmproj (784,52 MB en Q8_0; 1,04 GB en BF16) y el imatrix (809,74 MB).
- GPU recomendadas y colocación (según la tabla de la card):
  - GPU de 24 GB: `IQ2_XXS-E4` (83,07 GB), `-ngl 16`, 18,3 GB en GPU y 64,8 GB en RAM del host, 96 GB de RAM total.
  - GPU de 32 GB: `IQ2_M-E4` (91,90 GB), `-ngl 20`, 25,9 GB en GPU y 66,0 GB en RAM del host, 96 GB de host.
  - NVIDIA H100 (80 GB): `IQ3_XXS-E4` (100,53 GB), con "Engram" en RAM del host.
  - NVIDIA H200 (141 GB): `Q4_K_M-E4` (133,45 GB), en una sola GPU.
  - NVIDIA B200 (180 GB): `Q5_K_M-E5` (156,93 GB), en una sola GPU.
  - NVIDIA B300 (288 GB): `Q8_0` (228,86 GB), en una sola GPU.
  - RTX PRO 6000 (96 GB): `IQ4_XS-E4` (122,58 GB), `-ngl 99`, 86,5 GB en GPU y 36,0 GB en RAM, 64 GB de host.
  - Memoria unificada: 128 GB (DGX Spark / Mac Studio) con `Q3_K_M-E4`; 192 GB (Mac Studio) con `Q5_K_M-E5`; 256 GB (Mac Studio) con `Q6_K`.
- Cabe en GPU de consumo: sí, la card documenta configuraciones para GPUs de 24 GB y 32 GB, aunque con reparto parcial de capas en RAM del host y cuantizaciones IQ2.
- Opciones de despliegue: llama.cpp (`llama-server -hf Xylolabs/Hy4-flash-GGUF:...`), con flags `--override-tensor '^per_layer_token_embd\.weight$=CPU'`, `--load-mode mmap`, `--lazy-mode on`, `-ngl 99`, `--jinja`, `-c 8192`, `-np 1`, y `--no-mmproj` para las cuantizaciones que no necesitan proyector.
- Compatibilidad de versiones: llama.cpp actual no carga `Q5_K_M`, `Q6_K` ni `Q8_0`; la build b12755 sí lo hace, según la card.
- Latencia y throughput: 57-77 tokens/s en un único slot (`-np 1`) con Hy4.1-flash; sin datos adicionales para otras configuraciones.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/Hy4-flash-GGUF | 218,94 B (MoE) | no disponible | Tencent Hy License 1.0 | GGUF (llama.cpp), multimodal | Cuantizaciones de 83 a 229 GB, proyectores mmproj |
| tencent/Hy4-flash-FP8 | no disponible | no disponible | Tencent Hy License 1.0 | FP8 (checkpoint original) | Modelo base del que derivan los GGUF |
| tencent/Hy4.1-flash | no disponible | no disponible | no disponible | no disponible | Misma arquitectura según la card; usado para la medición de 57-77 tok/s |

No se dispone en la información proporcionada de comparativas con otros modelos de la misma categoría (mismo tamaño o tarea). No hay datos de benchmarks de tareas que permitan una comparación de calidad.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al tratarse de un modelo entrenado en inglés y chino, es esperable un sesgo hacia esos idiomas y culturas.
- Riesgo de alucinación: no se documenta en la card. Como en cualquier modelo generativo, debe supervisarse en aplicaciones de producción.
- Limitaciones de contexto e idioma: solo se declaran `en` y `zh`; la longitud de contexto máxima no se especifica y la configuración de referencia usa 8192 tokens (`-c 8192`).
- Restricciones de licencia: licencia Tencent Hy License, Version 1.0 (licencia "other", distinta de Apache/MIT). Es imprescindible revisar los términos antes de uso comercial y consultar el fichero NOTICE.
- Caveat de cuantización: en niveles IQ2 la desviación respecto a BF16 es alta (Mean KL 0,5555 y 0,7312), lo que puede degradar la calidad perceptible en tareas sensibles.
- Caveat de compatibilidad: las cuantizaciones `Q5_K_M`, `Q6_K` y `Q8_0` requieren una build de llama.cpp concreta (b12755); con versiones actuales no cargan.
- Caveat de reparto de capas: las configuraciones para GPUs de 24-32 GB exigen reparto GPU/RAM y un host con al menos 96 GB de RAM, además de `--override-tensor` para el embedding por capa.
- Proveedor de la variante: esta cuantización la publica Xylolabs, no Tencent; la calidad y el soporte dependen del mantenedor de la variante.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Hy4-flash-GGUF
- Modelo base (FP8): https://huggingface.co/tencent/Hy4-flash-FP8
- Guía de ejecución del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/hy4-flash-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ficheros de referencia en el repo: `LICENSE`, `NOTICE`, `BENCHMARKS.md`, `accuracy-by-size.csv`
- Sidecars en el repo: `mmproj-Hy4-flash-Q8_0.gguf`, `mmproj-Hy4-flash-BF16.gguf`, `Hy4-flash.imatrix.gguf`
