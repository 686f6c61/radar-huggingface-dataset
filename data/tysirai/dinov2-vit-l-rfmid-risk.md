# tysirai/DINOv2-ViT-L-RFMiD-Risk

## Resumen

DINOv2-ViT-L-RFMiD-Risk es un clasificador de imagen médica multiclase publicado por TysirAI (usuario `tysirai`) que evalúa el riesgo de enfermedad retiniana en imágenes de fondo de ojo del dataset RFMiD (Retinal Fundus Multi-disease Image Dataset). El modelo combina un encoder DINOv2 ViT-L/14 preentrenado de forma auto-supervisada sobre LVD-142M (imágenes naturales) y congelado, junto con una cabeza lineal de regresión logística ajustada específicamente sobre el split de entrenamiento oficial de RFMiD (1.920 imágenes), lo que lo convierte en un ejemplo de adaptación lineal (*linear probing*) eficiente sobre un backbone visual de propósito general.

La tarea resuelta es la clasificación binaria de riesgo (normal frente a anormal) en retinografía, una pregunta clínica de cribado que antecede a la clasificación fina de las 46 patologías de RFMiD. Su relevancia práctica radica en que ofrece métricas de referencia publicadas y trazables en el board `Retina-RFMiD-Risk-Leaderboard-results` (AUROC 0,971; accuracy 0,916), junto con un contrato de interfaz estable (`images` como entrada; `cls:logits`, `cls:probs` y `cls:label` como salidas) y pesos bajo licencia Apache-2.0.

El modelo se distribuye como un paquete `hosted` en la librería `tysirai`: el repositorio de Hugging Face contiene únicamente la cabeza lineal (tamaño de repo reportado: 0,0 GB), mientras que el encoder ViT-L se carga en tiempo de ejecución desde `timm/vit_large_patch14_dinov2.lvd142m` en el commit `4741e1cafbf45415e77074bb0cb42dba76c8684a`, con verificación de SHA-256. Está marcado explícitamente como uso exclusivo de investigación y no apto para diagnóstico.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ViT-L/14 (DINOv2, patch 14, resolución nativa 142M de LVD-142M) congelado + cabeza lineal (regresión logística estandarizada, C = 0,01) |
| Parametros totales | No disponible (el backend DINOv2 ViT-L/14 corresponde al checkpoint `vit_large_patch14_dinov2.lvd142m` de timm; el recuento no está verificado por el autor) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de visión; resolución de entrada no especificada en la información proporcionada) |
| Tipos de cuantizacion | No disponible (no se documentan variantes FP16/INT8/GGUF) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 para código y pesos; datos de entrenamiento RFMiD bajo CC-BY-4.0 (pesos del dataset no públicos) |
| Formato de pesos | safetensors (cabeza lineal en el repo; encoder externo en safetensors de timm) |

## Arquitectura y entrenamiento

El modelo está compuesto por dos bloques: un encoder DINOv2 ViT-L/14 preentrenado de forma auto-supervisada sobre LVD-142M (imágenes naturales, sin supervisión) y una cabeza lineal de clasificación. El encoder se mantiene congelado y su extracción de características se alimenta a una regresión logística multinomial con estandarización de características doblada dentro de la cabeza, regularización `C = 0,01`, seleccionada por AUROC sobre el split de validación oficial. El ajuste de la cabeza se realizó sobre las 1.920 imágenes del split de entrenamiento oficial de RFMiD.

La receta está registrada como `probe/1` en `src/tysirai/packs/retina/recipes/dinov2-vitl-rfmid-risk-v1.yaml`. El protocolo de evaluación corresponde a `retina/rfmid-risk@v1`. No se menciona RLHF, DPO ni ajuste fino del backbone: la única adaptación al dominio médico es el *linear probe* sobre características DINOv2. La fidelidad numérica del grafo está especificada con tolerancias `atol = 0,01` para `cls:logits` y `atol = 0,001` para `cls:probs`, con `rtol = 0` en ambos casos.

## Capacidades

