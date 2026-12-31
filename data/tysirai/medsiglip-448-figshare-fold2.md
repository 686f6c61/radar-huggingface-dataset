# tysirai/MedSigLIP-448-Figshare-fold2

## Resumen

`tysirai/MedSigLIP-448-Figshare-fold2` es una cabecera de clasificación lineal (regresión logística) montada sobre el codificador de imagen médica MedSigLIP-448 de Google, publicada por TysirAI como parte de una validación cruzada de cinco folds. Clasifica imágenes de resonancia magnética cerebral en tres clases de tumor (meningioma, glioma y tumor pituitario) y devuelve logits, probabilidades y etiqueta predicha.

El modelo no entrena el codificador: lo congela y carga los pesos originales desde el repositorio `google/medsiglip-448` en un commit fijado, verificando su SHA-256. Lo único que aloja este repositorio es la cabecera lineal. El resultado en el fold de evaluación (fold 2) es una exactitud balanceada de 0,939 (intervalo del 95 %: 0,919-0,959), exactitud de 0,950 y F1 macro de 0,946, con 2.385 filas de entrenamiento procedentes de los otros cuatro folds.

Su relevancia es metodológica: demuestra cómo adaptar un modelo fundacional médico multimodal (MedSigLIP) a una tarea concreta de clasificación con un coste de entrenamiento mínimo. Es un artefacto de investigación con finalidad exclusivamente científica; no está destinado a diagnóstico clínico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Codificador de imagen SigLIP (transformer visual, MedSigLIP-448) congelado + cabecera lineal (regresión logística sobre características estandarizadas) |
| Parámetros totales | No disponible (la cabecera es una regresión logística sobre las características del codificador; el autor no publica el recuento) |
| Parámetros activos | No aplicable (no es MoE) |
| Longitud de contexto | No aplicable (entrada de imagen; resolución de trabajo 448 px, según el nombre del modelo) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (modelo de clasificación de imágenes) |
| Licencia | Pesos: Health AI Developer Foundations terms of use; código: Apache-2.0 (transformers); datos de entrenamiento: no publicados (pares médico-texto e imagen-texto natural) y CC-BY-4.0 (Figshare) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El componente visual es MedSigLIP-448, un codificador de imagen basado en SigLIP entrenado por Google sobre pares de imagen médica y texto, más pares de imagen natural y texto. Los pesos se cargan desde `google/medsiglip-448` en el commit `9cea28a1a1195f665105faa6e8544c112fd960a4` sin copiarlos en el repositorio. Sobre las características extraídas (`enc:features`) se ajusta una regresión logística de scikit-learn con estandarización de características integrada en la propia cabecera.

El entrenamiento de la cabecera usó `tysirai/Figshare-Brain-Tumor-Cls@v1` en los splits fold1, fold3, fold4 y fold5 (2.385 filas en total), con el codificador congelado. La regularización se barrió entre 1e-05, 0,0001, 0,001, 0,01, 0,1, 1 y 10, seleccionando C = 0,01 mediante exactitud balanceada sobre el 10 % de las filas de entrenamiento agrupadas por paciente (247 filas, exactitud balanceada 0,9410, semilla 0). El ajuste se ejecutó en una GPU NVIDIA L4 con CUDA 13.0, PyTorch 2.14.1+cu130 y Python 3.12.16. La receta completa está publicada en el repositorio `tysirai/tysirai`.

## Capacidades

- Clasificación multiclase de imágenes de resonancia magnética cerebral en tres categorías: meningioma, glioma y tumor pituitario.
- Salida tensorial configurable: logits `cls:logits` (forma B×C), probabilidades `cls:probs` (opcional) y etiqueta entera `cls:label` (opcional, int64).
- Procesamiento por lotes (`B`) de imágenes RGB.
- Inferencia con verificación de integridad de pesos externos mediante SHA-256.
- No incluye generación de texto, tool calling, capacidades de agente, vision-language conversacional ni modo de razonamiento pensado para razonamiento explícito.

## Casos de uso

- Investigación de clasificación tumoral cerebral: como punto de partida reproducible para comparar métodos de adaptación de modelos médicos fundacionales sobre el dataset Figshare Brain Tumor.
- Validación de metodología de probing: el fold 2 permite evaluar una cabecera entrenada sin datos de ese fold, útil para diseñar protocolos de evaluación cruzada sin fuga de información.
- Construcción de líneas base en estudios de detección asistida: sirve como referencia cuantitativa (exactitud balanceada 0,939, F1 macro 0,946) frente a la que comparar modelos propios.
- Experimentación con cuantización, cuantificación o destilación sobre clasificadores médicos, dado que la cabecera lineal es ligera y el coste de reentrenamiento es bajo.
- Docencia y formación en machine learning médico: ilustra cómo obtener un clasificador multiclase útil reutilizando un codificador multimodal congelado.
- Pipeline de preprocesado y etiquetado asistido en estudios retrospectivos, siempre con revisión humana y fuera de cualquier uso clínico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos publicados son del protocolo interno de validación cruzada del autor:

