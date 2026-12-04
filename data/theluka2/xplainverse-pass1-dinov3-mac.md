# theluka2/xplainverse-pass1-dinov3-mac

## Resumen
XPlainVerse Pass-1 — DINOv3-MAC es un clasificador binario de imágenes (real frente a generada por IA) publicado por el usuario theluka2 en Hugging Face. Se construye sobre el backbone DINOv3-Large (`vit_large_patch16_dinov3.lvd1689m`, preentrenado en LVD-1689M) al que se añade una cabeza de clasificación MAC (receta DINO-MAC) sobre las cuatro últimas capas, con adaptadores LoRA en las proyecciones qkv de la atención (r=32, α=64). El resultado es un checkpoint de aproximadamente 1,3 GB distribuido como `ckpt.pt` en PyTorch.

El modelo está diseñado como segunda torre "decorrelacionada" dentro de un sistema de fusión de logits junto a `theluka2/xplainverse-pass1-siglip2-dinov2`. En la entrega reportada, la fusión asigna peso 0,6 a este modelo y 0,4 al ensemble, con umbral de decisión 0,360. La salida es una probabilidad `p_fake` calculada sobre entradas de 512 píxeles, con soporte de test-time augmentation (TTA).

Es relevante en el contexto de la detección de deepfakes y de contenido sintético: entrena sobre 3.242.904 imágenes procedentes de cinco corpus (XPlainVerse, OpenFake, DFBench, SID-Set y NTIRE 2026 AIGen Detection) y reporta un macro-F1 de aproximadamente 0,974 en el holdout de 1.000 imágenes de XPlainVerse, que sube a aproximadamente 0,979 con TTA. El checkpoint es Apache-2.0, aunque los pesos del backbone DINOv3 exigen aceptar la licencia de Facebook Research.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (DINOv3-Large, `vit_large_patch16_dinov3.lvd1689m`) con cabeza MAC sobre las 4 últimas capas y LoRA en qkv |
| Parametros totales | no disponible (repo de 1,3 GB; backbone ViT-L) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de 512 px) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch `ckpt.pt`; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (clasificación de imagen, sin componente textual) |
| Licencia | Apache-2.0 para el checkpoint; pesos DINOv3 bajo licencia de Facebook Research |
| Formato de pesos | `ckpt.pt` (PyTorch, `state_dict`), ~1,3 GB |

## Arquitectura y entrenamiento
La arquitectura es un ViT-Large de DINOv3 (parches de 16×16, preentrenado en LVD-1689M) utilizado como extractor congelado o parcialmente adaptado: la cabeza MAC agrega características de las cuatro últimas capas y se aplican adaptadores LoRA (r=32, α=64) sobre las proyecciones qkv de la atención. La entrada se procesa a 512 píxeles y la salida es una probabilidad escalar `p_fake`. El checkpoint se guarda como `ckpt.pt` con la clave `model_state`.

El entrenamiento usa `manifest_all_v4.parquet`, con 3.242.904 imágenes: 559.000 de XPlainVerse (pooled), 1.729.876 de OpenFake (JPEG 0–23), 436.385 de DFBench train, 240.000 de SID-Set train+val y 277.643 de NTIRE AIGen train. Se realizan 2 épocas con focal loss y deep supervision, evaluando macro-F1 sobre el mismo holdout de 1.000 imágenes de XPlainVerse que el ensemble. No se documenta RLHF/DPO ni decodificación especulativa (no aplica a clasificación).

## Capacidades
- Clasificación binaria de imagen real frente a imagen generada por IA, con salida de probabilidad `p_fake`.
- Detección de deepfakes y contenido sintético en imágenes a 512 px.
- Test-time augmentation (TTA) para mejorar la robustez de la predicción.
- Fusión de logits con una segunda torre (`xplainverse-pass1-siglip2-dinov2`) mediante pesos y umbral configurables.
- Extracción de características DINOv3 reutilizable para otras tareas de visión (el backbone es un ViT-L preentrenado).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador de imagen.

