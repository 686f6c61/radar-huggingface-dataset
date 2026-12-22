# shiwano/sam3-gguf

## Resumen

`shiwano/sam3-gguf` es una conversión a formato GGUF del modelo SAM 3 de Meta (`facebook/sam3`), orientada a la segmentación de instancias en imágenes fijas mediante indicaciones de texto. El modelo original es un sistema de segmentación "concepto a máscara": dado un sustantivo en inglés (por ejemplo, "chair"), devuelve una máscara binaria a resolución completa por cada instancia detectada. Esta conversión extrae únicamente el detector de imágenes fijas y su tokenizador CLIP, empaquetados en un único fichero `sam3-f16.gguf` para su uso con el runtime `imaging.cpp`.

La relevancia de esta ficha radica en que permite ejecutar SAM 3 fuera de PyTorch, en un runtime C++ ligero con pesos en F16/F32 mixtos, lo que facilita el despliegue en entornos sin GPU o con recursos limitados. No obstante, se trata de una conversión de terceros con 0 descargas y 0 likes en el momento de la consulta, sin benchmarks publicados y con la licencia SAM de Meta, que incluye restricciones de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAM 3 (encoder de texto CLIP, encoder de imagen, feature pyramid, encoder y decoder DETR, cabezas de scoring y de máscara de instancia) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el prompt de texto se limita a 30 tokens CLIP) |
| Tipos de cuantizacion | F16 para pesos lineales, convolucionales y embeddings de token; F32 para datos posicionales, biases y parámetros de normalización |
| Idiomas soportados | no disponible (el prompt de texto debe ser una frase nominal en inglés, ASCII imprimible) |
| Licencia | SAM License (`sam-license`, etiqueta `other`), con restricciones de uso |
| Formato de pesos | GGUF (fichero `sam3-f16.gguf`) |

## Arquitectura y entrenamiento

La conversión mantiene la arquitectura de SAM 3 de Meta: un encoder de texto basado en CLIP que codifica la frase nominal, un encoder de imagen, una feature pyramid, un encoder y un decoder DETR, y cabezas de scoring y de máscara de instancia. El conversor `scripts/convert/sam3.py` de `imaging.cpp` extrae estos componentes y omite el seguimiento de vídeo, las indicaciones geométricas y la salida semántica. Los pesos lineales, convolucionales y de embedding de token se redondean a F16, mientras que los datos posicionales, biases y parámetros de normalización se conservan en F32.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo original empleó RLHF o DPO. La model card tampoco detalla innovaciones técnicas específicas de entrenamiento; se limita a describir el proceso de conversión y los componentes extraídos.

## Capacidades

- Segmentación de instancias en imágenes fijas a partir de una indicación de texto en inglés (frase nominal ASCII imprimible de hasta 30 tokens CLIP).
- Generación de una máscara binaria PNG a resolución completa por cada instancia detectada, ordenadas por score descendente.
- Umbral de score configurable (por defecto 0,5) y salida en `detections.json`.
- Tokenizador CLIP incluido en el mismo fichero GGUF.
- No soporta seguimiento de vídeo, indicaciones geométricas (puntos, cajas) ni salida semántica, según la model card.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo.

## Casos de uso

- Análisis de inventario en imágenes: dado un catálogo fotográfico, ejecutar `imaging-cli` con frases como "chair" o "table" para obtener máscaras por instancia y contar objetos sin GPU.
- Etiquetado automático de datasets: generar máscaras de instancia para clases concretas y exportarlas como PNG binarios para entrenar modelos de segmentación posteriores.
- Procesamiento en entornos embebidos o sin PyTorch: el formato GGUF y el runtime `imaging.cpp` permiten integrar la segmentación en pipelines C++ con dependencias mínimas.
- Filtrado de imágenes en servidores de bajo coste: usar el umbral de score (0,5 por defecto) para descartar o priorizar imágenes según la presencia de un objeto concreto.
- Preprocesado para visión por computador clásica: obtener máscaras a resolución completa y aplicar recortes o mediciones geométricas posteriores con OpenCV.
- Verificación de presencia de objetos en flujos de control de calidad: comprobar si aparece un objeto determinado en una imagen y registrar el score en `detections.json`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible (la model card no indica el tamaño del fichero `sam3-f16.gguf` ni el consumo de memoria).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: `imaging.cpp` con arquitectura `sam3` (compilación con soporte `sam3`); el comando de ejemplo es `imaging-cli -m sam3-f16.gguf -i input.jpg --text "chair" -o output/chairs`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / prompt | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `shiwano/sam3-gguf` | no disponible | 30 tokens CLIP | Segmentación de instancias por texto en imagen fija | SAM License | GGUF para `imaging.cpp` |
| `facebook/sam3` | no disponible | no disponible | Segmentación por conceptos (imagen y vídeo, indicaciones geométricas) | SAM License | Pesos originales en safetensors |
| SAM 2 (Meta) | no disponible | no disponible | Segmentación de vídeo e imagen con indicaciones geométricas | Licencia de Meta (no verificada en esta ficha) | Disponible en Hugging Face |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- La licencia SAM incluye restricciones de uso; la redistribución debe hacerse bajo los mismos términos y con copia de la licencia.
- El prompt de texto debe ser una frase nominal en inglés, ASCII imprimible y de hasta 30 tokens CLIP; no se documenta soporte multilingüe.
- La conversión omite seguimiento de vídeo, indicaciones geométricas y salida semántica presentes en el modelo original.
- Es una conversión de terceros con 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria publicada.
- No se han publicado benchmarks ni métricas de precisión para esta conversión.
- El umbral de score por defecto (0,5) puede requerir ajuste según el dominio; no se documentan curvas de precisión-recall.
- Riesgo de sesgos y alucinaciones de detección: no disponible en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/shiwano/sam3-gguf
- Modelo base: https://huggingface.co/facebook/sam3
- Repositorio `imaging.cpp`: https://github.com/shiwano/imaging.cpp
- Guía del modelo SAM 3 en `imaging.cpp`: https://github.com/shiwano/imaging.cpp/blob/main/docs/models/sam3.md
- Repositorio SAM 3 de Meta: https://github.com/facebookresearch/sam3
- Revisión concreta del modelo base usada en la conversión: https://huggingface.co/facebook/sam3/tree/3c879f39826c281e95690f02c7821c4de09afae7
