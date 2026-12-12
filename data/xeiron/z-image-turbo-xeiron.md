# Xeiron/z-image-turbo-xeiron

## Resumen

Z-Image-Turbo · XEIRON es una cuantización del transformer de difusión Tongyi-MAI/Z-Image-Turbo, un modelo de generación de imágenes texto-a-imagen desarrollado originalmente por Tongyi-MAI (Alibaba). La aportación de Xeiron no es un modelo nuevo, sino un formato de compresión propio llamado `.xeiron`, basado en cuantización polar sobre el toro de Clifford, que reduce el peso del transformer original a entre 3,42 GB y 6,32 GB según la configuración, con precisiones efectivas de 4,45 a 8,22 bits por peso.

El objetivo es hacer viable la inferencia del modelo original en GPUs de consumo. Según las mediciones del autor en una RTX 5090, las configuraciones publicadas consumen entre 5,33 GB y 7,90 GB de VRAM en pico, con latencias de 2,34 a 3,04 segundos por imagen a 1024×1024, 8 pasos y CFG 0. Es, por tanto, una alternativa orientada a entornos con recursos limitados frente al modelo completo en precisión nativa.

Se trata de un primer lanzamiento experimental: los ficheros `.xeiron` no funcionan con `diffusers` de forma autónoma, sino que requieren el código de XEIRON y una GPU NVIDIA. La licencia es Apache 2.0, igual que la del modelo base, y el autor declara explícitamente que no es un producto oficial de Tongyi-MAI ni está respaldado por este.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (texto-a-imagen), cuantizado con XEIRON (cuantización polar sobre el toro de Clifford) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `.xeiron` con 4,45, 4,79, 5,28, 5,77, 6,26, 6,75, 7,24, 7,73 y 8,22 bits por peso (9 ficheros) |
| Idiomas soportados | en, es |
| Licencia | apache-2.0 |
| Formato de pesos | `.xeiron` (formato binario propio); requiere componentes del modelo original (text encoder, tokenizer, VAE) |

## Arquitectura y entrenamiento

El modelo base es un transformer de difusión para generación de imágenes a partir de texto, con pipeline `text-to-image`. XEIRON no reentrena el modelo: aplica una transformación geométrica a los tensores (representación polar con ángulos de toro de Clifford) y los almacena en un formato binario propio, `.xeiron`. Cada fichero se nombra como `A<n>-<S|L>`, donde `n` es la parte entera de los bits por peso y `S`/`L` indica la mitad inferior o superior de la parte decimal, de modo que el nombre refleja la precisión efectiva real.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original, ya que la model card de esta cuantización no lo detalla. La innovación técnica destacable es el propio esquema de cuantización y el formato `.xeiron`, documentado en un preprint del autor (XEIRON: AI Tensor Quantization in Transformed Space, versión 1.0.0, licencia CC BY 4.0). El autor reporta mediciones con y sin kernels fusionados; las cifras de latencia de la tabla corresponden a la ejecución sin kernels fusionados.

## Capacidades

- Generación de imágenes a partir de descripciones textuales (text-to-image) a 1024×1024 con 8 pasos de muestreo y CFG 0.
- Muestreo rápido: el sufijo "Turbo" del modelo base indica un régimen de pocos pasos, coherente con los 8 pasos usados en la evaluación.
- Soporte de prompts en inglés y español, según los idiomas declarados en la model card.
- Integración con ComfyUI mediante un plugin propio y el flujo `Xeiron_ZImage_t2i.json`.
- Evaluación reproducible: el repositorio incluye galerías de imágenes, mapas de diferencia, gráficas y embeddings de texto precalculados.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión de entrada, audio ni modo de razonamiento.

## Casos de uso

- Generación de imágenes en GPUs de consumo: con la configuración A4-S (3,42 GB de pesos, 5,33 GB de VRAM en pico) el modelo cabe en tarjetas de gama media-alta, lo que permite prototipar sin alquilar hardware de datacenter.
- Iteración rápida de prompts en estudio: la latencia de 2,34 a 3,04 segundos por imagen a 1024×1024 y 8 pasos hace viable probar decenas de variaciones en una sesión de trabajo.
- Flujos de trabajo en ComfyUI: el plugin y el JSON de ejemplo permiten integrar el modelo en pipelines nodales existentes para composición, variaciones o lotes.
- Evaluación comparativa de cuantizaciones: las métricas PSNR, SSIM, LPIPS y FID frente al modelo sin cuantizar permiten elegir el equilibrio precisión/VRAM adecuado para cada caso (por ejemplo, A6-S con FID 23,2 frente a A8-S con FID 12,6).
- Investigación sobre compresión de modelos generativos: el preprint y el código permiten reproducir el esquema de cuantización polar y compararlo con otras técnicas.
- Generación de material gráfico en entornos con presupuesto de memoria ajustado: el rango de 5,33 a 7,90 GB de VRAM en pico permite desplegar el modelo en una sola GPU sin paralelismo.