| Conjunto | Métrica | Valor |
|---|---|---|
| Fold 1 (test) | Exactitud balanceada | 0,939 (IC 95 %: 0,919-0,959) |
| Fold 1 (test) | Exactitud | 0,950 |
| Fold 1 (test) | F1 macro | 0,946 |
| Validación sobre 247 filas (10 % de entrenamiento por grupos) | Exactitud balanceada | 0,9410 |

Nota: el intervalo de confianza publicado se obtiene remuestreando cortes (slices), no pacientes completos; el autor advierte que un intervalo que remuestree pacientes sería más amplio.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; depende del codificador MedSigLIP-448 y de la resolución de entrada. No se infiere a partir del tamaño del repositorio, que es 0,0 GB porque los pesos del codificador se descargan de otro repositorio.
- GPU recomendadas: no especificadas; el ajuste de la cabecera se realizó en una NVIDIA L4. La inferencia del codificador visual es viable en GPU de gama media.
- Encaje en GPU de consumo: no disponible como dato explícito.
- Opciones de despliegue: la librería TysirAI (llamada mediante `tysirai.load("hf://...")`); el ecosistema de `transformers` para el codificador subyacente MedSigLIP-448 está soportado según la propia model card (código Apache-2.0).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto/entrada | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `tysirai/MedSigLIP-448-Figshare-fold2` | Cabecera lineal sobre MedSigLIP-448 congelado | No disponible | Imagen (448 px según nombre) | Exactitud balanceada 0,939 en fold 2 | Health AI Developer Foundations terms of use (pesos) | HF |
| `google/medsiglip-448` | Codificador multimodal imagen-texto | No disponible | Imagen y texto | No disponible en la información | Health AI Developer Foundations terms of use | HF |
| `tysirai/MedSigLIP-448-Figshare` (fold 1) | Cabecera lineal equivalente sobre el mismo codificador | No disponible | Imagen | No disponible en la información | Misma que el modelo | HF |

No se dispone de datos de terceros comparables en la información proporcionada.

## Limitaciones y advertencias

- Uso exclusivamente de investigación; la propia model card indica "Research use only; not for diagnosis".
- No evaluar este artefacto sobre otros folds del protocolo: fue entrenado con fold1, fold3, fold4 y fold5, por lo que puntuar en esos folds produce resultados inflados.
- Riesgo de alucinación: no aplica al ser un clasificador; el riesgo real es de error de clasificación (falsos positivos y negativos) con consecuencias clínicas si se empleara fuera de un entorno de investigación.
- Sesgos: no se publican análisis de sesgo por edad, sexo, equipo de adquisición ni población de origen.
- Restricciones de licencia: los pesos del codificador original están bajo Health AI Developer Foundations terms of use, con condiciones específicas de uso comercial y redistribución; el código de la cabecera se publica bajo las condiciones que correspondan al repositorio TysirAI (no detalladas en la información proporcionada). El dataset Figshare está bajo CC-BY-4.0.
- Soportes de datos: el intervalo de confianza publicado (0,919-0,959) se calcula remuestreando cortes, no pacientes, por lo que es optimista respecto a un intervalo por paciente.
- El recuento de parámetros no está verificado por la plataforma; no debe inferirse tamaño de pesos ni VRAM a partir del tamaño del repositorio.
- La cabecera fue entrenada sobre una copia local del codificador; la receta publicada nombra la versión publicada, y el ajuste no registró un commit que contenga su código.
- La salida del ejemplo de la model card se acompaña de un descargo explícito: no es un diagnóstico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/MedSigLIP-448-Figshare-fold2
- Codificador original: https://huggingface.co/google/medsiglip-448
- Paper: Sellergren et al., "MedGemma Technical Report", arXiv:2507.05201 (https://arxiv.org/abs/2507.05201)
- Receta de entrenamiento: https://github.com/tysirai/tysirai/blob/20add00e96d2bb6aa59a0245eaa68650f29c4f85/src/tysirai/packs/brain/recipes/medsiglip-448-figshare-v1.yaml
- Ejemplo de inferencia: https://github.com/tysirai/examples/blob/samples-v1/samples/brain/meningioma.jpg
- Dataset de clasificación tumoral Figshare: `tysirai/Figshare-Brain-Tumor-Cls@v1` (referenciado en la model card; URL no incluida en la información proporcionada)
- Fold 1 equivalente: `tysirai/MedSigLIP-448-Figshare` (referenciado en la model card; URL no incluida en la información proporcionada)
