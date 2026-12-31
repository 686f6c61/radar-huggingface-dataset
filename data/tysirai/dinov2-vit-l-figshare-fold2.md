# tysirai/DINOv2-ViT-L-Figshare-fold2

## Resumen

DINOv2-ViT-L-Figshare-fold2 es una sonda lineal (linear probe) de clasificación multiclase de tumores cerebrales construida sobre el encoder congelado DINOv2 ViT-L/14 (variante `vit_large_patch14_dinov2.lvd142m` de timm). Lo publica el usuario tysirai bajo el marco TysirAI, que empaqueta el grafo de inferencia (encoder más cabeza de clasificación) como un modelo "hosted" que se carga mediante la librería `tysirai`.

El modelo recibe una imagen y devuelve logits, probabilidades y etiqueta para tres clases: meningioma, glioma y tumor pituitario. Es una de las cinco sondas de una validación cruzada de 5 folds sobre el conjunto Figshare de tumores cerebrales; esta corresponde al fold 2 y se entrenó con los folds 1, 3, 4 y 5 (2.385 filas), por lo que solo es válida para evaluar sobre el fold 2.

Su relevancia es metodológica más que de producto: demuestra un patrón de reutilización de encoders de visión autosupervisados con cabezas ligeras, con trazabilidad de commits, verificación SHA-256 de pesos externos y métricas de fidelidad numérica. El repositorio no almacena los pesos del encoder (0,0 GB de tamaño), sino únicamente la cabeza lineal.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer ViT-L/14 (DINOv2) congelado + regresión logística lineal multiclase |
| Parametros totales | No disponible (el recuento de parámetros no está verificado; no se infiere tamaño de pesos a partir de él) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (entrada de imagen; etiquetas en inglés: meningioma, glioma, pituitary tumor) |
| Licencia | Apache-2.0 (código y pesos); datos de entrenamiento CC-BY-4.0 (Figshare) |
| Formato de pesos | safetensors (cabeza lineal en el repo; encoder externo cargado desde timm en commit fijado) |
| Pipeline | image-classification (medical/classification/multiclass) |
| Entrada | `images` (imagen RGB) |
| Salidas | `cls:logits` Tensor(B, C), `cls:probs` Tensor(B, C) opcional, `cls:label` Tensor(B) int64 opcional |

## Arquitectura y entrenamiento

El encoder es un ViT-L/14 de DINOv2, preentrenado de forma autosupervisada sobre LVD-142M (imágenes naturales) según Oquab et al., TMLR 2024. Sobre ese encoder congelado se extraen las características `enc:features` y se ajusta una regresión logística de scikit-learn con estandarización incorporada en la propia cabeza, C = 1 y `max_iter` = 1000, mediante la receta `probe/1` (`src/tysirai/packs/brain/recipes/dinov2-vitl-figshare-v1.yaml`).

Los datos de entrenamiento son `tysirai/Figshare-Brain-Tumor-Cls@v1` en los splits fold1, fold3, fold4 y fold5, con un total de 2.385 filas y objetivo `tumor` con 3 clases. El hiperparámetro C se eligió entre 1e-5, 1e-4, 1e-3, 1e-2, 0,1, 1 y 10 maximizando balanced accuracy sobre un 10% de las filas de entrenamiento agrupadas por paciente (247 filas, balanced accuracy 0,9276), con semilla 0. El ajuste se ejecutó en una GPU NVIDIA L4 con CUDA 13.0, PyTorch 2.14.1+cu130 y Python 3.12.16. No hubo RLHF, DPO ni entrenamiento de código ni de la cabeza más allá de la regresión logística.

Los pesos del encoder no se copian en el repositorio: el grafo los carga desde `timm/vit_large_patch14_dinov2.lvd142m` en el commit `4741e1cafbf45415e77074bb0cb42dba76c8684a` y verifica su SHA-256. El modelo incluye un conjunto de fidelidad con tolerancias atol/rtol: `cls:probs` atol 0,0001 y rtol 0; `cls:logits` atol 0,001 y rtol 0; `cls:label` atol 0 y rtol 0.

## Capacidades

- Clasificación de imagen multiclase en 3 clases: meningioma, glioma y tumor pituitario.
- Extracción de características visuales mediante el encoder DINOv2 ViT-L/14 subyacente (`enc:features`), aunque no se expone como salida en la interfaz pública del modelo.
- Salidas calibradas como logits y probabilidades (`cls:probs`) además de la etiqueta discreta (`cls:label`).
- Procesamiento por lotes: los tensores de salida tienen dimensión de batch B.
- No soporta tool calling, ni razonamiento multi-paso, ni agentes, ni capacidades multilingües de texto.
- El ejemplo oficial de la model card muestra una única imagen de ejemplo (meningioma), con la advertencia explícita de que es un ejemplo de software y no un diagnóstico.

## Casos de uso

