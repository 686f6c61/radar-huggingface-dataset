# VBoussot/impact-torchscript-models

## Resumen

El repositorio `VBoussot/impact-torchscript-models` no contiene un modelo de lenguaje, sino una colección de modelos de visión por computador exportados a TorchScript y ONNX para su uso con la métrica de similitud semántica IMPACT, orientada al registro de imágenes médicas. Lo publica V. Boussot y el trabajo asociado, "IMPACT: A Generic Semantic Loss for Multimodal Medical Image Registration" (arXiv:2503.24121), está en revisión. La métrica se integra en el framework Elastix y compara características profundas en lugar de intensidades, lo que permite registrar imágenes de modalidades distintas (por ejemplo, CT y MR).

El repositorio agrupa tres familias: los codificadores Anatomix (una U-Net de 4 niveles y una variante ViT denominada PrimusV2 de 27,1 M de parámetros), tres redes de segmentación IMPACT-Seg (Fine3D, Fine2.5D y Coarse) entrenadas para CT, CBCT y MR, y exportaciones ONNX de la distancia perceptual LPIPS con redes alex, vgg y squeeze. El tamaño total del repositorio es de 15,6 GB, con licencia Apache 2.0 para el código de exportación, aunque los pesos de origen tienen términos propios recogidos en `NOTICE` y `LICENSES/`.

Su relevancia actual radica en que ofrece pesos listos para producción en formatos sin dependencia de PyTorch (TorchScript y ONNX), con utilidades de manejo, mapas de parámetros de ejemplo y un entorno Docker reproducible, lo que facilita reproducir resultados y desplegar el registro en pipelines clínicos o de investigación sin reentrenar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | U-Net 3D (Anatomix, IMPACT-Seg Fine3D/Coarse), ViT PrimusV2 (AnatomixDevViT), red 2.5D sobre 5 cortes axiales (Fine2.5D), CNN perceptual (LPIPS con alex/vgg/squeeze) |
| Parámetros totales | 27,1 M en AnatomixDevViT; no disponible para el resto |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelos de imagen) |
| Tipos de cuantización | no disponible (exportaciones en precisión original, float32) |
| Idiomas soportados | no aplica (procesamiento de imagen médica) |
| Licencia | Apache 2.0 para el repositorio; pesos de origen con términos propios (ver `NOTICE` y `LICENSES/`) |
| Formato de pesos | TorchScript (`.pt`) y ONNX (`.onnx`) |

## Arquitectura y entrenamiento

Anatomix es una U-Net de 4 niveles con 16 canales de características y entrada de tamaño libre siempre que cada eje sea múltiplo de 16. La variante AnatomixDevViT emplea un ViT PrimusV2 de 27,1 M de parámetros con 32 canales de características y una embedding posicional dimensionada para un cubo de 128 vóxeles, por lo que debe evaluarse parche a parche a 128×128×128 (configuración `PatchSize 128 128 128` en Elastix o `feature_patch: 128` en el motor FireANTs de KonfAI). Ambos se trazan en modo evaluación para que las capas de normalización usen estadísticas aprendidas; una revisión anterior de `Anatomix.pt` se trazó en modo entrenamiento y producía características de rango aproximadamente ±109 frente a ±5 actuales, con correlación de 0,21 sobre entrada aleatoria.

IMPACT-Seg incluye tres redes: Fine3D (U-Net 3D con encoder residual, canales/stride 32/1, 64/2, 128/4, 256/8, 320/16, 512/32, decoder 32/1 y head 132/1, entrenada a 1,5×1,5×2 mm), Fine2.5D (red 2D aplicada a 5 cortes axiales adyacentes con el mismo esquema de canales, stride solo en el plano, entrenada a 1,5×1,5×2 mm) y Coarse (U-Net 3D con 16/1, 32/2, 64/4, 128/8, 192/16, decoder 16/1 y head 12/1, entrenada a 3 mm). Cada red devuelve las etapas del encoder, el último bloque del decoder y el one-hot de la etiqueta por vóxel, estandariza la entrada con `stats` (media y desviación) y la reorienta a RAS con `direction`. Fine2.5D refleja los cortes vecinos en los extremos del volumen y sus BatchNorms usan estadísticas aprendidas, por lo que no requiere `norms`.

LPIPS se exporta en ONNX desde la versión 0.1 del paquete `lpips` con las redes `alex`, `vgg` y `squeeze`, con entradas `in0` e `in1` en float32 de forma `[N, 3, H, W]` en el rango [-1, 1] y salida de distancia `[N, 1, 1, 1]`, con N, H y W libres. No se dispone de datos sobre el número de tokens, composición del dataset ni uso de RLHF/DPO, ya que no son modelos de lenguaje.

## Capacidades

- Extracción de características profundas para registro de imágenes médicas multimodales (CT, CBCT, MR).
- Segmentación semántica por vóxel con salida one-hot en las redes IMPACT-Seg.
- Cálculo de distancia perceptual aprendida (LPIPS) entre pares de imágenes.
- Estandarización de entrada y reorientación a RAS integradas en los módulos TorchScript.
- Soporte de tamaños de entrada arbitrarios (con redondeo hacia arriba en lados impares y recorte de cada paso del decoder a su skip), salvo AnatomixDevViT, restringido a 128×128×128.
- Ejecución en motores que no dependen de PyTorch (ONNX Runtime) para LPIPS.
- Integración con Elastix (parámetro `PatchSize`) y con el motor FireANTs de KonfAI (`feature_patch`).
- No dispone de tool calling, capacidades de agente, multilingües ni de generación de texto.

## Casos de uso

