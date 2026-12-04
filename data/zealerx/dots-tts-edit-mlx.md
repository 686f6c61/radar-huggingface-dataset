# zealerx/dots.tts.edit-mlx

## Resumen

dots.tts.edit-mlx es una conversión a MLX del modelo dots.tts.edit desarrollado por dots-studio (studio-dots-ai), orientada a la edición de voz sobre audio existente. No se trata de un TTS convencional de texto a voz, sino de un modelo de edición de habla que permite sustituir, insertar o eliminar palabras de una grabación, así como modificar emoción, tono, velocidad y pausas, conservando la identidad de la voz original. La conversión la firma el usuario zealerx y se apoya en el trabajo previo sb1992/dots-tts-mlx.

El modelo está empaquetado para Apple Silicon mediante la librería MLX, lo que permite ejecutarlo sin PyTorch en equipos Mac con chips M-series. El repositorio ocupa 5,2 GB y mantiene en bf16 el LM, el patch encoder y el DiT tal como se publicaron, mientras que el AudioVAE (con weight norm plegada) y el CAM++ se guardan en float32 para preservar la paridad numérica con la versión original.

Es relevante para desarrolladores que necesitan pipelines de posproducción de audio o doblaje en local sobre hardware Apple, sin depender de CUDA ni de infraestructura en la nube. La licencia Apache 2.0 del repositorio facilita su integración, aunque la model card remite a la licencia del modelo original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline de edición de habla con LM, patch encoder, DiT y AudioVAE, más un encoder CAM++ para identidad de voz |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Pesos en bf16 (LM, patch encoder, DiT) y float32 (AudioVAE, CAM++) según la model card; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con remisión a la licencia del modelo original) |
| Formato de pesos | Pesos MLX (librería mlx); no se indica safetensors ni GGUF |
| Frecuencia de salida | 48 kHz |
| Modelo base | dots-studio/dots.tts.edit |
| Repositorio | 5,2 GB |
| Librería | mlx |
| Pipeline | text-to-speech (etiqueta de Hugging Face) |

## Arquitectura y entrenamiento

La model card describe la composición del pipeline: un modelo de lenguaje (LM), un patch encoder, un DiT y un AudioVAE, además de un encoder CAM++ empleado presumiblemente para preservar la identidad del hablante durante la edición. La conversión mantiene el LM, el patch encoder y el DiT en bf16 tal como se publicaron en el modelo original, mientras que el AudioVAE, con la weight norm plegada, y el CAM++ se almacenan en float32. Esta decisión busca que, en float32, una edición con la misma semilla de ruido coincida con la versión PyTorch, según el documento de paridad enlazado por el autor.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo original empleó RLHF o DPO. Tampoco se detallan innovaciones como decodificación especulativa o atención lineal. La conversión se realizó con la herramienta speech-mlx del propio autor y funciona sin PyTorch en tiempo de inferencia.

## Capacidades

- Edición de habla sobre audio existente: sustitución de palabras, inserción y borrado dentro de una transcripción alineada con el audio fuente.
- Modificación de atributos prosódicos: emoción, tono, velocidad y pausas.
- Preservación de la identidad de voz mediante el encoder CAM++.
- Salida de audio a 48 kHz.
- Ejecución nativa en Apple Silicon a través de MLX, sin dependencia de PyTorch.
- Paridad numérica con la implementación PyTorch original en float32 con la misma semilla de ruido.
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada distinto del propio audio a editar.
- Capacidades multilingües: no disponible.

## Casos de uso

- Posproducción de pódcast: corregir una palabra mal pronunciada o un lapsus sin regrabar la toma completa, sustituyendo el fragmento por la transcripción editada y conservando la voz del locutor.
- Doblaje y localización: ajustar pausas y velocidad de una locución para encajar con la duración de un vídeo, modificando únicamente los tramos necesarios.
- Corrección de audiolibros: eliminar repeticiones o insertar frases olvidadas en una narración larga manteniendo el tono y la emoción originales.
- Prototipado de contenido en Mac: iterar sobre variantes de una locución (tono más grave, ritmo más lento) en un portátil con chip M-series, sin acceso a GPUs CUDA.
- Investigación en edición de voz: comparar resultados frente a la implementación PyTorch gracias a la paridad documentada en float32, útil para reproducibilidad experimental.
- Generación de variantes emocionales: producir distintas versiones de una misma línea de audio para pruebas A/B en publicidad o vídeo, cambiando solo la emoción del fragmento seleccionado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica cualitativa aportada es la paridad numérica con la versión PyTorch en float32 con la misma semilla de ruido, documentada en docs/PARITY.md.

## Requisitos de hardware

- Hardware objetivo: Apple Silicon (chips M-series) mediante MLX; no se contempla CUDA en esta conversión.
- VRAM estimada: no disponible de forma explícita; el repositorio pesa 5,2 GB, por lo que se necesita memoria unificada suficiente para cargar los pesos en bf16 y float32 según el componente.
- GPU recomendadas: no disponibles; el requisito es un SoC Apple con memoria unificada. No se documentan equivalentes en A100, H100 ni RTX 4090 para esta conversión.
- ¿Cabe en GPU de consumo? La conversión está pensada para Mac; no se indica compatibilidad con GPUs de consumo NVIDIA.
- Opciones de despliegue: paquete speech-mlx con extras `[indextts,dots]` instalado desde el repositorio Git del autor; uso mediante la clase `EditModel` con `from_pretrained`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Licencia | Disponibilidad |
|---|---|---|---|---|
| zealerx/dots.tts.edit-mlx | Edición de habla en MLX | Apple Silicon | Apache 2.0 | Hugging Face, 34 descargas |
| dots-studio/dots.tts.edit | Edición de habla original | PyTorch | Según licencia del original | Hugging Face |
| sb1992/dots-tts-mlx | TTS en MLX (base de la conversión) | Apple Silicon | no disponible | Hugging Face |

No se dispone de datos de parámetros, contexto ni rendimiento de los modelos comparados en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al ser una conversión de un modelo de voz, hereda los sesgos del modelo original, no evaluados aquí.
- Riesgo de alucinación o artefactos en el audio editado: no se aportan métricas de calidad objetivas más allá de la paridad numérica.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingüe.
- La licencia del repositorio es Apache 2.0, pero la model card remite a la licencia del modelo original, que debe revisarse antes de uso comercial.
- Dependencia exclusiva de MLX y Apple Silicon: no hay soporte CUDA ni despliegue en servidores NVIDIA con esta conversión.
- El pipeline está etiquetado como text-to-speech en Hugging Face, pero su función real es edición de habla; conviene no confundir ambos usos.
- Repositorio con muy pocas descargas (34) y sin likes, lo que sugiere poca validación por parte de la comunidad.
- Requiere instalar dependencias desde un repositorio Git, no desde PyPI estable, lo que añade riesgo de reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zealerx/dots.tts.edit-mlx
- Modelo base original: https://huggingface.co/dots-studio/dots.tts.edit
- Repositorio speech-mlx: https://github.com/xiaozealer/speech-mlx
- Documento de paridad: https://github.com/xiaozealer/speech-mlx/blob/main/docs/PARITY.md
- Conversión previa de referencia: sb1992/dots-tts-mlx (enlace no proporcionado en la información disponible)
