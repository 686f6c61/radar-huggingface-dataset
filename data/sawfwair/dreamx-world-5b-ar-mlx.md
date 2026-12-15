# Sawfwair/DreamX-World-5B-AR-MLX

## Resumen

DreamX-World-5B-AR-MLX es la conversión a formato MLX en BF16 del modelo autoregresivo DreamX-World-5B, un world model de generación de vídeo a partir de imagen (image-to-video) desarrollado por el DreamX Team. El checkpoint original se distribuye en GD-ML/DreamX-World-5B y esta variante lo adapta para el runtime nativo Swift/MLX de mere.run sobre Apple Silicon.

El modelo es un transformer causal de 5.283.110.592 parámetros que, partiendo de una imagen inicial, texto y movimientos de cámara, genera clips de vídeo sucesivos de forma autoregresiva. Incluye atención de cámara aprendida en los 30 bloques del transformer, lo que permite control explícito del movimiento de cámara durante la generación. La conversión no añade entrenamiento: redondea los pesos FP32 originales a BF16 y reordena los tensores al layout del runtime.

Es relevante porque traslada un world model interactivo de 5B al ecosistema Apple Silicon con un formato de pesos compacto (10,6 GB frente a los 21,1 GB del checkpoint upstream), aunque con requisitos de memoria unificada elevados (64 GB mínimo, 128 GB recomendado).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal autoregresivo con atención de cámara aprendida en 30 bloques |
| Parámetros totales | 5.283.110.592 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 (conversión desde FP32 mediante round-to-nearest, ties-to-even) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX, BF16) |

## Arquitectura y entrenamiento

El modelo es un transformer causal autoregresivo que genera clips de vídeo sucesivos condicionados por una imagen de partida, texto y movimientos de cámara. El checkpoint contiene el transformer completo, con 1.125 tensores y 300 tensores dedicados a atención de cámara distribuidos en los 30 bloques, lo que habilita el control explícito del movimiento de cámara en cada paso de generación.

La conversión a MLX no implicó entrenamiento adicional: el script de conversión redondea los pesos FP32 a BF16, mapea los nombres de embedding, proyección y feed-forward al layout del runtime y aplana la proyección de parches. El modelo depende de componentes externos de Wan2.2-TI2V-5B (tokenizer, encoder UMT5 y VAE), distribuidos por separado. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de vídeo a partir de imagen (image-to-video) de forma autoregresiva, produciendo clips sucesivos.
- Control de movimiento de cámara mediante atención de cámara aprendida en los 30 bloques.
- Condicionamiento por texto para guiar la generación.
- Generación de escenas interactivas tipo world model, con continuidad entre clips.
- No se dispone de información sobre tool calling, function calling, capacidades de agentes, multilingüismo ni modos de razonamiento.

## Casos de uso

- Prototipado de world models en Apple Silicon: desarrolladores que quieran experimentar con generación de vídeo interactiva localmente en equipos Mac con memoria unificada alta (64 GB mínimo), sin depender de GPUs NVIDIA.
- Previsualización de movimientos de cámara para cine y animación: el modelo permite generar clips con movimientos de cámara controlados a partir de una imagen fija, útil para storyboards animados o previsualizaciones rápidas.
- Generación de vídeo interactivo para demos y experiencias web: integrado mediante la API HTTP loopback de mere.run, puede servir escenas que responden a entradas de texto y cámara en tiempo de ejecución.
- Investigación en modelos generativos de vídeo: la conversión permite reproducir y analizar el comportamiento del transformer causal de DreamX en un runtime MLX, facilitando experimentos de ablación sobre la atención de cámara.
- Creación de contenido para redes y publicidad: generación de clips cortos a partir de una imagen de producto con movimientos de cámara que aportan dinamismo, siempre que se acepte la posible deriva entre clips.
- Evaluación de pipelines image-to-video: como referencia para comparar calidad y coherencia temporal frente a otros modelos de la misma categoría en un entorno local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 64 GB de memoria unificada como mínimo y 128 GB recomendado, según el catálogo de mere.run.
- GPU recomendadas: Apple Silicon con memoria unificada de 64 GB o más (Mac Studio, MacBook Pro de gama alta); no aplica a GPUs NVIDIA en esta variante MLX.
- Cabe en consumer GPU: no en GPUs de consumo convencionales; requiere Apple Silicon con memoria unificada elevada.
- Opciones de despliegue: runtime mere.run (`mere.run world serve`), que requiere también los componentes de Wan2.2 TI2V 5B MLX (tokenizer, encoder UMT5 y VAE) en un segundo directorio raíz.
- Latencia y throughput estimados: no disponibles.
- Tamaño en disco: 10,6 GB para el checkpoint convertido (frente a 21,1 GB del upstream FP32).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| DreamX-World-5B-AR-MLX | 5.283.110.592 | no disponible | MIT | safetensors MLX BF16 | Hugging Face (Sawfwair) |
| DreamX-World-5B (upstream) | 5.283.110.592 | no disponible | MIT | safetensors FP32 | Hugging Face (GD-ML) |
| Wan2.2-TI2V-5B | no disponible | no disponible | Apache 2.0 | no disponible | Hugging Face (Wan-AI) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Las escenas generadas pueden derivar (drift) a lo largo de los movimientos de cámara, según advierte el autor.
- El layout de pesos es específico de mere.run; no es directamente compatible con otros runtimes MLX sin adaptación.
- Requiere componentes externos de Wan2.2-TI2V-5B (tokenizer, encoder UMT5 y VAE) distribuidos por separado; el servidor necesita ambas raíces al arrancar.
- Requisitos de memoria unificada muy altos (64 GB mínimo, 128 GB recomendado), lo que excluye la mayoría de equipos consumer.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgos de alucinación específicos.
- Licencia MIT para el checkpoint DreamX; el modelo base Wan2.2-TI2V-5B está bajo Apache 2.0, por lo que deben respetarse ambas licencias en uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria conocida.

## Enlaces

- Hugging Face: https://huggingface.co/Sawfwair/DreamX-World-5B-AR-MLX
- Modelo base upstream: https://huggingface.co/GD-ML/DreamX-World-5B
- Wan2.2-TI2V-5B: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Wan2.2 TI2V 5B MLX: https://huggingface.co/SceneWorks/wan2.2-ti2v-5b-mlx
- Paper: https://arxiv.org/abs/2606.16993
- Guía del runtime world: https://github.com/sawfwair/mere-run/blob/main/docs/runtime/world.md
- Script de conversión: https://github.com/sawfwair/mere-run/blob/a7542a8429b05505023aeab761f5c675314ef520/scripts/model-conversion/convert_dreamx_ar_checkpoint.py
