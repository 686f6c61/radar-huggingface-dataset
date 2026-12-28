# tysirai/MedSigLIP-448-Figshare-fold2

## Resumen

MedSigLIP-448-Figshare-fold2 es un modelo de clasificación multiclase de imágenes médicas publicado por el usuario tysirai en Hugging Face. Se trata de un paquete de inferencia que combina el codificador de imagen MedSigLIP-448 (desarrollado por Google, con pesos alojados en google/medsiglip-448) con una cabeza lineal de regresión logística ajustada sobre características congeladas del codificador, para clasificar tumores cerebrales en tres categorías: meningioma, glioma y tumor pituitario.

El modelo se construye a partir de datos de Figshare (repositorio tysirai/Figshare-Brain-Tumor-Cls@v1) y forma parte de una validación cruzada de cinco pliegues; esta versión corresponde al fold 2, entrenada con los pliegues 1, 3, 4 y 5 y evaluada sobre el pliegue 2. La relevancia principal es metodológica: demuestra que un codificador médico preentrenado como MedSigLIP puede adaptarse a una tarea de clasificación concreta mediante una sonda lineal ligera sin reentrenar el codificador.

Su uso está restringido a investigación; la model card indica explícitamente que no debe emplearse para diagnóstico. El modelo no publica datos de arquitectura del clasificador más allá de la naturaleza de la cabeza, y los pesos del codificador se cargan de forma externa desde el repositorio original de Google.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Codificador de visión-lenguaje MedSigLIP-448 (compactación de representaciones y modelos grandes, según la model card) con cabeza lineal de regresión logística (scikit-learn) sobre características estandarizadas |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de clasificación de imagen, no de texto) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | Pesos: Health AI Developer Foundations terms of use; código: Apache-2.0 (transformers); datos de entrenamiento: CC-BY-4.0 (Figshare) y datos médicos no publicados |
| Formato de pesos | safetensors; el codificador se carga externamente desde google/medsiglip-448 (commit 9cea28a1a1195f665105faa6e8544c112fd960a4) con verificación SHA-256 |

## Arquitectura y entrenamiento

El modelo es una sonda de clasificación (probe) construida sobre el codificador MedSigLIP-448, un modelo de visión-lenguaje de Google presentado en el informe técnico de MedGemma (Sellergren et al., arXiv:2507.05201, 2025). El codificador se mantiene congelado y se extraen características estandarizadas que alimentan una regresión logística de scikit-learn con C = 0,01, valor elegido por precisión equilibrada sobre 247 filas (10 % de los pacientes de los pliegues 1, 3, 4 y 5, semilla 0). La estandarización está integrada en la cabeza.

La cabeza se ajusta sobre 2.385 filas correspondientes a los pliegues 1, 3, 4 y 5 del conjunto Figshare-Brain-Tumor-Cls@v1, reservando el pliegue 2 para la evaluación. La receta de entrenamiento es `probe/1` con el archivo `src/tysirai/packs/brain/recipes/medsiglip-448-figshare-v1.yaml`. Los pesos del codificador no se copian en este repositorio: el grafo los carga desde google/medsiglip-448 en un commit fijado y verifica su SHA-256. No se proporcionan detalles sobre el dataset de preentrenamiento de MedSigLIP más allá de que se compone de pares imagen-texto médicos deidentificados y pares imagen-texto naturales.

## Capacidades

- Clasificación multiclase de imágenes médicas en tres etiquetas: meningioma, glioma y tumor pituitario.
- Inferencia por lotes sobre imágenes de entrada (`images`), con salidas `cls:logits` (Tensor B×C), `cls:probs` (opcional) y `cls:label` (opcional, int64).
- Extracción de características latentes del codificador MedSigLIP-448 (reutilizable para otras tareas de visión médica con cabezas específicas).
- Integración con la librería `tysirai`: carga desde `hf://tysirai/MedSigLIP-448-Figshare-fold2@v1` y llamada directa al modelo.
- No se declaran capacidades de generación de texto, razonamiento, tool calling, agentes ni multimodalidad conversacional.

## Casos de uso

