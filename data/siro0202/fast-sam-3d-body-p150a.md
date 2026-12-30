# Siro0202/fast-sam-3d-body-p150a

## Resumen

Fast SAM 3D Body p150a es un port a TTNN (el stack de software de Tenstorrent) del modelo Fast SAM 3D Body, desarrollado por el usuario Siro0202 sobre los pesos originales de facebook/sam-3d-body-dinov3. El modelo resuelve la recuperación de malla corporal 3D completa a partir de una única imagen RGB: detecta a la persona, estima su profundidad, recupera 18.439 vértices y devuelve parámetros SMPL (orientación, pose y forma) junto con 70 keypoints 3D. Su relevancia radica en que ejecuta todo el pipeline (detector, modelo de profundidad, encoder, ambos decoders y modelo corporal) en una sola tarjeta Tenstorrent Blackhole p150a en 63,2 ms por fotograma, un rendimiento comparable a los ~65 ms reportados por los autores en una RTX 5090.

El modelo está pensado para entornos de inferencia sin GPU NVIDIA, aprovechando la arquitectura de aceleradores Tenstorrent. Se distribuye únicamente en formato de pesos propio del port y depende de los pesos con acceso restringido del modelo base. La precisión declarada frente a la implementación de referencia en FP32 es de 4,32 mm MPJPE y 3,14 mm PVE en el peor de tres casos de prueba.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline CNN/transformer de recuperación de malla humana (DINOv3 como backbone del modelo base, modelo de profundidad MoGe-2, detector, decoders y modelo corporal SMPL); portado a TTNN |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo image-to-3D, no de lenguaje) |
| Tipos de cuantizacion | no disponible; el port usa los pesos originales del modelo base |
| Idiomas soportados | no disponible (entrada visual; sin capacidades de texto) |
| Licencia | sam-license (license: other, enlazada al repositorio sam-3d-body de Meta) |
| Formato de pesos | formato propio del port Tenstorrent (no safetensors ni GGUF); requiere descarga verificada por SHA-256 |

## Arquitectura y entrenamiento

El modelo combina un detector de personas, un estimador de profundidad (MoGe-2 operando sobre parches de 35x35 en la configuración recomendada) y el encoder/decoders de SAM 3D Body con backbone DINOv3, que producen 18.439 vértices de malla y parámetros SMPL de 76 valores (3 de orientación, 63 de pose y 10 de forma). Todo el grafo se ejecuta en la p150a mediante TTNN 0.82.0, con compilación de kernels SFPI 7.93.0 integrada en el entorno de ejecución.

No se han publicado datos de entrenamiento, número de tokens ni procesos de RLHF/DPO en la información disponible: el port reutiliza los pesos originales de facebook/sam-3d-body-dinov3 y la innovación técnica se centra en la optimización de inferencia (configuración `u65-ht35-seq2-moge-compact` con captura de traza y precalentamiento de 84,5 s). Las fluctuaciones de focal length causadas por el recorte de parches de MoGe-2 (18% de error en vídeo) se corrigieron restaurando los parches originales de 35x35.

## Capacidades

- Recuperación de malla corporal 3D completa (18.439 vértices) desde una imagen RGB.
- Estimación de parámetros SMPL: orientación, pose (63 valores) y forma (10 valores).
- Salida de 70 keypoints 3D por persona detectada.
- Inferencia en vídeo fotograma a fotograma (cada fotograma se calcula de forma independiente).
- Detección automática de personas (campo `people`; solo fiables las filas con un único sujeto).
- Inferencia completamente en tarjeta Tenstorrent p150a en 63,2 ms por fotograma (batch 1, una persona).
- Modo simulado (`--mock`) para verificar la instalación sin tarjeta.
- No dispone de generación de texto, tool calling, agentes, capacidades multilingües ni visión conversacional: es un modelo puramente image-to-3D.

## Casos de uso

- Captura de movimiento en tiempo real: 63,2 ms por fotograma permiten procesar vídeo a ~15 fps por persona en una sola p150a, reconstruyendo pose y forma corporal para animación o análisis deportivo sin GPU NVIDIA.
- VFX y pipelines de animación: los parámetros SMPL de 76 valores y la malla de 18.439 vértices son directamente importables en herramientas como Blender o MotionBuilder para rigging y retargeting.
- Retargeting de personajes en motores de juego: el modelo devuelve la pose en ejes de cámara (x derecha, y abajo, z adelante, en metros), reduciendo la conversión manual al integrar las poses en un runtime.
- Telepresencia y avatares: con salida de forma y pose por fotograma, un avatar puede replicar los movimientos del usuario desde una sola cámara web de forma independiente de la GPU del cliente.
- Análisis ergonómico o clínico en entornos edge: los 70 keypoints 3D permiten medir ángulos articulares y posturas en estaciones de trabajo con acelerador Tenstorrent de bajo consumo, sin enviar vídeo a la nube.
- Evaluación offline de vídeos: el runner acepta clips completos (`clip.mp4`), verificando primero que los dos primeros fotogramas contengan exactamente una persona, para procesar lotes de grabaciones en un único comando.
- Pruebas de integración sin hardware: el modo `--mock` genera todas las salidas con ceros para validar pipelines de datos y pruebas unitarias (`pytest`) en CPU.

## Benchmarks y rendimiento

Resultados declarados en la model card frente a la implementación de referencia del autor (FP32 en CPU, sin alineación; MPJPE sobre 70 keypoints, PVE sobre 18.439 vértices; peor de tres fotografías):

