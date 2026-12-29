# thisisisheanesu/TinyKeyframe-HQ

## Resumen
TinyKeyframe-HQ es un prototipo de investigacion de generacion de video y animacion desarrollado por Isheanesu Nigel Misi, presentado como un experimento independiente entrenado unicamente en CPU sobre un ThinkPad L490. El modelo genera clips cortos a resolucion nativa de 256x170 (aproximadamente 6,64 veces mas pixeles que su predecesor de 96x64) a partir de prompts con un vocabulario estricto de escenas, objetos, paletas y acciones.

La propuesta tecnica combina un decodificador convolucional compartido a baja resolucion, residuales de detalle aprendidos a resolucion nativa, un decodificador de materiales que predice mascaras de 9 clases a 64x64 y un MLP de accion/tiempo que predice posiciones. Las capas se cachean durante la inferencia y se componen con warps alfa diferenciables, sin leer ni generar imagenes externas en tiempo de inferencia.

Su relevancia es acotada pero interesante como caso de estudio: demuestra que es posible entrenar un generador de animacion determinista y completamente reproducible en hardware de consumo sin GPU, aunque su dominio visual queda limitado a un conjunto cerrado de cuatro escenas y cuatro objetos. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador convolucional compartido low-res + residuales nativos aprendidos (4x7x170x256) + decodificador de materiales (4x9x64x64) + MLP accion/tiempo |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (generacion de video de 2 a 144 fotogramas a 24 fps) |
| Tipos de cuantizacion | no disponible (pesos en NPZ; archivos FP16 comprimidos se recargan como FP32 en CPU) |
| Idiomas soportados | no disponible (prompts en ingles con vocabulario estricto) |
| Licencia | no disponible |
| Formato de pesos | NPZ (matrices numericas, sin pickle) |

## Arquitectura y entrenamiento
El modelo parte de un decodificador convolucional compacto compartido que predice capas de fondo y de oclusor en primer plano, al que se suman residuales de detalle aprendidos a resolucion nativa completa (tensores de 4x7x170x256) y tensores de detalle de material (4x9x64x64). Un decodificador de materiales separado predice mascaras de 9 clases a 64x64, con vectores de paleta entrenables que sintetizan el sprite RGB. Un MLP de accion/tiempo predice las posiciones, y las capas cacheadas se colocan y componen mediante warps alfa diferenciables.

Los objetivos de entrenamiento son arte procedural original creado exclusivamente para el entrenamiento: cuatro escenas (cresta lunar, dunas al atardecer, costa con baliza, ciudad de neon) y cuatro siluetas de vehiculos mecanicos, con paletas amber/mint/violet/rose y acciones traverse/climb/arc/bob. Los residuales nativos se obtienen por actualizaciones de gradiente y funcionan como memoria visual aprendida por escena, no como un modelo de difusion libre. El repositorio incluye scripts de entrenamiento (`train-lr`, `train-native`, 450 pasos cada uno con limite de 300), evaluacion (`eval_hq.py`, `prior_eval.py`) y pruebas unitarias (`test_hq`). No se proporciona informacion sobre numero de tokens, composicion exacta del dataset ni uso de RLHF o DPO.

## Capacidades
- Generacion de video/animacion determinista a 256x170 y 24 fps a partir de prompts restringidos.
- Composicion basada en capas: fondo, oclusor en primer plano, sprite y detalle de material.
- Vocabulario estricto: exactamente una escena, un objeto, una paleta y una accion, en cualquier orden.
- Control de direccion horizontal (`--direction -1`) y escalar de estilo continuo.
- Seleccion del numero de fotogramas entre 2 y 144.
- Rechazo explicito de categorias desconocidas en lugar de aproximarlas.
- Inferencia solo en CPU, sin requisito de GPU.
- Capacidades de vision por computador, tool calling, agentes, razonamiento multilingue o modo thinking: no disponibles.

