# tysirai/MedSigLIP-448-Figshare-fold3

## Resumen

MedSigLIP-448-Figshare-fold3 es un modelo alojado en Hugging Face por el usuario tysirai que implementa una tarea de clasificación multiclase de imágenes médicas: la clasificación de tipo de tumor cerebral (meningioma, glioma y tumor pituitario) a partir de imágenes del conjunto Figshare Brain Tumor. No es un modelo entrenado desde cero: se compone del encoder visual MedSigLIP-448 de Google (cargado desde su repositorio original a un commit fijado con verificación SHA-256) congelado, más una cabeza lineal de regresión logística ajustada sobre características estandarizadas.

El modelo forma parte de una validación cruzada de cinco particiones (folds) sobre el conjunto Figshare; esta versión corresponde al fold 3, entrenado sobre los folds 1, 2, 4 y 5 y evaluado en el fold 3 no visto. En esa partición alcanza una exactitud balanceada de 0,940 (intervalo del 95 %: 0,919-0,958), exactitud de 0,939 y F1 macro de 0,934. Es relevante como ejemplo de un flujo reproducible de adaptación de un encoder médico multimodal (Visón-Lenguaje) a una tarea de clasificación concreta mediante sondas lineales, y como artefacto de investigación de un pipeline propio de TysirAI.

El repositorio ocupa 0,0 GB porque los pesos del encoder no se copian: solo aloja la cabeza lineal, y la gráfica de inferencia carga el encoder desde google/medsiglip-448. La licencia de los pesos es la de Health AI Developer Foundations (términos de uso), y el autor declara explícitamente que es solo para investigación y no para diagnóstico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder visual MedSigLIP-448 (ViT de Google, congelado) + cabeza lineal (regresión logística sobre características estandarizadas) |
| Parametros totales | no disponible (el recuento de parámetros no está verificado; el repo solo aloja la cabeza) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (modelo de visión/clasificación de imágenes) |
| Licencia | Peso: Health AI Developer Foundations terms of use; código: Apache-2.0 (transformers); datos de entrenamiento: no publicada (pares médicos imagen-texto desidentificados y pares de imagen natural) + CC-BY-4.0 (Figshare) |
| Formato de pesos | safetensors (encoder externo cargado en tiempo de inferencia); cabeza lineal en el repositorio del modelo |

## Arquitectura y entrenamiento

El componente principal es MedSigLIP-448, un encoder visual de tipo ViT (Vision Transformer) con resolución de entrada de 448×448, procedente del ecosistema MedGemma de Google (Sellergren et al., arXiv:2507.05201, 2025). En este artefacto el encoder está congelado y no se ajusta: se usa como extractor de características. Sobre las características extraídas se aplica una estandarización y una clasificación lineal mediante regresión logística de scikit-learn, con la normalización incorporada a la cabeza. La regularización se fijó en C = 0,1, seleccionada por exactitud balanceada sobre 249 filas (10 % de los pacientes de los folds 1, 2, 4 y 5, semilla 0), y la cabeza final se ajustó sobre todas las 2492 filas de esos cuatro folds.

El protocolo de validación (brain/figshare-fold3@v1) es una validación cruzada de cinco particiones donde cada sonda se entrena sin el fold sobre el que se evalúa. La cabeza reporta una exactitud balanceada de 0,940 (intervalo del 95 %: 0,919-0,958, remuestreando por cortes; el autor advierte de que un tablero que remuestree pacientes completos obtendría un intervalo más ancho), exactitud de 0,939 y F1 macro de 0,934. El encoder se carga desde google/medsiglip-448 en el commit 9cea28a1a1195f665105faa6e8544c112fd960a4 con comprobación de SHA-256. Los datos de entrenamiento del encoder original (MedSigLIP pretrain) se describen como pares médicos imagen-texto desidentificados y pares de imagen natural, sin cifra de tokens publicada.

## Capacidades

- Clasificación multiclase de imágenes médicas en tres clases: meningioma, glioma y tumor pituitario.
- Extracción de características visuales mediante el encoder MedSigLIP-448 congelado (resolución 448).
- Salidas de la interfaz: `cls:logits` (Tensor B×C), `cls:probs` (B×C, opcional) y `cls:label` (Tensor B int64, opcional).
- Inferencia por lotes de imágenes (`images` como entrada de tipo imagen, salida por lote B).
- No hay generación de texto, tool calling, razonamiento multi-paso ni capacidades de agentes.
- No se documenta soporte multilingüe (es un modelo de visión).
- No se documenta modo de razonamiento, visión generativa, audio ni otras capacidades especiales.

## Casos de uso

