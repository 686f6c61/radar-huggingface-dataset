# SceneWorks/minimax-h3-candle

## Resumen

MiniMax-H3 Candle es una redistribución cuantizada de MiniMax-H3, un modelo generativo de vídeo con audio desarrollado por MiniMax. El repositorio, publicado por SceneWorks, no contiene pesos nuevos sino dos niveles de cuantización (q4 y q8) de los transformadores de difusión y del codificador de texto del modelo original, empaquetados en un formato de bloques GGML que el runtime Candle de Hugging Face carga directamente. El objetivo es hacer viable la inferencia local de un modelo de gran tamaño en Windows y Linux sin depender del stack de PyTorch.

La relevancia de esta ficha es acotada: se trata de un artefacto de conversión con cero descargas y cero likes en el momento de la consulta, no de un modelo entrenado por SceneWorks. La arquitectura subyacente es un transformer de difusión (DiT) con particiones para text-to-video con audio (t2va) y para flujo con imagen de referencia (fl2va/Ref2VA), condicionado por un codificador Qwen3-VL-32B. El repositorio ocupa 166,6 GB e incluye únicamente los bloques cuantizados, no los VAE ni el tokenizer.

La ficha describe por tanto el contenido efectivamente publicado: los tiers cuantizados, el formato binario de los pesos, la licencia heredada del modelo base y las limitaciones derivadas de la ausencia de documentación de benchmarks, idiomas y parámetros totales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (DiT) para generacion de video con audio, con codificador de texto Qwen3-VL-32B |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_1 (20 bytes por 32 pesos) y Q8_0 (34 bytes por 32 pesos), en formato GGML |
| Idiomas soportados | no disponible |
| Licencia | MiniMax H3 Community License Agreement (modelo base); el codificador de texto Qwen3-VL-32B-Instruct es Apache-2.0 |
| Formato de pesos | safetensors con tensores U8 que contienen bloques GGML crudos; layout compatible con Candle |
| Tamano del repositorio | 166,6 GB |
| Pipeline | text-to-video |
| Modelo base | MiniMaxAI/MiniMax-H3 |
| Componentes incluidos | `q4/transformer/`, `q4/transformer_ref/`, `q4/text_encoder/`, `q8/transformer/`, `q8/transformer_ref/`, `q8/text_encoder/` |
| Componentes excluidos | VAE, tokenizer y documentos `FL2VA/` (deben tomarse del repositorio upstream) |

## Arquitectura y entrenamiento

El modelo subyacente es MiniMax-H3, un generador de vídeo con audio basado en difusión. El repositorio distribuye dos particiones del transformer de difusión: una para text-to-video con audio (t2va) y otra para flujo con imagen de referencia (fl2va/Ref2VA). La condicionación textual la aporta Qwen3-VL-32B, un modelo de lenguaje y visión de 32 mil millones de parámetros, aquí también cuantizado. No se proporciona información sobre el número de parámetros del DiT, los datos de entrenamiento, el número de tokens vistos ni si hubo etapas de RLHF o DPO.

La innovación técnica de este repositorio no está en el entrenamiento sino en el empaquetado: cada proyección lineal cuantizada se almacena como un único tensor `U8` con forma `[out, in / 32, block_bytes]` que contiene bloques GGML en crudo. Las normas, sesgos y cabezas de entrada/salida en float32 conservan su precisión original, y cada `config.json` declara `"quantization": {"bits": 4 | 8, "storage": "ggml"}`. La conversión parte de los tiers afines a MLX de SceneWorks/minimax-h3-mlx en la revisión `137ce668c55a20bc0935fd1cf2a3de8448abb7f4`: el tier q4 es sin pérdidas respecto a ese origen salvo el redondeo de escalas y mínimos a f16, mientras que el q8 recuantiza la rejilla afín de 8 bits a Q8_0.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) con pista de audio asociada, según la partición t2va.
- Generación condicionada por imagen de referencia (Ref2VA) mediante la partición fl2va.
- Condicionación textual y multimodal a través del codificador Qwen3-VL-32B.
- Carga nativa en el runtime Candle sobre Windows y Linux.
- Selección entre dos niveles de cuantización (q4 y q8) según el equilibrio deseado entre tamaño y fidelidad.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso ni modo thinking.