| Configuracion | ms por fotograma | MPJPE | PVE | PVE, foto reservada |
|---|---:|---:|---:|---:|
| `q-base`, primer port TTNN | 278,1 | 2,96 mm | 1,99 mm | 1,59 mm |
| `u65-ht35-seq2` | 64,5 | 3,88 mm | 2,74 mm | 2,74 mm |
| **`u65-ht35-seq2-moge-compact`**, recomendada | **63,2** | 4,32 mm | 3,14 mm | 2,53 mm |
| Fast SAM 3D Body en RTX 5090 (autores, ~65 ms) | ~65 | — | — | — |

En vídeo (396 fotogramas, 1280x720; comparado frente a `q-base` sobre 381 fotogramas con una persona):

| Configuracion | ms medio / p95 | Error de focal length | Keypoints corporales | Todos los keypoints, medio / mediana |
|---|---:|---:|---:|---:|
| `q-base` | 262,3 / 273,6 | referencia | referencia | referencia |
| `u65-ht35-seq2` | 61,7 / 62,0 | 17,5% | 7,4 mm | 11,7 / 7,4 mm |
| **`u65-ht35-seq2-moge-compact`** | **60,3 / 60,6** | **1,5%** | **2,7 mm** | 8,8 / 3,2 mm |

El tiempo de 60,8 ms se midió para una foto de 480x640 y 65,6 ms para una de 2250x1500; no incluye la decodificación de la imagen. Los datos de MMLU, HumanEval o GSM8K no aplican a este modelo.

## Requisitos de hardware

- Acelerador: una única Tenstorrent Blackhole p150a con driver y firmware compatibles con `ttnn` 0.82.0; x86-64 Linux.
- Entorno: Python 3.12 y git; espacio en disco de ~5,5 GB (3,0 GB de pesos y 2,5 GB de entorno con compilador SFPI 7.93.0).
- Primera ejecución: descarga de 3,1 GB (~4 minutos a 100 Mbit/s) y ~1,4 minutos de preparación (84,5 s de precalentamiento y 0,4 s de captura de traza); las siguientes reutilizan la traza.
- No se declara soporte para GPU consumer (RTX 4090, etc.): el port depende exclusivamente de TTNN; la referencia de ~65 ms corresponde a una RTX 5090 vía el modelo original, no a este port.
- Opciones de despliegue: `run_p150a.py` (foto o vídeo), modo `--mock` en CPU y tests con `pytest`; no hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 63,2 ms por fotograma (batch 1, una persona; 60,8 ms en 480x640 y 65,6 ms en 2250x1500). El throughput no se declara explícitamente.
- Advertencia operativa: la apertura directa de la tarjeta no está probada; en las pruebas de los autores, abrirla poco después de que otro proceso la cerrara dejó la tarjeta colgada, resoluble con `tt-smi -r 0`. Se recomienda arrancar en una máquina recién reiniciada, sin otros procesos usando la tarjeta, y detenerse en el primer error de dispositivo.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano / parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Fast SAM 3D Body p150a (este port) | image-to-3D, TTNN | no disponible | no aplica | 63,2 ms/fotograma, 4,32 mm MPJPE (p150a) | sam-license (other) | HF, pesos verificados SHA-256 |
| Fast SAM 3D Body original | image-to-3D, CUDA | no disponible | no aplica | ~65 ms/fotograma (RTX 5090, autores) | sam-license (other) | Requiere acceso al modelo base |
| facebook/sam-3d-body-dinov3 | image-to-3D, backbone DINOv3 | no disponible | no aplica | referencia de precisión del port | sam-license (other) | HF, acceso restringido (gated) |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Licencia `sam-license`: es necesario revisar las restricciones de uso comercial en https://github.com/facebookresearch/sam-3d-body/blob/main/LICENSE antes de desplegar en producción.
- Los pesos del modelo base `facebook/sam-3d-body-dinov3` están restringidos: hay que solicitar acceso en Hugging Face antes de la primera ejecución.
- El port abre la tarjeta directamente; en las pruebas de los autores esto provocó cuelgues si otro proceso la había usado recién. No se garantiza estabilidad si hay procesos concurrentes sobre la p150a.
- En vídeo, los dos primeros fotogramas deben mostrar exactamente a una persona; el campo `people` indica cuántas detectó el modelo y solo las filas con valor 1 son fiables.
- En la configuración recomendada persiste el artefacto de una mano oculta que salta en fotogramas aislados.
- El error de focal length en vídeo se redujo al 1,5% con MoGe-2 a parches de 35x35; configuraciones anteriores tenían un 17,5%.
- La métrica de precisión del port se mide frente al código de los autores en FP32 sin alineación, no frente a la realidad.
- No hay capacidades lingüísticas, de tool calling ni de agentes; no es un modelo basado en texto.
- El modelo no está cuantizado en formatos estándar (GGUF, safetensors): el port tiene formato propio y depende de `ttnn` 0.82.0 y SFPI 7.93.0.
- Muy baja adopción declarada en Hugging Face (0 descargas, 0 likes en la fecha de creación/actualización), lo que limita el soporte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Siro0202/fast-sam-3d-body-p150a
- Modelo base (acceso restringido): https://huggingface.co/facebook/sam-3d-body-dinov3
- Licencia sam-license / repositorio oficial: https://github.com/facebookresearch/sam-3d-body/blob/main/LICENSE
- Paper Fast SAM 3D Body: https://arxiv.org/abs/2603.15603
- Otros arXiv referenciados en los tags: https://arxiv.org/abs/2612.24195, https://arxiv.org/abs/2602.15989, https://arxiv.org/abs/2507.02546, https://arxiv.org/abs/2508.10104
