# tysirai/DINOv2-ViT-L-Figshare-fold3

## Resumen

DINOv2-ViT-L-Figshare-fold3 es un modelo de clasificación multiclase de imágenes médicas cerebrales publicado por TysirAI. No es un modelo entrenado desde cero, sino una sonda lineal (regresión logística de scikit-learn) ajustada sobre las características extraídas por un congelado DINOv2 ViT-L (`timm/vit_large_patch14_dinov2.lvd142m`) para distinguir tres tipos de tumor: meningioma, glioma y tumor hipofisario.

El modelo forma parte de una validación cruzada de cinco pliegues sobre el conjunto de datos Figshare de tumores cerebrales. Esta variante concreta es el pliegue 3, entrenada con los pliegues 1, 2, 4 y 5 (2.492 filas) y evaluada solo sobre el pliegue 3, donde obtiene una balanced accuracy de 0,894 (intervalo del 95 %: 0,868-0,919), una accuracy de 0,897 y un macro F1 de 0,888.

Su relevancia es acotada y metodológica: sirve como ejemplo de sonda lineal reproducible para clasificación multiclase médica con un backbone ViT-L de propósito general, con los pesos del encoder fijados a un commit concreto y verificados por SHA-256. Está marcado explícitamente como uso de investigación y no para diagnóstico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder DINOv2 ViT-L (Vision Transformer, patch 14) congelado + cabeza lineal de regresión logística (estandarización incluida en la cabeza) |
| Parámetros totales | no disponible (la sonda lineal no está cuantificada; el encoder DINOv2 ViT-L se carga externamente desde timm, no se aloja en el repositorio) |
| Parámetros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de visión; tamaño de imagen no especificado en la información disponible) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de imagen, no de texto) |
| Licencia | Apache-2.0 (código y pesos); datos de entrenamiento: no públicos, CC-BY-4.0 (Figshare) |
| Formato de pesos | safetensors (cabeza lineal en el repo; encoder externo en safetensors desde `timm/vit_large_patch14_dinov2.lvd142m`) |

## Arquitectura y entrenamiento

La arquitectura es una sonda lineal sobre un ViT-L de DINOv2 (backbone de auto-supervisión visual de Oquab et al., TMLR 2024). El encoder se mantiene completamente congelado y las características de salida (`enc:features`) se pasan a una regresión logística multiclase de scikit-learn con estandarización plegada dentro de la cabeza. El parámetro de regularización C = 0,01 se eligió entre {1e-5, 1e-4, 1e-3, 0,01, 0,1, 1, 10} maximizando balanced accuracy sobre un 10 % de las filas de entrenamiento agrupadas por paciente (249 filas, balanced accuracy 0,8594), y después se ajustó sobre las 2.492 filas completas de los pliegues 1, 2, 4 y 5. Semilla: 0.

El entrenamiento se realizó con la receta `probe/1` de TysirAI sobre `tysirai/Figshare-Brain-Tumor-Cls@v1` (datos de Figshare, licencia CC-BY-4.0) en una NVIDIA L4 con CUDA 13.0, PyTorch 2.14.1+cu130 y Python 3.12.16. No hubo entrenamiento de los pesos del encoder; el repositorio solo contiene la cabeza lineal, y el encoder se carga desde `timm/vit_large_patch14_dinov2.lvd142m` en el commit `4741e1cafbf45415e77074bb0cb42dba76c8684a` con verificación SHA-256. No se emplea RLHF, DPO ni entrenamiento con instrucciones: es una sonda discriminativa supervisada.

## Capacidades

- Clasificación multiclase de imágenes médicas cerebrales en tres clases: meningioma, glioma y tumor hipofisario.
- Salida de logits (`cls:logits`), probabilidades opcionales (`cls:probs`) y etiqueta predicha (`cls:label`).
- Extracción de características visuales a través del encoder DINOv2 congelado (`enc:features`).
- Inferencia por lotes (`Tensor(B, C)`).
- Verificación de fidelidad numérica frente a una salida de referencia (tolerancias definidas para `cls:probs`, `cls:logits` y `cls:label`).
- No dispone de generación de texto, razonamiento, código, tool calling, capacidades de agente ni multilingüismo: es un modelo puramente de visión y clasificación.