## Casos de uso

- Prototipado local de generación de vídeo con audio: el tier q4 permite ejecutar el DiT en Candle sobre estaciones de trabajo Windows o Linux sin convertir los pesos a otro formato, lo que reduce el tiempo de puesta en marcha.
- Integración en aplicaciones de escritorio: al cargarse directamente en Candle, los bloques GGML pueden incorporarse a herramientas nativas de escritorio que ya usan ese runtime, evitando una dependencia de PyTorch.
- Evaluación comparativa de cuantización: disponer de q4 y q8 del mismo modelo permite medir la degradación perceptual del vídeo generado entre ambos tiers con idéntico pipeline.
- Generación de clips condicionados por imagen de referencia: la partición fl2va sirve para producir vídeo a partir de una imagen dada, útil en previsualización de producto o animación de storyboards.
- Investigación en eficiencia de inferencia: el formato de bloques crudos con cabezas en float32 facilita estudiar el impacto de la cuantización solo en las proyecciones lineales.
- Despliegue en entornos con restricciones de memoria: el tier q4 reduce el espacio ocupado frente a los pesos originales, lo que permite alojar el modelo en máquinas con menos VRAM que las necesarias para el modelo completo.
- Reproducción de resultados del ecosistema MLX: al derivarse de los tiers afines a MLX, permite contrastar la salida entre el runtime MLX y Candle sobre los mismos pesos de partida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repositorio completo ocupa 166,6 GB, pero ese tamaño incluye simultáneamente los tiers q4 y q8 y el codificador de texto; la VRAM necesaria para inferencia depende del tier elegido y de la partición cargada.
- GPU recomendadas: no disponible. Por el volumen de pesos, se requiere hardware de centro de datos (A100, H100) o GPUs profesionales con memoria amplia; no hay confirmación del autor.
- GPU de consumo: no disponible. El tamaño del repositorio y la presencia de un codificador de 32B sugieren que no cabe en GPUs de consumo convencionales, pero no se aporta una cifra verificable.
- Opciones de despliegue: runtime Candle (soporte nativo del layout); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SceneWorks/minimax-h3-candle | no disponible | no disponible | safetensors con bloques GGML (q4/q8) | MiniMax H3 Community License | Hugging Face, 0 descargas |
| MiniMaxAI/MiniMax-H3 (upstream) | no disponible | no disponible | safetensors originales | MiniMax H3 Community License | Hugging Face |
| SceneWorks/minimax-h3-mlx | no disponible | no disponible | tiers afines a MLX | MiniMax H3 Community License | Hugging Face |

No se dispone de datos de rendimiento ni de parámetros para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El repositorio no incluye los VAE, el tokenizer ni los documentos `FL2VA/`; sin tomarlos del repositorio upstream el modelo no es funcional.
- La licencia MiniMax H3 Community License Agreement restringe el territorio aplicable, impone una política de uso aceptable y limita el uso de las salidas del modelo para mejorar otros modelos de IA. Es obligatorio leer el texto completo antes de cualquier uso comercial.
- El codificador de texto es una copia cuantizada de Qwen3-VL-32B-Instruct, sujeto a Apache-2.0, con condiciones distintas a las del DiT.
- No hay información publicada sobre sesgos, tasas de alucinación visual, idiomas soportados ni comportamiento en dominios específicos.
- El tier q4 introduce redondeo de escalas y mínimos a f16 respecto al origen MLX; el q8 recuantiza desde una rejilla afín, por lo que no es una copia exacta de los pesos originales.
- El repositorio tiene cero descargas y cero likes, sin evidencia de validación por parte de la comunidad.
- No se documentan requisitos de hardware verificados ni latencias, lo que dificulta planificar un despliegue en producción.
- Al ser un artefacto de conversión, cualquier error en los scripts de cuantización se hereda sin que el autor documente pruebas de fidelidad más allá de la afirmación sobre q4.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SceneWorks/minimax-h3-candle
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia del modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- Tiers MLX de origen: https://huggingface.co/SceneWorks/minimax-h3-mlx
- Runtime Candle: https://github.com/huggingface/candle
