# vegidio/open-photo-ai

## Resumen

Open Photo AI es una coleccion de modelos de vision por computador empaquetados en formato ONNX por el desarrollador vegidio, pensada para alimentar la aplicacion de escritorio Open Photo AI. No se trata de un unico modelo generativo de lenguaje, sino de un catalogo de 24 redes especializadas en tareas de mejora fotografica: eliminacion de objetos, reduccion de ruido, deteccion facial y de segmentacion, recuperacion de rostros, colorizacion, ajuste de iluminacion, balance de blancos, enfoque y reescalado.

Cada componente reutiliza arquitecturas de referencia publicadas por equipos de investigacion (LaMa, MAT, NAFNet, Restormer, RetinaFace, Segment Anything, CodeFormer, GFPGAN, DDColor, DeOldify, IAT, Deep White-Balance, SwinIR, Real-ESRGAN y SeedVR2) y se exporta a ONNX con precisiones FP32 y FP16 (y en un caso INT8). El repositorio ocupa 18,6 GB, lo que refleja la suma de todos los pesos en sus distintas variantes de precision.

Su relevancia practica reside en la unificacion: en lugar de integrar una docena de repositorios dispares con dependencias de PyTorch y CUDA, un desarrollador obtiene un conjunto homogeneo de grafos ONNX con formas de entrada documentadas, ejecutables en CPU o GPU mediante ONNX Runtime. Es un recurso de infraestructura para pipelines de edicion fotografica mas que un modelo a evaluar de forma aislada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Coleccion heterogenea: CNN (LaMa, MAT, NAFNet, Restormer, RetinaFace/ResNet34), transformer (SwinIR, IAT, CIT-EC), VAE+DiT (SeedVR2), Segment Anything |
| Parametros totales | no disponible (varia por submodelo; el repo suma 18,6 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelos de vision, no de texto) |
| Tipos de cuantizacion | FP32, FP16; INT8 solo en Osaka (SeedVR2) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | no disponible |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El repositorio no entrena modelos propios: redistribuye pesos preentrenados de terceros convertidos a ONNX. Las arquitecturas subyacentes abarcan varios paradigmas. Para inpainting y eliminacion de objetos se usan LaMa (Dubai) y MAT (Abu Dhabi), ambos con entrada fija de 512x512. La reduccion de ruido y el enfoque recurren a NAFNet y Restormer (Stockholm, Gothenburg, Malmo, Moscow, St. Petersburg, Novgorod), con parches de 256x256. La deteccion facial emplea RetinaFace con backbone ResNet34 (New York, 640x640), y la segmentacion usa Segment Anything (Los Angeles, forma dinamica).

La recuperacion de rostros se apoya en CodeFormer (Athens) y GFPGAN (Santorini), ambos a 512x512. La colorizacion combina dos variantes de DDColor (Delhi natural, Mumbai artistico) y DeOldify (Jaipur, 560x560). El ajuste de iluminacion usa IAT (Paris) y CIT-EC (Lyon) a 1024x1024, el balance de blancos usa Deep White-Balance y Mixed-Illuminant WB (Rio, Sao Paulo) a 656x656, y el reescalado usa SwinIR (Tokyo), Real-ESRGAN general y anime (Kyoto, Saitama) y SeedVR2 (Osaka, DiT a 960x960 con VAE dinamico). No se documentan en la model card los datasets de entrenamiento originales, el numero de pasos ni si hubo ajuste fino; esa informacion corresponderia a los repositorios de origen de cada arquitectura.

## Capacidades

- Eliminacion de objetos en imagen (inpainting) con mascara, mediante Dubai (LaMa) y Abu Dhabi (MAT).
- Reduccion de ruido en fotografias reales y eliminacion de lluvia (Gothenburg, Malmo, Stockholm).
- Deteccion de rostros con cajas y puntos faciales (New York, RetinaFace).
- Segmentacion de objetos con prompt, de forma dinamica (Los Angeles, Segment Anything).
- Restauracion de rostros degradados o de baja resolucion (Athens, Santorini).
- Colorizacion de fotografias en blanco y negro, en estilo natural o artistico (Delhi, Mumbai, Jaipur).
- Ajuste de iluminacion en escenas mal expuestas (Paris, Lyon).
- Correccion de balance de blancos, incluida la estimacion con iluminantes mixtos (Rio, Sao Paulo).
- Enfoque y deblurring de desenfoque de movimiento y de foco (Moscow, St. Petersburg, Novgorod).
- Superresolucion y reescalado, con variante para anime (Tokyo, Kyoto, Saitama, Osaka).
- Ejecucion via ONNX Runtime en CPU o GPU; no requiere PyTorch en produccion.
- No soporta tool calling, agentes, texto, audio ni razonamiento multi-paso.

## Casos de uso

