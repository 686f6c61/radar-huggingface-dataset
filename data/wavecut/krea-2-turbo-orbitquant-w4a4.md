# WaveCut/Krea-2-Turbo-OrbitQuant-W4A4

## Resumen

Krea-2-Turbo-OrbitQuant-W4A4 es un checkpoint de despliegue cuantizado del modelo de generación de imágenes texto-a-imagen Krea-2-Turbo, desarrollado por Krea y cuantizado por el usuario WaveCut. El modelo original es un pipeline de difusión con un transformador (DiT) como componente generador y un codificador de texto Qwen3-VL que produce los embeddings de prompt. Esta versión aplica cuantización de 4 bits en pesos y activaciones (W4A4) mediante OrbitQuant a ambos componentes, reduciendo el almacenamiento de pesos aprendidos de 32,74 GiB en BF16 a 9,97 GiB, un 69,5 % menos.

El modelo resuelve el problema del coste de VRAM de los pipelines de difusión de gran tamaño: el DiT tiene 7.841.980.999 parámetros y el repo completo ocupa 41,5 GB, lo que dificulta su despliegue en GPUs de consumo. Con la cuantización W4A4 y una política de protección de calidad selectiva (28 proyecciones `ff.down` se mantienen en INT8 W8A8 y `img_in` en BF16), el modelo busca preservar la fidelidad visual del original mientras reduce la huella de memoria. Está pensado para generación de imágenes a 2048×2048 en 8 pasos con guidance 0 y schedule destilado.

Es relevante ahora porque demuestra una vía práctica de despliegue de difusión de alta resolución en hardware modesto, con kernels empaquetados y reutilización de activaciones, y porque publica comparativas visuales emparejadas BF16 frente a cuantizado sobre diez prompts, lo que facilita evaluar la pérdida de calidad antes de adoptarlo en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline de difusión: transformador DiT (Krea2Transformer2DModel) + codificador de texto Qwen3-VL (Qwen3VLModel) + VAE |
| Parámetros totales | 7.841.980.999 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | W4A4 (4 bits pesos y activaciones) en Qwen y en la mayoría de lineales del DiT; W8A8 INT8 por fila en 28 proyecciones `ff.down`; BF16 en `img_in` y 3 proyecciones de tiempo/salida |
| Idiomas soportados | en |
| Licencia | krea-2-community-license (other) |
| Formato de pesos | safetensors (librería diffusers) |

## Arquitectura y entrenamiento

El modelo base Krea-2-Turbo es un pipeline texto-a-imagen con un transformador de difusión como generador y un codificador de texto Qwen3-VL. Esta versión cuantizada no reentrena el modelo: aplica OrbitQuant sobre el checkpoint original en la revisión `98e0fe118d17c9e3547fbb2e25acdbae2cadf7c7`. La cuantización emplea rotación RP-BH, códecs Lloyd-Max y no requiere dataset de calibración. En el codificador Qwen se cuantizan las 356/356 módulos lineales a W4A4; en el DiT se cuantizan 232 lineales a W4A4 y se protegen 28 proyecciones `ff.down` de los bloques principales como INT8 por fila (W8A8), dejando `img_in` y tres proyecciones de tiempo/salida en BF16.

El transformador se almacena como bloques fusionados (OrbitQuant 0.11+): por bloque hay una GEMM agrupada Q|K|V|gate W4A4 con la puerta sigmoide en el epílogo, un kernel de RMSNorm Q/K más RoPE, la proyección de salida de atención, una GEMM SwiGLU gate|up y las 28 proyecciones `ff.down` protegidas como GEMM W8A8. La atención calcula Q·Kᵀ en INT8 y P·V en FP16 (esquema SageAttention v1); los bloques 0 y 26, con escalas de RMSNorm Q/K muy dispares en un canal, mantienen atención Flash en BF16. El runtime empaquetado usa `native_packed_matmul`, preparación directa de activaciones con sustituto INT8, reutilización de activaciones entre proyecciones adyacentes y sin caché de pesos decodificados. Los ajustes Turbo probados son 2048×2048, 8 pasos, guidance 0 y schedule destilado con mu=1.15.

## Capacidades

- Generación de imágenes texto-a-imagen de alta resolución, hasta 2048×2048 según los ajustes probados.
- Generación en pocos pasos: 8 pasos de denoising con guidance 0 y schedule destilado.
- Comprensión de prompts en inglés mediante el codificador Qwen3-VL.
- Ejecución con componentes escalonados: Qwen genera embeddings y se libera antes de cargar DiT y VAE en CUDA.
- Decodificación VAE con mosaico (tiled VAE decoding) para limitar el uso de VRAM.
- Carga directa con Diffusers mediante `Krea2Pipeline` cuando la GPU puede alojar todo el pipeline.
- Soporte de kernels empaquetados OrbitQuant con instalación precompilada o compilación local.
- No se documentan tool calling, agentes ni modo thinking en la información disponible.

## Casos de uso

