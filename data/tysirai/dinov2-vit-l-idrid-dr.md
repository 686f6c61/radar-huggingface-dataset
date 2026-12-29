# tysirai/DINOv2-ViT-L-IDRiD-DR

## Resumen

DINOv2-ViT-L-IDRiD-DR es un modelo alojado en Hugging Face por el autor tysirai (TysirAI) para clasificación multiclase de retinopatía diabética a partir de imágenes de fondo de ojo. No entrena un backbone visual nuevo: reutiliza el encoder ViT-L/14 de DINOv2 (timm/vit_large_patch14_dinov2.lvd142m, congelado) y añade una cabeza lineal entrenada sobre el conjunto IDRiD con cinco grados de severidad (0 a 4).

La arquitectura efectiva es la de un ViT de tipo large con parches de 14x14 procedente de DINOv2, sobre el que se ha ajustado una regresión logística de scikit-learn con estandarización de características y C = 0,01. El entrenamiento se hizo sobre las 413 imágenes del split oficial de entrenamiento de IDRiD, sin reentrenar el encoder, y la métrica declarada en el split de prueba es un kappa cuadrático de 0,59 (IC 95 %: 0,436–0,725), accuracy del 53,4 %, balanced accuracy del 39,69 % y F1 macro del 39,66 %.

Su relevancia es metodológica: sirve como línea base reproducible de tipo linear probe sobre una de las variables clínicas con más literatura (diabetic retinopathy grading del dataset IDRiD) y como ejemplo de integración en un pipeline de modelos alojados donde los pesos del encoder no se redistribuyen, sino que se referencian por commit y SHA-256.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ViT-L/14 (DINOv2) congelado + cabeza lineal (regresión logística) |
| Parámetros totales | no disponible (el autor advierte de que el recuento no está verificado) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada por la ventana de atención del encoder ViT-L/14 DINOv2) |
| Tipos de cuantización | no disponible; los pesos se distribuyen en safetensors |
| Idiomas soportados | no disponible (tarea visual) |
| Licencia | Apache-2.0 (código y pesos); datos de entrenamiento IDRiD con CC-BY-4.0 |
| Formato de pesos | safetensors (la carpeta del modelo contiene solo la cabeza lineal; el encoder se carga desde timm/vit_large_patch14_dinov2.lvd142m en el commit 4741e1cafbf45415e77074bb0cb42dba76c8684a) |

## Arquitectura y entrenamiento

El modelo es un linear probe sobre el encoder DINOv2 ViT-L/14 congelado (`tysirai/DINOv2-ViT-L@v1`), preentrenado en LVD-142M (imágenes naturales) según el paper de Oquab et al. (TMLR 2024). La cabeza clásica del encoder no se modifica: se extraen las características `enc:features` y sobre ellas se aplica una estandarización (plegada dentro de la propia cabeza) seguida de una regresión logística de scikit-learn que produce logits para las cinco clases de grado de retinopatía diabética (0 a 4) presentes en IDRiD.

El ajuste siguió la receta interna `probe/1` (fichero `dinov2-vitl-idrid-dr-v1.yaml`): 413 imágenes del split de entrenamiento oficial de IDRiD, búsqueda de C en el conjunto {1e-05, 0,0001, 0,001, 0,01, 0,1, 1, 10} y selección por kappa cuadrático sobre un 10 % del entrenamiento (41 imágenes, seed 0), al no disponer IDRiD de partición de validación en el split oficial. C = 0,01 fue el valor seleccionado. El ajuste se realizó en una GPU NVIDIA L4 con CUDA 13.0, PyTorch 2.14.1+cu130 y Python 3.12.16. No hay reentrenamiento del backbone ni uso de RLHF/DPO: es un ajuste supervisado clásico sobre características congeladas.

## Capacidades

- Clasificación de imágenes de fondo de ojo en cinco grados de retinopatía diabética (IDRiD DR, clases 0 a 4).
- Extracción de características de banda latente y logits/probabilidades: interfaz con `images` (tipo `image`) y salidas `cls:logits`, `cls:probs` y `cls:label`.
- Salida determinista y reproducible: fidelidad declarada con tolerancias `atol = 0,01` para logits y `atol = 0,001` para probabilidades.
- No soporta tool calling, agentes, visión general, audio ni generación de texto: es un clasificador visual de propósito único.
- Multilingüe: no aplica; la salida se limita a etiquetas de clase numéricas.

## Casos de uso

- **Línea base reproducible para grading de retinopatía diabética**: permite a investigadores comparar nuevas arquitecturas visuales (ViT-B, ConvNeXt, encoders médicos como RETFound) frente a una referencia sencilla y bien documentada sobre el protocolo `retina/idrid-dr@v1`.
- **Evaluación de encoders visuales médicos**: como el backbone DINOv2 se carga por commit con verificación SHA-256, se puede sustituir por otra versión del encoder para estudiar el efecto del preentrenamiento en el rendimiento del probe sin cambiar el pipeline de evaluación.
- **Prototipado de triaje asistencial en entornos de investigación**: los logits y probabilidades permiten ordenar imágenes por riesgo potencial y probar umbrales de derivación, siempre como material de investigación y nunca como diagnóstico.
- **Auditoría de sesgo de datos médicos**: al mantener fija la cabeza logística, es posible analizar de forma aislada cómo los sesgos de dominio de IDRiD afectan la balanced accuracy y el F1 macro en las clases minoritarias.
- **Integración en el ecosistema TysirAI**: el ejemplo de código (`tysirai.load("hf://tysirai/DINOv2-ViT-L-IDRiD-DR@v1")`) sirve para validar el formato de modelo alojado con slots de entrada/salida antes de portar modelos propios al mismo formato.
- **Enseñanza de transferencia con encoder congelado**: ejemplo didáctico de linear probe sobre un ViT-L/14 con solo 413 imágenes de entrenamiento, útil en cursos y talleres para ilustrar cuándo outperforma el fine-tuning superficial y cuándo no.
- **Verificación de fidelidad de modelos alojados**: las tolerancias declaradas por el autor (atol 0,01 en logits, 0,001 en probabilidades) permiten usarlo como caso de prueba para pipelines de verificación numérica de inferencia.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el split de test de IDRiD con el protocolo `retina/idrid-dr@v1`:

