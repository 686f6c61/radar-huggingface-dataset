# triq0/lifeguard-drone-z5cc

## Resumen

Lifeguard Drone Z5CC es un detector de objetos basado en YOLO11s, desarrollado por el usuario triq0 como componente de percepción de un sistema de salvamento autónomo (Autonomous AI Lifeguard System), un proyecto de ingeniería estudiantil. El modelo detecta personas en el agua de una piscina desde una cámara lateral o de borde de piscina, y asigna a cada caja una puntuación de "nadando" o "ahogándose". Resuelve un problema de visión por computador muy concreto: localizar bañistas y estimar una señal de socorro que alimente un motor de riesgo temporal.

Técnicamente es un `DetectionModel` de Ultralytics YOLO11 en escala `s`, con 9.428.566 parámetros y entrada fija de 448 × 448 píxeles. Se inicializa desde los pesos preentrenados `yolo11s.pt` y se afina completamente sobre un subconjunto del dataset Z5cc de detección de ahogamientos. En el conjunto de test (6 vídeos no vistos) alcanza un mAP50 de 0,704 y un recall de ahogamiento de 0,633.

Su relevancia es acotada pero clara: es un ejemplo reproducible de detección de eventos de riesgo en vídeo con un modelo pequeño que corre en tiempo real (≈14 ms por fotograma en una GTX 1650). No es un dispositivo de seguridad: la propia model card advierte que una detección en un solo fotograma no demuestra que alguien se esté ahogando y que la licencia está sin resolver.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO11s `DetectionModel` (escala `s`), strides 8/16/32 |
| Parámetros totales | 9.428.566 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, sin contexto textual) |
| Tipos de cuantización | no disponible (pesos publicados en FP16; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | `other` / `unresolved` (no aclarada; ver enlace LICENSE_STATUS.md) |
| Formato de pesos | PyTorch checkpoint (`.pt`), FP16, 19.149.786 bytes |

## Arquitectura y entrenamiento

El modelo es un detector YOLO11s de la familia Ultralytics, con cuello y cabeza de detección estándar y tres escalas de stride (8, 16 y 32). Se parte de los pesos preentrenados `yolo11s.pt` y se realiza un ajuste fino completo sobre el dataset de piscina. La entrada debe ser de 448 × 448 píxeles para coincidir con el entrenamiento. El checkpoint incluye los `train_args` y la configuración de inferencia publicada en `config.yaml`.

Los datos de entrenamiento provienen del dataset Z5cc *drowning-detection* de David Nicklaser (2024): 82 vídeos de YouTube (principalmente del canal "Lifeguard Rescue") recortados en fragmentos de 224 × 224 a 30 FPS, con cajas anotadas a mano en CVAT cada 6 fotogramas e interpoladas entre medias, con etiquetas `swim` / `drown`. La model card indica que se usó un subconjunto de ese dataset, pero el texto disponible se corta antes de detallar el tamaño exacto de la partición. No se documenta el número de tokens ni el uso de RLHF/DPO, que no aplican a este tipo de modelo.

## Capacidades

- Detección de personas en el agua de una piscina desde vista lateral o de borde de piscina.
- Clasificación por caja en dos clases: `swimming` (persona en el agua no etiquetada como ahogamiento) y `drowning` (persona etiquetada como ahogamiento en el vídeo de origen).
- Puntuación de socorro por caja: la confianza de la clase `drowning` se usa como `distress_score` en el sistema.
- Integración con seguimiento multiobjeto: pensado para alimentar ByteTrack y promediar la puntuación de socorro por bañista durante 2 segundos.
- Inferencia en tiempo real: ≈14 ms por fotograma en una GTX 1650.
- No soporta tool calling, agentes, razonamiento multi-paso, visión general ni capacidades multilingües; es un detector de objetos puro.

## Casos de uso

- **Vigilancia de piscina asistida por operador**: el detector localiza bañistas y genera una señal de socorro por caja; un motor de riesgo temporal la combina con tiempo de inmersión y lanza una prealerta que un socorrista humano confirma. Es adecuado porque su latencia (≈14 ms/fotograma) permite procesar vídeo en directo en hardware modesto.
- **Investigación en visión por computador aplicada a seguridad acuática**: sirve como línea base reproducible para experimentos de detección de ahogamiento, con pesos, checksum y configuración publicados.
- **Docencia y demos de pipelines de detección + tracking**: el proyecto incluye un dashboard de demostración (`triq0/lifeguard-drone-demo`) con vídeos de test, útil para enseñar integración YOLO → ByteTrack → motor de reglas.
- **Prototipado de sistemas de alerta temprana en instalaciones deportivas**: con la advertencia de que solo cubre vista lateral y piscina, puede usarse para validar la arquitectura de percepción antes de invertir en un sistema certificado.
- **Evaluación de detección de eventos raros**: el desequilibrio entre clases (`swimming` vs `drowning`) y la necesidad de evidencia temporal lo convierten en un caso de estudio para métricas de recall en clases minoritarias.
- **Integración en drones de rescate simulados**: el proyecto lo sitúa como front-end de percepción de un dron de rescate simulado, con despacho confirmado por humano; útil para probar la lógica de confirmación y las tasas de falsa alarma.

## Benchmarks y rendimiento

| Métrica | Valor | Condiciones |
|---|---|---|
| mAP50 (test) | 0,704 | 6 vídeos no vistos |
| AP50 clase `drowning` | 0,649 | 6 vídeos no vistos |
| Recall clase `drowning` | 0,633 | 6 vídeos no vistos |
| Latencia | ≈14 ms/fotograma | GTX 1650 |
| Detección de casi-ahogamientos | 5/6 clips (1,9–8 s) | 12 clips de test, prealerta con media de 2 s |
| Falsas alertas | 0/6 | 12 clips de test |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que no aplican a un detector de objetos.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; un checkpoint de ~19 MB en FP16 cabe holgadamente en cualquier GPU con 2 GB o más.
- GPU recomendadas: GTX 1650 o superior para tiempo real; RTX 3060/4090, A100 o H100 para lotes grandes o múltiples cámaras.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1650, RTX 2060, RTX 3060, RTX 4090).
- Opciones de despliegue: Ultralytics 8.4.218 (requerido por el checkpoint), exportación a ONNX/TensorRT/OpenVINO mediante Ultralytics, y ejecución en CPU para pruebas (latencia mayor, no documentada).
- Latencia y throughput: ≈14 ms por fotograma en GTX 1650 (≈70 FPS) a 448 × 448; no se documentan cifras para otras GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lifeguard Drone Z5CC (este) | 9,43 M | 448 × 448 | Detección piscina lateral, 2 clases | Sin resolver | Hugging Face |
| Lifeguard Drone DDT (triq0) | no disponible | no disponible | Detección piscina cenital | no disponible | Hugging Face |
| YOLO11s base (Ultralytics) | ≈9,4 M | variable | Detección COCO, 80 clases | AGPL-3.0 / Enterprise | Ultralytics |

