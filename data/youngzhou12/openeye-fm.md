# youngzhou12/OPENEye-FM

## Resumen

OPENEye-FM es un modelo fundacional visión-lenguaje para fotografías de fondo de ojo en color, desarrollado por Yang Zhou y colaboradores (autor de Hugging Face: youngzhou12). Resuelve el problema de la clasificación de enfermedades y signos oftalmológicos de forma unificada: alinea imágenes con descripciones textuales de 36 etiquetas de enfermedad y signo, lo que permite clasificación multietiqueta, ajuste fino, linear probing, few-shot y clasificación zero-shot sobre un único checkpoint.

El modelo se basa en un codificador de imagen ViT-B/14 con 4 registros inicializado desde DINOv2 (`vit_base_patch14_reg4_dinov2.lvd142m`) y un codificador de texto congelado Sentence-BERT `all-MiniLM-L6-v2`. Emplea una función de pérdida de entropía cruzada binaria multietiqueta enmascarada sobre 36 etiquetas, y produce logits independientes (sigmoide por etiqueta, no softmax sumatorio).

Es relevante ahora por su entrenamiento sobre OPENEye-Data, un conjunto armonizado de 233.651 fotografías de fondo de ojo provenientes de 37 datasets de código abierto, con 178 anotaciones originales normalizadas a 36 etiquetas. La pretensión de entrenar en aproximadamente 2 horas sobre una única NVIDIA A100 y publicar bajo licencia MIT lo sitúa como una alternativa ligera y reproducible para adaptación eficiente en oftalmología.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language de dos torres: ViT-B/14 con 4 registros (inicializado desde DINOv2) + Sentence-BERT `all-MiniLM-L6-v2` congelado |
| Parametros totales | No disponible (checkpoint PyTorch de 462 MB en `OpenEye.pth`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; entrada de imagen 224 × 224 píxeles, 36 etiquetas de salida |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch state dict (`OpenEye.pth`, 462 MB); repo de 0,5 GB |

## Arquitectura y entrenamiento

La arquitectura combina dos codificadores. El codificador de imagen es un ViT-B/14 con 4 registros, inicializado a partir de `timm/vit_base_patch14_reg4_dinov2.lvd142m`, que procesa fotografías de fondo de ojo en color redimensionadas a 224 × 224. El codificador de texto es `sentence-transformers/all-MiniLM-L6-v2`, congelado, que convierte descripciones textuales de cada etiqueta en embeddings; el modelo construye un "book" de prompts con `encode_prompts` y calcula los logits sobre 36 etiquetas mediante la combinación de las representaciones de imagen y texto.

El objetivo de entrenamiento es entropía cruzada binaria multietiqueta enmascarada, ignorando las etiquetas desconocidas. Los datos de entrenamiento proceden de OPENEye-Data: 233.651 fotografías de fondo de ojo en color de 37 datasets de código abierto, con 178 anotaciones originales armonizadas a 36 etiquetas de enfermedad y signo, y un manifiesto de etiquetas más un script para reconstruir las imágenes a partir de sus fuentes públicas en el repositorio de GitHub. La pretensión de entrenamiento reportada es de aproximadamente 2 horas en una única GPU NVIDIA A100.

## Capacidades

- Clasificación de enfermedades y signos en fotografías de fondo de ojo en color: 36 etiquetas de salida en el orden del manifiesto de etiquetas.
- Inferencia zero-shot: el modelo puede puntuar cualquier texto de etiqueta, no limitado a las 36 etiquetas fijas, mediante `encode_prompts`.
- Ajuste fino (fine-tuning), linear probing y aprendizaje few-shot documentados en el README de GitHub.
- Clasificación multietiqueta con probabilidades sigmoideas independientes por etiqueta (no suman 1).
- Evaluación zero-shot a nivel de dataset documentada en el repositorio.
- Visión médica oftalmológica (retina, fondo de ojo); no dispone de capacidades de texto generativo, visión general, tool calling ni razonamiento multi-paso.

## Casos de uso

- Investigación en IA oftalmológica: el modelo sirve como punto de partida preentrenado sobre 233.651 imágenes de fondo de ojo para experimentos de adaptación con linear probing o ajuste fino en nuevas cohortes.
- Detección zero-shot de retinopatía diabética, glaucoma y degeneración macular asociada a la edad: usando prompts textuales de cada etiqueta sin entrenamiento adicional, útil para cribado preliminar en investigación.
- Etiquetado asistido de datasets: clasificación multietiqueta sobre 36 etiquetas para preanotar imágenes nuevas antes de revisión por especialistas, aprovechando la tolerancia a etiquetas desconocidas durante el entrenamiento.
- Adaptación few-shot a dominios concretos: con pocas imágenes etiquetadas de un nuevo equipo o población, el ajuste fino del ViT-B/14 permite construir clasificadores específicos con coste de cómputo bajo.
- Evaluación comparativa de sistemas de cribado: el checkpoint único permite generar puntuaciones sobre datasets públicos (como IDRiD) y comparar metodologías de armonización de etiquetas.
- Estudio de armonización de etiquetas: el manifiesto de 36 etiquetas y la alineación con descripciones textuales sirven para investigar cómo unificar anotaciones heterogéneas de 37 datasets distintos.
- Prototipado en hardware limitado: un ViT-B/14 con ViT de 224 × 224 y un encoder de texto MiniLM puede ejecutarse en GPU de consumo, facilitando experimentos académicos sin grandes recursos.

## Benchmarks y rendimiento

Datos reportados en la model card, procedentes del paper en revisión:

| Evaluación | AUC | F1 |
|---|---|---|
| 11 tareas de clasificación de enfermedades (media) | 93,2 % | 65,3 % |
| Detección zero-shot de enfermedades (media) | 89,8 % | 55,0 % |

No se han publicado resultados de benchmarks desglosados (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint de 462 MB corresponde a un ViT-B/14 (~86 M parámetros) y un MiniLM (~22 M parámetros), por lo que la inferencia en float32 debería ajustarse holgadamente en GPUs de consumo de 8 GB o superiores.
- GPU recomendadas: la model card indica que el entrenamiento se realizó en una única NVIDIA A100; no se especifican recomendaciones de despliegue.
- Cabe en GPU de consumo: previsiblemente sí, en tarjetas con al menos 8 GB de VRAM (datos exactos no disponibles).
- Opciones de despliegue: PyTorch con el código del repositorio de GitHub (`models`, `inference`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OPENEye-FM | No disponible (checkpoint 462 MB) | Imagen 224 × 224, 36 etiquetas | AUC 93,2 % (11 tareas), AUC zero-shot 89,8 % | MIT | Hugging Face y GitHub |
| Resto de modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de modelos comparables de la misma categoría (visión-lenguaje para fondo de ojo) con datos verificables.

## Limitaciones y advertencias

- Uso previsto exclusivamente para investigación en IA oftalmológica; no está aprobado para diagnóstico clínico ni decisiones de tratamiento.
- Los datos de entrenamiento provienen de 37 datasets de código abierto y a cada imagen le aplica la licencia de su dataset de origen; el script de reconstrucción en GitHub debe revisarse caso por caso.
- Solo se documenta inglés para textos de etiqueta; no hay evaluación multilingüe.
- El rendimiento F1 es notablemente inferior al AUC (65,3 % frente a 93,2 % en clasificación; 55,0 % frente a 89,8 % en zero-shot), lo que sugiere limitaciones en umbralización y precisión para etiquetas individuales.
- No hay información sobre sesgos por población, equipo de captura o calidad de imagen.
- Riesgo de falsos positivos/negativos en contextos clínicos; las puntuaciones sigmoideas independientes no forman una distribución de probabilidad conjunta.
- No se documentan opciones de cuantización ni de despliegue en motores de inferencia optimizados.

## Enlaces

- Hugging Face: https://huggingface.co/youngzhou12/OPENEye-FM
- Repositorio de código: https://github.com/yangzhou12/OPENEye-FM
- Lista de etiquetas: https://github.com/yangzhou12/OPENEye-FM/blob/main/labels/openeye_labels.json
- Modelo base de imagen: https://huggingface.co/timm/vit_base_patch14_reg4_dinov2.lvd142m
- Modelo base de texto: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Dataset de imagen de ejemplo (IDRiD): https://idrid.grand-challenge.org/
- Paper: en revisión (no disponible enlace)