## Casos de uso

- **Evaluación metodológica de sondas lineales en imágenes médicas**: usar este modelo como referencia reproducible para comparar cómo rinde un backbone DINOv2 ViT-L congelado frente a encoders específicos de dominio en clasificación de tumores cerebrales. El protocolo de CV de cinco pliegues y los ficheros de receta están publicados.
- **Prototipado de pipelines de clasificación radiológica**: integrar el modelo mediante la librería `tysirai` (carga con `tysirai.load("hf://tysirai/DINOv2-ViT-L-Figshare-fold3@v1")`) para obtener logits y etiquetas sobre lotes de imágenes en un flujo de investigación, no en producción clínica.
- **Extracción de características para transferencia**: reutilizar `enc:features` del backbone DINOv2 congelado para entrenar clasificadores alternativos (por ejemplo, SVM, MLP o cabezas más profundas) sobre el conjunto de datos Figshare u otros de imágenes cerebrales.
- **Docencia y divulgación sobre evaluación correcta en clasificación médica**: ilustrar por qué una sonda debe evaluarse solo en el pliegue reservado. El autor advierte explícitamente que no debe puntuarse este pliegue 3 con pliegues distintos, ya que se entrenó con ellos.
- **Auditoría de reproducibilidad y trazabilidad de pesos**: el modelo fija commits, verificaciones SHA-256 y tolerancias de fidelidad (`cls:probs` atol 1e-4, `cls:logits` atol 1e-3), lo que sirve para practicar pipelines de verificación de artefactos en investigación.
- **Comparación entre pliegues de validación cruzada**: junto con `tysirai/DINOv2-ViT-L-Figshare` (pliegue 1), permite analizar la variabilidad entre pliegues del mismo protocolo (`brain/figshare-fold3@v1`).

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el pliegue de test (fold 3):

| Métrica | Valor | Intervalo del 95 % |
|---|---|---|
| Balanced accuracy | 0,894 | 0,868-0,919 (remuestreando por cortes; el intervalo es más ancho si se remuestrea por pacientes) |
| Accuracy | 0,897 | no disponible |
| Macro F1 | 0,888 | no disponible |
| Balanced accuracy en validación (10 % de entrenamiento, 249 filas) | 0,8594 | no disponible |

No se han publicado comparativas con otros modelos ni resultados en datasets estándar como MMLU o HumanEval (no aplicables). No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- **VRAM para la cabeza lineal**: mínima (regresión logística con estandarización sobre vectores de características DINOv2 ViT-L; el repositorio ocupa 0,0 GB y no contiene los pesos del encoder). La VRAM dominante proviene del encoder ViT-L externo (tamaño del encoder no declarado en la información disponible, por lo que no se estima cifra exacta).
- **GPU recomendadas**: según el autor, el ajuste se hizo en una NVIDIA L4 con CUDA 13.0, PyTorch 2.14.1+cu130 y Python 3.12.16. Para inferencia con el encoder ViT-L completo se necesita una GPU con VRAM suficiente para un ViT-L en punto flotante estándar (VRAM exacta no disponible).
- **Compatibilidad con GPU de consumo**: no confirmada en la información disponible; dependerá de la VRAM que exija el encoder ViT-L congelado.
- **Opciones de despliegue**: la librería oficial es `tysirai` (carga vía `hf://...` con verificación SHA-256 del encoder). También se pueden cargar los pesos del encoder desde `timm/vit_large_patch14_dinov2.lvd142m` y la cabeza lineal desde los safetensors del repositorio. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Clases | Backbone | Rendimiento en fold 3 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DINOv2-ViT-L-Figshare-fold3 (este) | Sonda lineal | 3 (meningioma, glioma, hipofisario) | DINOv2 ViT-L congelado | Balanced acc. 0,894; acc. 0,897; macro F1 0,888 | Apache-2.0 (código y pesos); datos CC-BY-4.0 | HF (encoder externo en timm) |
| DINOv2-ViT-L-Figshare (fold 1) | Sonda lineal | 3 | DINOv2 ViT-L congelado | no disponible en esta ficha | Apache-2.0 (según el autor) | HF |
| DINOv2 ViT-L base (`timm/vit_large_patch14_dinov2.lvd142m`) | Encoder de propósito general | no aplica (sin cabeza) | DINOv2 ViT-L | no aplica | Apache-2.0 | HF (timm) |
| Otros clasificadores de tumores cerebrales sobre Figshare | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Los modelos comparables con datos concretos son, en la información disponible, las otras sondas del mismo protocolo y el encoder DINOv2 base. No se dispone de métricas de terceros en el mismo pliegue.