## Casos de uso
- Moderación de contenido en plataformas: filtrar imágenes generadas por IA antes de publicación, usando `p_fake` con el umbral 0,360 y TTA para reducir falsos positivos en lotes grandes.
- Verificación periodística: señalizar imágenes sospechosas de ser sintéticas en flujos de fact-checking, combinando este modelo con la segunda torre mediante fusión de logits.
- Detección de deepfakes en entornos de RRHH o KYC: comprobar la autenticidad de fotos de perfil o documentos antes de validaciones manuales.
- Investigación en detección de contenido sintético: reproducir el pipeline de entrenamiento (focal loss, deep supervision, LoRA) sobre los corpus publicados para comparar recetas.
- Construcción de ensembles de detección: integrar este checkpoint como segundo miembro de un sistema de fusión con pesos 0,6/0,4 y umbral ajustable.
- Auditoría de datasets: etiquetar automáticamente grandes volúmenes de imágenes para estimar la proporción de contenido sintético en un corpus.
- Preprocesado en pipelines de visión: usar el backbone DINOv3-Large como extractor de características para tareas downstream (clasificación, recuperación, clustering).

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Macro-F1 en holdout XPlainVerse (1k) | ~0,974 |
| Macro-F1 con TTA | ~0,979 |
| Peso en la fusión de la entrega | 0,6 (frente a 0,4 del ensemble) |
| Umbral de decisión | 0,360 |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) por tratarse de un clasificador de imagen; los únicos datos son los de validación interna del autor.

## Requisitos de hardware
- VRAM estimada para inferencia: el checkpoint ocupa ~1,3 GB; con backbone ViT-L en fp16 se estiman aproximadamente 2–3 GB, y en fp32 en torno a 4–5 GB (estimación, no publicada).
- GPU recomendadas: cualquier GPU con al menos 6–8 GB de VRAM para fp16; A100/H100 para lotes grandes y entrenamiento; RTX 4090 para inferencia de alto throughput.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090 y similares.
- Opciones de despliegue: PyTorch nativo (carga de `ckpt.pt` mediante `create_dinov3_mac`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a un clasificador de imagen).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Base | Entrada | Licencia | Notas |
|---|---|---|---|---|
| XPlainVerse Pass-1 DINOv3-MAC | DINOv3-Large + MAC + LoRA | 512 px | Apache-2.0 (backbone con licencia FB) | Macro-F1 ~0,974; segunda torre de fusión |
| xplainverse-pass1-siglip2-dinov2 | SigLIP2 + DINOv2 | no disponible | no disponible | Primera torre del ensemble; fusión 0,4 |
| Detectores genéricos de IA (p. ej. basados en ViT/CLIP) | ViT/CLIP | variable | variable | No se dispone de comparación numérica en la información |

No se dispone de datos comparativos de benchmarks frente a alternativas en la información proporcionada.

## Limitaciones y advertencias
- Sesgos no documentados: no se reporta análisis de sesgo por demografía, dominio o tipo de generador.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí de falsos positivos/negativos en la clasificación; el macro-F1 ~0,974 procede de un holdout de solo 1.000 imágenes.
- Limitaciones de contexto o idioma: no aplica idioma; la entrada está fijada a 512 px y el rendimiento puede degradarse con imágenes de otras resoluciones o compresiones distintas a las del entrenamiento.
- Restricciones de licencia: el checkpoint es Apache-2.0, pero los pesos DINOv3 requieren aceptar la licencia de Facebook Research y pueden imponer condiciones adicionales para uso comercial.
- Caveats para producción: el umbral 0,360 y los pesos de fusión 0,6/0,4 están calibrados para la entrega concreta; deben revalidarse en el dominio objetivo. El modelo depende de un backbone "gated" en Hugging Face, lo que añade un paso de aceptación de licencia en el despliegue.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/theluka2/xplainverse-pass1-dinov3-mac
- Modelo base DINOv3: https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
- Segunda torre del ensemble: https://huggingface.co/theluka2/xplainverse-pass1-siglip2-dinov2
- Paper (MRAC '26): https://doi.org/10.1145/3840474.3840547
- Código: https://github.com/TheLukaDragar/XPlainVerse-ACMChallenge
- Dataset XPlainVerse: https://huggingface.co/datasets/Abhijeet8901/XPlainVerse
- Dataset OpenFake: https://huggingface.co/datasets/ComplexDataLab/OpenFake
- Dataset DFBench: https://huggingface.co/datasets/IntMeGroup/DFBench
- Dataset SID-Set: https://huggingface.co/datasets/saberzl/SID_Set
- Dataset NTIRE Robust AIGen Detection: https://huggingface.co/datasets/deepfakesMSU/NTIRE-RobustAIGenDetection-train
