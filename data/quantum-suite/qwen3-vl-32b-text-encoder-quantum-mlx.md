# quantum-suite/Qwen3-VL-32B-Text-Encoder-Quantum-MLX

## Resumen

Qwen3-VL-32B-Text-Encoder-Quantum-MLX es una conversión cuantizada en formato MLX del codificador de texto del modelo Qwen3-VL-32B-Instruct, publicada por el usuario quantum-suite para su uso dentro de Quantum Suite en Apple Silicon. No se trata de un modelo de chat ni de generación de texto: el repositorio contiene únicamente la parte lingüística del modelo original (tabla de embeddings y capas decodificadoras 0-50 de 64), sin `lm_head`, sin norma final y sin torre de visión. Su función es producir estados ocultos que alimentan el transformer de difusión de MiniMax H3, un modelo de generación de imagen y vídeo.

La relevancia de esta ficha es acotada: el artefacto es un componente interno de un pipeline de generación visual, no un modelo autónomo. Los pesos del codificador de texto de MiniMax H3 son idénticos byte a byte a los del Qwen3-VL-32B-Instruct correspondiente, por lo que la conversión se realiza desde el repositorio de Qwen. El resultado son tres variantes cuantizadas (8, 6 y 4 bits) con tamaños de 27,98 GB, 21,76 GB y 15,54 GB respectivamente, todas ellas con una recomendación de 32 GB de memoria unificada para su carga.