- Registro multimodal CT-MR en planificación de radioterapia: usar los codificadores Anatomix o IMPACT-Seg como extractores de características para calcular la métrica IMPACT dentro de Elastix, comparando representaciones semánticas en lugar de intensidades y evitando el fallo típico del registro por intensidad entre modalidades.
- Segmentación automática de órganos en CT, CBCT y MR: desplegar Fine3D o Coarse según la resolución objetivo (1,5×1,5×2 mm o 3 mm) y obtener etiquetas one-hot por vóxel listas para contorneo.
- Segmentación 2.5D con memoria reducida: emplear Fine2.5D cuando la VRAM disponible impida cargar una U-Net 3D completa, procesando volúmenes como pilas de cortes axiales con contexto de dos vecinos por lado.
- Evaluación de calidad de imagen reconstruida: usar las exportaciones ONNX de LPIPS (alex, vgg o squeeze) en pipelines de posprocesado que no ejecutan PyTorch para medir distancias perceptuales entre imagen de referencia y reconstruida.
- Registro de parches en volúmenes grandes: con AnatomixDevViT, dividir el volumen en parches de 128×128×128 (configuración `feature_patch: 128`) para calcular características consistentes con la embedding posicional del modelo.
- Reproducibilidad de experimentos clínicos: fijar la revisión (`revision="<sha>"`) en `ImpactModelConfiguration` para reproducir resultados obtenidos con versiones anteriores de `Anatomix.pt` trazadas en modo entrenamiento.
- Despliegue en contenedores: usar el entorno Docker incluido en el repositorio para ejecutar los modelos y los mapas de parámetros de ejemplo sin configurar dependencias manualmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta comprobaciones de equivalencia: en parches propios de un CT y un MR reales, cada capa de las redes IMPACT-Seg coincide vóxel a vóxel con la salida de la red original y la head coincide con sus etiquetas; las exportaciones de DINOv2 Small difieren en aproximadamente 7e-3 con estadísticas y coinciden hasta 9e-6 sin ellas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repositorio ocupa 15,6 GB, pero el tamaño por modelo individual no se detalla.
- GPU recomendadas: no disponible. Los modelos son de tamaño moderado (27,1 M de parámetros en AnatomixDevViT; el resto no se especifica) y las entradas 3D pueden consumir memoria considerable según el volumen.
- Cabe en GPU consumer: probablemente sí para los modelos pequeños, pero no hay datos confirmados en la información proporcionada.
- Opciones de despliegue: TorchScript (ejecución con PyTorch o libtorch), ONNX Runtime para LPIPS, Elastix (con `PatchSize`) y KonfAI FireANTs (con `feature_patch`), además del entorno Docker incluido.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IMPACT TorchScript (este repo) | Registro y segmentación médica | 27,1 M (ViT); no disponible el resto | Volumen libre (múltiplo de 16) o 128³ para ViT | Apache 2.0 (repo); pesos con términos propios | Hugging Face, TorchScript/ONNX |
| Anatomix original | Segmentación médica | no disponible | Volumen libre | no disponible en la información | GitHub (neel-dey/anatomix) |
| IMPACT-Seg original | Segmentación CT/CBCT/MR | no disponible | Parches de la app | no disponible en la información | Hugging Face (HCedric/IMPACTSeg) |
| LPIPS (paquete `lpips` 0.1) | Distancia perceptual | no disponible | Imágenes 2D libres | no disponible en la información | PyPI |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes, y no tiene capacidades multilingües.
- AnatomixDevViT solo acepta entradas de 128×128×128; otros tamaños requieren evaluación por parches.
- Las redes 3D IMPACT-Seg necesitan `norms` y, sin ellos, la etapa más profunda exige un lado mayor de 32 vóxeles (16 en Coarse) para evitar normalizar un único vóxel.
- Fine2.5D refleja los cortes vecinos en los extremos del volumen, lo que introduce una suposición de contigüidad que puede no cumplirse en volúmenes con cortes faltantes.
- Los pesos de origen tienen términos distintos de Apache 2.0: TotalSegmentator publica parte de sus tareas bajo Apache 2.0 y el resto tras un número de licencia (solo se exportan las abiertas), y los checkpoints de DINOv3 están cubiertos por el DINOv3 License Agreement, por lo que se construyen localmente en lugar de redistribuirse. Revisar `NOTICE` y `LICENSES/` antes de uso comercial.
- La revisión de `Anatomix.pt` anterior al 2026-09-23 se trazó en modo entrenamiento y produce características con escala y correlación distintas; fijar la revisión para reproducir resultados antiguos.
- No hay datos publicados de sesgos, tasas de alucinación (no aplica) ni rendimiento cuantitativo en benchmarks.
- El pipeline de Hugging Face no está disponible, lo que limita el uso directo con las utilidades estándar de la plataforma.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/VBoussot/impact-torchscript-models
- Preprint IMPACT: https://arxiv.org/abs/2503.24121
- Implementación de IMPACT y exportaciones: https://github.com/vboussot/ImpactLoss
- Scripts de exportación Anatomix: https://github.com/vboussot/ImpactLoss/tree/main/Data/Models/builds/Anatomix
- Scripts de exportación IMPACT-Seg: https://github.com/vboussot/ImpactLoss/tree/main/Data/Models/builds/ImpactSeg
- Anatomix original: https://github.com/neel-dey/anatomix
- IMPACT-Seg original: https://github.com/HEMONCedric/IMPACTSeg
- IMPACT-Seg en Hugging Face: https://huggingface.co/HCedric/IMACTSeg (referencia citada en la model card como HCedric/IMPACTSeg)
