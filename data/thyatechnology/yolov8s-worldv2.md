# ThyaTechnology/yolov8s-worldv2

## Resumen

ThyaTechnology/yolov8s-worldv2 es una conversión a ONNX del detector YOLOv8s-Worldv2 de código abierto para detección de objetos con vocabulario abierto (zero-shot). El autor original del grafo es Instemic, y ThyaTechnology lo ha modificado únicamente para cambiar la versión de IR de ONNX a la 8, con el objetivo de que sea compatible con ONNX Runtime Web 1.15.1, verificando el grafo resultante sin alterar operadores ni pesos. Se trata, por tanto, de un artefacto de despliegue más que de un modelo entrenado de nuevo.

El modelo resuelve la detección de objetos sin necesidad de reentrenar: se le pasan etiquetas de texto arbitrarias codificadas con un codificador CLIP y devuelve cajas delimitadoras con puntuaciones por clase. Su relevancia radica en que permite ejecutar detección open-vocabulary completamente en el navegador o en dispositivo (on-device), mediante una PWA que usa ONNX Runtime Web y almacena los pesos en IndexedDB.

El repositorio ocupa aproximadamente 0,1 GB e incluye un único archivo ONNX (`yolov8s_worldv2.onnx`) con hash SHA-256 `3ea90f0819731f4e7ad3297c572c24dce235668fbaea6e8e19db90fda4e5038f`. La arquitectura subyacente es YOLOv8s-Worldv2, un detector de la familia YOLO-World de AILab-CVC, con backbone YOLOv8s y rama de texto CLIP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8s-Worldv2 (detector YOLO con rama de texto CLIP para vocabulario abierto) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX sin cuantizar de forma explícita) |
| Idiomas soportados | no disponible (las etiquetas de texto se codifican con CLIP ViT-B/32; la model card recomienda frases cortas en inglés) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (IR version 8) |

## Arquitectura y entrenamiento

El modelo es un detector YOLOv8s-Worldv2 exportado a ONNX. La arquitectura combina un backbone y cabeza de detección YOLOv8s con una rama de texto que consume embeddings CLIP L2-normalizados de forma `1 × N × 512`, donde N es el número de etiquetas. La entrada de imagen esperada es un tensor RGB en flotantes en el rango [0,1] con letterbox negro de tamaño `1 × 3 × 512 × 512`. La salida `output0` contiene coordenadas de centro, ancho, alto y N puntuaciones de clase, sobre las que se aplica NMS por clase.

No se proporcionan en la información disponible datos sobre el entrenamiento original (número de tokens, composición del dataset, uso de RLHF/DPO o similares). La model card indica que los operadores y pesos no han sido modificados respecto al grafo de Instemic; el único cambio es la versión de IR de ONNX, elevada a 8 para compatibilidad con ONNX Runtime Web 1.15.1. El codificador de texto CLIP compartido proviene de Xenova/clip-vit-base-patch32 y se reutiliza entre este modelo y YOLOE en la PWA de Thya.

## Capacidades

- Detección de objetos con vocabulario abierto (zero-shot): acepta etiquetas de texto arbitrarias en tiempo de inferencia.
- Codificación de etiquetas mediante CLIP ViT-B/32 (embeddings de 512 dimensiones L2-normalizados).
- Inferencia on-device y en navegador mediante ONNX Runtime Web.
- Decodificación de cajas (centro, ancho, alto) y puntuaciones por clase con NMS por clase configurable (la PWA usa umbral de score 0,2 e IoU 0,7).
- Ejecución en PWA móvil con persistencia de pesos en IndexedDB.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión generativa, audio ni modo thinking.

## Casos de uso

