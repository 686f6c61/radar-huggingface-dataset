# octamap/siglip

## Resumen

SigLIP 2 es una familia de codificadores vision-lenguaje desarrollada por Google (Tschannen et al., 2025) que mejora el modelo SigLIP original en comprension semantica, localizacion y caracteristicas densas. El repositorio `octamap/siglip` no contiene los pesos originales, sino una conversion de tres variantes de SigLIP 2 (base-patch16-224, large-patch16-256 y so400m-patch16-384) al formato consumible por el crate de Rust `siglip`, con motores MLX para Apple Silicon y ONNX Runtime para el resto de plataformas.

La conversion preserva las dos torres del modelo (vision y texto) sin cambios funcionales, pero reorganiza los pesos: las tablas de embeddings de tokens se cuantizan a int8 simetrico con escalas float32 cada 64 valores, mientras que las torres se exportan en float16 (MLX) o float32 con pesos grandes en float16 (ONNX). El objetivo es permitir inferencia local de clasificacion zero-shot de imagenes y calculo de embeddings imagen-texto sin depender de PyTorch ni de `transformers`.

El modelo es relevante para desarrolladores que necesitan un encoder vision-lenguaje ligero, con licencia Apache 2.0, ejecutable en hardware consumer (incluido Apple Silicon via MLX) y con una API de inferencia simplificada: logits = coseno(imagen, texto) x escala + sesgo, cuya sigmoide da la probabilidad de que el texto describa la imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de dos torres (vision + texto) tipo SigLIP 2, con pooling head y atencion tipo SigLIP |
| Parametros totales | No disponible de forma explicita; tres variantes: base (D=768), large (D=1024), so400m (D=1152) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Texto truncado a 64 tokens; imagen a 224x224 (base), 256x256 (large) o 384x384 (so400m) |
| Tipos de cuantizacion | Tabla de tokens en int8 simetrico (escala float32 por cada 64 valores); torres en float16 (MLX) o float32 con pesos grandes en float16 (ONNX) |
| Idiomas soportados | No disponible (tokenizer de Gemma; SigLIP 2 es multilingue segun el paper, pero el repo no detalla idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), ONNX (opset 17), tokenizer.json |

## Arquitectura y entrenamiento

SigLIP 2 sigue la arquitectura de dos torres de SigLIP: un encoder de vision tipo ViT con patch embedding de 16x16 y un encoder de texto transformer que consume embeddings de tokens (no ids) del tokenizer de Gemma. La innovacion principal de SigLIP 2 frente a SigLIP es la incorporacion de objetivos de entrenamiento que mejoran la comprension semantica, la localizacion espacial y las caracteristicas densas, segun el paper de Tschannen et al. (2025). El modelo usa una pooling head con un probe constante y una query proyectada una sola vez.

La conversion de `octamap/siglip` no reentrena el modelo: restatea ambas torres a partir de los pesos convertidos y las verifica contra `transformers` en cuatro imagenes y diez prompts, con diferencias de features dentro de 1.4e-4. En ONNX Runtime la desviacion es de coseno 0.999997 respecto al restatement; en MLX (float16) sobre Apple M5, las features de imagen quedan en coseno 0.999997, las de texto (con tabla int8) en 0.9999 y los logits dentro de 0.1. Los pesos ONNX se almacenan en float32 con los grandes en float16, casteados al cargar la sesion para reducir el tamano de descarga a la mitad.

## Capacidades

- Clasificacion zero-shot de imagenes mediante comparacion coseno entre embedding de imagen y embedding de texto.
- Calculo de embeddings imagen-texto alineados en un espacio comun (D=768, 1024 o 1152 segun variante).
- Busqueda y recuperacion imagen-texto (image-text retrieval) por similitud coseno.
- Descripcion de imagenes via puntuacion de probabilidad (sigmoide de logits) para cada texto candidato.
- Soporte multilingue segun el paper de SigLIP 2 (el repo no detalla lista de idiomas).
- Inferencia en Apple Silicon via MLX y en otras plataformas via ONNX Runtime.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un encoder, no un modelo generativo.
- No soporta thinking mode, vision generativa, audio ni agentes.

## Casos de uso