| Métrica | Valor |
|---|---|
| Quadratic kappa | 0,59 (IC 95 %: 0,436–0,725) |
| Accuracy | 53,4 % |
| Balanced accuracy | 39,69 % |
| F1 macro | 39,66 % |

Los mismos valores aparecen en el `model-index` para la media del tablero `TysirAI retina-idrid board 2026.1` (run `b5c2cc4a8ff2a821`). No se han publicado en la información disponible otras comparativas (p. ej. MMLU, HumanEval o GSM8K no aplican a este modelo de visión).

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible. El modelo encarpeta solo la cabeza lineal, pero en tiempo de ejecución debe cargar el encoder `timm/vit_large_patch14_dinov2.lvd142m` desde su repositorio original; por tanto, la VRAM dependerá del ViT-L/14 completo más la cabeza.
- **GPU recomendadas**: no hay recomendación explícita. El ajuste se hizo en una NVIDIA L4; encoders ViT-L/14 de este tipo son viables en GPUs de 16–24 GB en precisión reducida, pero el autor no documenta consumo de inferencia.
- **Consumer GPU**: probablemente viable en tarjetas de 16 GB o más (p. ej. RTX 4080/4090) usando precisión mixta o fp16; no está confirmado en la model card.
- **Opciones de despliegue**: la interfaz oficial es mediante el paquete `tysirai` con `tysirai.load("hf://tysirai/DINOv2-ViT-L-IDRiD-DR@v1")`; no se documentan exportaciones a ONNX, vLLM, llama.cpp u Ollama (no aplican a un clasificador visual con backbone cargado aparte).
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

No se han publicado resultados comparativos con otros modelos en la información disponible.

| Modelo | Parámetros | Contexto | Rendimiento IDRiD DR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/DINOv2-ViT-L-IDRiD-DR | no disponible | no aplica | Kappa 0,59 / Acc 53,4 % / Bal. acc 39,69 % / F1 macro 39,66 % | Apache-2.0 | Hugging Face (alojado, solo cabeza en el repo) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Uso solo de investigación**: la model card indica explícitamente "Research use only; not for diagnosis". No debe utilizarse como herramienta diagnóstica ni para decisiones clínicas.
- **Rendimiento modesto**: balanced accuracy (39,69 %) y F1 macro (39,66 %) bajos sugiere un desempeño pobre en clases minoritarias del split de test; el kappa cuadrático (0,59) cae por debajo de umbrales habitualmente exigidos en literatura clínica (p. ej. > 0,6–0,7) y su intervalo (0,436–0,725) es amplio.
- **Sesgo de datos de entrenamiento**: solo 413 imágenes de IDRiD en entrenamiento; el modelo hereda los sesgos demográficos, de dispositivo de captura y de prevalencia de la cohorte india de IDRiD, sin validación externa.
- **Dependencia de un encoder externo**: los pesos del encoder no están en el repositorio; cualquier cambio de versión o disponibilidad del commit 4741e1cafbf45415e77074bb0cb42dba76c8684a de `timm/vit_large_patch14_dinov2.lvd142m` rompe la reproducibilidad (solo se protege con verificación SHA-256).
- **Tamaño real del repositorio**: el repo ocupa 0,0 GB porque solo contiene la cabeza lineal; no confundir con un modelo pequeño.
- **Caveat de licencia de datos**: la licencia de modelo es Apache-2.0, pero los datos de entrenamiento IDRiD son CC-BY-4.0 y su uso requiere citar la fuente; hay una restricción adicional de uso clínico que no cubre Apache-2.0.
- **Interfaz cerrada**: la salida es exclusivamente clasificación de retinopatía diabética; no admite otras tareas clínicas ni entrada en otros idiomas.
- **Datos sin verificar**: las métricas del `model-index` están marcadas como `verified: false`; conviene reproducirlas antes de usarlas como referencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/DINOv2-ViT-L-IDRiD-DR
- Paper DINOv2: Oquab et al., "DINOv2: Learning Robust Visual Features without Supervision", TMLR 2024 (referenciado en la model card)
- Código oficial DINOv2: https://github.com/facebookresearch/dinov2
- Encoder original: https://huggingface.co/timm/vit_large_patch14_dinov2.lvd142m (commit 4741e1cafbf45415e77074bb0cb42dba76c8684a)
- Resultados del tablero: https://huggingface.co/datasets/tysirai/Retina-IDRiD-DR-Leaderboard-results/tree/2026.1
- Dataset de la tarea: https://huggingface.co/datasets/tysirai/IDRiD-Cls
- Receta de entrenamiento: https://github.com/tysirai/tysirai/blob/3597db0bee40d5711dae50bff8b0a9d1a791afef/src/tysirai/packs/retina/recipes/dinov2-vitl-idrid-dr-v1.yaml
- Ejemplo de imagen de entrada: https://github.com/tysirai/examples/blob/samples-v1/samples/retina/diabetic-retinopathy.jpg
