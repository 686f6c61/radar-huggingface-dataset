# StudioYebisu-ship-it/OmniSAM

## Resumen

OmniSAM es un componente de refinado de mattes (recortes con canal alfa) que forma parte de una pipeline de segmentación y matting de imagen y vídeo denominada también OmniSAM. El repositorio que nos ocupa, publicado por StudioYebisu-ship-it, contiene exclusivamente la denominada "fusion head" `v2_bn_aspp`, un módulo de 4.632.044 parámetros que transforma máscaras gruesas en valores de alfa y en color de primer plano "straight" (sin pre-multiplicar) utilizando características extraídas por el codificador BEN3.

El modelo no es autónomo: requiere características del decodificador BEN3 y una máscara objetivo gruesa como entradas, además de un estado temporal previo en forma de ConvGRU. Forma parte de un ecosistema mayor que integra SAM 3.1, BEN3 y Molmo3-4B, y se distribuye como pesos en formato safetensors (FP32, incluyendo estadísticas de BatchNorm) bajo licencia Apache-2.0.

Su relevancia actual radica en que aborda el problema del matting de alta calidad (separación fina de primer plano y fondo, incluyendo pelo, bordes semitransparentes y detalles finos) sobre máscaras de segmentación ya existentes, con soporte para vídeo mediante estado recurrente. Es una pieza especializada dentro de un pipeline mayor orientado a herramientas como ComfyUI.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `OmniAlphaFusionHead` (CNN con encoder multiescala, ASPP y ConvGRU temporal) |
| Parámetros totales | 4.632.044 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no textual) |
| Tipos de cuantización | FP32 (pesos publicados); FP16 en el checkpoint unificado empaquetado |
| Idiomas soportados | no disponible (modelo de imagen/vídeo, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 (solo estos pesos) |
| Formato de pesos | safetensors (`omni_alpha_fusion_v1.safetensors`, 18.578.552 bytes) |

## Arquitectura y entrenamiento

La fusion head es una red convolucional que recibe una pila espacial de 15 canales compuesta por RGB (3), logits de máscara objetivo y de distractor (2), banda de trimap (1), hipótesis de BEN3 (3), matte base guiado (1), alfa previo (1), validez del fotograma anterior (1) y diferencia RGB entre fotogramas (3). Además, consume características de BEN3 a resolución 1/2 (64 canales) y 1/4 (256 canales). El encoder tiene anchuras de 24, 64, 128 y 192 canales hasta resolución 1/8. Mantiene un estado oculto ConvGRU de 128 canales a resolución 1/4 para dar coherencia temporal en vídeo. Produce tres salidas: alfa, RGB de primer plano recto y el siguiente estado oculto. Soporta buckets de 512, 768 y 1024 píxeles.

El entrenamiento se realizó en 2.300 pasos en dos etapas: 1.800 pasos a 512 px y 500 pasos combinando 512 y 768 px. Se usaron 1.755 imágenes de entrenamiento y 200 de validación procedentes de los conjuntos AIM-500, P3M-10K y AM-2K. Las máscaras gruesas de entrada se generaron a partir de SAM 3.1 real sobre fotos originales, máscaras simuladas sobre composiciones sintéticas y algunas máscaras sembradas por BEN3. No se documenta el uso de RLHF ni de DPO, algo esperable en un modelo de visión.

## Capacidades

- Refinado de mattes: convierte máscaras de segmentación gruesas en canales alfa de alta calidad y color de primer plano recto.
- Matting de imagen con soporte para resoluciones de 512, 768 y 1024 píxeles.
- Matting de vídeo con coherencia temporal gracias al estado ConvGRU de 128 canales.
- Eliminación de fondo (background removal) con bordes finos y semitransparencias.
- Integración con máscaras de SAM 3.1 y características de BEN3.
- Manejo de distractores mediante el canal de logits de máscara distractor.
- Soporte de trimap para guiar el refinado en zonas ambiguas.
- Integración con ComfyUI mediante nodos personalizados y API de Python.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües; es un componente puramente visual.

## Casos de uso

- Eliminación de fondo en fotografía de producto: la fusion head refina la máscara gruesa de SAM 3.1 y produce un alfa limpio con bordes nítidos, adecuado para catálogos de e-commerce donde se requiere transparencia precisa.
- Rotoscopia asistida en vídeo: gracias al estado ConvGRU y al canal de diferencia entre fotogramas, mantiene la coherencia temporal del alfa a lo largo de secuencias, reduciendo el parpadeo típico del matting fotograma a fotograma.
- Postproducción de vídeo y VFX: separa intérpretes u objetos del fondo con calidad de matte para composición posterior, usando el matte base guiado y la banda de trimap para controlar zonas dudosas.
- Extracción de pelo y detalles finos: los canales de BEN3 y la resolución de trabajo permiten resolver mechones y bordes semitransparentes que una máscara binaria no captura.
- Integración en pipelines de ComfyUI: mediante los nodos personalizados del proyecto, se puede encadenar segmentación, matting y composición en flujos de trabajo gráficos sin escribir código.
- Generación de datasets con canal alfa: al producir RGB de primer plano recto y alfa por separado, facilita la creación de recortes RGBA para entrenamiento de otros modelos o para bancos de imágenes.
- Automatización de flujos de diseño gráfico: inserción de sujetos recortados en nuevas composiciones manteniendo la iluminación original del primer plano gracias a la salida RGB recta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una evaluación sobre un conjunto de validación de 200 muestras por split usada durante la iteración de la versión v2, pero advierte explícitamente que esas métricas son de selección y no una prueba imparcial, y no proporciona cifras concretas en el extracto disponible.

## Requisitos de hardware

- VRAM estimada para la fusion head: muy reducida, en torno a unos pocos cientos de MB en FP32 (18,6 MB de pesos más activaciones a 512-1024 px), pero el consumo real depende del pipeline completo (SAM 3.1, BEN3 y Molmo3-4B).
- Checkpoint unificado: aproximadamente 5,29 GiB, lo que condiciona la VRAM total del sistema.
- GPU recomendadas: para el pipeline completo, GPUs con al menos 8-12 GB de VRAM; para la head aislada, cualquier GPU moderna es suficiente.
- Cabe en GPU de consumo: sí, la head por sí sola en cualquier GPU; el pipeline completo requiere tarjetas de gama media-alta (RTX 3060 12 GB en adelante, orientativo).
- Opciones de despliegue: ComfyUI con los nodos personalizados, CLI y API de Python del proyecto; exportaciones ONNX Runtime disponibles en el repositorio AlphaCut-maxxing-ONNX (sin PyTorch).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto/resolución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OmniSAM fusion head | Head de matting sobre máscaras | 4,63 M | buckets 512/768/1024 | Apache-2.0 | Hugging Face |
| SAM 3.1 (componente) | Segmentación promptable | no disponible | no disponible | SAM License | Requerido como upstream |
| BEN3 (componente) | Codificador de características | no disponible | no disponible | no disponible | Requerido como upstream |
| AlphaCut-maxxing-ONNX | Exportaciones ONNX del pipeline | no disponible | 1024/512 | MIT + DINOv3 + Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: necesita características de BEN3 y una máscara gruesa; no puede ejecutarse de forma aislada.
- Los pesos de SAM 3.1, BEN3 y Molmo3 no se incluyen en este repositorio y arrastran sus propias licencias (SAM License, DINOv3 License, entre otras), lo que puede restringir el uso comercial del pipeline completo.
- La licencia Apache-2.0 cubre únicamente los pesos de la fusion head, no el ecosistema completo.
- Los conjuntos de datos de entrenamiento (AIM-500, P3M-10K, AM-2K) tienen sus propios términos de uso que deben verificarse antes de reutilizar sus datos.
- Las métricas de validación publicadas son de selección de modelo y no constituyen una evaluación imparcial; no deben citarse como rendimiento en producción.
- Al ser un componente de visión, no procesa lenguaje ni tiene capacidades multilingües, de tool calling o de agentes.
- Riesgo de artefactos en bordes cuando la máscara gruesa de entrada es de baja calidad o cuando el trimap no cubre adecuadamente las zonas ambiguas.
- No se documentan sesgos específicos, pero al depender de datasets de matting mayoritariamente fotográficos, el rendimiento puede degradarse en dominios alejados de la distribución de entrenamiento (ilustración, imágenes médicas, etc.).
- El nombre del archivo (`v1`) no refleja la arquitectura (`v2_bn_aspp`), lo que puede generar confusión en la gestión de versiones.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/StudioYebisu-ship-it/OmniSAM
- Checkpoint unificado: https://huggingface.co/StudioYebisu-ship-it/OmniSAM-v1-Unified
- Exportaciones ONNX: https://huggingface.co/StudioYebisu-ship-it/AlphaCut-maxxing-ONNX
- Repositorio ComfyUI-OmniSAM: https://github.com/yebisu0529-ship-it/ComfyUI-OmniSAM
- Repositorio ComfyUI-BEN3: https://github.com/yebisu0529-ship-it/ComfyUI-BEN3
- README del proyecto: https://github.com/yebisu0529-ship-it/ComfyUI-OmniSAM#readme