## Benchmarks y rendimiento

Mediciones del autor en una RTX 5090 (Runpod), 100 prompts, 1024×1024, 8 pasos, CFG 0, semilla 4386. PSNR, SSIM, LPIPS y FID miden similitud con las imágenes del modelo sin cuantizar, no calidad estética.

| Fichero | Tamano (GB) | Bits/peso | VRAM pico (GB) | Latencia (s) | PSNR (dB) | SSIM | LPIPS | FID |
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

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada en pico: de 5,33 GB (A4-S) a 7,90 GB (A8-S), según mediciones del autor en RTX 5090.
- GPU recomendadas: RTX 5090 para las cifras publicadas; el autor incluye también un informe con 10 prompts en RTX 5070 Ti. Se requiere GPU NVIDIA.
- Cabe en GPU de consumo: sí, todas las configuraciones quedan por debajo de 8 GB de VRAM en pico, por lo que encajan en tarjetas de 8 GB o más.
- Opciones de despliegue: código XEIRON desde GitHub y plugin de ComfyUI; no es compatible con `diffusers` de forma autónoma. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a LLM, no a este pipeline).
- Latencia: 2,34 a 3,04 segundos por imagen a 1024×1024, 8 pasos y CFG 0 en RTX 5090, sin kernels fusionados. El throughput no se publica de forma explícita; la latencia depende del hardware y de la implementación del cargador.
- Componentes adicionales necesarios: text encoder, tokenizer y VAE descargados del modelo original Tongyi-MAI/Z-Image-Turbo.

## Comparativa con modelos similares

| Modelo | Tipo | Pesos (GB) | VRAM pico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Z-Image-Turbo · XEIRON A4-S | Cuantización `.xeiron` | 3,42 | 5,33 GB | Apache 2.0 | Hugging Face + GitHub |
| Z-Image-Turbo · XEIRON A8-S | Cuantización `.xeiron` | 6,32 | 7,90 GB | Apache 2.0 | Hugging Face + GitHub |
| Tongyi-MAI/Z-Image-Turbo (original) | Modelo de difusión sin cuantizar | no disponible | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones del modelo original en la información proporcionada, por lo que no es posible comparar rendimiento frente a alternativas de la misma categoría (otros modelos text-to-image cuantizados). Los datos de latencia y VRAM de esta ficha corresponden exclusivamente a las configuraciones XEIRON medidas por el autor.

## Limitaciones y advertencias

- Primer lanzamiento experimental: el autor lo califica como tal y advierte de que los ficheros `.xeiron` no funcionan con `diffusers` por sí solos.
- Dependencia de código y hardware propietarios: requiere el código XEIRON y una GPU NVIDIA; no hay soporte documentado para otras plataformas.
- Obra derivada no oficial: no es un producto de Tongyi-MAI ni está respaldado por este.
- Idiomas limitados a inglés y español según la model card; el rendimiento en otros idiomas no está documentado.
- Las métricas publicadas miden similitud con el modelo sin cuantizar, no calidad estética; un FID de 59,8 en A4-S indica una degradación notable frente a A8-S (12,6).
- Riesgo de alucinación visual y sesgos del modelo base: no se documentan análisis específicos de sesgo ni de fidelidad semántica en esta cuantización.
- Las cifras de latencia y VRAM provienen de una única GPU (RTX 5090) y de una ejecución sin kernels fusionados; pueden variar en otro hardware o implementación del cargador.
- La descarga completa de material de evaluación (unos 12 GB, alrededor de 14.000 ficheros) puede toparse con límites de tasa de Hugging Face (error 429).
- Verificación de integridad: el autor recomienda obtener la herramienta de verificación únicamente del repositorio oficial de GitHub, nunca de una descarga de modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xeiron/z-image-turbo-xeiron
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Organización en Hugging Face: https://huggingface.co/xeiron
- Código en GitHub: https://github.com/Aishor/xeiron
- Instrucciones del plugin de ComfyUI: https://github.com/Aishor/xeiron/blob/main/Plugin_ComfyUI/README.md
- Sitio web del autor: https://xeiron.dev
- Informe completo en RTX 5090: https://zimage.xeiron.dev
- Preprint (DOI): https://doi.org/10.5281/zenodo.24864290
- Preprint en inglés (PDF): https://zenodo.org/records/24864290/files/xeiron-paper-v1-en.pdf
- Preprint en español (PDF): https://zenodo.org/records/24864290/files/xeiron-paper-v1-es.pdf