- Clasificación multiclase binaria de riesgo retiniano (normal o anormal) sobre imágenes de fondo de ojo.
- Extracción de características visuales de propósito general mediante el backbone DINOv2 ViT-L/14 congelado.
- Interfaz de entrada/salida tipada: entrada `images` (tipo `image`); salidas `cls:logits` (`Tensor(B, C)`), `cls:probs` (`Tensor(B, C)`, opcional) y `cls:label` (`Tensor(B)`, int64, opcional).
- Evaluación reproducible con métricas AUROC, accuracy, balanced accuracy y macro F1 sobre el protocolo `rfmid-risk@v1`.
- Cargado en runtime mediante `tysirai.load("hf://tysirai/DINOv2-ViT-L-RFMiD-Risk@v1")` con verificación de integridad SHA-256 del encoder externo.
- No soporta tool calling, agentes, razonamiento multi-paso, generación de texto, matemáticas, audio ni diálogo multilingüe.

## Casos de uso

- Cribado automático preliminar de retinografía en investigación oftalmológica: el modelo devuelve una probabilidad de riesgo (`cls:probs`) usable como primera etapa en pipelines de triaje de imágenes de fondo de ojo antes del análisis detallado de las 46 patologías de RFMiD.
- Aprendizaje por transferencia (*transfer learning*) en nuevas cohortes minoritarias: al mantener el encoder congelado y ajustar solo una cabeza lineal, es posible reentrenar la capa de salida sobre pocos cientos de imágenes etiquetadas de una nueva clínica manteniendo las características robustas de DINOv2.
- Evaluación reproducible de métodos: el protocolo `retina/rfmid-risk@v1` y las métricas publicadas (AUROC 0,971; accuracy 0,916) permiten usar el modelo como baseline en papers o estudios comparativos sobre clasificación de riesgo retiniano.
- Integración en cuadernos de investigación con entrada directa de imágenes: la API `tysirai.load(...)` y la salida tipada `cls:logits`/`cls:probs`/`cls:label` simplifican la incorporación a pipelines de Python con `torch` y `scikit-learn` sin gestionar manualmente el backbone timm.
- Auditoría de equidad de modelos médicos: con `balanced_accuracy = 0,873` y `f1_macro = 0,873` reportadas, el modelo puede servir como referencia para medir sesgos y diferencias por subgrupos al analizar el gap frente a la `accuracy` global de 0,916.
- Benchmarking de backbones visuales para dominio médico: comparar el rendimiento del linear probe sobre DINOv2 ViT-L frente a otros encoders (por ejemplo, bio-médicos) en la misma tarea de clasificación de riesgo y con el mismo protocolo de evaluación.
- Prototipado de sistemas de alerta en investigación clínica: mientras el modelo permanezca en uso exclusivo de investigación, puede integrarse en paneles experimentales de evaluación de riesgo retiniano para medir su concordancia con etiquetas expertas antes de cualquier validación regulatoria.

## Benchmarks y rendimiento

Los datos siguientes proceden del `model-index` declarado por el autor (no verificados de forma independiente).

| Métrica | Valor | Dataset / protocolo |
|---|---|---|
| AUROC | 97,13 % | RFMiD test split (tysirai/RFMiD-Cls@v1) |
| Accuracy | 91,56 % | RFMiD test split (tysirai/RFMiD-Cls@v1) |
| Balanced accuracy | 87,26 % | RFMiD test split (tysirai/RFMiD-Cls@v1) |
| Macro F1 | 87,26 % | RFMiD test split (tysirai/RFMiD-Cls@v1) |

| Métrica (media del board 2026.1) | Valor |
|---|---|
| Accuracy, average | 91,56 % |
| AUROC, average | 97,13 % |
| Balanced accuracy, average | 87,26 % |
| F1 macro, average | 87,26 % |