- Clasificación experimental de imágenes de resonancia magnética cerebral: el modelo asigna una etiqueta entre meningioma, glioma y tumor pituitario a cada corte, útil como sonda de referencia en pipelines de investigación de cribado.
- Banco de pruebas de reproducibilidad: sirve para validar entornos de inferencia que cargan encoders externos con SHA-256 y una cabeza lineal sobre las características extraídas.
- Estudio de transferencia por sonda lineal: permite comparar el rendimiento de MedSigLIP-448 congelado frente a otros encoders visuales (CLIP, SigLIP) en una tarea médica concreta, manteniendo el mismo protocolo de validación cruzada.
- Educación y demostración metodológica: ejemplo de cómo adaptar un modelo multimodal de propósito general a una tarea médica sin reentrenar el encoder, mostrando el coste/rendimiento de una cabeza logística.
- Componente en una cadena de investigación con verificación de licencias: el modelo separa explícitamente la licencia del código (Apache-2.0), la de los pesos (Health AI Developer Foundations) y la de los datos (CC-BY-4.0), útil en flujos de auditoría.
- Evaluación de la generalización entre pacientes: al especificar la partición fold 3 y el intervalo de confianza, se puede usar para medir la variabilidad de la tarea entre subconjuntos y detectar fuga de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor solo reporta métricas de la tarea propia de validación cruzada en el fold 3:

| Metrica (fold 3, no visto) | Valor |
|---|---|
| Exactitud balanceada | 0,940 (IC 95 %: 0,919-0,958) |
| Exactitud | 0,939 |
| F1 macro | 0,934 |

No hay comparación con modelos similares en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se especifica el tamaño del encoder ni del head en el repositorio; el repo ocupa 0,0 GB porque los pesos externos se cargan al ejecutar).
- GPU recomendadas: no disponible.
- Si cabe en GPU de consumo: no disponible.
- Opciones de despliegue: librería `tysirai` (`tysirai.load("hf://tysirai/MedSigLIP-448-Figshare-fold3@v1")`), que carga el encoder MedSigLIP-448 desde su repositorio original en el commit fijado. No se documentan integraciones con vLLM, llama.cpp, Ollama, TGI ni scripts de despliegue.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento (tarea) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/MedSigLIP-448-Figshare-fold3 | Encoder MedSigLIP-448 congelado + cabeza logística | no aplica (clasificación) | 0,940 exactitud balanceada (fold 3) | Health AI Developer Foundations terms of use / Apache-2.0 código | Hugging Face |
| google/medsiglip-448 | Encoder visual multimodal base | no disponible | no disponible | Health AI Developer Foundations terms of use | Hugging Face |
| tysirai/MedSigLIP-448-Figshare (fold 1) | Igual, sonda del fold 1 | no aplica | no disponible en la información | Igual | Hugging Face |

No se han identificado otros modelos comparables en la información disponible.

## Limitaciones y advertencias

- Solo para investigación; el autor indica explícitamente "not for diagnosis". No debe usarse en diagnóstico clínico ni en decisiones de tratamiento.
- Validación cruzada específica del fold 3: el modelo se entrenó con los folds 1, 2, 4 y 5, por lo que no debe evaluarse sobre esos folds (hubo fuga de datos). La versión de fold 1 es un artefacto distinto (tysirai/MedSigLIP-448-Figshare).
- El encoder se carga desde google/medsiglip-448 con verificación SHA-256; si el acceso al repositorio original falla o el commit no está disponible, la inferencia no puede completarse.
- Los intervalos de confianza reportados remuestrean cortes, no pacientes; el propio autor advierte de que el intervalo real (remuestreando pacientes completos) es más ancho.
- Clases limitadas a tres tipos de tumor cerebral del conjunto Figshare; no se ha evaluado en otras patologías, modalidades de imagen ni poblaciones.
- La licencia de los pesos (Health AI Developer Foundations terms of use) impone restricciones de uso que deben revisarse antes de cualquier aplicación comercial o clínica.
- No se publica información sobre sesgos, composición demográfica de los pacientes ni sobre el corpora de entrenamiento del encoder.
- Riesgo de alucinación reconsiderado: al ser un clasificador, el riesgo se traslada a falsos positivos y falsos negativos en las tres clases; no hay umbral de confianza documentado para producción.
- Tamaño del repositorio 0,0 GB: el artefacto no contiene los pesos del encoder, solo la cabeza lineal; cualquier uso debe contemplar la descarga del encoder externo.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/tysirai/MedSigLIP-448-Figshare-fold3
- Encoder original: https://huggingface.co/google/medsiglip-448
- Código original de MedSigLIP: https://huggingface.co/google/medsiglip-448
- Paper: Sellergren et al., "MedGemma Technical Report", arXiv:2507.05201, 2025: https://arxiv.org/abs/2507.05201
- Conjunto Figshare Brain Tumor (referencia de datos): https://huggingface.co/datasets/tysirai/Figshare-Brain-Tumor-Cls
