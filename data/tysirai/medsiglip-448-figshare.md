# tysirai/MedSigLIP-448-Figshare

## Resumen

MedSigLIP-448-Figshare es un artefacto de clasificación multiclase publicado por Tysirai (usuario `tysirai`) sobre Hugging Face. No es un modelo de extremo a extremo entrenado desde cero: consiste en un cabezal lineal (regresión logística de scikit-learn) montado sobre el codificador de imagen congelado `google/medsiglip-448`, que se carga desde su repositorio original en un commit fijado. El artefacto incluye únicamente los pesos del cabezal; el codificador externo se verifica por SHA-256.

El modelo resuelve una tarea concreta: clasificar imágenes médicas del conjunto Figshare Brain Tumor en tres clases (meningioma, glioma y tumor pituitario). Se ha ajustado como sonda lineal sobre 2.522 filas procedentes de los folds 2 a 5 del dataset `tysirai/Figshare-Brain-Tumor-Cls@v1`, con el codificador congelado, regularización C = 1 y validación por grupos de pacientes.

Su relevancia es acotada: se trata de un artefacto de investigación y reproducibilidad (versión v2, publicada el 25 de diciembre de 2026, actualizada el 28 de diciembre de 2026), con 152 descargas y licencia de pesos "Health AI Developer Foundations terms of use". Está marcado explícitamente como "research use only; not for diagnosis". En el repositorio no se publica tamaño de parámetros ni longitud de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezal lineal (regresión logística de scikit-learn) sobre codificador de imagen congelado `google/medsiglip-448` |
| Parametros totales | No disponible para el artefacto publicado; el codificador externo `google/medsiglip-448` no se aloja en este repo |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión, no de texto; el nombre indica resolución de entrada 448) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (tarea de clasificación de imágenes) |
| Licencia | Pesos: Health AI Developer Foundations terms of use; código: Apache-2.0 (transformers); datos de entrenamiento: no publicados (pares imagen-texto médicos deidentificados y pares imagen-texto naturales); CC-BY-4.0 (Figshare) |
| Formato de pesos | safetensors (artefacto del cabezal); el codificador se carga desde `google/medsiglip-448` en el commit `9cea28a1a1195f665105faa6e8544c112fd960a4` |
| Tarea | medical/classification/multiclass |
| Clases | 3 (meningioma, glioma, tumor pituitario) |
| Version | v2 (v1 con nota corregida sobre el intervalo de la puntuación; el modelo es el mismo) |
| Tamano del repositorio | 0.0 GB |

## Arquitectura y entrenamiento

El artefacto combina dos piezas: (1) el codificador de visión-lenguaje `google/medsiglip-448` en su commit `9cea28a1a1195f665105faa6e8544c112fd960a4`, cargado desde su repositorio original y verificado por SHA-256, y (2) un cabezal lineal propio de Tysirai. El cabezal es una regresión logística de scikit-learn sobre características estandarizadas (la estandarización se pliega dentro del cabezal), con C = 1 elegido por balanced accuracy sobre 269 filas (10 % de los pacientes de los folds 2 a 5, semilla 0) y ajustado finalmente sobre las 2.522 filas de los cuatro folds. El codificador permanece congelado.

La receta concreta (`probe/1`, archivo `src/tysirai/packs/brain/recipes/medsiglip-448-figshare-v1.yaml`) emplea el espacio de características `enc:features`, `batch_size` = 32, `max_iter` = 1000, `seed` = 0, `holdout` = 0.1 con agrupación por paciente mediante la expresión regular `^([^/]+)/`, y una rejilla de C de {1e-05, 0.0001, 0.001, 0.01, 0.1, 1, 10}. Se ejecutó en una GPU NVIDIA L4 con CUDA 13.0, PyTorch 2.14.1+cu130 y Python 3.12.16. No consta que la receta registrara un commit con el código del ajuste. El código del codificador base es Apache-2.0 (transformers); los pesos del codificador están bajo los términos de uso de Health AI Developer Foundations.

## Capacidades

- Clasificación multiclase de imágenes médicas en tres categorías (meningioma, glioma, tumor pituitario) con salida de logits, probabilidades y etiqueta.
- Exposición de logits (`cls:logits`, forma Tensor(B, C)), probabilidades opcionales (`cls:probs`) y etiqueta opcional (`cls:label`, int64) por lote.
- Interfaz programática mediante `tysirai.load("hf://tysirai/MedSigLIP-448-Figshare@v2")` y llamada `model(images=images)`.
- Reutilización de un codificador de imagen congelado de 448 píxeles (MedSigLIP); no se entrena el codificador en esta receta.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes, visión general o audio en el sentido de un LLM; es un clasificador de imagen a etiqueta.
- Fidelidad declarada sobre el conjunto `fidelity`: tolerancias de `cls:probs` (atol 0.0001, rtol 0), `cls:logits` (atol 0.001, rtol 0) y `cls:label` (atol 0, rtol 0).

## Casos de uso

