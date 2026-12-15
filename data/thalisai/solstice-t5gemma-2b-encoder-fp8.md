# ThalisAI/solstice-t5gemma-2b-encoder-fp8

## Resumen

`ThalisAI/solstice-t5gemma-2b-encoder-fp8` es una cuantización en fp8 de solo pesos del codificador (encoder) del modelo `google/t5gemma-2b-2b-ul2`, publicada por ThalisAI como componente de su modelo de generación de pixel art Solstice 62M. Se trata de un encoder de texto derivado de la familia T5Gemma de Google, pensado para convertir descripciones textuales en representaciones internas que alimentan un modelo de difusión de imágenes. El repositorio contiene únicamente el encoder; el decoder del modelo original no está incluido.

El interés del artefacto es de eficiencia: reduce el peso del encoder de 11,2 GB (fp32, encoder y decoder) a un único fichero `model_fp8.safetensors` de 2,62 GB, y el uso de VRAM de 9,82 GB en fp32 a 2,44 GB, con una pérdida de fidelidad medida del 96,9% de solapamiento de silueta respecto al encoder fp32 en la tarea concreta de generación de sprites. No aporta ganancia de velocidad porque las activaciones se calculan en bf16 o fp32; es una cuantización weight-only orientada a ahorro de memoria y de descarga.

El modelo está registrado con pipeline `feature-extraction` y librería `transformers`, y se distribuye bajo los términos de licencia Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5Gemma (encoder T5Gemma-2b, derivado de google/t5gemma-2b-2b-ul2); solo encoder, sin decoder |
| Parametros totales | 2b (según el modelo base google/t5gemma-2b-2b-ul2); peso del fichero fp8: 2,62 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp8 weight-only (float8_e4m3fn con escala bf16 por fila de salida); el modelo base está disponible en fp32 y bf16 |
| Idiomas soportados | no disponible |
| Licencia | gemma (Gemma Terms of Use y Gemma Prohibited Use Policy) |
| Formato de pesos | safetensors (`model_fp8.safetensors`), metadata de formato `solstice-fp8-rows` |

## Arquitectura y entrenamiento

El modelo es la mitad encoder de `google/t5gemma-2b-2b-ul2`, un modelo de la familia T5Gemma de Google que combina la arquitectura encoder-decoder de T5 con el tokenizador y los componentes de Gemma. El repositorio de ThalisAI no reentrena el modelo: parte de los pesos del encoder original y aplica una cuantización weight-only a fp8. Cada capa lineal y de embedding almacena `<module>.weight` como `float8_e4m3fn` y `<module>.weight_scale` como una escala bf16 por fila de salida, de modo que el peso efectivo es `weight × weight_scale`. El resto de tensores (norms, biases) conserva su dtype original.

No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo fases de RLHF o DPO; esos detalles corresponden al modelo base `google/t5gemma-2b-2b-ul2` y no están documentados en la información proporcionada. La innovación técnica del artefacto es el esquema de cuantización por filas (`solstice-fp8-rows`), que permite cargar el fichero directamente sin paso de conversión y reduce el tiempo de carga de 8,7 s (conversión al vuelo) a 1,8 s. Las activaciones se calculan en bf16 (CUDA) o fp32 (CPU), por lo que no hay aceleración de inferencia, solo menor huella de memoria.

## Capacidades

- Codificación de texto: transforma prompts en representaciones internas para condicionar un modelo de generación de imágenes (Solstice 62M).
- Extracción de características: pipeline declarado `feature-extraction`.
- Integración con modelos de difusión de pixel art: es el text encoder del modelo `ThalisAI/solstice-62m-pixel-art`.
- Ejecución en CUDA (cómputo en bf16) y en CPU (cómputo en fp32).
- Carga directa con `transformers` sin conversión previa, usando PyTorch 2.1 o superior y una versión de safetensors compatible con `F8_E4M3`.
- Compatibilidad con ComfyUI mediante el nodo `Solstice T5Gemma-2b fp8` de Pixel Art Nodes.
- No incluye decoder, por lo que no genera texto de forma autónoma.
- Soporte de tool calling, agentes, visión o audio: no disponible.

## Casos de uso

- Generación de sprites y pixel art condicionada por texto: el encoder convierte la descripción (por ejemplo, "a knight in silver armour holding a sword, facing left") en embeddings que alimentan el modelo Solstice 62M; su reducida huella de 2,44 GB permite ejecutarlo junto al modelo de difusión en GPUs con VRAM limitada.
- Despliegue en ComfyUI: mediante Pixel Art Nodes, el nodo `Solstice T5Gemma-2b fp8` carga el encoder en flujos de trabajo de generación de imágenes, con descarga automática activando `allow_download`.
- Prototipado en equipos con poca VRAM: al reducir el encoder de 9,82 GB (fp32) a 2,44 GB, permite probar pipelines de text-to-image en GPUs de gama media donde el encoder original no cabría junto al modelo de difusión.
- Distribución y empaquetado de modelos: el fichero único de 2,62 GB frente a los 11,2 GB del repositorio original facilita incluir el encoder en contenedores, artefactos de despliegue o réplicas locales con menor coste de descarga.
- Evaluación comparativa de cuantizaciones: el repositorio documenta métricas de fidelidad (solapamiento de silueta del 96,9% y diferencia de color de 7,4 sobre 255 frente a fp32), lo que lo convierte en un caso de referencia para medir el impacto de fp8 en un encoder de texto.
- Integración en pipelines de inferencia con `transformers`: al mantener los nombres de state-dict ordinarios y el tokenizador de Gemma sin modificar, puede cargarse en código Python existente que espere un encoder T5Gemma, sustituyendo la versión fp32 o bf16.
- Uso en CPU para pruebas sin GPU: el modelo funciona en CPU con cómputo en fp32, adecuado para validación de pipelines o entornos de desarrollo sin acelerador.

