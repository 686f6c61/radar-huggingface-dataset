# Xeiron/qwen3-4b-z-image-turbo-textencoder-xeiron

## Resumen

`Xeiron/qwen3-4b-z-image-turbo-textencoder-xeiron` es una cuantización del modelo Qwen3-4B de Alibaba (familia Qwen3) realizada por el desarrollador independiente Xeiron (Axel Rocholl Gullón) mediante su método propietario XEIRON, basado en geometría polar sobre el toro de Clifford. El resultado se almacena en el formato binario `.xeiron`, diseñado para ejecutarse en GPUs de consumo NVIDIA.

La pieza corresponde al *text encoder* que utiliza el pipeline de generación de imágenes Z-Image-Turbo (Tongyi-MAI): en lugar del encoder original sin cuantizar, se ofrece una versión comprimida entre 3,44 y 8,25 bits por peso, con ficheros de entre 1,75 y 4,17 GB y picos de VRAM de 2,37 a 4,46 GB. Dado que el modelo subyacente es un Qwen3-4B completo, también puede emplearse como modelo de chat mediante el código de XEIRON.

Su relevancia radica en dos factores: por un lado, permite ejecutar el pipeline completo de Z-Image-Turbo en tarjetas consumer (una RTX 5070 Ti de 16 GB es el hardware de referencia del autor); por otro, introduce un formato de cuantización alternativo a GGUF/AWQ/GPTQ con métricas propias de fidelidad medida sobre imágenes generadas. Es una primera versión experimental, con 52 descargas y sin likes en el momento de la consulta.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de Qwen3 (cuantizado con XEIRON, geometría polar sobre toro de Clifford) |
| Parametros totales | 4B (heredados de Qwen/Qwen3-4B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la información proporcionada (depende de Qwen/Qwen3-4B base) |
| Tipos de cuantizacion | XEIRON `.xeiron`, en variantes A3-S (3,44 bits/peso), A3-L (3,81), A4-S (4,35), A4-L (4,69), A6-S (6,25), A6-L (6,74) y A8-S (8,25) |
| Idiomas soportados | inglés y español (según la model card; el tag de Hugging Face indica "no disponibles") |
| Licencia | Apache 2.0 |
| Formato de pesos | `.xeiron` (binario propietario; requiere el código de github.com/Aishor/xeiron y una GPU NVIDIA). No compatible con `transformers` por sí solo |
| Tamano del repositorio | 19,5 GB en total (incluye los siete ficheros de pesos más las carpetas `evaluation/` y `report/`) |
| Pipeline declarado | `feature-extraction` |
| Modelo base | Qwen/Qwen3-4B (relación: cuantizado) |

## Arquitectura y entrenamiento

No hay reentrenamiento: se trata de una cuantización post-entrenamiento de los pesos de Qwen3-4B, un transformer decoder-only de la familia Qwen3. La innovación es el método de cuantización XEIRON, descrito en el preprint del autor (*XEIRON: AI Tensor Quantization in Transformed Space. Polar Geometry with Clifford-Torus Angles and the .xeiron Binary Format on Consumer GPUs*, v1.0.0, CC BY 4.0, DOI 10.5281/zenodo.24864290). El método transforma los tensores a un espacio polar con ángulos sobre el toro de Clifford antes de cuantizar, y empaqueta los pesos en el formato binario `.xeiron`.

La nomenclatura `A<n>-<S|L>` indica los bits por peso efectivos: la parte entera (`n`) más la mitad inferior (`S`) o superior (`L`) de la fracción decimal. Por ejemplo, A4-L corresponde a 4,69 bits/peso. El autor reporta mediciones sobre 10 prompts con imágenes 1024×1024 generadas por Z-Image-Turbo usando cada variante como text encoder, comparando contra la variante A8-S como referencia (no contra el modelo sin cuantizar). La carga precisa `transformers==5.25.0`; con otra versión, la fusión de Qwen3 se desactiva con un aviso y la decodificación se ralentiza.

## Capacidades

- Generación de texto y chat en inglés y español (el modelo subyacente es Qwen3-4B completo; el autor documenta un script de chat interactivo).
- Extracción de características y codificación de prompts para el pipeline de generación de imágenes Z-Image-Turbo.
- Razonamiento y generación de código heredados de la familia Qwen3 (no documentados explícitamente en esta model card).
- Capacidades específicas del modelo base Qwen3-4B (tool calling, modo de razonamiento, multilingüismo amplio): no están verificadas ni descritas en la ficha del autor, por lo que deben considerarse no confirmadas en esta cuantización.
- Ejecución en GPUs NVIDIA de consumo: los siete niveles de cuantización permiten ajustar el equilibrio entre fidelidad de codificación y uso de memoria.

## Casos de uso

- Generación de imágenes con Z-Image-Turbo en GPU de consumo: sustituir el text encoder original por una variante `.xeiron` (por ejemplo A4-L, 2,38 GB) permite ejecutar el pipeline completo en una RTX de 16 GB con 0,04 s por prompt de codificación.
- Despliegue en entornos con VRAM limitada: la variante A3-S ocupa 1,75 GB con un pico de 2,37 GB de VRAM, adecuada para tarjetas de 8 GB o inferiores si el resto del pipeline lo permite.
- Evaluación de cuantizaciones para investigación: el repositorio incluye la carpeta `evaluation/` con mapas de diferencia, gráficas e `index.html`, útil para analizar el impacto de cada nivel de bits sobre la salida de un pipeline generativo.
- Chat local en español: el autor documenta cómo usar el fichero `.xeiron` como modelo conversacional con `chat_qwen3_4b.bat`, aprovechando que el text encoder es en realidad un Qwen3-4B completo.
- Integración en pipelines de generación de imágenes personalizados: el formato requiere el código de XEIRON, así que encaja en proyectos que ya usan el repositorio del autor o que quieran comparar cuantizadores propietarios frente a GGUF o AWQ.
- Banco de pruebas de cuantización alternativa: útil para quienes investigan formatos de compresión de pesos en transformers pequeños (4B) y quieren comparar fidelidad PSNR/SSIM/LPIPS con otras técnicas.
- Prototipado en Windows con GPU NVIDIA: el autor reporta mediciones en Windows sobre RTX 5070 Ti, por lo que encaja en flujos de trabajo de escritorio bajo ese sistema operativo.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la codificación de prompts medida sobre imágenes generadas por Z-Image-Turbo (10 prompts, 1024×1024). Las referencias (PSNR, SSIM, LPIPS, FID) se calculan frente a la variante A8-S, no frente al modelo sin cuantizar.

| Variante | Tamaño (GB) | Bits/peso | Pico VRAM (GB) | Codificación (s/prompt) | PSNR (dB) | SSIM | LPIPS | FID |
|---|---|---|---|---|---|---|---|---|
| A3-S | 1,75 | 3,44 | 2,37 | 0,05 | 18,57 | 0,669 | 0,295 | 98,1 |
| A3-L | 1,94 | 3,81 | 2,53 | 0,05 | 18,80 | 0,678 | 0,285 | 88,2 |
| A4-S | 2,20 | 4,35 | 2,79 | 0,04 | 21,44 | 0,783 | 0,210 | 67,3 |
| A4-L | 2,38 | 4,69 | 2,95 | 0,04 | 21,59 | 0,789 | 0,207 | 60,6 |
| A6-S | 3,16 | 6,25 | 3,68 | 0,05 | 25,38 | 0,889 | 0,126 | 38,1 |
| A6-L | 3,41 | 6,74 | 3,89 | 0,06 | 28,21 | 0,925 | 0,088 | 22,4 |
| A8-S | 4,17 | 8,25 | 4,46 | 0,08 | referencia | referencia | referencia | referencia |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras anteriores miden fidelidad de codificación de prompts, no calidad estética ni capacidad de razonamiento del modelo.

## Requisitos de hardware

- VRAM de inferencia (text encoder): entre 2,37 GB (A3-S) y 4,46 GB (A8-S) de pico, según la tabla del autor.
- GPU de referencia: NVIDIA RTX 5070 Ti (16 GB), Windows, usada para las mediciones de chat con la variante A4-L.
- GPUs recomendadas: cualquier NVIDIA con soporte CUDA y al menos 4 GB de VRAM libre para el text encoder aislado; para el pipeline completo de Z-Image-Turbo se necesita además el transformer, el VAE y el tokenizer, cuyo consumo no se detalla en la información proporcionada.
- Cabe en GPUs de consumo: sí, todas las variantes, al menos en términos del text encoder aislado. Series RTX 30/40/50 y tarjetas con 8 GB o más son compatibles con las variantes bajas (A3-S, A3-L).
- Opciones de despliegue: exclusivamente el código de XEIRON en GitHub (`github.com/Aishor/xeiron`), con `transformers==5.25.0`. No hay integración con vLLM, llama.cpp, Ollama ni TGI en la información disponible, porque el formato `.xeiron` es propietario.
- Latencia de codificación: 0,04 s por prompt en variantes A4, 0,05 s en A3/A6-S, 0,06 s en A6-L y 0,08 s en A8-S, según las mediciones del autor en su hardware.
- Throughput de chat: no documentado en la información proporcionada; el autor solo indica que `transformers` en versión distinta de 5.25.0 desactiva la fusión de Qwen3 y ralentiza la decodificación.

## Comparativa con modelos similares

| Modelo | Parámetros | Cuantización | Tamaño | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xeiron/qwen3-4b-z-image-turbo-textencoder-xeiron | 4B | `.xeiron` (3,44–8,25 bits/peso) | 1,75–4,17 GB | Apache 2.0 | Hugging Face + GitHub del autor; requiere GPU NVIDIA |
| Qwen/Qwen3-4B (original) | 4B | BF16/FP16 | ~8 GB | Apache 2.0 | Hugging Face; compatible con `transformers`, vLLM, llama.cpp, Ollama |
| Cuantizaciones GGUF de Qwen3-4B (comunidad) | 4B | Q4/Q5/Q8 estándar | ~2–5 GB | Según el repositorio | Amplia disponibilidad en Hugging Face; compatible con llama.cpp y Ollama |
| AWQ/GPTQ de Qwen3-4B | 4B | 4 bits con calibración | ~2,5 GB aprox. | Según el repositorio | Integradas en vLLM/TGI |

No se han publicado comparativas directas entre XEIRON y GGUF/AWQ/GPTQ sobre Qwen3-4B en la información disponible. El punto diferencial de XEIRON es el rango de niveles (hasta 8,25 bits/peso) y su foco en la fidelidad del text encoder para pipelines de imagen, con métricas PSNR/SSIM/LPIPS/FID sobre imágenes generadas.

## Limitaciones y advertencias

- Primera versión experimental: el propio autor la califica como release inicial y experimental.
- Formato propietario: los ficheros `.xeiron` no funcionan con `transformers`, llama.cpp ni Ollama; exigen el código de XEIRON y una GPU NVIDIA.
- Dependencia de versión: se requiere `transformers==5.25.0`; con otra versión, la fusión de Qwen3 se desactiva y la decodificación es más lenta.
- Workaround en Windows: el autor indica cerrar otros servidores XEIRON que estén usando la GPU antes de arrancar.
- Las métricas PSNR, SSIM, LPIPS y FID se miden contra la variante A8-S (no contra el modelo sin cuantizar) y no evalúan calidad estética.
- Sesgos y alucinaciones: no se documentan en la model card; al ser una cuantización de Qwen3-4B, hereda los sesgos del modelo base, no evaluados aquí.
- Idiomas: la model card declara inglés y español; no se confirma el multilingüismo más amplio de Qwen3 en esta cuantización.
- Uso comercial: la licencia es Apache 2.0, pero el autor aclara que es un trabajo derivado modificado, no un producto oficial de Qwen ni de Tongyi-MAI, sin respaldo de estos.
- Repositorio de 19,5 GB: la mayor parte del tamaño corresponde a las carpetas `evaluation/` y `report/`, que no son necesarias para usar el modelo; conviene descargar solo el fichero `.xeiron` deseado.
- Adopción muy baja (52 descargas, 0 likes en el momento de la consulta): escasa validación por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xeiron/qwen3-4b-z-image-turbo-textencoder-xeiron
- Organización Xeiron en Hugging Face: https://huggingface.co/Xeiron
- Código XEIRON: https://github.com/Aishor/xeiron
- Web del autor: https://xeiron.dev
- Evaluación del text encoder: https://llm.xeiron.dev/zimage/
- Paper (DOI): https://doi.org/10.5281/zenodo.24864290
- Paper en inglés (PDF): https://zenodo.org/records/24864290/files/xeiron-paper-v1-en.pdf
- Paper en español (PDF): https://zenodo.org/records/24864290/files/xeiron-paper-v1-es.pdf
- Modelo base Qwen/Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Transformer de Z-Image-Turbo cuantizado con XEIRON: https://huggingface.co/Xeiron/z-image-turbo-xeiron
- Z-Image-Turbo original (Tongyi-MAI): https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