## Limitaciones y advertencias

- **Uso exclusivamente de investigación**: el propio autor indica "Research use only; not for diagnosis". La salida no constituye un diagnóstico clínico bajo ninguna circunstancia.
- **No reutilizar en otros pliegues**: esta sonda se entrenó con los pliegues 1, 2, 4 y 5, por lo que su puntuación solo es válida sobre el pliegue 3. Evaluar en cualquier otro pliegue introduce fuga de datos.
- **Intervalo de confianza optimista**: la horquilla 0,868-0,919 se obtuvo remuestreando cortes individuales; el autor advierte que un tablero que remuestree pacientes completos obtendrá un intervalo más ancho.
- **Dependencia externa del encoder**: los pesos del encoder no se alojan en el repositorio; se cargan desde timm en un commit fijo con verificación SHA-256. Si ese commit o el archivo cambian, la inferencia deja de ser reproducible.
- **Dataset de entrenamiento no público**: los datos de entrenamiento son de Figshare (CC-BY-4.0), pero la versión usada por TysirAI (`tysirai/Figshare-Brain-Tumor-Cls@v1`) no es de acceso público completo en la información disponible; no se puede auditar la composición exacta del conjunto.
- **Parámetros no cuantificados**: no hay conteo publicado de parámetros ni tamaño de los pesos del repositorio (0,0 GB); no inferir tamaño ni VRAM a partir de él.
- **Sesgos y robustez**: no hay estudios publicados sobre sesgos por demografía, tipo de escáner o institución; al ser una sonda lineal sobre un backbone de imágenes naturales (LVD-142M), puede haber un dominio-gap frente a imágenes radiológicas reales.
- **Solo tres clases**: no cubre otras patologías ni subtipos tumorales, y no gestiona entradas fuera de dominio.
- **Idiomas y contexto**: no aplican; el modelo no procesa texto.

## Enlaces

- Hugging Face: <https://huggingface.co/tysirai/DINOv2-ViT-L-Figshare-fold3>
- Encoder base en timm (commit fijado): <https://huggingface.co/timm/vit_large_patch14_dinov2.lvd142m/resolve/4741e1cafbf45415e77074bb0cb42dba76c8684a/model.safetensors>
- Repositorio de código original de DINOv2: <https://github.com/facebookresearch/dinov2>
- Receta de entrenamiento (`probe/1`): <https://github.com/tysirai/tysirai/blob/20add00e96d2bb6aa59a0245eaa68650f29c4f85/src/tysirai/packs/brain/recipes/dinov2-vitl-figshare-v1.yaml>
- Ejemplos de TysirAI (imagen de muestra): <https://github.com/tysirai/examples/blob/samples-v1/samples/README.md>
- Paper de DINOv2: Oquab et al., "DINOv2: Learning Robust Visual Features without Supervision", TMLR 2024 (referencia citada por el autor; enlace no disponible)
