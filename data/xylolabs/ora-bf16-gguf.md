# Xylolabs/Ora-BF16-GGUF

## Resumen

Ora-BF16-GGUF es una versión cuantizada en formato GGUF de cuantizaciones calibradas con imatrix generadas por Xylolabs a partir del modelo Amazon-FAR/Ora-BF16 (revisión upstream `88b958391a`). Ora es un modelo visión-lenguaje-acción (VLA) de 9B (8.985.383.424 parámetros) que razona en texto y controla dos brazos robóticos a 30 Hz, desarrollado por Amazon FAR (Frontier AI & Robotics) y basado en Qwen3.5-9B. El paquete GGUF está pensado para ejecutarse en `llama.cpp`, junto con los proyectores multimodales `mmproj` (Q8_0 y BF16), el archivo imatrix y los ficheros del tokenizador de acciones.

El problema que resuelve esta distribución es llevar un VLA de robótica a infraestructura de inferencia estándar y consumo: permite servir el modelo con `llama.cpp`/`llama-server` en GPUs de 16 GB (por ejemplo Q8_0 con contexto de 32K) y ofrece un abanico de cuantizaciones desde Q8_0 (9,56 GB) hasta Q2_K (3,94 GB), lo que habilita la experimentación con políticas robóticas de dos brazos en hardware mucho más modesto que el BF16 de referencia.

Es relevante porque el modelo base procede de un laboratorio de robótica de Amazon con licencia Apache 2.0, realiza razonamiento nativo en lenguaje y control de bajo nivel a 30 Hz, y ahora está disponible en un formato ampliamente soportado con métricas de degradación por cuantización medidas (KL frente a BF16 y acuerdo Top-1). El repo incluye el tokenizador de acciones, necesario para la parte de control robótico.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo visión-lenguaje-acción (VLA) derivado de Qwen3.5-9B; transformer multimodal con procesador de cámara y tokenizador de acciones |
| Parametros totales | 8.985.383.424 |
| Parametros activos | No disponible (no MoE) |
| Longitud de contexto | 32768 tokens (el card indica que Q8_0 cabe en 16 GB con 32K de contexto; en quickstart se usa `-c 8192`) |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, IQ3_XXS, Q2_K |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (también existe versión NVFP4 en Xylolabs/Ora-BF16-NVFP4) |

## Arquitectura y entrenamiento

Ora es un modelo VLA de 9B basado en Qwen3.5-9B, exportado en BF16 sin cuantización por Amazon FAR. El modelo incorpora un procesador de cámara y tokenizadores separados para texto y acciones, lo que le permite razonar en palabras y emitir comandos de control de bajo nivel para dos brazos robóticos a 30 Hz. La cuantización GGUF realizada por Xylolabs se ha calibrado con una matriz de importancia (imatrix) y se distribuye junto con proyectores multimodales `mmproj-Ora-BF16-Q8_0.gguf` (624,2 MB) y `mmproj-Ora-BF16-BF16.gguf` (921,7 MB), además de los ficheros del tokenizador de acciones.

Los tensores fusionados requieren `llama.cpp` build b12343 o superior, y el quickstart usa `--jinja` para los templates de chat. La cuantización estándar Q4_K_M (5,703 GB) y Q8_0 (9,561 GB) han sido evaluadas en NVIDIA H200 con `llama-perplexity` y FlashAttention activado frente a BF16 en tres particiones: WikiText-2 (80×512), chat nativo (39×512) y held-out (40×512). No se dispone de información detallada sobre el dataset de entrenamiento, número de tokens o técnicas de RLHF/DPO; el autor indica que el paper, el código de entrenamiento y la infraestructura de RL están "coming soon".

## Capacidades

- Generación de texto y razonamiento en lenguaje dentro de la política VLA.
- Comprensión de imágenes mediante entrada `image-text-to-text` con procesador de cámara y proyectores `mmproj`.
- Control robótico de dos brazos a 30 Hz mediante tokenizador de acciones específico.
- Razonamiento multi-paso orientado a la selección de acciones.
- Conversación (tag `conversational`) con plantilla Jinja.
- Soporte de cuantizaciones GGUF ampliamente compatible con `llama.cpp`.
- Capacidades multilingües: no disponible (los idiomas no están declarados en los metadatos).
- Tool calling / function calling: no disponible (no declarado).
- Soporte para agentes: no declarado explícitamente, aunque el modelo realiza razonamiento de acciones.
- Thinking mode / visión / audio: solo visión declarada (vía pipeline image-text-to-text); no se documentan otras modalidades.

## Casos de uso

