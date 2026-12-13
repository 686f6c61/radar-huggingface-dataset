# tract-nnef/bonsai-image-ternary-4B-nnef

## Resumen

Bonsai Image Ternary 4B NNEF es una exportación del modelo de generación de imágenes Bonsai Image Ternary 4B de Prism ML al formato NNEF (Neural Network Exchange Format), pensada para su ejecución con el motor de inferencia tract. La publica el perfil tract-nnef y no es un modelo nuevo entrenado desde cero, sino una conversión técnica del checkpoint base `prism-ml/bonsai-image-ternary-4B-unpacked` con pesos cuantizados en el momento de la exportación y dimensiones de imagen simbólicas (formas dinámicas).

El paquete se descompone en cuatro componentes independientes: el transformer (3,88B parámetros), el text encoder original (3,11B), una variante adicional del text encoder calibrada con GPTQ (también 3,11B) y el decodificador VAE (49,6M). Cada componente se distribuye como un archivo `.nnef.tar` que contiene el grafo y los pesos. No se trata de un pipeline Diffusers listo para usar, sino de piezas que un integrador debe orquestar por su cuenta.

La relevancia actual del modelo es doble: por un lado, demuestra una vía de despliegue de un modelo de difusión tipo Flux en entornos donde no hay PyTorch disponible (incluido el navegador vía wasm y wgpu); por otro, documenta con detalle los compromisos de precisión y memoria de la cuantización ternaria y Q4_0 en este tipo de arquitecturas. El autor advierte explícitamente de que se trata de exportaciones experimentales sin validación de calidad de imagen generada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de difusión tipo Flux (con rotary embeddings) + text encoder + VAE decoder |
| Parámetros totales | 3,88B (transformer) + 3,11B (text encoder) + 49,6M (VAE decoder) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (text encoder truncado a 64 tokens en calibración) |
| Tipos de cuantización | Q2_0_T (transformer), Q4_0 (text encoder), f32 y f16 (embeddings y VAE) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | NNEF (archivos `.nnef.tar` con grafo y pesos) |
| Tamaño del repo | 12,6 GB |
| Modelo base | prism-ml/bonsai-image-ternary-4B-unpacked |
| Pipeline | text-to-image |
| Herramientas de exportación | torch-to-nnef 0.25.0, NeuroPress 0.2.0 |

Desglose por componente:

| Archivo | Tamaño descarga | Parámetros | Almacenamiento de pesos |
|---|---:|---:|---|
| `transformer.nnef.tar` | 1,80 GiB | 3,88B | 100 tensores Q2_0_T; resto f32 |
| `text_encoder.nnef.tar` | 2,88 GiB | 3,11B | 189 tensores Q4_0; embedding f32 |
| `text_encoder_gptq.nnef.tar` | 2,15 GiB | 3,11B | 189 tensores Q4_0; embedding f16 |
| `vae_decoder.nnef.tar` | 190 MiB | 49,6M | f32 |

## Arquitectura y entrenamiento

El transformer sigue la familia de modelos de difusión tipo Flux, con atención y rotary position embeddings calculados en f32 (incluidas las rutas de position IDs de imagen y texto). El exportador rechaza grafos con operaciones f64, y el transformer preserva un contrato de cinco entradas: `hidden`, `enc`, `t`, `img_ids` y `txt_ids`. Frente a la implementación de referencia en CPU Diffusers con rotary en f64, el transformer completo en PyTorch difiere como máximo en 2,25e-6 de error L2 relativo en cuatro casos de prueba (32×48, 64×144, 512×512 e IDs espaciales desplazados).

El text encoder original se exportó con calibración max/7 y mantiene la tabla de embeddings en f32. La variante GPTQ se calibró con NeuroPress 0.2.0 sobre 256 prompts de entrenamiento del dataset `Gustavosta/Stable-Diffusion-Prompts` (revisión fijada, semilla 3309), seleccionando prompts completos con plantilla Bonsai que caben en 64 tokens. La cuantización Q4_0 almacena 32 pesos de 4 bits con signo y una escala f16 por bloque, lo que equivale a 4,5 bits por peso cuantizado. Los códigos enteros de GPTQ se preservan y el empaquetado redondea las escalas a f16 sin recalibrar.

En la evaluación con 32 prompts retenidos, el encoder GPTQ reduce el error L2 relativo frente al checkpoint original en f32 de un 15,360 % (método max/7) a un 0,883 % en todos los tokens, y de un 15,296 % a un 0,528 % en tokens no de relleno, con menor error en los 32 prompts. No se documenta el proceso de entrenamiento del modelo base (número de tokens, composición del dataset ni si hubo RLHF/DPO).

## Capacidades

- Generación de imágenes texto-a-imagen mediante un transformer de difusión tipo Flux, con formas dinámicas que permiten una única archive para múltiples resoluciones.
- Codificación de texto con un encoder de 3,11B parámetros, disponible en versión f32-embedding y en versión GPTQ con embeddings f16.
- Decodificación de latentes a imagen con un VAE decoder de 49,6M parámetros en f32.
- Inferencia con formas dinámicas: el transformer y el VAE usan un solo archivo independientemente de la resolución de imagen.
- Ejecución potencial en entornos sin PyTorch mediante tract (CPU y, parcialmente, wgpu).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión de entrada, audio ni modo thinking.

