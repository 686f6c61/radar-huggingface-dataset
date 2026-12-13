# tract-nnef/bonsai-image-ternary-4B

## Resumen

Bonsai Image Ternary 4B es un modelo de generación de imágenes texto-a-imagen desarrollado originalmente por Prism ML. La versión aquí descrita, publicada por tract-nnef, es una exportación directa de los pesos originales al formato NNEF (Neural Network Exchange Format) para su ejecución con el motor de inferencia tract, con pesos cuantizados y dimensiones de imagen simbólicas (dynamic shapes). El objetivo no es ofrecer un pipeline listo para producción, sino proporcionar componentes de modelo (transformer, codificador de texto y decodificador VAE) exportados y verificados numéricamente para su despliegue en entornos ligeros, incluido potencialmente el navegador mediante WebAssembly y wgpu.

El transformer, de 3.880 millones de parámetros, almacena 100 tensores en cuantización ternaria Q2_0_T y el resto en f32, con una precisión rotatoria calculada íntegramente en f32. El codificador de texto (3.110 millones de parámetros, primeras 27 capas sin cabeza de lenguaje) se ofrece en dos variantes: una con calibración original max/7 y otra calibrada con GPTQ mediante NeuroPress 0.2.0, que reduce el error relativo L2 de todos los tokens del 15,360% al 0,883%. El VAE contiene únicamente el decodificador, con 49,6 millones de parámetros en f32.