- **Control de brazos robóticos de doble brazo**: el modelo emite tokens de acción mediante el tokenizador incluido y funciona a 30 Hz, lo que permite usarlo como política de control en entornos de manipulación bimanual con una ventana de contexto de 32K si se requiere historial amplio.
- **Manipulación guiada por visión en laboratorio**: al aceptar entrada `image-text-to-text` con procesador de cámara, se puede desplegar en un robot equipado con cámara RGB para tareas de pick-and-place, acompañado del `mmproj-Ora-BF16-Q8_0.gguf` en `llama-server`.
- **Integración rápida con proyectos basados en `llama.cpp`**: las cuantizaciones Q4_K_M (5,7 GB) o Q5_K_M (6,5 GB) permiten incrustar la política en pipelines existentes de `llama.cpp` sin GPU de datacenter, usando el servidor HTTP compatible con endpoints.
- **Prototipado en GPU de consumo**: `Q8_0` cabe en 16 GB con 32K de contexto y versiones más pequeñas como Q4_K_M o IQ4_XS (5,28 GB) permiten experimentar en RTX 4090/4080 con pérdida de fidelidad medida (KL ~0,02 en Q4_K_M).
- **Investigación reproducible sobre cuantización de VLA**: el repo incluye imatrix, CSV de precisión por tamaño de fichero (`accuracy-by-size.csv`), MANIFEST y gráficos de KL/Top-1 frente a BF16, lo que facilita estudios comparativos del impacto de la cuantización en políticas robóticas.
- **Punto de referencia BF16 o comparación de formatos**: el modelo incluye accesos a la versión BF16 y a NVFP4 en paralelo, útil para validar la fidelidad de las ejecuciones en entornos sin aceleración de FP8/NVFP4.
- **Despliegue con agentes de código**: el prompt de "quickstart with agents" permite que un agente de código ejecute la carga del modelo con `llama-server -hf` en un entorno de desarrollo.
- **Simulación y validación de políticas antes de transferir a hardware**: gracias a que el modelo razona en texto, se pueden registrar sus explicaciones intermedias junto a las acciones emitidas para depurar comportamientos.

## Benchmarks y rendimiento

Precisión medida en NVIDIA H200 con `llama-perplexity`, FlashAttention activado y frente a BF16 en WikiText-2 (80×512), chat nativo (39×512) y held-out (40×512). Top-1 se refiere al acuerdo Top-1 frente a BF16.

| Cuantización | Tamaño | KL Wiki | KL Chat | KL Held-out | KL medio | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 | 9,561 GB | 0,001393 | 0,001343 | 0,001558 | 0,001431 | 98,29% |
| Q6_K | 7,385 GB | 0,003830 | 0,003223 | 0,003096 | 0,003383 | 97,13% |
| Q5_K_M | 6,519 GB | 0,006927 | 0,007142 | 0,006305 | 0,006791 | 95,86% |
| Q5_K_S | 6,329 GB | 0,008445 | 0,007839 | 0,007679 | 0,007988 | 95,71% |
| Q4_K_M | 5,703 GB | 0,021997 | 0,019911 | 0,019246 | 0,020385 | 93,01% |
| Q4_K_S | 5,380 GB | 0,025786 | 0,022235 | 0,022748 | 0,023590 | 92,48% |
| IQ4_XS | 5,281 GB | 0,031345 | 0,026449 | 0,026601 | 0,028132 | 92,12% |
| Q3_K_M | 4,701 GB | 0,094346 | 0,080480 | 0,086578 | 0,087135 | 86,47% |
| IQ3_XXS | 4,028 GB | 0,139325 | 0,125467 | 0,128414 | 0,131069 | 83,17% |
| Q2_K | 3,940 GB | 0,222854 | 0,203120 | 0,214002 | 0,213325 | 78,94% |

No se han publicado resultados de benchmarks de tareas tipo MMLU, HumanEval o GSM8K en la información disponible; los datos disponibles son las métricas de fidelidad frente a BF16 arriba mostradas.

## Requisitos de hardware

- **VRAM estimada**: Q8_0 = 9,561 GB de pesos (el card indica que cabe en 16 GB con 32K de contexto); Q4_K_M = 5,703 GB; Q2_K = 3,940 GB. Añadir ~624 MB (mmproj Q8_0) o ~922 MB (mmproj BF16) por el proyector multimodal.
- **GPU recomendadas**: GPU de 16 GB o superior para Q8_0 (RTX 4080/4090, A4000 16 GB, L4 24 GB); H200/A100 se usaron para medir la precisión de referencia.
- **Consumer GPU**: sí, idealmente RTX 4090 (24 GB) para Q8_0 con 32K; en 16 GB como RTX 4080 o RTX 4060 Ti 16 GB funciona Q8_0 con contexto 32K según el propio autor, y Q4_K_M/Q5_K_M sin problema.
- **Despliegue**: `llama.cpp` (`llama-server`, `llama-perplexity`) con build b12343 o superior; `--jinja` para los templates de chat; `-ngl 99` para volcar todas las capas a GPU; `-c 8192` en el quickstart. Endpoints compatibles.
- **Latencia y throughput**: no disponibles. El modelo base ejecuta acciones a 30 Hz, pero no se publican cifras de tokens/s en la información disponible.
- **Formatos alternativos**: NVFP4 para GPU que soporten ese formato (Xylolabs/Ora-BF16-NVFP4); BF16 de referencia en Amazon-FAR/Ora-BF16.

## Comparativa con modelos similares