- Investigación en clasificación de tumores cerebrales: aplicar el cabezal sobre imágenes del conjunto Figshare Brain Tumor para reproducir el protocolo `brain/figshare@v1` y validar resultados de balanced accuracy y macro F1 en entornos de laboratorio.
- Comparación de sondas lineales: usar este artefacto como línea base de clasificación con codificador congelado frente a otros esquemas de ajuste del mismo codificador (por ejemplo, fine-tuning completo o sondas alternativas).
- Validación de pipelines de visión médica: integrar la salida `cls:logits` o `cls:probs` como componente de un sistema de investigación que necesite una señal de clasificación con metadatos de protocolo y tolerancias de fidelidad declaradas.
- Reproducibilidad y auditoría de artefactos: el artefacto fija el commit del codificador y verifica SHA-256, lo que permite auditar la procedencia de los pesos en estudios y publicaciones.
- Conjuntos de datos de Figshare como bloque de construcción: el cabezal está entrenado sobre `tysirai/Figshare-Brain-Tumor-Cls@v1`, por lo que sirve como ejemplo reproducible de una receta `probe/1` aplicada a datos médicos abiertos con licencia CC-BY-4.0.
- Evaluación de sesgos y calibración en clasificación médica de imágenes: las salidas de probabilidad permiten analizar curvas de calibración y comportamiento por clase en contexto de investigación.

## Benchmarks y rendimiento

| Protocolo | Particion | Balanced accuracy | Accuracy | Macro F1 | Intervalo (95 %) |
|---|---|---|---|---|---|
| brain/figshare@v1 | Fold 1 | 0.961 | 0.961 | 0.955 | 0.943 a 0.977 (remuestreando slices; un tablero que remuestree pacientes daría un intervalo más ancho) |

Adicionalmente, en la búsqueda de C sobre el 10 % de validación (269 filas, C = 1) se obtuvo balanced accuracy de 0.9680. No se han publicado más resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El artefacto publicado solo incluye el cabezal lineal; el coste de inferencia depende del codificador `google/medsiglip-448`, cargado desde su repositorio externo.
- El ajuste del cabezal se realizó en una GPU NVIDIA L4 con CUDA 13.0, PyTorch 2.14.1+cu130 y Python 3.12.16.
- El tamaño de parámetros del codificador externo no se publica en este repositorio, por lo que no se puede estimar VRAM de inferencia a partir de este artefacto.
- La talla del repositorio propio es 0.0 GB (gi/binario del cabezal y metadatos).
- GPU recomendadas, VRAM por cuantización, opciones de despliegue (vLLM, llama.cpp, Ollama, TGI) y latencia/throughput: no disponibles en la documentación proporcionada.
- La interfaz de inferencia documentada es `tysirai`, no un backend estándar de transformers o de LLM.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedSigLIP-448-Figshare v2 | No disponible (cabezal lineal sobre codificador congelado) | No disponible | Clasificación de imagen médica (3 clases) | Health AI Developer Foundations terms of use (pesos); Apache-2.0 (código) | Hugging Face: `tysirai/MedSigLIP-448-Figshare` |
| google/medsiglip-448 | No disponible en esta información | No disponible | Codificador de visión-lenguaje médico | Health AI Developer Foundations terms of use | Hugging Face: `google/medsiglip-448` |
| Otras sondas lineales en `tysirai` | No disponible | No disponible | Varias tareas médicas | No disponible | Hugging Face (repositorio del usuario `tysirai`) |

No hay más modelos comparables documentados en la información disponible.

## Limitaciones y advertencias

- Marcado explícitamente como "research use only; not for diagnosis": no debe usarse en diagnóstico clínico ni en decisiones médicas.
- Los pesos del codificador no están alojados en el repositorio; la inferencia depende de cargar `google/medsiglip-448` desde su repositorio y verificar el SHA-256 correspondiente al commit `9cea28a1a1195f665105faa6e8544c112fd960a4`.
- Licencia de pesos sujeta a los términos de uso de Health AI Developer Foundations, con restricciones para uso comercial y clínico no detalladas aquí.
- Los datos de entrenamiento del codificador y del cabezal no están publicados en su totalidad: el README indica pares imagen-texto médicos deidentificados, pares imagen-texto naturales no publicados y licencia CC-BY-4.0 para Figshare.
- El cabezal es una regresión logística sobre características congeladas; su capacidad expresiva es limitada y no cubre otras patologías o tareas fuera de las tres clases de Figshare.
- La validación se realiza sobre slices y no por pacientes, lo que estrecha artificialmente el intervalo de confianza; el propio README advierte que un tablero que remuestree pacientes daría un intervalo más ancho.
- La receta de ajuste no registró un commit que contenga el código del ajuste, lo que afecta a la reproducibilidad exacta.
- Riesgo de alucinación y sesgos: no aplica como en un LLM de texto; no obstante, el rendimiento está condicionado a la distribución y a la calidad de las imágenes de Figshare Brain Tumor y no se han documentado análisis de sesgo.
- No se especifican idiomas soportados ni longitud de contexto porque la tarea es de clasificación de imágenes.

## Enlaces

- Hugging Face del artefacto: https://huggingface.co/tysirai/MedSigLIP-448-Figshare
- Codificador base: https://huggingface.co/google/medsiglip-448
- Commit del codificador: https://huggingface.co/google/medsiglip-448/tree/9cea28a1a1195f665105faa6e8544c112fd960a4
- Receta de ajuste: https://github.com/tysirai/tysirai/blob/d19ee87af2abf8545f414125070fe5cd4b8cfd78/src/tysirai/packs/brain/recipes/medsiglip-448-figshare-v1.yaml
- Paper de referencia: Sellergren et al., "MedGemma Technical Report", arXiv:2507.05201, 2025 — https://arxiv.org/abs/2507.05201
- Dataset de entrenamiento: `tysirai/Figshare-Brain-Tumor-Cls@v1` (referenciado en el README de Tysirai)