La relevancia de esta ficha radica en su carácter experimental y en la transparencia de sus validaciones: se documentan los fallos de tolerancia en el codificador de texto original (3 de 491.520 valores de salida), la ausencia de validación de calidad de imagen generada y los problemas de memoria en navegador (los tres archivos suman unos 4,14 GiB, por encima del espacio de direcciones wasm de 4 GiB). Es, por tanto, un artefacto para investigadores que necesiten integrar Bonsai Image en tract o experimentar con cuantización ternaria, no un modelo de uso directo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (Flux/Bonsai) exportado a NNEF; VAE decoder separado |
| Parámetros totales | 3,88B (transformer) + 3,11B (text encoder) + 49,6M (VAE decoder) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen; prompts de calibración limitados a 64 tokens) |
| Tipos de cuantización | Q2_0_T (ternaria, 100 tensores del transformer), Q4_0 (189 tensores del text encoder, 4,5 bits por peso), f32, f16 (embeddings GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | NNEF (archivos `.nnef.tar` con grafo y pesos) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de difusión de la familia Bonsai/Flux, dividida en tres componentes exportados de forma independiente: un transformer de 3,88B parámetros con 100 tensores cuantizados en formato ternario Q2_0_T y el resto en f32; un codificador de texto de 3,11B parámetros que conserva las primeras 27 capas y omite la normalización final y la cabeza de lenguaje; y un decodificador VAE de 49,6M parámetros en f32. La exportación emplea torch-to-nnef 0.25.0 y preserva un contrato de cinco entradas para el transformer: `hidden`, `enc`, `t`, `img_ids` y `txt_ids`. Las dimensiones de imagen son simbólicas, de modo que un único archivo del transformer y otro del VAE cubren todas las resoluciones, sin necesidad de concatenar archivos de pesos separados.

La innovación técnica principal es la precisión rotatoria: el transformer calcula frecuencias, ángulos, seno y coseno en f32, incluyendo las rutas de position IDs de imagen y texto, sin operaciones f64 explícitas (el exportador rechaza grafos con f64). Frente a la implementación f64 de Diffusers en CPU, el transformer completo difiere como máximo en 2,25e-6 de L2 relativa en cuatro casos de prueba (32×48, 64×144, 512×512 y IDs espaciales desplazados). El codificador GPTQ se calibró con NeuroPress 0.2.0 sobre 256 prompts de entrenamiento del dataset Gustavosta/Stable-Diffusion-Prompts (revisión fijada, semilla 3309), filtrando prompts completos con plantilla Bonsai que cupieran en 64 tokens, y se evaluó sobre 32 prompts retenidos. No se documentan datos de entrenamiento originales (número de tokens, composición del dataset, RLHF/DPO) en la información disponible.

## Capacidades

- Generación de imágenes texto-a-imagen mediante difusión, con el transformer y el VAE decoder exportados.
- Codificación de texto con dos variantes intercambiables (calibración original y GPTQ), mismo contrato de entrada/salida.
- Inferencia con formas dinámicas: un solo archivo por componente cubre múltiples resoluciones de imagen.
- Ejecución en CPU mediante tract (validada en PyTorch/tract para transformer y VAE).
- Compatibilidad parcial con wgpu: el grafo aislado de rotación f32 pasa las comprobaciones nativas, pero un transformer aleatorio produce NaN en carga completa, por lo que la compatibilidad extremo a extremo no está establecida.
- Soporte de cuantización ternaria (Q2_0_T) y Q4_0 con calibración GPTQ.
- No se documentan capacidades de tool calling, agentes, multilingüismo, visión, audio ni modo de razonamiento.

## Casos de uso

- Investigación en cuantización ternaria: el transformer con 100 tensores Q2_0_T permite estudiar el impacto de la cuantización ternaria en la calidad de generación frente a los pesos f32 originales, comparando salidas numéricas con la referencia.
- Despliegue en tract para entornos embebidos: los archivos NNEF con formas dinámicas se integran en el motor tract para inferencia en CPU sin dependencia de PyTorch, adecuado para dispositivos con recursos limitados.
- Evaluación de calibración GPTQ: el codificador `text_encoder_gptq.nnef.tar` permite comparar el error de reconstrucción (0,883% L2 en todos los tokens frente a 15,360% de la calibración original) en pipelines de investigación sobre cuantización post-entrenamiento.
- Prototipado de pipelines de difusión modulares: al ser componentes separados (transformer, encoder, VAE), se pueden sustituir y recombinar en experimentos de investigación sin cargar un pipeline Diffusers completo.
- Validación numérica de exportaciones torch-to-nnef: los manifiestos de comparación rotatoria y validación del transformer sirven como referencia para verificar otras exportaciones del mismo exportador.
- Experimentación con WebAssembly/wgpu: a pesar de las limitaciones de memoria (4,14 GiB frente al límite wasm de 4 GiB), el modelo sirve para investigar estrategias de gestión de memoria y streaming de pesos en navegador.
- Estudio de precisión rotatoria en modelos de difusión: la comparación f32 frente a f64 (2,25e-6 de L2 relativa) es un caso de referencia para analizar el impacto de la precisión en las tablas rotatorias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de imagen (FID, CLIP score, etc.) en la información disponible. Los únicos datos numéricos publicados son métricas de validación numérica y de error de cuantización:

| Métrica | Valor |
|---|---|
| Diferencia máxima transformer f32 vs Diffusers f64 (L2 relativa) | 2,25e-6 (4 casos: 32×48, 64×144, 512×512, IDs desplazados) |
| Error L2 relativo text encoder original, todos los tokens | 15,360% |
| Error L2 relativo text encoder original, tokens no padding | 15,296% |
| Error L2 relativo text encoder GPTQ, todos los tokens | 0,883% |
| Error L2 relativo text encoder GPTQ, tokens no padding | 0,528% |
| Reducción de error GPTQ vs original (todos los tokens) | 94,3% |
| Valores de salida del text encoder original fuera de tolerancia | 3 de 491.520 |

## Requisitos de hardware

- VRAM estimada para inferencia: los tres archivos suman aproximadamente 4,14 GiB en disco (transformer 1,80 GiB, text encoder GPTQ 2,15 GiB, VAE 190 MiB); la memoria en ejecución requiere copias adicionales de pesos y almacenamiento de activaciones, no medida en la información disponible.
- GPU recomendadas: no disponible; la validación documentada es en CPU (PyTorch/tract) y parcial en wgpu nativo.
- Cabe en GPU de consumo: no confirmado; el tamaño de archivos (4,14 GiB) es compatible con GPUs de 8 GB o más, pero no se ha validado la ejecución completa.
- Opciones de despliegue: tract (CPU, validado para transformer y VAE), wgpu (compatibilidad extremo a extremo no establecida), WebAssembly (limitado por el espacio de direcciones de 4 GiB).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tract-nnef/bonsai-image-ternary-4B | 3,88B (transformer) + 3,11B (encoder) + 49,6M (VAE) | no disponible | NNEF | Apache 2.0 | Hugging Face |
| prism-ml/bonsai-image-ternary-4B-unpacked | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Modelos Flux comparables | no disponible | no disponible | safetensors | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos alternativos en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Exportación experimental: no se ha validado la calidad de las imágenes generadas ni la compatibilidad en navegador.
- El codificador de texto original falla la tolerancia por defecto de `check_io` en 3 de 491.520 valores de salida.
- El transformer completo produce NaN en wgpu nativo con pesos aleatorios; la compatibilidad extremo a extremo con wgpu no está establecida.
- Los tres archivos (4,14 GiB) superan el espacio de direcciones wasm de 4 GiB si se mantienen simultáneamente en memoria; se requiere gestión de ciclos de vida y streaming de pesos.
- El tamaño de archivo no equivale a la memoria pico de ejecución; se necesitan copias adicionales durante carga, traducción y subida a GPU.
- No es un pipeline Diffusers listo para usar: son componentes de modelo que requieren un cargador propio.
- No se documentan sesgos conocidos, riesgo de alucinación, limitaciones de idioma ni restricciones de uso comercial más allá de la licencia Apache 2.0.
- La cuantización ternaria Q2_0_T del transformer puede degradar la calidad de generación frente a los pesos f32, aunque no se han publicado métricas de calidad que lo cuantifiquen.
- El codificador de texto omite la normalización final y la cabeza de lenguaje, por lo que no puede usarse como modelo de lenguaje.
- El VAE contiene únicamente el decodificador, sin codificador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tract-nnef/bonsai-image-ternary-4B
- Modelo base: https://huggingface.co/prism-ml/bonsai-image-ternary-4B-unpacked
- Paper de referencia (arXiv:2210.17323): https://arxiv.org/abs/2210.17323
- Dataset de calibración: https://huggingface.co/datasets/Gustavosta/Stable-Diffusion-Prompts
- Comparación rotatoria: bonsai-rotary-comparison.json (incluido en el repositorio)
- Validación del transformer: transformer-f32-validation.json (incluido en el repositorio)