## Benchmarks y rendimiento

Los datos publicados por el autor miden la fidelidad del encoder en la generación de sprites con Solstice 62M Regular (30 pasos Heun, guidance 4, 16 captions en dos bloques de semilla, en una RTX PRO 5000 Blackwell):

| Encoder | Memoria GPU | Tiempo de carga | Solapamiento de silueta | Diferencia de color (de 255) |
|---|---|---|---|---|
| T5Gemma-2b fp32 | 9,82 GB | 5,5 s | referencia | referencia |
| T5Gemma-2b bf16 | 4,87 GB | 2,3 s | 98,4% | 4,0 |
| T5Gemma-2b fp8, convertido al cargar | 2,44 GB | 8,7 s | 96,9% | 7,4 |
| Este fichero (fp8) | 2,44 GB | 1,8 s | 96,9% | 7,4 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM para el encoder: 2,44 GB en fp8, frente a 4,87 GB en bf16 y 9,82 GB en fp32.
- GPU recomendadas: el autor reporta mediciones en una RTX PRO 5000 Blackwell; no se especifican otras GPU recomendadas.
- Cabe en GPU de consumo: sí, con 2,44 GB de VRAM para el encoder, aunque debe sumarse la memoria del modelo de difusión asociado (Solstice 62M).
- Opciones de despliegue: `transformers` (con PyTorch 2.1 o superior y safetensors con soporte de `F8_E4M3`), el script `generate.py` de Solstice 62M con `--text-encoder t5gemma-fp8` o `--text-encoder path/to/folder --text-encoder-dtype fp8`, y ComfyUI mediante Pixel Art Nodes.
- Latencia y throughput: no se publican cifras de latencia ni throughput de inferencia; solo tiempos de carga (1,8 s para este fichero, 8,7 s para la conversión al vuelo, 2,3 s en bf16 y 5,5 s en fp32).
- Cómputo: CUDA en bf16 y CPU en fp32; no hay ganancia de velocidad respecto a bf16 porque solo los pesos están en fp8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Memoria GPU (encoder) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThalisAI/solstice-t5gemma-2b-encoder-fp8 | 2b (encoder) | no disponible | 2,44 GB | gemma | Hugging Face |
| google/t5gemma-2b-2b-ul2 (fp32, encoder y decoder) | 2b + 2b | no disponible | 9,82 GB (encoder) | gemma | Hugging Face |
| google/t5gemma-2b-2b-ul2 (bf16) | 2b + 2b | no disponible | 4,87 GB (encoder) | gemma | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base documentadas en la información proporcionada; no se dispone de datos de otros encoders comparables.

## Limitaciones y advertencias

- La cuantización fp8 altera algunos píxeles: los sprites conservan sujeto y composición, pero difiere un pequeño porcentaje de píxeles de silueta y algunos tonos, aproximadamente el doble que la diferencia entre bf16 y fp32.
- Solo los pesos están en fp8; las activaciones se calculan en bf16 o fp32, por lo que no hay mejora de velocidad, solo menor memoria y menor tamaño de descarga.
- Para obtener la mayor fidelidad respecto a las condiciones de entrenamiento del modelo se recomienda usar el encoder fp32 o bf16.
- El repositorio no incluye el decoder: no sirve para generación de texto autónoma, solo como encoder.
- Requiere PyTorch 2.1 o superior y una versión de safetensors compatible con `F8_E4M3`.
- Licencia Gemma: el uso está sujeto a los Gemma Terms of Use y a la Gemma Prohibited Use Policy, con obligaciones específicas para uso comercial y redistribución.
- No se dispone de información sobre idiomas soportados, sesgos conocidos, riesgo de alucinación ni longitud de contexto.
- El modelo está orientado a un caso de uso concreto (text encoder de Solstice 62M); su comportamiento fuera de ese pipeline no está documentado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ThalisAI/solstice-t5gemma-2b-encoder-fp8
- Modelo base: https://huggingface.co/google/t5gemma-2b-2b-ul2
- Modelo de imagen asociado (Solstice 62M): https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Nodos de ComfyUI (Pixel Art Nodes): https://github.com/thalismind/comfyui-pixel-art-nodes
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