- Clasificacion zero-shot de imagenes en produccion: el modelo puntua cada par imagen-texto con coseno x escala + sesgo y su sigmoide, permitiendo clasificar sin entrenamiento especifico por categoria. Adecuado por su licencia Apache 2.0 y su ejecucion via ONNX Runtime.
- Busqueda semantica de imagenes: indexar embeddings de imagen (D=768/1024/1152) y recuperar por similitud coseno contra embeddings de consultas textuales, usando la variante so400m para mayor calidad o base para menor latencia.
- Moderacion de contenido visual: comparar imagenes contra un conjunto de descripciones de politicas y usar la probabilidad sigmoide para decidir si una imagen coincide con una categoria prohibida.
- Etiquetado automatico de datasets de imagenes: generar embeddings y asignar etiquetas por similitud con textos candidatos, reduciendo el coste de anotacion manual.
- Filtrado de imagenes en pipelines de datos: descartar imagenes que no coincidan con descripciones esperadas usando el umbral de probabilidad, con inferencia local en Apple Silicon via MLX.
- Sistemas de recomendacion visual: calcular embeddings de imagenes de catalogo y de descripciones de usuario para recomendar productos por similitud semantica.
- Verificacion de alineacion imagen-texto en control de calidad: detectar pares imagen-texto mal emparejados en datasets o catalogos usando la puntuacion de probabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio solo reporta verificaciones de fidelidad de la conversion: features dentro de 1.4e-4 respecto a `transformers`, coseno 0.999997 en ONNX Runtime, y en MLX sobre Apple M5 coseno 0.999997 (imagen), 0.9999 (texto con tabla int8) y logits dentro de 0.1.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repo ocupa 7.4 GB en total para las tres variantes; cada variante individual pesa entre ~0.7 GB (base) y ~2.5 GB (so400m) sumando torres y tabla de tokens.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4/M5) via MLX; cualquier GPU compatible con ONNX Runtime (CUDA, DirectML, CoreML) para el resto.
- Cabe en GPU consumer: si, las tres variantes caben en GPUs consumer con suficiente memoria; la variante base es la mas ligera.
- Opciones de despliegue: crate `siglip` de Rust con backend MLX (Apple Silicon) u ONNX Runtime (otras plataformas).
- Latencia y throughput: no disponibles; el repo solo reporta precision numerica, no tiempos.

## Comparativa con modelos similares

| Modelo | Parametros / dimension | Contexto texto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| octamap/siglip (base) | D=768, imagen 224 | 64 tokens | Apache 2.0 | safetensors MLX, ONNX | Hugging Face |
| octamap/siglip (large) | D=1024, imagen 256 | 64 tokens | Apache 2.0 | safetensors MLX, ONNX | Hugging Face |
| octamap/siglip (so400m) | D=1152, imagen 384 | 64 tokens | Apache 2.0 | safetensors MLX, ONNX | Hugging Face |
| google/siglip2-base-patch16-224 | D=768, imagen 224 | 64 tokens | Apache 2.0 | safetensors PyTorch | Hugging Face |
| google/siglip2-large-patch16-256 | D=1024, imagen 256 | 64 tokens | Apache 2.0 | safetensors PyTorch | Hugging Face |
| google/siglip2-so400m-patch16-384 | D=1152, imagen 384 | 64 tokens | Apache 2.0 | safetensors PyTorch | Hugging Face |

La diferencia principal frente a los originales de Google es el formato: `octamap/siglip` ofrece pesos listos para MLX y ONNX Runtime, con tabla de tokens en int8, mientras que los originales requieren PyTorch y `transformers`. Las capacidades y dimensiones son equivalentes.

## Limitaciones y advertencias

- Es un encoder vision-lenguaje, no un modelo generativo: no produce texto libre, solo embeddings y puntuaciones de similitud.
- El texto se trunca a 64 tokens; descripciones mas largas pierden informacion.
- La imagen se redimensiona a S x S (224, 256 o 384) sin recorte, lo que puede distorsionar relaciones de aspecto no cuadradas.
- La tabla de tokens en int8 introduce una desviacion de coseno de hasta 0.9998 en las features de texto; aceptable para la mayoria de usos pero no identica al modelo original.
- No se detalla la lista de idiomas soportados en el repo; el paper de SigLIP 2 indica soporte multilingue, pero conviene validar el idioma concreto antes de produccion.
- Riesgo de sesgo y alucinacion: no documentado en la informacion disponible; al ser un encoder, el riesgo se manifiesta como falsos positivos en la clasificacion, no como texto inventado.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda citar el paper y los modelos base de Google.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni validacion externa.
- La fecha de creacion indicada (2026-12-02) es futura respecto a la informacion habitual; conviene verificar la integridad de los pesos con los SHA-256 publicados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/octamap/siglip
- Modelo base google/siglip2-base-patch16-224: https://huggingface.co/google/siglip2-base-patch16-224
- Modelo base google/siglip2-large-patch16-256: https://huggingface.co/google/siglip2-large-patch16-256
- Modelo base google/siglip2-so400m-patch16-384: https://huggingface.co/google/siglip2-so400m-patch16-384
- Paper SigLIP 2 (Tschannen et al., 2025): no disponible en la informacion proporcionada
- Repositorio del crate `siglip` (Rust): no disponible en la informacion proporcionada