- Detección en navegador sin backend: integración del ONNX en una PWA con ONNX Runtime Web para detectar objetos etiquetados por el usuario (por ejemplo, "blue bus") directamente en el cliente, sin enviar imágenes a un servidor.
- Aplicaciones móviles offline: uso en dispositivo con pesos almacenados en IndexedDB, útil en escenarios sin conectividad o con requisitos de privacidad.
- Etiquetado asistido de imágenes: generación de cajas candidatas para clases definidas por texto, que luego un anotador humano revisa.
- Filtrado y búsqueda visual por descripción textual: localizar objetos descritos con frases cortas en inglés dentro de un conjunto de imágenes.
- Prototipado rápido de pipelines de visión: validar vocabularios personalizados sin reentrenar, aprovechando la naturaleza zero-shot del modelo.
- Benchmarking de inferencia web: la propia PWA incluye una pestaña Benchmark con una foto fija de calle y la frase "blue bus", midiendo cinco pasadas tras warm-up y excluyendo la codificación del prompt.
- Sistemas de vigilancia o conteo con clases configurables: definir etiquetas como "person", "car" o "bicycle" y aplicar NMS con umbrales ajustables según el caso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo menciona que la pestaña Benchmark de la PWA mide cinco pasadas de imagen tras warm-up excluyendo la codificación del prompt, pero no se proporcionan cifras de latencia, throughput ni métricas de precisión (mAP u otras).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,1 GB y el modelo es YOLOv8s (variante small), por lo que el consumo de memoria es reducido.
- GPU recomendadas: no disponible; al tratarse de un modelo orientado a on-device y navegador, no se especifican GPU de servidor.
- Compatibilidad con GPU de consumo: no disponible; el diseño apunta a ejecución en CPU/navegador mediante ONNX Runtime Web.
- Opciones de despliegue: ONNX Runtime Web 1.15.1 (requisito explícito por la versión de IR 8), PWA móvil de Thya; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de visión).
- Latencia y throughput estimados: no disponible; solo se indica que el benchmark mide cinco pasadas tras warm-up.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThyaTechnology/yolov8s-worldv2 | no disponible | no aplica | no disponible | AGPL-3.0 | ONNX en HF, PWA de Thya |
| Instemic/yolo-world-onnx | no disponible | no aplica | no disponible | no disponible | ONNX en HF (grafo origen) |
| AILab-CVC/YOLO-World (upstream) | no disponible | no aplica | no disponible | no disponible | GitHub upstream |
| ThyaTechnology/yoloe-26n-open | no disponible | no aplica | no disponible | no disponible | HF (comparte codificador CLIP en la PWA) |

No se dispone de datos suficientes en la información proporcionada para comparar parámetros, contexto o rendimiento entre estas alternativas.

## Limitaciones y advertencias

- La model card advierte explícitamente de que pueden producirse falsos positivos, omisiones y fronteras aproximadas; los ejemplos son solo exploratorios y no establecen precisión.
- Se recomienda empezar con frases cortas en inglés; el comportamiento con otros idiomas no está documentado.
- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte, relevantes si se integra en productos o servicios en red; conviene revisar su compatibilidad con el uso comercial previsto.
- El modelo es una conversión de un grafo de terceros (Instemic); la responsabilidad sobre pesos y operadores recae en el origen, no en Thya.
- La versión de IR de ONNX es 8, por lo que la compatibilidad con versiones de ONNX Runtime distintas de 1.15.1 no está garantizada.
- No se documentan sesgos conocidos ni evaluación de robustez; al ser un detector open-vocabulary dependiente de CLIP, la calidad de las etiquetas de texto condiciona los resultados.
- No hay información sobre cuantización ni sobre rendimiento en hardware concreto, lo que dificulta planificar despliegues en producción.

## Enlaces

- Hugging Face: https://huggingface.co/ThyaTechnology/yolov8s-worldv2
- Grafo ONNX de origen (Instemic): https://huggingface.co/Instemic/yolo-world-onnx/blob/7e1d02c9467c32b141df81890737490764776785/yolov8s-worldv2.onnx
- Proyecto upstream YOLO-World: https://github.com/AILab-CVC/YOLO-World
- Codificador CLIP de Xenova: https://huggingface.co/Xenova/clip-vit-base-patch32
- Modelo YOLOE de Thya (comparte CLIP en la PWA): https://huggingface.co/ThyaTechnology/yoloe-26n-open
- Demo PWA móvil: https://demo.thya-technology.com/mobile/