- Clasificación experimental de tumores cerebrales en investigación: el modelo puede asignar una de tres etiquetas (meningioma, glioma, tumor pituitario) a imágenes de resonancia procesadas en el conjunto de validación fold 2, con precisión de 0,950 y F1 macro de 0,946 según la model card.
- Validación metodológica de sondas lineales: permite comprobar, reproduciendo la receta `probe/1`, si un codificador médico congelado como MedSigLIP-448 generaliza bien en clasificación con una cabeza ligera.
- Punto de partida para adaptación a nuevas cohortes: al mantener el codificador congelado y ser la cabeza una regresión logística entrenable en minutos, sirve como línea base para experimentos con otros conjuntos de imágenes médicas etiquetadas.
- Comparación entre pliegues de validación cruzada: al disponer de cinco modelos (uno por fold), los investigadores pueden evaluar la variabilidad entre particiones de pacientes y detectar posibles fugas de datos.
- Integración en pipelines de análisis de imágenes en entornos de investigación: la interfaz `tysirai` permite cargar el modelo y ejecutar inferencia por lotes sobre tensores de imagen, facilitando su inclusión en scripts de evaluación y automatización experimental.
- Estudio de robustez y calibración de codificadores médicos: las salidas de logits y probabilidades permiten analizar curvas ROC, matrices de confusión y calibración, aunque el modelo no está pensado para uso clínico ni diagnóstico.

## Benchmarks y rendimiento

| Conjunto / pliegue | Métrica | Valor |
|---|---|---|
| Equilibrio (protocolo brain/figshare-fold2@v1) | Precisión equilibrada | 0,939 |
| Equilibrio (protocolo brain/figshare-fold2@v1) | Intervalo de confianza 95 % | 0,919 – 0,959 (remuestreo de cortes; con re muestreo de pacientes sería más amplio) |
| Equilibrio (protocolo brain/figshare-fold2@v1) | Exactitud | 0,950 |
| Equilibrio (protocolo brain/figshare-fold2@v1) | F1 macro | 0,946 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada (el tamaño del repositorio es de 0,0 GB; los pesos del codificador se cargan externamente).
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? No available: no se especifica el tamaño de los pesos del codificador MedSigLIP-448 ni requisitos de memoria.
- Opciones de despliegue: librería `tysirai` (flujo documentado en la model card). Para el codificador subyacente, la referencia es google/medsiglip-448 y la familia transformers (código Apache-2.0). Otros motores como vLLM, llama.cpp, Ollama o TGI no estarán soportados: se trata de un modelo de visión para clasificación, no de un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/MedSigLIP-448-Figshare-fold2 | No disponible | No aplica | Balanced accuracy 0,939; accuracy 0,950; F1 macro 0,946 | Health AI Developer Foundations terms of use | Hugging Face (tysirai) |
| google/medsiglip-448 | No disponible | No aplica | No aplica (modelo base, no clasificador específico) | Health AI Developer Foundations terms of use | Hugging Face (google) |
| tysirai/MedSigLIP-448-Figshare (fold 1) | No disponible | No aplica | No disponible | Health AI Developer Foundations terms of use | Hugging Face (tysirai) |

## Limitaciones y advertencias

- Uso exclusivo en investigación: la model card indica "research use only; not for diagnosis". No debe emplearse en entornos clínicos ni para diagnóstico real.
- Restricción de estanqueidad entre pliegues: esta versión fue entrenada con los pliegues 1, 3, 4 y 5; evaluarla sobre otro pliegue que no sea el 2 produciría un sesgo de fuga de datos. El intervalo de confianza se obtiene remuestreando cortes; si se remuestrean pacientes completos, el intervalo será más amplio.
- Tamaño de muestra y alcance limitado: entrenada con 2.385 filas y evaluada sobre un único pliegue del conjunto Figshare, con tres clases; no se informa de generalización a otras instituciones, modalidades o patologías.
- Licencia restrictiva: los pesos del codificador subyacente están sujetos a los Health AI Developer Foundations terms of use, lo que impone condiciones de uso comercial que deben revisarse antes de cualquier despliegue.
- Riesgo de alucinación y errores: al ser un clasificador, no genera texto, pero puede producir falsos positivos/negativos en imágenes con artefactos, cortes atípicos o etiquetas ruidosas; no se publican análisis de sesgo ni de equidad.
- Dependencia de pesos externos: el codificador se descarga desde google/medsiglip-448 en un commit fijado y se valida por SHA-256; cualquier cambio en ese repositorio o restricción de acceso impediría la carga del modelo.
- Sin datos publicados de cuantización, idiomas ni soporte multilingüe; no se indica soporte más allá de la inferencia en imágenes médicas.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/tysirai/MedSigLIP-448-Figshare-fold2
- Codificador original (google/medsiglip-448): https://huggingface.co/google/medsiglip-448
- Commit de pesos del codificador: https://huggingface.co/google/medsiglip-448/tree/9cea28a1a1195f665105faa6e8544c112fd960a4
- Informe técnico MedGemma (Sellergren et al., arXiv:2507.05201): https://arxiv.org/abs/2507.05201
- Conjunto de datos Figshare del proyecto: tysirai/Figshare-Brain-Tumor-Cls@v1 (referenciado en la model card; no se proporciona URL directa)