- Generación de ilustraciones a 2048×2048 en estaciones de trabajo con GPU de 16 GB: el escalonado de componentes y el VAE con mosaico permiten ejecutar el pipeline en una RTX 4060 Ti 16 GB, según la prueba del autor a 1024×1024.
- Prototipado rápido de conceptos visuales: con 8 pasos y guidance 0, un equipo de diseño puede iterar prompts en inglés y obtener imágenes de referencia en segundos por paso de denoising.
- Producción de material gráfico para web y publicaciones: la resolución nativa de 2048×2048 evita reescalados en la mayoría de formatos impresos y de pantalla.
- Evaluación de cuantización antes de adoptar un pipeline: las comparativas emparejadas BF16 frente a W4A4 sobre diez prompts permiten medir la pérdida de calidad con criterios propios.
- Despliegue en servidores con GPUs A40 de 48 GB: el autor valida el benchmark en una A40, lo que encaja en entornos de inferencia con una sola GPU por instancia.
- Investigación sobre cuantización de modelos de difusión: la política selectiva (W4A4 con protecciones W8A8 y BF16) sirve como referencia para estudiar el impacto de la precisión por tipo de proyección.
- Integración en flujos de Diffusers: la carga directa con `Krea2Pipeline` facilita incorporar el modelo a scripts y servicios existentes basados en esa librería.

## Benchmarks y rendimiento

El autor publica una medición de runtime en RTX 4060 Ti 16 GB con torch 2.10.0+cu128, Diffusers `80c7ed26`, 1024×1024, 8 pasos, guidance 0 y componentes escalonados con `enable_model_cpu_offload()`, sobre los seis primeros prompts de `benchmark/prompts.json`:

| Runtime del DiT | Segundos por paso de denoising | Pico asignado del DiT |
|---|---:|---:|
| Capas empaquetadas por proyección (revisión `56f91291`, llamada al pipeline) | 2,61 | 10,7 GiB |
| `Krea2FastRunner` de OrbitQuant 0.10 con `transformer_fused/` | no disponible (texto truncado en la model card) | no disponible |

No se han publicado resultados de benchmarks de calidad (FID, CLIP score, MMLU u otros) en la información disponible.

## Requisitos de hardware

- Almacenamiento de pesos aprendidos: 9,97 GiB cuantizados frente a 32,74 GiB en BF16; el repo completo ocupa 41,5 GB.
- VRAM estimada para inferencia: el DiT alcanza un pico asignado de 10,7 GiB a 1024×1024 con el runtime empaquetado; a 2048×2048 se requiere más memoria y el autor recomienda escalonar componentes.
- GPU validadas por el autor: NVIDIA A40 48 GB para el benchmark y RTX 4060 Ti 16 GB para la medición de runtime.
- Cabe en GPU de consumo: sí, al menos en RTX 4060 Ti 16 GB con escalonado de componentes y VAE con mosaico a 1024×1024; para 2048×2048 no se especifica el mínimo.
- Opciones de despliegue: Diffusers con `Krea2Pipeline`, runner recomendado `scripts/run_inference.py` y kernels OrbitQuant (`orbitquant kernels-install --build`); requiere Flash SDPA y kernels empaquetados.
- Latencia: 2,61 segundos por paso de denoising en RTX 4060 Ti 16 GB a 1024×1024, lo que supone unos 21 segundos de denoising para 8 pasos, sin contar codificación de texto ni decodificación VAE.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WaveCut/Krea-2-Turbo-OrbitQuant-W4A4 | 7.841.980.999 | no disponible | W4A4, W8A8 y BF16 selectivos | krea-2-community-license | Hugging Face, público y sin gating |
| krea/Krea-2-Turbo (base) | no disponible en la información | no disponible | BF16 | krea-2-community-license | Hugging Face |
| Otras cuantizaciones de Krea-2-Turbo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés según la etiqueta de idioma; los prompts en otros idiomas no están garantizados.
- La cuantización W4A4 puede introducir degradación visual; el autor publica comparativas emparejadas, pero no métricas objetivas de calidad.
- El modelo base es destilado (Turbo) y está ajustado a 8 pasos, guidance 0 y mu=1.15; otros ajustes pueden degradar el resultado.
- La licencia krea-2-community-license es de tipo "other" y no es una licencia open source estándar; deben revisarse sus términos antes de uso comercial.
- Requiere kernels OrbitQuant específicos y Flash SDPA; la compilación local exige toolkit CUDA y ninja, lo que añade complejidad de despliegue.
- El escalonado de componentes es necesario en GPUs de 16 GB; mantener todo residente desperdicia VRAM sin mejorar el resultado según el autor.
- Riesgo de alucinación visual y de artefactos en texto renderizado dentro de la imagen; no se documentan garantías al respecto.
- No se documentan sesgos específicos del modelo ni evaluaciones de seguridad en la información disponible.
- El repo tiene pocas descargas (45) y un único like en el momento de la consulta, lo que limita la validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WaveCut/Krea-2-Turbo-OrbitQuant-W4A4
- Modelo base: https://huggingface.co/krea/Krea-2-Turbo
- Licencia: https://cdn.jsdelivr.net/gh/krea-ai/krea-2@db3984fbc6e13b34c0064990fc2d95ac64d00058/assets/hf_samples/LICENSE.pdf
- Comparativa visual BF16 frente a W4A4: https://huggingface.co/WaveCut/Krea-2-Turbo-OrbitQuant-W4A4/resolve/main/assets/original_vs_orbitquant_w4a4.webp
- Generaciones individuales: https://huggingface.co/WaveCut/Krea-2-Turbo-OrbitQuant-W4A4/tree/main/artifacts/generations
- Layout por proyección (revisión anterior): https://huggingface.co/WaveCut/Krea-2-Turbo-OrbitQuant-W4A4/tree/56f91291ef309a2acc9cfc5961718076eeb692bb
- Requisitos del runtime: https://huggingface.co/WaveCut/Krea-2-Turbo-OrbitQuant-W4A4/resolve/main/runtime-requirements.txt