- Validación de pipelines de clasificación médica: usar el modelo como referencia reproducible de fold 2 para comprobar que una implementación propia del protocolo `brain/figshare-fold2@v1` obtiene balanced accuracy cercana a 0,884 sobre el mismo split.
- Investigación en learning con modelos congelados: verificar el rendimiento de sondas lineales sobre características DINOv2 ViT-L/14 en una tarea de dominio médico concreta antes de invertir en fine-tuning completo.
- Experimentos de selección de hiperparámetros: replicar la búsqueda de C con validación agrupada por paciente y comparar el efecto de la regularización en balanced accuracy.
- Docencia y formación en visión por computador: mostrar el flujo completo encoder preentrenado más cabeza lineal, con trazabilidad de commits, semilla y verificación de integridad de pesos.
- Pruebas de integración del runtime TysirAI: el modelo sirve para validar la carga de pesos externos por commit, la verificación SHA-256 y los umbrales de fidelidad numérica de la plataforma.
- Preparación de líneas base para clasificación de tumores cerebrales: emplear las métricas del fold 2 como baseline antes de probar encoders alternativos (por ejemplo, ViT-B o Swin) con el mismo protocolo.

## Benchmarks y rendimiento

| Metrica | Valor (fold 2) |
|---|---|
| Balanced accuracy | 0,884 (intervalo de confianza del 95%: 0,857 a 0,908, remuestreando cortes; un tablero que remuestree pacientes completos dará un intervalo más amplio) |
| Accuracy | 0,895 |
| Macro F1 | 0,887 |
| Balanced accuracy en validación interna (C elegido) | 0,9276 (247 filas, 10% agrupado por paciente) |

No se han publicado otros resultados de benchmarks en la información disponible. No se describe comparación con modelos de la misma tarea en el material proporcionado.

## Requisitos de hardware

- El repositorio tiene un tamaño de 0,0 GB: solo contiene la cabeza lineal. Los pesos del encoder ViT-L/14 se descargan por separado desde `timm/vit_large_patch14_dinov2.lvd142m`.
- VRAM estimada: no disponible de forma explícita. El entrenamiento se ejecutó en una NVIDIA L4; el tamaño del encoder ViT-L/14 no está indicado en el material.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la librería `tysirai` con la llamada `tysirai.load("hf://tysirai/DINOv2-ViT-L-Figshare-fold2@v1")`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo de clasificación).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de comparativas publicadas en la información proporcionada. Como referencias del mismo ecosistema se listan:

| Modelo | Relación | Licencia | Disponibilidad |
|---|---|---|---|
| `timm/vit_large_patch14_dinov2.lvd142m` | Encoder base DINOv2 ViT-L/14 sin cabeza de clasificación | Apache-2.0 | Hugging Face (commit fijado por este modelo) |
| `tysirai/DINOv2-ViT-L-Figshare` | Sonda idéntica para el fold 1; no debe evaluarse en el fold 2 porque se entrenó con él | Apache-2.0 | Hugging Face |
| `tysirai/DINOv2-ViT-L-Figshare-fold2` | Sonda de este modelo, entrenada sin el fold 2 | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Solo uso en investigación; la model card indica explícitamente que no es para diagnóstico.
- No debe evaluarse esta sonda en los folds 1, 3, 4 ni 5: se entrenó con ellos, por lo que las métricas serían artificialmente altas. El fold 2 es el único conjunto de evaluación válido.
- La validación cruzada de 5 folds da cinco sondas distintas; usar la fold equivocada invalida cualquier comparación.
- El intervalo de confianza publicado (0,857 a 0,908) se calculó remuestreando cortes, no pacientes completos; un análisis por paciente agrupado daría un intervalo más amplio.
- Riesgo de alucinación / mala calibración: el modelo asigna siempre una de tres clases con logits y probabilidades; no dispone de clase "desconocida" ni rechazo, por lo que imágenes fuera de dominio pueden recibir predicciones con aparente confianza.
- Sesgos: no se reportan análisis de sesgo demográfico, de fabricante de escáner ni de protocolo de adquisición.
- El encoder se carga de un repositorio externo en un commit concreto y se verifica SHA-256; cambiar de commit o no verificar la integridad puede alterar las salidas.
- Restricciones de licencia: código y pesos Apache-2.0; los datos de entrenamiento no son públicos en su versión procesada y proceden de Figshare bajo CC-BY-4.0, por lo que el uso comercial requiere revisar las condiciones de atribución de los datos originales.
- La receta reportada no registró un commit que contenga el código del ajuste; la reproducibilidad exacta depende del archivo de receta enlazado en el repositorio de TysirAI.
- No hay soporte multilingüe ni de texto: la interfaz solo acepta imágenes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/DINOv2-ViT-L-Figshare-fold2
- Encoder DINOv2 ViT-L/14 en timm: https://huggingface.co/timm/vit_large_patch14_dinov2.lvd142m
- Paper DINOv2 (Oquab et al., TMLR 2024): https://arxiv.org/abs/2304.07193
- Código original DINOv2: https://github.com/facebookresearch/dinov2
- Receta de entrenamiento: https://github.com/tysirai/tysirai/blob/20add00e96d2bb6aa59a0245eaa68650f29c4f85/src/tysirai/packs/brain/recipes/dinov2-vitl-figshare-v1.yaml
- Ejemplo de imagen de entrada: https://github.com/tysirai/examples/blob/samples-v1/samples/brain/meningioma.jpg
- Repositorio de ejemplos de TysirAI: https://github.com/tysirai/examples
- Datos de origen: Figshare (CC-BY-4.0)
