# Xylolabs/Florence-2-base-CoreML

## Resumen

Florence-2-base-CoreML es un paquete Core ML cuantizado a int8 del modelo Florence-2-base de Microsoft, preparado por Xylolabs para ejecutarse en el Apple Neural Engine. Se trata de un modelo vision-language de proposito general que resuelve tareas de comprension visual mediante prompting: genera titulos de imagen, detecta objetos con cajas delimitadoras, segmenta regiones, lee texto (OCR) y localiza frases dentro de una imagen.

El modelo original tiene 0.23B parametros activos (casi 232M) y una arquitectura basada en un encoder visual DaViT y un decoder transformer seq2seq, con una ventana de contexto de 1024 tokens y prompts de hasta 32 tokens. La relevancia de esta version reside en la compilacion y cuantizacion para el Neural Engine de Apple Silicon, que permite inferencia local con latencias de 190 ms (caption de 15 tokens) y 324 ms (deteccion de 44 tokens) en un Apple M4, con una perdida de precision margina respecto al modelo original en FP32.

El repositorio ocupa 0.2 GB en disco y se distribuye bajo licencia MIT, lo que facilita su integracion en aplicaciones de escritorio y movil para macOS 15 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language seq2seq (encoder visual DaViT + decoder transformer) |
| Parametros totales | ~0.23B (232M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (prompt de hasta 32 tokens) |
| Tipos de cuantizacion | int8 (Core ML); el original en FP32 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Core ML (paquete compilado `.mlmodelc` / `.mlpackage`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Florence-2-base: un encoder visual DaViT (Dual Attention Vision Transformer) que procesa la imagen y un decoder transformer seq2seq basado en la arquitectura de UniLM que genera la salida como texto estructurado. La comunicacion entre encoder y decoder se realiza mediante tokens de tarea ("<CAPTION>", "<OD>", "<OCR>", etc.) que dirigen la generacion hacia la tarea deseada.

No se dispone de informacion detallada en la documentacion proporcionada sobre el numero de tokens de entrenamiento, la composicion del dataset o el uso de RLHF/DPO. La version de Xylolabs es una conversion a Core ML con cuantizacion a int8, optimizada para el Apple Neural Engine, manteniendo la decodificacion greedy del original (la model card del original usa busqueda por haces con 3 beams).

## Capacidades

- Generacion de titulos de imagen (captioning) y descripciones detalladas y por parrafos.
- Deteccion de objetos con cajas delimitadoras en pixeles.
- Segmentacion de regiones y grounding de frases ("a man with a dog", "a red bicycle").
- Reconocimiento optico de caracteres (OCR) con y sin cajas de texto.
- Procesamiento de texto e imagen conjuntamente para tareas guiadas por prompt.
- Ejecucion local en Apple Silicon via Apple Neural Engine, CPU o GPU.
- Decodificacion greedy, con latencias medidas en M4.

## Casos de uso

- Catalogacion automatica de imagenes: generar titulos y descripciones detalladas en lotes sobre macOS, aprovechando los 190 ms por caption en el Neural Engine.
- Accesibilidad: generar descripciones de imagenes para lectores de pantalla en aplicaciones nativas de Apple.
- Digitalizacion de documentos escaneados: extraer texto con OCR y localizar cajas de texto en facturas o formularios mediante `ocr` y `ocr-boxes`.
- Deteccion de objetos en aplicaciones de escritorio: integrar `detect` en flujos de analisis de imagenes con latencias de ~324 ms en M4.
- Busqueda visual: usar `ground` o `find` para localizar un objeto descrito en lenguaje natural dentro de una fotografia.
- Prototipado rapido de pipelines vision-language en local sin infraestructura cloud, reduciendo costes y preservando privacidad.

## Benchmarks y rendimiento

| Conjunto de prueba | Medida | Original FP32 | Este paquete int8 | Diferencia |
|---|---|---:|---:|---:|
| COCO val2017 (1.000 imagenes) | Objetos, box AP | 29.61 | 29.82 | +0.21 [-0.30, +0.56] |
| COCO val2017 (1.000 imagenes) | Captions, CIDEr | 138.73 | 138.87 | +0.14 [-0.51, +0.86] |
| HierText (400 imagenes) | Texto, palabras encontradas | 41.12% | 40.79% | -0.33 [-0.63, -0.03] |

**Tiempos medianos en Apple M4 (40 imagenes COCO):**

| Tarea | Neural Engine | CPU | GPU |
|---|---:|---:|---:|
| Caption, 15 tokens | 190 ms | 336 ms | 364 ms |
| Objetos, 44 tokens | 324 ms | 499 ms | 563 ms |

## Requisitos de hardware

- Dispositivo: Apple Silicon con macOS 15 o superior.
- Unidades de ejecucion: Neural Engine (recomendado), CPU o GPU de Apple Silicon.
- Almacenamiento: paquete de 0.2 GB.
- Arranque: ~30 s la primera vez (compilacion del paquete); ~1 s en arranques posteriores.
- Dependencias: `coremltools`, `tokenizers`, `numpy`, `pillow`, `huggingface_hub`.
- No requiere GPU NVIDIA ni despliegue en vLLM, llama.cpp u Ollama; el despliegue se hace via Core ML / `florence.py`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Plataforma |
|---|---|---|---|---|
| Florence-2-base-CoreML (este) | ~232M | 1024 | MIT | Core ML / Apple Neural Engine |
| Microsoft Florence-2-base | ~232M | 1024 | MIT | PyTorch / GPU general |
| Florence-2-large | ~0.77B | 1024 | MIT | PyTorch / GPU general |
| Otros modelos VLM ligeros | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El rendimiento de OCR en HierText es del 40.79%, por debajo del 41.12% del original; muchas imagenes contienen mas texto del que el modelo devuelve en un solo prompt.
- Capacidades multilingues no documentadas en la informacion disponible; no se garantiza soporte fuera del ingles.
- Prompts limitados a 32 tokens, lo que restringe la longitud de la instruccion.
- Decodificacion greedy (sin busqueda por haces), lo que puede reducir calidad frente al original en algunos casos.
- Requiere macOS 15+ y Apple Silicon; no es portable a otras plataformas.
- Riesgo de alucinacion en captions y grounding, especialmente con imagenes ambiguas o con objetos fuera de las clases de COCO.
- Licencia MIT heredada del modelo original; se recomienda revisar LICENSE y NOTICE.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Florence-2-base-CoreML
- Modelo base: https://huggingface.co/microsoft/Florence-2-base
- Guia Model Zoo: https://modelzoo.xylolabs.com/m/florence-2-base-coreml/
- Repositorio: https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalles de benchmarks: BENCHMARKS.md (en el repositorio)