## Casos de uso
- Prototipado de animacion por capas en investigacion: el modelo permite experimentar con composicion alfa diferenciable y cacheo de capas sin depender de GPU de gama alta.
- Investigacion academica sobre generacion determinista de video: al rechazar prompts fuera de vocabulario y usar seeds fijas, sirve como banco de pruebas reproducible para analizar estabilidad temporal y deriva de fondo.
- Ensenanza de modelos generativos en entornos sin GPU: los scripts de entrenamiento y evaluacion que acompanan al repo permiten reproducir un pipeline completo en un portatil.
- Benchmark de metodos de upscaling: el repo incluye comparativas entre upscaling nearest y bilinear frente a generacion nativa, util para evaluar tecnicas de superresolucion (PSNR, SSIM, MAE).
- Estudio de memoria visual aprendida por escena: los residuales nativos funcionan como memoria por escena para un vocabulario fijo, lo que permite estudiar la frontera entre memorizacion y generalizacion compositiva.
- Generacion de assets de demostracion para composicion: los videos de 256x170 con composicion alfa pueden servir como entrada en pruebas de integracion de pipelines de video con FFmpeg/libx264.
- Stress testing de robustez de prompts: el repositorio documenta pruebas con combinaciones inusuales y rechazos explicitos, util para validar comportamiento ante entradas fuera de distribucion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El repositorio describe metricas internas (PSNR/SSIM de imagen completa, MAE de ROI del objeto en movimiento, MAE de ROI del oclusor, MAE de diferencia temporal, IoU/MAE de mascara alfa y error medio de posicion predicha a escala nativa), pero no se proporcionan cifras.

## Requisitos de hardware
- Inferencia solo en CPU segun el autor; no se indica VRAM porque no requiere GPU.
- Modelo disenado y entrenado en un ThinkPad L490 (CPU), con variables de entorno recomendadas para limitar hilos: `TINY_THREADS=2`, `OMP_NUM_THREADS=2`, `OPENBLAS_NUM_THREADS=1`, `MKL_NUM_THREADS=2`, `CUDA_VISIBLE_DEVICES=''`.
- Dependencias declaradas: Python 3, FFmpeg con libx264 y PyTorch (build de CPU).
- GPU recomendadas: no aplica; el autor no publica requisitos de GPU.
- Latencia y throughput estimados: no disponibles.
- Opciones de despliegue: CLI propia (`hq_experiment.py generate`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyKeyframe-HQ (256x170) | no disponible | no aplica (2-144 fotogramas) | Metricas internas sin cifras publicadas | no disponible | Hugging Face, autor thisisisheanesu |
| TinyKeyframe 96x64 (predecesor, mismo autor) | no disponible | no aplica | Comparativa interna en el repo; no se publican cifras | no disponible | Repo anterior del autor |
| Modelos de difusion de video abiertos (familia genérica) | no disponible en la consulta | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada no permite construir una comparativa con cifras frente a modelos de video de codigo abierto de referencia; los unicos datos comparativos son los del propio predecesor 96x64 evaluado con prompts y referencias nuevas, lo que el autor aclara que no constituye una ablacion controlada pura de resolucion.

## Limitaciones y advertencias
- Dominio cerrado: el modelo solo genera cuatro escenas, cuatro objetos, cuatro paletas y cuatro acciones; cualquier prompt fuera de ese vocabulario se rechaza.
- Memoria visual por escena: los residuales nativos actuan como memoria visual aprendida para un vocabulario fijo, no como generacion libre; no se deben esperar capacidades de sintesis abierta.
- No es un modelo de difusion: las imagenes de referencia no se almacenan ni se leen en inferencia, pero el resultado esta atado a la apariencia aprendida durante el entrenamiento.
- Resolucion nativa real de 256x170; la escala 512x340 del reel es un escalado nearest-neighbor de visualizacion, no una capacidad nativa del modelo.
- Licencia no declarada: no hay informacion sobre permisos de uso comercial o redistribucion, por lo que su uso en produccion queda sujeto a confirmar con el autor.
- Repositorio con 0 descargas y 0 likes y creado el mismo dia de la consulta: no existe evidencia externa de adopcion ni validacion independiente.
- No se publican datos sobre sesgos, alucinacion o seguridad; al ser un prototipo de investigacion, no se recomienda su uso en produccion sin evaluacion adicional.
- Ausencia de cuantizacion documentada: no se indica soporte GGUF, AWQ ni otras variantes para despliegue optimizado.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/thisisisheanesu/TinyKeyframe-HQ
- Demo reel a escala 2x (archivo del repo): `hq_learned_reel.mp4`
- Muestra a resolucion nativa: `native_resolution_demo.mp4`
- Comparativa de mayor resolucion: `hq_comparison.png`
- Resultados de stress test de prompts: `weird_prompt_results.json`
- Reel de stress test (18 segundos): `weird_prompt_reel.mp4`
- Hoja de contactos de composiciones de ejemplo: `weird_prompt_contact_sheet.png`
