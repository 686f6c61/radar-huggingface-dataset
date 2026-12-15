# tomfl/obscura-models

## Resumen

Obscura models es un repositorio de modelos ONNX exportados para su uso por la aplicación Obscura (https://obscura.tomfl.dev), una herramienta de edición y restauración de imagen y vídeo. El repositorio no contiene un modelo único, sino un conjunto de artefactos de inferencia en formato ONNX opset 17: un modelo de denoising de imagen basado en NAFNet y varios componentes de segmentación y seguimiento de vídeo basados en SAM 2.1 y SAM 3 de Meta.

El propósito es práctico: empaquetar pesos oficiales de terceros (Megvii y Meta) convertidos a ONNX con precisión FP32 o FP16, listos para descarga bajo demanda y ejecución en el navegador o en local sin depender de PyTorch. El repositorio ocupa 5,2 GB y se distribuye con licencia MIT en su conjunto, aunque los artefactos derivados de SAM 3 quedan sujetos a la SAM License de Meta, con restricciones de uso explícitas.

Es relevante para desarrolladores que necesiten pipelines de restauración de imagen (denoising) y rotoscopia o segmentación guiada por texto en vídeo, con modelos de tamaño moderado (desde 57 MB hasta 921 MB por fichero) que pueden ejecutarse con ONNX Runtime en CPU o GPU sin infraestructura de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NAFNet (denoising de imagen); SAM 2.1 Hiera (encoder de vídeo + tracker); SAM 3 (encoder, tracker, detector y encoder de texto) |
| Parametros totales | No disponible de forma agregada; por fichero: NAFNet-SIDD-w32 FP32 117 MB, FP16 59 MB; SAM 2.1 tiny encoder 109 MB, small 138 MB, base_plus 277 MB, large 852 MB; tracker 56,8 MB; SAM 3 encoder 921 MB, tracker 59,3 MB, find 95,8 MB, text 707 MB |
| Parametros activos | No aplica (no son modelos MoE) |
| Longitud de contexto | No aplica (modelos de visión, no de lenguaje) |
| Tipos de cuantizacion | FP32 y FP16 (NAFNet y SAM 3); FP32 (SAM 2.1) |
| Idiomas soportados | No aplica; SAM 3 acepta frases cortas en texto para segmentación guiada por lenguaje (idiomas no especificados) |
| Licencia | MIT para el repositorio y NAFNet; Apache 2.0 para SAM 2.1; SAM License (noviembre de 2025) para los derivados de SAM 3 |
| Formato de pesos | ONNX (opset 17) |

## Arquitectura y entrenamiento

NAFNet (Nonlinear Activation Free Network) es una arquitectura de restauración de imagen presentada en "Simple Baselines for Image Restoration" (Chen, Chu, Zhang, Sun, ECCV 2022). El fichero incluido corresponde a la variante NAFNet-SIDD-width32 entrenada por Megvii sobre el dataset SIDD de denoising, convertida sin cambios desde el checkpoint oficial `NAFNet-SIDD-width32.pth`. La entrada y la salida son tensores float32 en formato NCHW RGB en el rango 0..1, con altura y anchura múltiplos de 16; el padding interno de la red se omite y el llamador debe aplicar tiling.

SAM 2.1 y SAM 3 son los modelos de segmentación de vídeo de Meta. La exportación divide cada tamaño en dos grafos: un encoder que se ejecuta una vez por fotograma y un paso de tracking cuyo banco de memoria es entrada y salida (la aplicación conserva dicho banco). En SAM 2.1 se exportan los cuatro tamaños Hiera (tiny, small, base_plus, large) con RoPE escrito mediante cos/sin y las claves de memoria proyectadas en dos partes para mantener dinámico el número de memorias; la validación frente a `SAM2VideoPredictor` en un clip de DAVIS reporta las mismas máscaras (IoU 1.0000) y logits de borde con diferencia inferior a 0,002. En SAM 3 el encoder almacena los pesos en float16 y los convierte a float32 al cargar (desviación media de características de 0,0003), con frames de 1008x1008, características de 72x72 y máscaras de 288x288; la coincidencia con PyTorch es de 4e-4 en los grafos y 0,014 en el encoder tras la conversión a float16. El detector SAM 3 (`sam3_find.onnx`) reutiliza la salida `trunk` del encoder y el encoder de texto (`sam3_text.onnx`) recibe 32 ids BPE de CLIP y devuelve las características de la frase.

## Capacidades

- Denoising de imagen mediante NAFNet-SIDD-width32, con entrada y salida RGB float32 en 0..1 y dimensiones múltiplos de 16.
- Segmentación y seguimiento de objetos en vídeo con SAM 2.1 en cuatro tamaños (tiny, small, base_plus, large), manteniendo el banco de memoria entre fotogramas.
- Seguimiento de vídeo con SAM 3 mediante encoder y tracker separados, con resolución de fotograma de 1008x1008.
- Segmentación guiada por texto en imagen con SAM 3: el detector localiza todas las instancias de una frase corta ("the dog", "wheel") a partir de las características del encoder.
- Codificación de texto con `sam3_text.onnx` (32 tokens BPE de CLIP) para alimentar el detector.
- Ejecución mediante ONNX Runtime sin dependencia de PyTorch, con grafos opset 17.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling ni capacidades de agentes: son modelos de visión.

## Casos de uso

- Restauración de fotografía con ruido de sensor: NAFNet-SIDD-width32 se aplica sobre imágenes RGB normalizadas a 0..1, con tiling para imágenes grandes; es adecuado porque el modelo está entrenado específicamente sobre SIDD y el fichero FP16 de 59 MB permite ejecución en CPU.
- Rotoscopia de vídeo en local: el par encoder/tracker de SAM 2.1 procesa cada fotograma y conserva el banco de memoria en la aplicación, lo que permite seguir objetos a lo largo del clip sin reejecutar el encoder sobre fotogramas ya vistos.
- Segmentación por texto en herramientas de edición: `sam3_find.onnx` junto con `sam3_text.onnx` y la salida `trunk` del encoder de SAM 3 localiza instancias descritas por una frase corta, útil para seleccionar objetos sin dibujar máscaras manualmente.
- Integración en aplicaciones web o de escritorio: al ser ONNX opset 17, los grafos pueden ejecutarse con ONNX Runtime Web o nativo, lo que encaja con el modelo de descarga bajo demanda de Obscura.
- Pipeline de vídeo con requisitos de memoria ajustados: la variante tiny de SAM 2.1 (encoder de 109 MB y tracker de 56,8 MB) permite seguimiento en equipos con poca VRAM o en CPU.
- Procesado por lotes de imágenes con control de calidad: la verificación de SHA-256 publicada para cada fichero permite validar la integridad de los pesos antes de desplegarlos en producción.
- Segmentación de alta resolución: la variante large de SAM 2.1 (encoder de 852 MB) y el encoder de SAM 3 (921 MB) están pensados para escenarios donde la precisión de máscara prima sobre el coste computacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo incluye validaciones de equivalencia numérica frente a las implementaciones de referencia: IoU 1.0000 y diferencia de logits de borde inferior a 0,002 para SAM 2.1 frente a `SAM2VideoPredictor` en un clip de DAVIS; coincidencia de 4e-4 en los grafos de SAM 3 frente a PyTorch y 0,014 en el encoder tras la conversión a float16; desviación media de características de 0,0003 al convertir los pesos del encoder de SAM 3 a float16.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia por tamaño de fichero, NAFNet FP16 (59 MB) y el tracker de SAM 2.1 (56,8 MB) son los artefactos más ligeros; el encoder de SAM 3 (921 MB) y el de SAM 2.1 large (852 MB) son los más pesados.
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabe en GPU de consumo: no confirmado; los ficheros de menor tamaño (NAFNet FP16, trackers de 56,8 MB, SAM 2.1 tiny de 109 MB) son candidatos razonables, pero no hay datos de consumo de VRAM publicados.
- Opciones de despliegue: ONNX Runtime (los grafos son ONNX opset 17); la model card no menciona vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de visión.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Obscura models (NAFNet-SIDD-w32) | Denoising de imagen | 117 MB (FP32) / 59 MB (FP16) | No aplica | MIT | ONNX en este repositorio |
| NAFNet oficial (Megvii) | Denoising de imagen | Checkpoint `NAFNet-SIDD-width32.pth` | No aplica | MIT | PyTorch en GitHub de Megvii |
| Obscura models (SAM 2.1) | Segmentación y seguimiento de vídeo | Encoder de 109 MB a 852 MB; tracker de 56,8 MB | No aplica | Apache 2.0 | ONNX en este repositorio |
| SAM 2.1 oficial (Meta) | Segmentación y seguimiento de vídeo | Checkpoints `sam2.1_hiera_{tiny,small,base_plus,large}.pt` | No aplica | Apache 2.0 | PyTorch en GitHub de Meta |
| Obscura models (SAM 3) | Segmentación guiada por texto y seguimiento | Encoder 921 MB, tracker 59,3 MB, find 95,8 MB, text 707 MB | No aplica | SAM License | ONNX en este repositorio |
| SAM 3 oficial (Meta) | Segmentación guiada por texto y seguimiento | Checkpoint `sam3.pt` | No aplica | SAM License | PyTorch en `facebook/sam3` |

## Limitaciones y advertencias

- El repositorio mezcla licencias: el conjunto se declara MIT, pero los artefactos derivados de SAM 3 están sujetos a la SAM License (actualizada el 19 de noviembre de 2025), que prohíbe usos militares, de guerra, nucleares, de espionaje o de armas y aplica controles comerciales. Es obligatorio revisar `SAM-LICENSE.txt` antes de cualquier uso comercial.
- Los artefactos de SAM 2.1 y SAM 3 son obras derivadas de los materiales de SAM de Meta; su uso implica aceptar las condiciones de dichas licencias.
- NAFNet requiere que altura y anchura sean múltiplos de 16 y no incluye padding interno: el llamador debe aplicar tiling, lo que introduce coste y posibles artefactos en los bordes si el tiling no se solapa.
- La conversión a FP16 en SAM 3 introduce una desviación de 0,014 en el encoder respecto a PyTorch; en aplicaciones sensibles a la precisión de máscara conviene validar el impacto.
- El detector de SAM 3 está pensado para frases cortas ("the dog", "wheel"); no se documenta su comportamiento con descripciones largas ni con idiomas distintos del inglés.
- No hay datos publicados de sesgos, tasas de alucinación, latencia ni consumo de VRAM; cualquier despliegue en producción debe medirlos internamente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de uso que permita inferir estabilidad o mantenimiento.
- La model card está truncada en la sección del detector SAM 3, por lo que la descripción de `sam3_text.onnx` y del pipeline de detección puede estar incompleta.

## Enlaces

- Hugging Face: https://huggingface.co/tomfl/obscura-models
- Aplicación Obscura: https://obscura.tomfl.dev
- NAFNet (Megvii): https://github.com/megvii-research/NAFNet
- Licencia MIT de NAFNet: https://github.com/megvii-research/NAFNet/blob/main/LICENSE
- SAM 2 (Meta): https://github.com/facebookresearch/sam2
- Licencia Apache 2.0 de SAM 2: https://github.com/facebookresearch/sam2/blob/main/LICENSE
- SAM 3 (Meta): https://github.com/facebookresearch/sam3
- Modelo SAM 3 en Hugging Face: https://huggingface.co/facebook/sam3
- Licencia SAM: fichero `SAM-LICENSE.txt` en el repositorio de Obscura models
