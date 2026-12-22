# shiwano/vitmatte-gguf

## Resumen

`shiwano/vitmatte-gguf` es una conversion a formato GGUF del modelo ViTMatte-Small (Composition-1k) de HUST-VL, orientada a la libreria `imaging.cpp`. ViTMatte es un modelo de image matting guiado por trimap que adapta un Vision Transformer plano (ViT) preentrenado para separar el primer plano del fondo con precision a nivel de pixel, produciendo un canal alfa de alta calidad. El modelo resuelve el problema clasico del matting: dada una imagen y una trimap (o una mascara binaria expandida mediante un radio de trimap), estimar la opacidad de cada pixel en la region desconocida.

La relevancia de esta ficha concreta es practica: no es un modelo nuevo, sino un empaquetado en GGUF que permite ejecutar ViTMatte-Small fuera de PyTorch, con `imaging.cpp`, mediante una CLI (`imaging-cli`) y sin dependencias de framework de deep learning. El repositorio ocupa unos 0.1 GB y el archivo F16 pesa 67.4 MiB, lo que lo hace muy ligero para despliegue en CPU o GPU de gama baja. La licencia es Apache-2.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) plano adaptado para matting guiado por trimap (ViTMatte) |
| Parametros totales | 30.466.577 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de entrada 512 y 1024 px con embeddings posicionales precomputados) |
| Tipos de cuantizacion | F16 (pesos lineales y convolucionales en F16, resto de tensores en F32) |
| Idiomas soportados | no disponibles (modelo de vision, sin componente de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (generado para imaging.cpp) |

## Arquitectura y entrenamiento

ViTMatte parte de un Vision Transformer plano preentrenado y lo adapta a la tarea de image matting mediante una cabeza de decodificacion ligera que combina caracteristicas del ViT con la informacion de la trimap. El modelo base `hustvl/vitmatte-small-composition-1k` fue entrenado sobre el conjunto Composition-1k, un benchmark estandar de matting que combina imagenes de alta resolucion con fondos compuestos y trimaps. La variante "small" reduce el tamano del ViT para permitir inferencia mas rapida con una perdida de calidad acotada frente a las variantes base y large.

La conversion a GGUF realizada por shiwano pliega las capas de normalizacion por lotes (batch normalization) del decodificador dentro de las convoluciones y precomputa los embeddings posicionales para resoluciones de 512 y 1024 px. Los pesos lineales y convolucionales se almacenan en F16, mientras que el resto de tensores permanece en F32. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion detallada del dataset ni el uso de tecnicas de RLHF o DPO, ya que se trata de un modelo de vision supervisado y no de un modelo de lenguaje.

## Capacidades

- Image matting guiado por trimap: estima el canal alfa de una imagen a partir de una trimap en escala de grises (0 fondo, 128 desconocido, 255 primer plano).
- Generacion de mascara binaria expandida: con `--trimap-radius 16`, acepta una mascara binaria 0/255 y genera internamente la trimap.
- Salida de recorte RGBA: produce `image.png` (cutout RGBA) y `mask.png` (canal alfa).
- Procesamiento de imagenes a resolucion de entrada, con soporte de embeddings posicionales precomputados para 512 y 1024 px.
- Ejecucion via CLI (`imaging-cli`) sin dependencias de PyTorch en tiempo de inferencia.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni multilingues, al ser un modelo puramente de vision.

## Casos de uso

- Recorte de productos en e-commerce: a partir de una foto de producto y una trimap generada manualmente o con un segmentador previo, ViTMatte-Small produce un PNG con transparencia limpia para catalogos y fichas de producto.
- Edicion de video y postproduccion: extraccion de alfa por fotograma en planos con fondo relativamente controlado, usando una trimap binaria expandida con `--trimap-radius 16` para reducir el trabajo manual.
- Composicion de imagenes y efectos visuales: generacion de mates de alta calidad para integrar sujetos en nuevos fondos, aprovechando la salida RGBA directa.
- Segmentacion asistida por IA en pipelines de vision: combinacion con un modelo de segmentacion (por ejemplo, SAM) que aporte la mascara binaria inicial, y ViTMatte para refinar los bordes y el alfa.
- Automatizacion de flujos de retoque fotografico: procesamiento por lotes de imagenes con `imaging-cli` en scripts, sin necesidad de entorno Python ni GPU dedicada.
- Prototipado en aplicaciones de escritorio o moviles: al ser un GGUF de 67.4 MiB ejecutable con imaging.cpp, es viable integrarlo en herramientas locales ligeras de edicion de imagen.
- Investigacion en matting: punto de partida reproducible para comparar resultados con el modelo original en PyTorch, verificando la fidelidad de la conversion mediante los SHA-256 publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas (SAD, MSE, Grad, Conn) del conjunto Composition-1k ni comparaciones con otras variantes de ViTMatte. Para datos de rendimiento habria que consultar el paper original de ViTMatte y la model card de `hustvl/vitmatte-small-composition-1k`.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo F16 pesa 67.4 MiB; con activaciones y buffers de imagen a 1024 px, el consumo deberia situarse en el rango de cientos de MiB a 1-2 GB, aunque no se proporciona una cifra oficial.
- GPU recomendadas: no disponible. Por tamano, cualquier GPU consumer moderna (RTX 3060 o superior) deberia ser suficiente; tambien es viable en CPU.
- Cabe en GPU consumer: si, previsiblemente en practicamente cualquier GPU con al menos 2 GB de VRAM, y en CPU.
- Opciones de despliegue: `imaging.cpp` mediante `imaging-cli` (unica via documentada). No se menciona soporte en vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|
| shiwano/vitmatte-gguf (ViTMatte-Small) | 30.466.577 | Matting guiado por trimap, GGUF | Apache-2.0 | Hugging Face, imaging.cpp |
| hustvl/vitmatte-small-composition-1k | 30.466.577 | Matting guiado por trimap, PyTorch | Apache-2.0 | Hugging Face, repo oficial |
| ViTMatte-Base / Large (HUST-VL) | no disponible en esta ficha | Matting guiado por trimap | Apache-2.0 | Hugging Face, repo oficial |
| Otros modelos de matting (p. ej. basados en CNN o SAM) | no disponible | Matting / segmentacion | variable | no disponible |

La comparativa mas directa es con el modelo original en PyTorch: misma arquitectura y pesos, pero el GGUF elimina la dependencia de PyTorch y facilita el despliegue ligero. Frente a las variantes Base y Large de ViTMatte, la Small sacrifica algo de calidad a cambio de menor tamano y mayor velocidad. No se dispone de datos de benchmarks para comparar numericamente.

## Limitaciones y advertencias

- Los errores en las zonas conocidas de la trimap se propagan directamente al recorte resultante; la calidad depende de la precision de la trimap de entrada.
- Requiere una trimap o una mascara binaria previa; no realiza segmentacion automatica por si solo.
- Modelo puramente de vision: no soporta texto, idiomas ni tareas de lenguaje.
- No se han publicado metricas de calidad para esta conversion GGUF; la fidelidad respecto al original debe validarse experimentalmente.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda conservar la atribucion a HUST-VL y al trabajo original.
- La model card no documenta sesgos, limites de resolucion distintos de 512/1024 px ni comportamiento con imagenes fuera de dominio.
- El proyecto `imaging.cpp` es de terceros y su madurez y soporte no estan garantizados.

## Enlaces

- Hugging Face: https://huggingface.co/shiwano/vitmatte-gguf
- Modelo base: https://huggingface.co/hustvl/vitmatte-small-composition-1k
- Repositorio imaging.cpp: https://github.com/shiwano/imaging.cpp
- Repositorio ViTMatte: https://github.com/hustvl/ViTMatte
- Paper ViTMatte: https://arxiv.org/abs/2305.15272
- Revision del modelo base usada en la conversion: https://huggingface.co/hustvl/vitmatte-small-composition-1k/tree/6a58ad7646403c1df626fbd746900aec7361ea1d
