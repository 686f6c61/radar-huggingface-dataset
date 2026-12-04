# wlsgur1018/MORPHOS

## Resumen

MORPHOS es un marco generativo autorregresivo de 4D desarrollado por el laboratorio KAIST AI (CVLab) que produce activos 3D dinamicos a partir de video. El modelo genera representaciones unificadas que incluyen mallas (meshes), Gaussianas 3D y campos de radiancia (radiance fields), todo ello condicionado temporalmente por el video de entrada. Se apoya en el modelo base microsoft/TRELLIS-image-large mediante fine-tuning, y su innovacion central es la representacion Temporal Structured Latents (T-SLat), que codifica conjuntamente geometria y apariencia a lo largo del tiempo.

La arquitectura combina un esquema autorregresivo con atencion causal, donde cada fotograma se condiciona sobre su historia previa, junto con una estrategia de aumentacion temporal-estructural que mitiga la acumulacion de errores en generaciones de horizonte largo. El modelo se entrena con diffusion forcing y emplea un dataset propio de 10.000 muestras (T-SLat-10K).

Es relevante porque aborda la generacion 4D (3D en movimiento) de forma unificada y autoregresiva, un area donde la mayoria de enfoques se limitan a representaciones estaticas o a una sola modalidad de salida. El repositorio pesa 3,3 GB e incluye pesos de dos modelos DiT de flujo (Temporal SS y T-SLat).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo con atencion causal y Diffusion Transformer (DiT) de flujo; basado en TRELLIS |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (contexto temporal definido por la secuencia de fotogramas) |
| Tipos de cuantizacion | no disponible (pesos en bf16/fp32 para entrenamiento e inferencia) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | .pt (checkpoints PyTorch) |

## Arquitectura y entrenamiento

MORPHOS es un modelo autorregresivo que genera representaciones 4D fotograma a fotograma, condicionando cada paso en la historia previa mediante atencion causal. Se compone de dos modelos DiT de flujo: un "Temporal SS flow DiT" y un "T-SLat flow DiT", que trabajan sobre la representacion T-SLat. Esta representacion unifica geometria y apariencia en el tiempo y permite decodificar a mallas, Gaussianas 3D o campos de radiancia. La decodificacion de malla emplea una version modificada de FlexiCubes.

El entrenamiento se realizo sobre el dataset T-SLat-10K (10.000 muestras) y utiliza diffusion forcing como estrategia de entrenamiento. La aumentacion temporal-estructural es una innovacion clave para reducir la acumulacion de errores en secuencias largas. El modelo parte del checkpoint microsoft/TRELLIS-image-large mediante fine-tuning. Todos los experimentos se entrenaron y evaluaron en NVIDIA B200 con PyTorch 2.11.0 y CUDA 12.8, usando autocast bf16 en el codificador DINOv2. No se detalla el numero total de tokens de entrenamiento ni la composicion completa del dataset.

## Capacidades

- Generacion de activos 4D (3D dinamico) a partir de video de entrada.
- Salida en multiples representaciones: mallas, Gaussianas 3D y campos de radiancia.
- Generacion autorregresiva con condicionamiento temporal sobre la historia de fotogramas.
- Manejo de horizonte largo gracias a la aumentacion temporal-estructural.
- Generacion unificada de geometria y apariencia coherentes en el tiempo.
- Integracion con el ecosistema TRELLIS (decodificadores de malla, Gaussianas y radiancia).
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.
- Capacidades multilingues: no disponibles (etiquetado como ingles).

## Casos de uso

- Reconstruccion y animacion 4D desde video: dado un clip de video, MORPHOS genera un activo 3D dinamico coherente temporalmente, util para captura de movimiento y digitalizacion de objetos en movimiento.
- Creacion de contenido para videojuegos y VR/AR: generar mallas y Gaussianas 3D animadas a partir de grabaciones, reduciendo el trabajo manual de modelado y rigging.
- Efectos visuales y postproduccion: producir campos de radiancia dinamicos para insertar objetos 3D animados en escenas reales con coherencia de apariencia.
- Gemelos digitales y simulacion: convertir video de escenas reales en representaciones 4D para simulacion fisica o entrenamiento de agentes.
- Investigacion en generacion 4D: servir como base reproducible (codigo de inferencia, evaluacion y entrenamiento liberado) para experimentar con latentes temporales estructurados.
- Prototipado de activos 3D interactivos: generar rapidamente variantes de objetos dinamicos para previsualizacion en pipelines de diseno.
- Educacion y demostraciones: ilustrar conceptos de geometria y apariencia en movimiento mediante activos 4D generados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; los pesos suman aproximadamente 3,34 GB, pero el pipeline completo (codificador DINOv2, DiT y decodificadores) requiere VRAM adicional no especificada.
- GPU de referencia: NVIDIA B200 (Blackwell) con CUDA 12.8, entorno usado en todos los experimentos del paper.
- Compatibilidad: puede ejecutarse en GPUs Blackwell o en el entorno original de TRELLIS (CUDA 12.4).
- Cabe en GPU de consumo: no confirmado; el uso de flash-attn-2 en bf16 y las dependencias (spconv, nvdiffrast, kaolin, cumm) sugieren requisitos moderados a altos.
- Opciones de despliegue: scripts de setup propios (setup_b200.sh o setup.sh de TRELLIS) con conda, PyTorch, xformers, flash-attn, diffoctreerast, spconv, mipgaussian, kaolin y nvdiffrast.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Representaciones de salida | Contexto temporal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MORPHOS | Autorregresivo 4D (DiT de flujo) | Mallas, Gaussianas 3D, radiancia | Atencion causal sobre historia | MIT | Pesos y codigo publicos |
| microsoft/TRELLIS-image-large | Generativo 3D desde imagen | Mallas, Gaussianas 3D, radiancia | Estatico (sin tiempo) | no disponible en la informacion | Publico |
| Alternativas 4D desde video | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion: el repositorio tiene 0 descargas y 0 likes, lo que sugiere escasa validacion externa.
- Dependencia del video de entrada: la calidad del activo 4D generado depende fuertemente de la calidad y cobertura del video.
- Acumulacion de errores: aunque la aumentacion temporal-estructural la mitiga, la generacion autorregresiva de horizonte largo puede degradarse.
- Idioma: etiquetado unicamente para ingles; no se documenta soporte multilingue.
- Requisitos de entorno complejos: dependencias nativas (spconv, nvdiffrast, kaolin, FlexiCubes modificado) que complican el despliegue.
- Sin datos de benchmarks ni de sesgos publicados; riesgo de alucinacion geometrica no cuantificado.
- Licencia MIT permite uso comercial, pero conviene verificar las licencias de las dependencias (TRELLIS, FlexiCubes, DINOv2) y del modelo base.
- Pesos en formato .pt propietario de PyTorch; no hay versiones GGUF ni cuantizadas para despliegue ligero.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wlsgur1018/MORPHOS
- Dataset T-SLat-10K: https://huggingface.co/datasets/wlsgur1018/T-SLat-10K
- Pagina del proyecto: https://cvlab-kaist.github.io/MORPHOS/
- Repositorio GitHub: https://github.com/cvlab-kaist/MORPHOS
- Modelo base TRELLIS: https://huggingface.co/microsoft/TRELLIS-image-large
- Instalacion de TRELLIS: https://github.com/microsoft/TRELLIS#-installation
- FlexiCubes modificado: https://github.com/MaxtirError/FlexiCubes
- PyTorch3D: https://github.com/facebookresearch/pytorch3d