- Aplicacion de escritorio de retoque fotografico: el conjunto cubre el flujo completo de un editor (detectar rostro, restaurarlo, eliminar ruido, ajustar luz y balance, reescalar), por lo que un desarrollador puede integrar todo el pipeline con un unico runtime ONNX.
- Restauracion de fotografia antigua o familiar: combinando Jaipur o Delhi (colorizacion) con Athens o Santorini (recuperacion facial) y Kyoto (superresolucion) se obtiene un flujo de digitalizacion mejorada sin dependencias de Python pesadas.
- Eliminacion de objetos no deseados en fotos de producto: Dubai o Abu Dhabi permiten borrar elementos con una mascara de 512x512, adecuado para catalogos de e-commerce que necesitan fondos limpios.
- Limpieza de imagenes de vigilancia o movil: Gothenburg y Malmo reducen ruido y lluvia en capturas nocturnas, y New York localiza rostros para anonimizacion posterior.
- Preprocesado para otros modelos de vision: Los Angeles (Segment Anything) genera mascaras que alimentan etapas posteriores de segmentacion semantica o recorte automatico en herramientas de diseno.
- Mejora de fotogramas de video o animacion: Saitama (Real-ESRGAN anime) y Osaka (SeedVR2) permiten reescalar contenido de animacion o video de baja resolucion en lotes por frames.
- Correccion automatica de exposicion en apps moviles: Paris y Lyon ajustan iluminacion a 1024x1024, y Rio y Sao Paulo corrigen dominantes de color, integrables en un servicio de subida de imagenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas PSNR, SSIM ni LPIPS para ningun submodelo, ni comparaciones cuantitativas con las implementaciones originales en PyTorch.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada; depende del submodelo cargado. Los modelos de 256x256 (NAFNet, Restormer) son ligeros y caben holgadamente en GPUs de 4-8 GB; los de 1024x1024 (IAT, CIT-EC) y el DiT de 960x960 (SeedVR2) requieren mas memoria, especialmente en FP32.
- El repositorio completo ocupa 18,6 GB en disco, pero en ejecucion solo se carga el submodelo necesario.
- GPU recomendadas: cualquier GPU compatible con ONNX Runtime (CUDA o DirectML); para los modelos grandes se recomienda al menos 8-12 GB de VRAM.
- Cabe en GPU de consumo: si, los submodelos de 256x256 y 512x512 caben en tarjetas como RTX 3060, RTX 4060 o superiores; los de 1024x1024 pueden requerir FP16 o 12 GB o mas.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, DirectML, CoreML), con integracion en aplicaciones de escritorio; no aplica vLLM, llama.cpp ni TGI, que son para modelos de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Open Photo AI (vegidio) | Coleccion ONNX de mejora fotografica | no disponible | no aplica | no disponible | Hugging Face, repo de 18,6 GB |
| Real-ESRGAN (xinntao) | Superresolucion | no disponible | no aplica | BSD-3-Clause (segun repo original) | GitHub, pesos PyTorch |
| GFPGAN (TencentARC) | Restauracion facial | no disponible | no aplica | Apache-2.0 (segun repo original) | GitHub, pesos PyTorch |
| CodeFormer (sczhou) | Restauracion facial | no disponible | no aplica | S-Lab License (segun repo original) | GitHub, pesos PyTorch |

La ventaja de Open Photo AI frente a estas alternativas es la unificacion en ONNX y la cobertura de tareas; la desventaja es que no aporta pesos nuevos ni mejoras de calidad, sino una conversion de los originales.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no procesa texto, no responde preguntas ni soporta agentes.
- La licencia no esta declarada en la model card; antes de uso comercial hay que verificar la licencia de cada arquitectura de origen (algunas, como CodeFormer con S-Lab License, imponen restricciones).
- Los pesos son conversiones a ONNX de modelos de terceros; los posibles sesgos son los de los datasets originales (por ejemplo, sesgos demograficos en deteccion facial o en colorizacion historica).
- Riesgo de artefactos y alucinacion visual: la colorizacion y la restauracion facial pueden inventar detalles no presentes en la imagen original.
- Formas de entrada fijas en la mayoria de submodelos (256x256, 512x512, 640x640, 1024x1024), lo que obliga a redimensionar o dividir la imagen en parches.
- Sin documentacion sobre versiones de ONNX Runtime probadas, precision numerica exacta ni tiempos de inferencia medidos.
- Repositorio con 0 descargas y 3 likes: no hay evidencia de uso en produccion ni validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/vegidio/open-photo-ai
- Repositorio GitHub de la aplicacion: https://github.com/vegidio/open-photo-ai
- LaMa: https://github.com/advimman/lama
- MAT: https://github.com/fenglinglwb/MAT
- NAFNet: https://github.com/megvii-research/NAFNet
- Restormer: https://github.com/swz30/Restormer
- RetinaFace (PyTorch): https://github.com/yakhyo/retinaface-pytorch
- Segment Anything: https://github.com/facebookresearch/segment-anything
- CodeFormer: https://github.com/sczhou/CodeFormer
- GFPGAN: https://github.com/TencentARC/GFPGAN
- DDColor: https://github.com/p1sangmas/re-DDColor
- DeOldify: https://github.com/jantic/DeOldify
- IAT: https://github.com/cuiziteng/Illumination-Adaptive-Transformer
- CIT-EC: https://github.com/rebeccaeexu/CIT-EC
- Deep White-Balance: https://github.com/mahmoudnafifi/Deep_White_Balance
- Mixed-Illuminant WB: https://github.com/mahmoudnafifi/mixedillWB
- SwinIR: https://github.com/JingyunLiang/SwinIR
- Real-ESRGAN: https://github.com/xinntao/Real-ESRGAN
- SeedVR2: https://github.com/ByteDance-Seed/SeedVR
