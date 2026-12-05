# Xeiron/z-image-turbo-xeiron

## Resumen

Z-Image-Turbo · XEIRON es una cuantización del transformer de difusión Tongyi-MAI/Z-Image-Turbo, un modelo de texto a imagen desarrollado originalmente por Tongyi-MAI (Alibaba). Esta versión, publicada por el desarrollador independiente Xeiron, aplica una técnica propietaria de cuantización polar sobre la geometría del toro de Clifford y almacena los pesos en el formato binario `.xeiron`, no compatible con `diffusers` de forma nativa.

El objetivo es reducir el peso del transformer para que quepa en GPUs de consumo: el archivo más pequeño ocupa 3,42 GB con 4,45 bits por peso y un pico de VRAM de 5,33 GB, frente a los requisitos típicos del modelo sin cuantizar. Se ofrecen nueve configuraciones entre 4,45 y 8,22 bits por peso, con compromisos medidos de fidelidad (PSNR, SSIM, LPIPS, FID) respecto a las imágenes del modelo original.

Es un lanzamiento experimental y de primera versión: requiere el código XEIRON de GitHub, una GPU NVIDIA y componentes adicionales (text encoder, tokenizer y VAE) descargados del modelo base. La licencia es Apache 2.0 y los idiomas declarados son inglés y español.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (texto a imagen), cuantizado con XEIRON (cuantización polar sobre toro de Clifford) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Nueve variantes `.xeiron`: A4-S (4,45 bits/peso), A4-L (4,79), A5-S (5,28), A5-L (5,77), A6-S (6,26), A6-L (6,75), A7-S (7,24), A7-L (7,73), A8-S (8,22) |
| Idiomas soportados | en, es |
| Licencia | Apache 2.0 |
| Formato de pesos | `.xeiron` (binario propietario; no compatible con `diffusers` sin el código XEIRON) |

## Arquitectura y entrenamiento

El modelo base es el transformer de difusión Z-Image-Turbo de Tongyi-MAI, orientado a generación de imágenes a partir de texto. Esta publicación no reentrena el modelo: aplica una cuantización post-entrenamiento denominada XEIRON, descrita en un preprint del autor (Rocholl Gullón, 2026) como cuantización polar en espacio transformado, con ángulos sobre el toro de Clifford. El resultado se serializa en el formato binario `.xeiron`.

La nomenclatura `A<n>-<S|L>` indica los bits por peso reales: la parte entera más la mitad inferior (S) o superior (L) de la parte decimal. La evaluación se realizó con 100 prompts en una RTX 5090 (Runpod), a 1024×1024, 8 pasos, CFG 0 y semilla 4386, midiendo la similitud con las imágenes del modelo sin cuantizar (no la calidad estética). Las cifras publicadas corresponden a la ejecución sin kernels fusionados. No se detallan en la información disponible los datos de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Generación de imágenes a partir de descripciones textuales (text-to-image), con resolución de trabajo de 1024×1024 en la evaluación publicada.
- Inferencia en 8 pasos con CFG 0, lo que reduce el coste computacional por imagen.
- Cuantización escalable: nueve niveles de precisión que permiten ajustar el equilibrio entre VRAM, latencia y fidelidad.
- Idiomas declarados: inglés y español.
- Integración con ComfyUI mediante el plugin oficial del proyecto XEIRON (instrucciones en español) y el flujo `Xeiron_ZImage_t2i.json`.
- Incluye embeddings de texto precalculados (`.pt`) y el listado de prompts usados en la evaluación.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión de entrada, audio ni modo de razonamiento.

## Casos de uso

- Generación de imágenes en GPU de consumo: con la variante A4-S (3,42 GB, pico de 5,33 GB de VRAM) se puede ejecutar el transformer en tarjetas de gama media-alta, algo inviable con el modelo sin cuantizar.
- Prototipado rápido de pipelines text-to-image: el flujo de ComfyUI incluido permite montar un entorno funcional en pocos pasos, útil para validar ideas antes de invertir en hardware mayor.
- Ilustración y material gráfico para blogs o documentación: la variante A8-S (8,22 bits/peso, PSNR 31,21 dB, SSIM 0,967) ofrece la mayor fidelidad respecto al original dentro de la familia.
- Evaluación de técnicas de cuantización: los informes incluidos (RTX 5090 con 100 prompts y RTX 5070 Ti con 10 prompts) y las métricas por configuración sirven como referencia para investigadores que comparen métodos de compresión.
- Despliegue con restricciones de memoria: en entornos donde la VRAM es el cuello de botella, las variantes A5 o A6 permiten mantener una calidad intermedia (FID entre 23,2 y 38,9) con picos de 5,75 a 6,51 GB.
- Generación bilingüe inglés/español: adecuado para equipos que redactan prompts en castellano y necesitan un modelo que declare soporte para ese idioma.
- Investigación sobre formatos binarios de pesos: el formato `.xeiron` y su herramienta de verificación con firma Ed25519 pueden estudiarse como caso de serialización segura de pesos cuantizados.

## Benchmarks y rendimiento

Métricas publicadas por el autor sobre 100 prompts en RTX 5090, 1024×1024, 8 pasos, CFG 0, semilla 4386. PSNR, SSIM, LPIPS y FID miden similitud con las imágenes del modelo sin cuantizar, no calidad estética.