Comparativa centrada en el modelo base y su cuantizada GGUF, ya que no hay otros modelos VLA de doble brazo con cuantización GGUF publicada en la información disponible.

| Modelo | Parámetros | Modalidad / tarea | Contexto | Fidelidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Amazon-FAR/Ora-BF16 | 8.985.383.424 | VLA visión-lenguaje-acción, 2 brazos a 30 Hz | 32K (según el card, Q8_0 cabe en 16 GB con 32K) | Referencia BF16 | Apache 2.0 | Hugging Face (Amazon-FAR) |
| Xylolabs/Ora-BF16-GGUF | 8.985.383.424 | VLA en GGUF para `llama.cpp` | 32K | KL medio 0,0014 en Q8_0 hasta 0,2133 en Q2_K frente a BF16 | Apache 2.0 | Hugging Face (Xylolabs) |
| Xylolabs/Ora-BF16-NVFP4 | 8.985.383.424 | VLA en NVFP4 | No disponible | No disponible | Apache 2.0 | Hugging Face (Xylolabs) |
| Qwen3.5-9B (base arquitectónica) | ~9B (no confirmado en la información) | LLM de texto y visión | No disponible | No aplica | No disponible | Hugging Face (Qwen) |

No se dispone de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- **Sesgos conocidos**: no hay información sobre sesgos; los metadatos no declaran idiomas, por lo que no se puede caracterizar el soporte multilingüe ni posibles sesgos lingüísticos.
- **Riesgo de alucinación**: no se han publicado evaluaciones de alucinación; en un modelo VLA cuyo núcleo lingüístico es un LLM de 9B, el riesgo existe en la fase de razonamiento textual y conviene validar las acciones en lazo cerrado.
- **Pérdida por cuantización**: en Q2_K la fidelidad cae a Top-1 78,94% y KL medio 0,2133 frente a BF16; se recomienda no descender de Q4_K_M para producción (KL medio 0,0204, Top-1 93,01%) y preferir Q8_0 o Q6_K si se necesita alta fidelidad.
- **Contexto**: el card indica que Q8_0 cabe en 16 GB con 32K; no se documenta si el contexto es 32K o mayor en el modelo base, ni si el proyector multimodal admite todo el contexto.
- **Requisitos de la build**: los tensores fusionados requieren `llama.cpp` build b12343 o superior; versiones antiguas no cargarán correctamente los pesos.
- **Tokenizador de acciones**: la cuantización GGUF no es funcionalmente completa para control robótico sin los ficheros del tokenizador de acciones y el `mmproj`, que deben descargarse aparte.
- **Restricciones de licencia**: Apache 2.0 tanto para el modelo base como para la cuantización; se requiere conservar LICENSE y NOTICE. Las modificaciones realizadas por Xylolabs se limitan a la cuantización GGUF.
- **Documentación pendiente**: el autor del modelo base indica que paper, código de entrenamiento e infraestructura de RL están "coming soon", por lo que no hay detalles públicos de dataset ni procedimiento de entrenamiento.
- **Necesidad de verificación en hardware**: las métricas KL/Top-1 se midieron en H200; el comportamiento de la cuantización en GPU de consumo puede variar por transporte de memoria y kernels.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ora-BF16-GGUF
- Modelo base: https://huggingface.co/Amazon-FAR/Ora-BF16
- Revisión upstream: https://huggingface.co/Amazon-FAR/Ora-BF16/tree/88b958391af7f29bcbbd166727d104d45391b713
- Repositorio del modelo base: https://github.com/amazon-far/Ora
- README de uso del modelo base: https://github.com/amazon-far/Ora#usage
- Colección de checkpoints: https://huggingface.co/collections/Amazon-FAR/ora-6b20afcb4bc1fc17457e350c
- Sitio del proyecto: https://ora-omni.github.io
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Amazon-FAR/Ora
- Versión NVFP4: https://huggingface.co/Xylolabs/Ora-BF16-NVFP4
- Guía de la cuantización: https://modelzoo.xylolabs.com/m/ora-bf16-gguf/
- `llama.cpp`: https://github.com/ggml-org/llama.cpp
- Documentación de benchmarks del repo: https://huggingface.co/Xylolabs/Ora-BF16-GGUF/blob/main/BENCHMARKS.md
- CSV de precisión por tamaño: https://huggingface.co/Xylolabs/Ora-BF16-GGUF/blob/main/accuracy-by-size.csv
- MANIFEST: https://huggingface.co/Xylolabs/Ora-BF16-GGUF/blob/main/MANIFEST
- Licencia: https://huggingface.co/Xylolabs/Ora-BF16-GGUF/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/Ora-BF16-GGUF/blob/main/NOTICE
- Proyector multimodal Q8_0: https://huggingface.co/Xylolabs/Ora-BF16-GGUF/resolve/main/mmproj-Ora-BF16-Q8_0.gguf
- Proyector multimodal BF16: https://huggingface.co/Xylolabs/Ora-BF16-GGUF/resolve/main/mmproj-Ora-BF16-BF16.gguf
