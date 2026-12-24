# tysirai/RAD-DINO-Figshare

## Resumen

RAD-DINO-Figshare es un modelo de clasificación multiclase de imágenes médicas publicado por TysirAI (usuario `tysirai`) en Hugging Face. Consiste en el codificador RAD-DINO, originalmente desarrollado por Microsoft Research y descrito en el artículo "Exploring scalable medical image encoders beyond text supervision" (Perez-Garcia et al., Nature Machine Intelligence, 2025), combinado con una cabeza lineal de clasificación de tumores cerebrales en tres clases: meningioma, glioma y tumor pituitario.

El modelo resuelve una tarea concreta: dado un conjunto de imágenes, devuelve logits, probabilidades y la etiqueta predicha. El codificador se mantiene congelado y la cabeza es una regresión logística de scikit-learn entrenada sobre 2.522 filas del conjunto Figshare-Brain-Tumor-Cls. Su relevancia radica en que demuestra un flujo de trabajo reproducible de ajuste lineal sobre un codificador médico de propósito general, con métricas publicadas por pliegue y una licencia permisiva (MIT para los pesos).

El repositorio ocupa 0,3 GB, con 86.582.787 parámetros registrados en los metadatos del Hub y pesos en formato safetensors. No se especifica la longitud de contexto porque se trata de un modelo de visión, no de un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de imágenes médicas tipo ViT (RAD-DINO, Microsoft) con cabeza lineal de clasificación; el codificador está congelado |
| Parametros totales | 86.582.787 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión, sin ventana de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (tarea de visión) |
| Licencia | MIT (pesos); Apache-2.0 (código); datos de entrenamiento mixtos, CC-BY-4.0 para Figshare |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un `hosted` de la librería `tysirai` para la tarea `medical/classification/multiclass`. Toma un tensor de imágenes como entrada y devuelve `cls:logits` (Tensor B×C), `cls:probs` (opcional) y `cls:label` (opcional, int64). El codificador es RAD-DINO v2 (sin cambios), preentrenado sobre MIMIC-CXR, CheXpert, NIH-ChestXray14, PadChest y BRAX. Sobre las características extraídas por el codificador congelado se ajusta una regresión logística de scikit-learn con estandarización incorporada en la cabeza, hiperparámetro C = 0,01, seleccionado por balanced accuracy sobre 269 filas (10 % de pacientes de los pliegues 2 a 5, semilla 0), y posteriormente reentrenado sobre las 2.522 filas de los cuatro pliegues.

No se emplea RLHF ni DPO: el entrenamiento es un ajuste supervisado lineal sobre características precalculadas. La receta está documentada en `src/tysirai/packs/brain/recipes/rad-dino-figshare-v1.yaml` y el protocolo de evaluación es `brain/figshare@v1`. El modelo incluye un conjunto de fidelidad con tolerancias `atol`/`rtol` de 0,0001/0 para probabilidades, 0,001/0 para logits y 0/0 para etiquetas, lo que permite verificar la reproducibilidad numérica de la inferencia.

## Capacidades

- Clasificación de imágenes médicas en tres clases tumorales: meningioma, glioma y tumor pituitario.
- Salida directa de logits, probabilidades y etiqueta predicha por lote.
- Extracción de características de imagen con un codificador médico de propósito general (RAD-DINO) entrenado sobre múltiples corpus de radiología y neuroimagen.
- Procesamiento por lotes (`Tensor(B, C)` significa que admite lotes de tamaño B).
- Sin soporte de tool calling, agentes, texto, visión general, audio ni razonamiento multi-paso: no es un modelo multimodal generativo.
- Sin modo de pensamiento ni capacidades Multilingües. El único dato de entrada es la imagen.

## Casos de uso

- Ayuda a la clasificación de tumores cerebrales en investigación: el modelo toma imágenes cerebrales y devuelve la probabilidad de meningioma, glioma o pituitary, con una balanced accuracy publicada de 0,900; es adecuado como línea base comparativa en experimentos académicos.
- Selección de candidatos para revisión radiológica: al procesar lotes de estudios con probabilidades por clase, se pueden priorizar los casos con alta probabilidad de glioma para que un neurorradiólogo los revise antes, reduciendo el tiempo de triaje.
- Reproducción de resultados: la receta, la semilla (0) y el protocolo de pliegues están publicados, lo que permite replicar la balanced accuracy de 0,900 en entornos propios y auditar métodos de ajuste lineal sobre codificadores médicos.
- Generación de características para otros clasificadores: el codificador congelado expone características reutilizables para entrenar nuevas cabezas con datasets propios sin reentrenar el modelo base.
- Validación de pipelines de despliegue médico: el modelo incluye un conjunto de fidelidad con tolerancias numéricas (0,0001 en probabilidades, 0,001 en logits), útil en tests de regresión de pipelines de inferencia médica.
- Docencia y formación en IA médica: por su arquitectura sencilla (codificador congelado más regresión logística), sirve como ejemplo didáctico de transferencia de aprendizaje y evaluación balanceada por paciente.
- Comparación de codificadores: mediante la interfaz `model(images=...)` se puede contrastar RAD-DINO con otros codificadores médicos sobre el mismo conjunto Figshare-Brain-Tumor-Cls.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Balanced accuracy (fold 1, protocolo brain/figshare@v1) | 0,900 (intervalo 95 %: 0,874 a 0,925, por paciente) |
| Accuracy (fold 1) | 0,897 |
| Macro F1 (fold 1) | 0,884 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es de texto ni de propósito general. El resto del rendimiento se resume en esta única tabla por pliegue; no hay cifras desglosadas por clase ni por pliegue individual.

