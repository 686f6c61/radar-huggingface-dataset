# TareHimself/comic-text-mask

## Resumen

`comic-text-mask` es un modelo de segmentación de imagen desarrollado por TareHimself que identifica qué píxeles de un recorte de globo de diálogo o cartela de cómic corresponden a texto, con el objetivo de poder borrarlos posteriormente (por ejemplo, antes de dibujar una traducción encima). No procesa una página completa, sino un recorte individual de una burbuja o cartela, generado normalmente por el detector previo `comic-detector` y consumido por la herramienta `comic-localizer`.

Arquitectónicamente es una U-Net con encoder ResNet-18 de aproximadamente 14,3 millones de parámetros, entrenada con `segmentation-models-pytorch` y distribuida también como TorchScript. Su relevancia radica en que cubre un paso crítico de los pipelines de traducción automática de manga, manhwa, manhua y cómics en 13 idiomas: la limpieza precisa del texto original sin destruir el arte subyacente, algo que los modelos genéricos de segmentación no resuelven bien en recortes pequeños.

El modelo se publica bajo licencia MIT, con pesos en `model.pt` (TorchScript), `model.safetensors` y `config.json`, y está pensado para ejecutarse en CPU o GPU con un coste muy bajo (entrada fija de 384 x 384 píxeles).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net con encoder ResNet-18 (segmentation-models-pytorch) |
| Parametros totales | 14.339.793 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de 384 x 384 píxeles) |
| Tipos de cuantizacion | no disponible (pesos fp32 en safetensors / TorchScript) |
| Idiomas soportados | ar, zh, en, fr, de, he, ja, ko, pl, ru, es, th, vi (13 idiomas en los datos de entrenamiento) |
| Licencia | MIT |
| Formato de pesos | `model.pt` (TorchScript), `model.safetensors` + `config.json`; metadatos en `tm_meta.json` |

## Arquitectura y entrenamiento

El modelo es una U-Net cuyo encoder parte de pesos ResNet-18 preentrenados en ImageNet. Toma como entrada imágenes `uint8` RGB de 384 x 384 (el recorte se reescala preservando proporción y se rellena con ceros hasta ese cuadrado), y devuelve un mapa de probabilidad por píxel entre 0 y 1. En la variante TorchScript (`model.pt`) el propio modelo normaliza los colores; en la variante `safetensors` para `smp.from_pretrained` la normalización con valores de ImageNet debe hacerse externamente y la salida es un logit crudo positivo para texto.

El entrenamiento se hizo exclusivamente con imágenes generadas, sin páginas reales de cómic. La mitad de los datos son recortes de páginas generadas en 13 idiomas (árabe, chino, inglés, francés, alemán, hebreo, japonés, coreano, polaco, ruso, español, tailandés y vietnamita); la otra mitad son recortes con letras aleatorias, signos, guiones largos y texto inclinado. Las fuentes empleadas son gratuitas (OFL o Apache 2.0), los fondos son CC0 o de dominio público y algunas frases provienen de Tatoeba (CC BY 2.0 FR). No se menciona uso de RLHF, DPO ni etapas de ajuste por preferencias, algo esperable en un modelo discriminativo de segmentación.

## Capacidades

- Segmentación binaria de píxeles de texto dentro de un recorte de globo de diálogo o cartela.
- Salida de probabilidad por píxel (0 a 1) o logit, según la variante de pesos utilizada.
- Funcionamiento sobre recortes de cualquier tamaño, reescalados internamente a 384 x 384.
- Cobertura multilingüe en 13 sistemas de escritura, incluidos alfabetos latinos, cirílico, árabe, hebreo, CJK y tailandés.
- Integración con el pipeline de cómic del mismo autor: `comic-detector` (detección de burbujas) y `comic-localizer` (borrado del texto y sobreescritura de la traducción).
- Inferencia en CPU o GPU con solo PyTorch (vía TorchScript) o con `segmentation-models-pytorch`.
- No soporta tool calling, agentes, razonamiento multi-paso ni modalidades de audio o vídeo (es un modelo puramente de visión).

## Casos de uso

- Limpieza de texto en traducción automática de manga y cómics: el modelo genera la máscara de píxeles de texto para que `comic-localizer` los elimine antes de superponer la traducción, manteniendo intactos los trazos y sombras del dibujo.
- Pipelines de escaneo y digitalización de editoriales: procesar recortes de burbujas para localizar y eliminar texto en ediciones localizadas de forma masiva, usando una entrada fija de 384 x 384 que permite paralelización en lotes.
- Reconstrucción de fondos en globos y cartelas: tras obtener la máscara, aplicar inpainting solo sobre esos píxeles en lugar de sobre toda la burbuja, reduciendo artefactos en fondos degradados o con tramas.
- Extracción previa a OCR: aislar los píxeles de texto antes de pasar el recorte por un OCR como `comic-ocr`, lo que según la model card reduce los errores de lectura al 0,1 % de letras mal leídas en Manga109-s.
- Etiquetado asistido de corpus de cómic: generar automáticamente máscaras de texto para construir datasets de entrenamiento o validación de otros modelos de OCR o de traducción.
- Filtrado de ruido en bases de datos de viñetas: descartar o marcar recortes que contienen texto antes de reutilizarlos en tareas de generación de imagen o de análisis visual.
- Herramientas de edición para fansubers y grupos de scanlation: integrar el modelo en utilidades de escritorio que borran el texto original de una burbuja concreta de forma selectiva y reversible (la máscara se guarda como imagen binaria).

