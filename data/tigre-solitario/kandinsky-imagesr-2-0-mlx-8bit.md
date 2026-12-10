# tigre-solitario/Kandinsky-ImageSR-2.0-mlx-8bit

## Resumen

Kandinsky-ImageSR-2.0-mlx-8bit es una conversión comunitaria del modelo de superresolución de imágenes Kandinsky ImageSR 2.0 de kandinskylab, adaptada al framework MLX de Apple y cuantizada a 8 bits. El objetivo es hacer viable la ampliación de imágenes en hardware de Apple Silicon, incluyendo dispositivos con memoria unificada limitada como un iPad Pro con 16 GB, donde el modelo original en bfloat16 no cabría con comodidad.

La conversión la firma el usuario tigre-solitario y mantiene el transformer original (50 bloques) con pesos de atención y feed-forward a 8 bits en grupos de 64, además de precalcular la modulación por paso de tiempo en una tabla (`mod_table`) para los 19 pasos de muestreo definidos. El VAE es el de FLUX.1 [schnell] en bfloat16, reordenado al layout de MLX. El repo ocupa 4,4 GB.

Es relevante porque demuestra que un modelo de superresolución de gama alta puede ejecutarse en local en dispositivos Apple sin GPU dedicada, con una pérdida de calidad mínima respecto al original en PyTorch (36,9 dB frente a 37,0 dB en la prueba reportada). No hay información sobre idiomas porque es un modelo de imagen, no de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (50 bloques) con VAE FLUX.1 [schnell] |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | 8 bits, grupo 64 (transformer); bfloat16 (VAE) |
| Idiomas soportados | no disponible (modelo de imagen) |
| Licencia | MIT (transformer), Apache 2.0 (VAE) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo es una adaptación del Kandinsky ImageSR 2.0 original, que emplea un transformer de difusion con 50 bloques para la tarea de superresolución (image-to-image). La conversión a MLX sustituye la atención y las capas feed-forward por versiones cuantizadas a 8 bits con tamaño de grupo 64, y precalcula la modulación dependiente del paso de tiempo en una tabla estática (`mod_table`) para los 19 pasos de muestreo definidos en `config.json`. El VAE asociado es el de FLUX.1 [schnell] de Black Forest Labs, en bfloat16 y con los pesos convolucionales reordenados al layout nativo de MLX.

No se dispone de información sobre el dataset de entrenamiento original, el número de tokens (no aplica en este caso) ni sobre si hubo RLHF o DPO, ya que se trata de un modelo de imagen. La innovación técnica destacable de esta ficha es la propia conversión: el pipeline está pensado para ejecutarse en MLX sobre Apple Silicon, con un consumo máximo de 6,6 GB y tiempos de 60-75 segundos por tesela de 1024 píxeles en un iPad Pro M4 de 16 GB.

## Capacidades

- Superresolución de imágenes (image-to-image) con factor de escala 4x según la prueba reportada por el autor.
- Procesamiento por teselas de 1024 píxeles, lo que permite ampliar imágenes de gran tamaño por partes.
- Control de "creatividad" (parámetro 4 en la prueba del autor) que ajusta el grado de regeneración frente a la fidelidad al original.
- Ejecución local en Apple Silicon mediante MLX, sin dependencia de CUDA.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al ser un modelo exclusivamente de imagen.
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales más allá de la propia imagen de entrada y salida.

## Casos de uso

- Ampliación de fotografías en local en un iPad Pro: el modelo cabe en 16 GB de memoria unificada y procesa teselas de 1024 píxeles en 60-75 segundos, lo que permite flujos de trabajo de retoque fotográfico sin conexión.
- Restauración de imágenes antiguas o de baja resolución: el pipeline image-to-image con factor 4x y control de creatividad permite recuperar detalle en escaneos y fotos históricas.
- Preparación de material gráfico para impresión: ampliar capturas o renders de baja resolución a resoluciones aptas para impresión por teselas.
- Prototipado de pipelines de superresolución en macOS: al estar en MLX, se integra en aplicaciones nativas de Apple sin necesidad de GPU NVIDIA.
- Investigación sobre cuantización de modelos de difusión: la ficha reporta métricas de fidelidad (36,9 dB frente a 37,0 dB del original) que sirven como referencia para estudiar el impacto del 8-bit en tareas de imagen.
- Ampliación de imágenes en entornos con restricciones de privacidad: al ejecutarse en local, no se envían imágenes a servicios externos, lo que es adecuado para material sensible.
- Docencia y demostraciones de modelos de difusión en hardware de consumo: el bajo consumo (6,6 GB pico) facilita su uso en aulas con equipos Apple.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Fidelidad frente al original bfloat16 en PyTorch (prueba del autor, 4x, creatividad 4, cuatro teselas de 1024 px) | 36,9 dB (8-bit) frente a 37,0 dB (sin cuantizar) |
| Diferencia entre el port en float32 y bfloat16 | 35,6 dB |
| Diferencia del build 8-bit frente al port sin cuantizar | 43 dB |
| Tiempo por tesela en iPad Pro M4 (16 GB) | 60-75 s |
| Memoria pico en iPad Pro M4 | 6,6 GB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que se trata de un modelo de imagen y no de texto.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 6,6 GB en pico según la prueba del autor en iPad Pro M4 de 16 GB.
- GPU recomendadas: Apple Silicon (M-series) con al menos 16 GB de memoria unificada; el autor lo valida en iPad Pro M4.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con 16 GB o más; no se reportan pruebas en GPU NVIDIA.
- Opciones de despliegue: MLX (librería nativa de Apple); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: 60-75 segundos por tesela de 1024 píxeles en iPad Pro M4; no se dispone de datos para otros dispositivos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kandinsky-ImageSR-2.0-mlx-8bit | no disponible | no aplica | 36,9 dB frente al original (prueba del autor) | MIT (transformer) / Apache 2.0 (VAE) | Hugging Face (MLX) |
| Kandinsky ImageSR 2.0 (original, PyTorch) | no disponible | no aplica | 37,0 dB (referencia) | MIT (transformer) / Apache 2.0 (VAE) | Hugging Face |
| Otros modelos de superresolución | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de información suficiente para comparar con alternativas concretas de la misma categoría; los datos disponibles solo permiten comparar esta conversión con el modelo base original.

## Limitaciones y advertencias

- El modelo es una conversión comunitaria no oficial; no está respaldado por kandinskylab y puede contener diferencias respecto al original.
- La licencia es MIT para el transformer y Apache 2.0 para el VAE; es necesario conservar los avisos de ambas licencias (`LICENSE`, `LICENSE-APACHE-2.0-VAE`, `NOTICE`) en cualquier redistribución.
- La cuantización a 8 bits introduce una pérdida de fidelidad medible (36,9 dB frente a 37,0 dB), aunque el autor la califica de ruido de redondeo.
- El modelo está pensado exclusivamente para MLX y Apple Silicon; no es directamente utilizable en CUDA, ROCm ni otros backends sin reconversión.
- No hay información sobre sesgos, alucinaciones (en el sentido de artefactos generados) ni limitaciones idiomáticas, al no ser un modelo de texto.
- El rendimiento en dispositivos distintos del iPad Pro M4 no está documentado; los 60-75 s por tesela pueden variar notablemente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tigre-solitario/Kandinsky-ImageSR-2.0-mlx-8bit
- Modelo base: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
- VAE original (FLUX.1 [schnell], Black Forest Labs): no disponible en la información proporcionada
- Paper, blog o demo del modelo original: no disponible en la información proporcionada