## Casos de uso

- Despliegue de generación de imágenes en navegador: los archivos NNEF pueden cargarse en tract compilado a wasm, lo que permite ejecutar el pipeline sin backend Python; requiere gestionar el ciclo de vida de los componentes porque los 4,14 GiB combinados superan el espacio de direcciones wasm de 4 GiB.
- Integración en aplicaciones Rust nativas: tract es una librería Rust, de modo que el modelo encaja en servicios de generación de imágenes escritos en Rust sin dependencia de PyTorch ni de CUDA.
- Evaluación de cuantización ternaria en modelos de difusión: el transformer con 100 tensores Q2_0_T y el resto en f32 sirve como banco de pruebas para medir el impacto de la cuantización agresiva en la calidad de imagen.
- Sustitución de encoders de texto en pipelines existentes: la variante GPTQ tiene el mismo contrato de entrada/salida que la original, por lo que puede intercambiarse en el loader sin cambiar el resto del pipeline.
- Investigación sobre precisión numérica: los informes de validación (rotary en f32, comparación GPTQ frente a max/7) permiten estudiar la propagación de error en exportaciones NNEF.
- Prototipado de pipelines de difusión en entornos embebidos o de recursos limitados, donde el tamaño reducido del transformer (1,80 GiB) frente al checkpoint original facilita el despliegue.
- Base para conversiones a otros formatos: al ser una exportación intermedia desde PyTorch, puede servir de punto de partida para generar variantes GGUF u otros formatos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de imagen (FID, CLIP score, etc.) en la información disponible. Los únicos datos numéricos son de validación numérica:

| Prueba | Resultado |
|---|---|
| Transformer f32 rotary vs. Diffusers f64 (4 casos) | ≤ 2,25e-6 error L2 relativo |
| Text encoder max/7, error L2 todos los tokens | 15,360 % |
| Text encoder GPTQ, error L2 todos los tokens | 0,883 % |
| Text encoder max/7, error L2 tokens no padding | 15,296 % |
| Text encoder GPTQ, error L2 tokens no padding | 0,528 % |
| Reducción de error con GPTQ | 94,3 % |
| Prompts con menor error usando GPTQ | 32 de 32 |

## Requisitos de hardware

- VRAM estimada para inferencia: los tres componentes principales (transformer, encoder GPTQ y VAE) ocupan unos 4,14 GiB en disco; en memoria se necesita espacio adicional para copias de pesos, traducción del grafo y activaciones, por lo que el pico real es superior y no está medido.
- GPU recomendadas: no disponible. El autor solo confirma que el grafo aislado de rotary f32 pasa comprobaciones nativas en wgpu; un transformer pequeño con pesos aleatorios carga en wgpu nativo pero produce NaNs, por lo que la compatibilidad wgpu de extremo a extremo no está establecida.
- Cabe en GPU de consumo: probablemente sí en términos de tamaño de pesos (4,14 GiB), pero no hay validación publicada de ejecución completa en ninguna GPU concreta.
- Opciones de despliegue: tract (CPU y wgpu), con carga de archivos NNEF; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| Bonsai Image Ternary 4B NNEF (este) | 3,88B + 3,11B + 49,6M | no disponible | NNEF | Apache 2.0 | Exportación experimental, sin validación de calidad |
| prism-ml/bonsai-image-ternary-4B-unpacked | no disponible | no disponible | no disponible | no disponible | Checkpoint base del que deriva este |
| Modelos Flux de referencia | no disponible | no disponible | safetensors | no disponible | No se dispone de datos comparables en la información |

No se dispone de datos de benchmarks ni de especificaciones de alternativas en la información proporcionada, por lo que no es posible una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Exportaciones experimentales: el autor indica que no se ha validado la calidad de las imágenes generadas ni la ejecución en navegador.
- El text encoder original falla la tolerancia por defecto de `check_io` en 3 de 491.520 valores de salida.
- La compatibilidad wgpu de extremo a extremo no está establecida: un transformer pequeño con pesos aleatorios produce NaNs en wgpu nativo.
- El paquete no es un pipeline Diffusers listo para usar; requiere que el integrador orqueste transformer, encoder y VAE.
- Los 4,14 GiB combinados superan el espacio de direcciones wasm de 4 GiB si se mantienen simultáneamente en memoria; un cargador en navegador debe gestionar el ciclo de vida y liberar pesos durante la subida a GPU. El tamaño de los archivos no equivale al pico de memoria.
- El text encoder conserva solo las primeras 27 capas y omite la normalización final y la cabeza de lenguaje; el VAE contiene únicamente el decoder. No son componentes completos.
- La calibración GPTQ se hizo con prompts truncados a 64 tokens, lo que puede limitar la fidelidad en prompts largos.
- No hay datos sobre sesgos, riesgo de alucinación visual, idiomas soportados ni restricciones adicionales de uso comercial más allá de la licencia Apache 2.0.
- El modelo base no documenta su proceso de entrenamiento en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/tract-nnef/bonsai-image-ternary-4B-nnef
- Modelo base: https://huggingface.co/prism-ml/bonsai-image-ternary-4B-unpacked
- Dataset de calibración: https://huggingface.co/datasets/Gustavosta/Stable-Diffusion-Prompts
- Paper de referencia (arXiv 2210.17323): https://arxiv.org/abs/2210.17323