Referencia adicional publicada en la model card: AUROC 0,971 con intervalo del 95 % de 0,959 a 0,981.

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada (no se documentan cuantizaciones ni tamaño de pesos del encoder). El encoder DINOv2 ViT-L/14 de timm es un checkpoint de ~300 millones de parámetros visuales aproximados, pero el autor no confirma cifras y no debe inferirse VRAM a partir del recuento de parámetros.
- GPU recomendadas: no disponible (no se especifican GPU objetivo en la información proporcionada).
- Compatibilidad con GPU de consumo: no disponible; depende del checkpoint `vit_large_patch14_dinov2.lvd142m` cargado desde timm, cuyos requisitos no están documentados por el autor.
- Opciones de despliegue: únicamente runtime `tysirai` vía `tysirai.load("hf://tysirai/DINOv2-ViT-L-RFMiD-Risk@v1")`. No se documentan exportaciones a vLLM, llama.cpp, Ollama, TGI ni ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento en RFMiD (riesgo) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DINOv2-ViT-L-RFMiD-Risk (este modelo) | No disponible (backbone ViT-L/14 de timm + cabeza lineal) | No disponible | AUROC 97,13; accuracy 91,56; balanced acc. 87,26; macro F1 87,26 | Apache-2.0 (código y pesos); datos RFMiD CC-BY-4.0 | Hugging Face (pesos de encoder externos en timm) |
| DINOv2 ViT-L/14 (`timm/vit_large_patch14_dinov2.lvd142m`) | No disponible | No disponible | No disponible (checkpoint base, sin cabeza ajustada a RFMiD) | Apache-2.0 | timm / Hugging Face |
| Otros modelos del board `Retina-RFMiD-Risk-Leaderboard-results` | No disponible | No disponible | No disponible en la información proporcionada | No disponible | Dataset de resultados en Hugging Face |

No se dispone de datos comparativos de otros clasificadores de riesgo retiniano (por ejemplo, basados en CNN) en la información proporcionada.

## Limitaciones y advertencias

- Uso exclusivo de investigación; la model card declara explícitamente "Research use only; not for diagnosis". No debe emplearse para diagnóstico clínico ni para toma de decisiones asistenciales.
- La tarea implementada es clasificación binaria de riesgo (normal o anormal), no la identificación de las 46 patologías concretas de RFMiD.
- El encabezado lineal se ajustó sobre 1.920 imágenes; con ese tamaño de muestra, la generalización a poblaciones con distinta prevalencia o diferentes equipos de retinografía no está garantizada.
- El encoder DINOv2 se preentrenó sobre imágenes naturales (LVD-142M), no sobre imagen oftalmológica: la representación puede ser subóptima para lesiones retinianas sutiles y no se ha comparado con backbones especializados en dominio médico.
- No se reportan sesgos por subgrupos (edad, etnia, diabetes, patología concomitante) más allá del `balanced_accuracy` y el `f1_macro` globales; el gap entre accuracy (0,916) y balanced accuracy (0,873) sugiere desequilibrio de clases que debe verificarse por subgrupo.
- Riesgo de alucinación: no aplica en sentido de generación de texto; el modelo solo produce logits y probabilidades. Sin embargo, las salidas no deben interpretarse como un diagnóstico determinista.
- Limitaciones de licencia: el dataset RFMiD es CC-BY-4.0 y los pesos de entrenamiento no son públicos; el uso comercial del modelo Apache-2.0 debe verificarse contra las condiciones de uso del dataset RFMiD y de la normativa aplicable a dispositivos médicos.
- El repositorio no contiene los pesos del encoder: la inferencia depende de descargar `model.safetensors` de `timm/vit_large_patch14_dinov2.lvd142m` en el commit `4741e1cafbf45415e77074bb0cb42dba76c8684a`, con verificación SHA-256. Un cambio de red o de hash en ese repositorio rompería la carga.
- Sin especificaciones de robustez: no se documentan tolerancias a compresión JPEG, rotaciones, cambios de iluminación o distinta resolución de retinografía.
- El recuento de parámetros no está verificado por el autor y no debe usarse para inferir tamaño de pesos ni VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/DINOv2-ViT-L-RFMiD-Risk
- Dataset de resultados del board: https://huggingface.co/datasets/tysirai/Retina-RFMiD-Risk-Leaderboard-results/tree/2026.1
- Dataset de clasificación RFMiD: https://huggingface.co/datasets/tysirai/RFMiD-Cls
- Checkpoint del encoder externo: https://huggingface.co/timm/vit_large_patch14_dinov2.lvd142m
- Commit del encoder referenciado: https://huggingface.co/timm/vit_large_patch14_dinov2.lvd142m/resolve/4741e1cafbf45415e77074bb0cb42dba76c8684a/model.safetensors
- Paper de DINOv2 (Oquab et al., TMLR 2024): https://arxiv.org/abs/2304.07193
- Código original de DINOv2: https://github.com/facebookresearch/dinov2
- Receta `probe/1` referenciada en la model card: `src/tysirai/packs/retina/recipes/dinov2-vitl-rfmid-risk-v1.yaml` (repositorio del paquete `tysirai`, no enlazado públicamente en la información disponible)