La comparación con YOLO11s base es la más directa en arquitectura, pero no se dispone de métricas comparables en el mismo dominio. No se han identificado otros detectores públicos de ahogamiento en piscina con los que comparar en la información disponible.

## Limitaciones y advertencias

- **No es un dispositivo de seguridad**: una caja de nadador o una puntuación alta de `drowning` en un fotograma no demuestra que alguien se esté ahogando; se requiere evidencia temporal y confirmación humana.
- **Ámbito restringido a piscina y vista lateral**: fuera de alcance agua abierta, playas, lagos, mar, cámaras subacuáticas, imágenes aéreas de dron y cámaras cenitales (para cenital existe el modelo DDT).
- **Licencia sin resolver**: no está autorizado para uso comercial mientras no se aclare; el enlace LICENSE_STATUS.md está pendiente de revisión.
- **Riesgo de falsos negativos y positivos**: recall de ahogamiento de 0,633 en test, lo que implica que aproximadamente un tercio de los casos no se detectan; las métricas provienen de solo 6 vídeos.
- **Sesgo de dominio**: entrenado sobre vídeos de YouTube de un canal concreto, con anotaciones cada 6 fotogramas e interpolación; puede degradarse con cámaras, iluminación o estilos de piscina distintos.
- **Sin capacidades de lenguaje ni tool calling**: no debe presentarse como un modelo de propósito general.
- **Uso prohibido**: identificación o perfilado de personas y vigilancia más allá de la seguridad de piscina.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/triq0/lifeguard-drone-z5cc
- Estado de licencia: https://huggingface.co/triq0/lifeguard-drone-z5cc/blob/main/LICENSE_STATUS.md
- Modelo cenital DDT: https://huggingface.co/triq0/lifeguard-drone-ddt
- Dataset de demostración: https://huggingface.co/datasets/triq0/lifeguard-drone-demo
- Repositorio del proyecto: https://github.com/tarekmhmd/lifeguard-drone-dataset-analysis
- Dataset original Z5cc: https://github.com/Z5cc/drowning-detection
- Documentación de inferencia: https://huggingface.co/triq0/lifeguard-drone-z5cc/blob/main/INFERENCE.md
- Configuración: https://huggingface.co/triq0/lifeguard-drone-z5cc/blob/main/config.yaml
- Checksums: https://huggingface.co/triq0/lifeguard-drone-z5cc/blob/main/SHA256SUMS.txt