La licencia es Apache-2.0, heredada del modelo base, y el repositorio completo ocupa 65,3 GB. No es una publicación oficial de Qwen ni de Alibaba Cloud, y no es intercambiable con PyTorch ni con transformers: está diseñado para cargarse a través de Quantum Image Studio mediante su almacén de modelos compartido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decodificador (solo capas 0-50 de 64 del LM de Qwen3-VL-32B-Instruct), sin torre de visión ni `lm_head` |
| Parametros totales | No disponible (el repositorio no declara el recuento; el modelo base Qwen3-VL-32B-Instruct tiene 32B nominales, pero aquí solo se conserva un subconjunto de capas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | MLX affine, group size 64: 8 bits (q8), 6 bits (q6) y 4 bits (q4); embeddings y vectores de norma en bfloat16 sin cuantizar |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors empaquetados en MLX (pesos `uint32` + escalas y sesgos `bfloat16`), con manifiesto `quantum-model.json` por variante |

## Arquitectura y entrenamiento

El artefacto deriva del transformer decodificador de Qwen3-VL-32B-Instruct, del que se conservan la tabla de embeddings de tokens y las capas decodificadoras 0 a 50. Se han eliminado las capas 51 a 63, la norma final, el `lm_head` y toda la torre de visión (`model.visual.*`). Los shards 12 a 14 del repositorio original no se utilizan. Los tensores conservados proceden de los shards 1 a 11 y mantienen los nombres originales, con los tensores `.scales` y `.biases` añadidos junto a cada peso cuantizado.

La cuantización aplicada es MLX affine con group size 64 sobre cada peso 2-D cuya dimensión de entrada es divisible por 64, lo que cubre todas las proyecciones de atención y MLP. La tabla de embeddings y los vectores de norma se almacenan en bfloat16 sin cuantizar. Los pesos se reempaquetaron en 6, 5 y 4 shards para q8, q6 y q4 respectivamente, más un nuevo índice. Los ficheros `config.json`, `tokenizer.json`, `tokenizer_config.json`, `vocab.json` y `merges.txt` son idénticos byte a byte a los del upstream. No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO, ya que esta ficha describe una conversión, no un entrenamiento.

## Capacidades

- Extracción de features: genera estados ocultos a partir de texto para alimentar el transformer de difusión de MiniMax H3.
- No genera texto: carece de `lm_head` y de norma final, por lo que no puede producir tokens de salida.
- No procesa imágenes: la torre de visión fue eliminada en la conversión.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni modo thinking.
- Capacidades multilingües: no disponibles en la informacion proporcionada (dependen del tokenizador heredado de Qwen3-VL).
- Uso previsto exclusivamente como codificador de texto dentro del pipeline de Quantum Image Studio.

## Casos de uso

- Generación de imagen con MiniMax H3 en Apple Silicon: el codificador transforma el prompt de texto en estados ocultos que el transformer de difusión consume para producir la imagen; es su función nativa y el único uso soportado por el autor.
- Generación de vídeo con MiniMax H3: mismo rol de codificador de texto dentro del pipeline de vídeo, aprovechando la ventana de contexto del modelo base para prompts largos y descriptivos.
- Despliegue local en equipos con memoria unificada de 32 GB: la variante q4 (15,54 GB) permite cargar el codificador junto con otros componentes del pipeline en un Mac con Apple Silicon.
- Experimentación con cuantización MLX: las tres variantes (8, 6 y 4 bits) permiten comparar la fidelidad de los estados ocultos frente al coste de memoria en un mismo hardware.
- Integración en flujos de trabajo de Quantum Suite: instalación a través del almacén de modelos compartido de Quantum Image Studio, con verificación de integridad mediante los SHA-256 del manifiesto.
- Investigación sobre pipelines de difusión texto-a-imagen/vídeo: útil para estudiar cómo un codificador de texto derivado de un VLM afecta a la generación visual, sustituyendo el codificador por defecto.
- No es adecuado para atención al cliente, generación de código, matemáticas ni ninguna tarea de generación de texto, al carecer de cabeza de salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria unificada recomendada por el autor: 32 GB para cualquiera de las tres variantes (q8, q6 y q4).
- Tamaño del codificador de texto por variante: q8 27,98 GB, q6 21,76 GB, q4 15,54 GB; el tokenizador compartido añade 0,01 GB.
- Hardware objetivo: Apple Silicon con MLX; no se mencionan GPU NVIDIA ni AMD.
- Cabe en equipos consumer Apple con 32 GB de memoria unificada o superior (por ejemplo, Mac Studio o MacBook Pro con chip M-series de gama alta).
- Opciones de despliegue: exclusivamente a través de Quantum Image Studio (Quantum Suite) mediante su almacén de modelos compartido; no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Uso |
|---|---|---|---|---|---|
| Qwen3-VL-32B-Text-Encoder-Quantum-MLX (este) | Subconjunto de 32B (capas 0-50) | No disponible | MLX safetensors cuantizado | Apache-2.0 | Codificador de texto para MiniMax H3 |
| Qwen/Qwen3-VL-32B-Instruct | 32B | No disponible | Safetensors PyTorch | Apache-2.0 | Modelo completo multimodal, chat y generación |
| MiniMaxAI/MiniMax-H3 | No disponible | No disponible | No disponible | No disponible | Generación de imagen y vídeo |

La comparación directa con otros codificadores de texto para modelos de difusión no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de generación de texto: carece de `lm_head` y de norma final, por lo que cualquier intento de usarlo como chat o completado fallará.
- No procesa imágenes: la torre de visión fue eliminada, pese a derivar de un modelo VL.
- Solo conserva 51 de las 64 capas decodificadoras, lo que degrada la representación respecto al modelo original completo.
- No es una publicación oficial de Qwen ni de Alibaba Cloud; es una conversión de terceros y su soporte depende de quantum-suite.
- No es compatible con PyTorch ni con transformers; para esos entornos debe usarse el modelo original Qwen/Qwen3-VL-32B-Instruct.
- Depende de Quantum Image Studio y del pipeline de MiniMax H3; sin el transformer y el VAE de H3 (no incluidos en este repositorio) el artefacto no es funcional.
- La cuantización a 4 y 6 bits puede introducir desviaciones en los estados ocultos que afecten a la calidad de la generación visual; no se han publicado métricas al respecto.
- Riesgo de sesgos y alucinaciones: no evaluable en este artefacto, ya que no genera texto; los sesgos heredados del modelo base podrían manifestarse en las imágenes o vídeos generados.
- Licencia Apache-2.0 permite uso comercial, pero debe verificarse la licencia y los términos del pipeline completo de MiniMax H3 antes de desplegar en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/quantum-suite/Qwen3-VL-32B-Text-Encoder-Quantum-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Repositorio MiniMax H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Conversor Quantum Image Studio: https://github.com/exalandru/Quantum-Image-Studio
- Paper Qwen3-VL (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
- Paper Qwen2.5-VL (arXiv:2502.13923): https://arxiv.org/abs/2502.13923
- Paper Qwen2-VL (arXiv:2409.12191): https://arxiv.org/abs/2409.12191
- Paper Qwen-VL (arXiv:2308.12966): https://arxiv.org/abs/2308.12966