| Archivo | Tamaño (GB) | Bits/peso | VRAM pico (GB) | Latencia (s) | PSNR (dB) | SSIM | LPIPS | FID |
|---|---|---|---|---|---|---|---|---|
| A4-S | 3,42 | 4,45 | 5,33 | 2,34 | 20,49 | 0,776 | 0,235 | 59,8 |
| A4-L | 3,69 | 4,79 | 5,48 | 2,34 | 21,99 | 0,815 | 0,201 | 50,5 |
| A5-S | 4,06 | 5,28 | 5,75 | 2,37 | 23,56 | 0,865 | 0,158 | 38,9 |
| A5-L | 4,44 | 5,77 | 6,11 | 2,39 | 25,09 | 0,899 | 0,125 | 29,3 |
| A6-S | 4,82 | 6,26 | 6,51 | 2,49 | 26,87 | 0,928 | 0,096 | 23,2 |
| A6-L | 5,19 | 6,75 | 6,86 | 2,61 | 27,89 | 0,940 | 0,085 | 21,4 |
| A7-S | 5,57 | 7,24 | 7,30 | 2,88 | 29,27 | 0,954 | 0,068 | 15,5 |
| A7-L | 5,95 | 7,73 | 7,60 | 2,99 | 30,17 | 0,957 | 0,063 | 13,8 |
| A8-S | 6,32 | 8,22 | 7,90 | 3,04 | 31,21 | 0,967 | 0,053 | 12,6 |

No se han publicado comparaciones con otros modelos de texto a imagen en la información disponible.

## Requisitos de hardware

- VRAM estimada para el transformer: entre 5,33 GB (A4-S) y 7,90 GB (A8-S) de pico, según las mediciones del autor en RTX 5090.
- Componentes adicionales necesarios: text encoder, tokenizer y VAE descargados del modelo base Tongyi-MAI/Z-Image-Turbo, que incrementan el consumo total de memoria.
- GPU recomendadas: RTX 5090 (usada en la evaluación principal) y RTX 5070 Ti (informe con 10 prompts). El autor exige una GPU NVIDIA; no se documenta soporte para AMD, Apple Silicon ni CPU.
- Cabe en GPU de consumo: sí, al menos las variantes de 4 a 6 bits con picos de 5,33 a 6,51 GB; las variantes A7 y A8 se acercan a los 8 GB.
- Opciones de despliegue: código XEIRON desde GitHub y plugin de ComfyUI con el flujo `Xeiron_ZImage_t2i.json`. No es compatible con `diffusers` de forma nativa, por lo que no se puede usar directamente con vLLM, TGI, llama.cpp ni Ollama.
- Latencia: 2,34 s por imagen en la configuración más ligera y 3,04 s en la más pesada, medida en RTX 5090 a 1024×1024 y 8 pasos sin kernels fusionados. El autor advierte que la latencia depende del hardware y de la implementación del cargador.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| Z-Image-Turbo · XEIRON (A8-S) | Text-to-image cuantizado | no disponible | no disponible | Apache 2.0 | `.xeiron`, requiere código XEIRON y GPU NVIDIA |
| Tongyi-MAI/Z-Image-Turbo (base) | Text-to-image | no disponible | no disponible | no disponible en la información | Pesos originales, compatible con el ecosistema estándar |
| Otras variantes XEIRON (A4-S a A7-L) | Text-to-image cuantizado | no disponible | no disponible | Apache 2.0 | `.xeiron`, mismo requisito de código y GPU |

No se dispone de datos de benchmarks frente a modelos de terceros (SDXL, Flux u otros) en la información proporcionada, por lo que la comparación cuantitativa con alternativas externas no está disponible.

## Limitaciones y advertencias

- Primera versión experimental: el autor la califica como tal y advierte de que los archivos `.xeiron` no funcionan con `diffusers` por sí solos.
- Dependencia de código externo: requiere descargar el código XEIRON desde GitHub y una GPU NVIDIA; sin ambos no hay inferencia posible.
- Dependencia del modelo base: necesita text encoder, tokenizer y VAE de Tongyi-MAI/Z-Image-Turbo, con sus propias condiciones de uso.
- Pérdida de fidelidad medible: incluso la variante de mayor precisión (A8-S) presenta FID 12,6 y PSNR 31,21 dB frente al original; en A4-S el FID sube a 59,8 y el SSIM baja a 0,776.
- Las métricas publicadas miden similitud con las salidas del modelo sin cuantizar, no calidad estética ni alineación con el prompt.
- Idiomas declarados limitados a inglés y español; no se documenta cobertura de otros idiomas.
- No es un producto oficial de Tongyi-MAI ni está respaldado por dicho equipo; es una obra derivada modificada.
- Riesgo de alucinación visual y sesgos: no se documentan en la información disponible análisis de sesgos ni tasas de fallo en la generación.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del código XEIRON antes de desplegar en producción.
- Verificación de integridad: el autor publica una clave pública Ed25519 y una herramienta de verificación; debe obtenerse del repositorio oficial de GitHub, nunca de la descarga del modelo.
- El repositorio completo ocupa 55,1 GB e incluye unas 14.000 imágenes de evaluación; las descargas masivas pueden toparse con límites de Hugging Face (error 429).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xeiron/z-image-turbo-xeiron
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Organización Xeiron en Hugging Face: https://huggingface.co/xeiron
- Código en GitHub: https://github.com/Aishor/xeiron
- Instrucciones del plugin de ComfyUI: https://github.com/Aishor/xeiron/blob/main/Plugin_ComfyUI/README.md
- Paper (DOI): https://doi.org/10.5281/zenodo.24864290
- Paper en inglés (PDF): https://zenodo.org/records/24864290/files/xeiron-paper-v1-en.pdf
- Paper en español (PDF): https://zenodo.org/records/24864290/files/xeiron-paper-v1-es.pdf