## Requisitos de hardware

- VRAM estimada: no disponible en la documentación; por el tamaño del repositorio (0,3 GB) y los 86,5 M de parámetros, la inferencia en precisión completa (fp32) requiere aproximadamente 0,35 GB solo para pesos, más el overhead de activaciones del ViT, lo que cabe holgadamente en GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (RTX 3060, RTX 4090, T4, A100) debería ser suficiente; no se aportan cifras de latencia ni throughput.
- Cabe en consumer GPU: sí, por el tamaño del modelo y el repo; no hay confirmación explícita del autor sobre la VRAM mínima.
- Opciones de despliegue: la interfaz canónica es la librería propia `tysirai` (`tysirai.load("hf://tysirai/RAD-DINO-Figshare@v1")`). No se documenta soporte para vLLM, TGI ni llama.cpp (no aplica para un clasificador de visión).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RAD-DINO (Microsoft, original) | No disponible | No aplica (visión) | No disponible | No disponible en la información | Hugging Face: `microsoft/rad-dino` |
| TysirAI RAD-DINO-Figshare | 86.582.787 | No aplica (visión) | Balanced accuracy 0,900 (fold 1, Figshare) | MIT (pesos) / Apache-2.0 (código) | Hugging Face: `tysirai/RAD-DINO-Figshare` |
| Otras cabezas de clasificación sobre RAD-DINO | No disponible | No aplica (visión) | No disponible | No disponible | No disponible en la información |

El único modelo directamente comparable del que se tiene información es `microsoft/rad-dino`, fuente del codificador base, pero no se dispone de sus cifras de rendimiento en esta ficha. Las alternativas específicas para clasificación de tumores cerebrales (glioma, meningioma, pituitary) sobre Figshare no se han encontrado en la información proporcionada.

## Limitaciones y advertencias

- Uso exclusivo en investigación: la model card indica explícitamente "Research use only; not for diagnosis". No debe usarse en diagnóstico clínico ni en decisiones médicas sin validación regulatoria.
- Sesgos: los datos de entrenamiento proceden de corpus poblacionales heterogéneos (MIMIC-CXR, CheXpert, NIH-ChestXray14, PadChest, BRAX, Figshare), con posibles sesgos de adquisición, equipos y demografía de los pacientes que no se documentan.
- Riesgo de alucinación: no es un modelo generativo de texto, pero sí puede dar predicciones erróneas con alta confianza; las métricas publicadas (balanced accuracy 0,900 en fold 1) dejan aproximadamente un 10 % de error.
- Contexto: al ser un modelo de visión no maneja secuencias de texto ni ventanas de contexto; la evaluación es por imagen individual y no incorpora metadatos clínicos.
- Licencia: los pesos son MIT, el código Apache-2.0, pero los datos de entrenamiento son mixtos con CC-BY-4.0 (Figshare) y los dataset médicos subyacentes pueden imponer sus propias restricciones de redistribución y uso comercial; no se detalla el cumplimiento de todas las licencias de los datasets de preentrenamiento.
- Caveat de producción: el modelo se distribuye como paquete `hosted` de la librería propietaria `tysirai`, con dependencia de su runtime; no se han publicado cuantizaciones ni perfiles de despliegue estándar (ONNX, TorchScript, GGUF).
- La única métrica por pliegue publicada es la del fold 1; no hay información de orfandad de pliegues, intervalos por clase ni robustez ante cambios de dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/RAD-DINO-Figshare
- Paper: Perez-Garcia et al., "Exploring scalable medical image encoders beyond text supervision", Nature Machine Intelligence, 2025, doi:10.1038/s42256-024-00965-w
- Código original: https://huggingface.co/microsoft/rad-dino
- Pesos originales: https://huggingface.co/microsoft/rad-dino/resolve/110cbc18d5133582e320b43d53bf5c44e410c936/model.safetensors