## Benchmarks y rendimiento

Datos publicados en la model card sobre recortes generados con fuentes y fondos no vistos durante el entrenamiento:

| Conjunto | Texto detectado | Píxeles marcados que son texto | IoU |
|---|---|---|---|
| Todos | 97,4 % | 97,6 % | 0,95 |
| Lado corto < 40 píxeles | 96,1 % | 97,5 % | 0,94 |

Evaluación indirecta sobre manga real (Manga109-s, tres páginas por libro, solo texto leído correctamente por `comic-ocr`; Manga109-s no se usó en entrenamiento):

| Condición | Resultado |
|---|---|
| Solo quedan los píxeles marcados | 0,1 % de letras mal leídas por `comic-ocr` |
| Píxeles marcados eliminados | `comic-ocr` aún lee el 2,3 % |
| Imagen vacía (línea base) | 0,2 % de acierto por azar |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, etc.) porque no aplican a un modelo de segmentación.

## Requisitos de hardware

- Inferencia muy ligera: 14,3 M de parámetros en fp32, aproximadamente 57 MB de pesos, más buffers de activación de la U-Net.
- VRAM estimada: por debajo de 1 GB en fp32 para lotes pequeños; con lotes de decenas de recortes de 384 x 384 conviene reservar 1-2 GB.
- Cabe sin problema en GPU de consumo: cualquier RTX con 4 GB o más (RTX 3050, RTX 4060, RTX 4090) y en integradas modernas con soporte de PyTorch.
- Funciona en CPU: la model card incluye un ejemplo con `map_location="cpu"`, adecuado para procesar páginas sueltas o lotes pequeños.
- Opciones de despliegue: PyTorch con `torch.jit.load` (TorchScript) o `segmentation-models-pytorch` con `smp.from_pretrained`; no hay versión GGUF, ONNX ni integración directa con Ollama, vLLM o TGI.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño (ResNet-18 a 384 x 384) se espera del orden de milisegundos por recorte en GPU y decenas de milisegundos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / entrada | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| comic-text-mask | U-Net + ResNet-18 para máscara de texto en cómic | 14,3 M | 384 x 384 píxeles | 97,4 % texto detectado, IoU 0,95 en recortes generados | MIT | Hugging Face, TorchScript y smp |
| comic-detector (mismo autor) | Detector de burbujas de diálogo | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| comic-ocr (mismo autor) | OCR especializado en cómic | no disponible | no disponible | usado como evaluador en la model card | no disponible | Hugging Face |
| Modelos genéricos de segmentación (p. ej. SAM, U2-Net) | Segmentación general de objetos | desde decenas de M hasta > 300 M | resolución variable | no disponible para esta tarea concreta | variable | múltiples repositorios |

La comparativa con segmentadores genéricos es cualitativa: no hay datos publicados de estos modelos sobre la tarea específica de máscara de texto en burbujas de cómic, por lo que no se pueden dar cifras de rendimiento comparadas.

## Limitaciones y advertencias

- Puede perder parte de un guion largo muy extendido.
- Marca en ocasiones puntos y líneas adyacentes al texto, así como bordes de burbujas pequeñas.
- No fue entrenado con onomatopeyas dibujadas (efectos de sonido), por lo que su comportamiento en ese tipo de texto no está garantizado.
- Entrenado solo con imágenes generadas: el salto a páginas reales puede introducir errores no medidos directamente; la validación en manga real es indirecta, a través de `comic-ocr`.
- La entrada está fijada a 384 x 384 con relleno de ceros; recortes muy alargados o de lado corto por debajo de 40 píxeles pierden resolución efectiva (aunque el rendimiento reportado sigue siendo alto en ese rango).
- Riesgo de alucinación no aplica en el sentido de generación de texto, pero sí puede producir falsos positivos (marcar arte como texto) o falsos negativos (dejar texto sin marcar), lo que se traduce en residuos o borrado de arte.
- Licencia MIT: permite uso comercial sin restricciones relevantes, pero los datos de entrenamiento incluyen frases de Tatoeba (CC BY 2.0 FR), lo que conviene tener en cuenta si se redistribuyen los datos derivados, aunque los pesos no incorporan esas frases como contenido textual.
- Requiere aplicar el recorte con un 10 % de margen adicional por cada lado, tal como se entrenó; no hacerlo degrada la precisión en los bordes.
- No es un modelo de OCR ni de traducción: solo produce una máscara binaria y debe combinarse con otras piezas del pipeline.

## Enlaces

- Hugging Face: https://huggingface.co/TareHimself/comic-text-mask
- Repositorio `comic-localizer`: https://github.com/TareHimself/comic-localizer
- Modelo `comic-detector`: https://huggingface.co/TareHimself/comic-detector
- Modelo `comic-ocr`: https://huggingface.co/TareHimself/comic-ocr
- Manga109-s: http://www.manga109.org/en/
- Tatoeba: https://tatoeba.org
