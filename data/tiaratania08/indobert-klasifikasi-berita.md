# tiaratania08/indobert-klasifikasi-berita

## Resumen

IndoBERT klasifikasi berita es un sistema de clasificación de texto en indonesio desarrollado por el usuario tiaratania08 (tiaratania08) en el contexto de un trabajo de fin de estudios, orientado a la categorización automática de noticias digitales en cinco secciones periodísticas: economía, derecho, deportes, educación y política. El repositorio no contiene un único modelo, sino una comparativa de dos arquitecturas: un ajuste fino de IndoBERT Base (indobenchmark/indobert-base-p1) con 124,4 millones de parámetros y un pipeline clásico de TF-IDF más SVM lineal con calibración de probabilidades mediante Platt Scaling.

El modelo transformer se apoya en la arquitectura BERT estándar (encoder bidireccional de 12 capas) adaptada al indonesio por el IndoBenchmark, y se ha ajustado para una tarea de clasificación multiclase de cinco etiquetas. El componente estadístico (TF-IDF + SVC lineal con C=1.0) se distribuye como artefacto joblib de aproximadamente 3,2 MB, lo que permite comparar coste computacional frente a calidad predictiva en un mismo entorno de despliegue.

La relevancia del proyecto es doble: por un lado, ofrece una referencia práctica para redacciones periodísticas que necesiten triaje automático de noticias en indonesio; por otro, documenta de forma explícita el compromiso entre un transformer contextual y un modelo lineal ligero, con métricas medidas sobre un conjunto de test bloqueado de 50 muestras. El sistema se acompaña de una aplicación web Flask (WEB_SKRIPSI) que integra ambos modelos y permite seleccionarlos en tiempo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT base (encoder transformer bidireccional, 12 capas) para IndoBERT; TF-IDF + SVM lineal (SVC kernel linear, C=1.0) como segundo modelo |
| Parametros totales | 124.445.189 (safetensors del transformer); el artefacto SVM ocupa ~3,2 MB |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no se especifica en la model card; IndoBERT Base p1 usa por defecto 512 tokens) |
| Tipos de cuantizacion | no disponible (se distribuyen safetensors y pytorch_model.bin en precisión completa) |
| Idiomas soportados | indonesio (id) |
| Licencia | MIT |
| Formato de pesos | safetensors, pytorch_model.bin, joblib (pipeline TF-IDF + SVM), config.json, vocab.txt |

## Arquitectura y entrenamiento

El componente principal es un ajuste fino de IndoBERT Base p1, un transformer encoder de tipo BERT con 124 millones de parámetros y vocabulario propio del indonesio, preentrenado por IndoBenchmark sobre corpus indonesios. Sobre esa base se añade una cabeza de clasificación para cinco categorías periodísticas. La model card no detalla el volumen de tokens de ajuste, la composición exacta del corpus de entrenamiento ni si se aplicaron técnicas de regularización adicionales, por lo que estos extremos deben considerarse no disponibles.

El segundo componente es un pipeline clásico de procesamiento de lenguaje natural: vectorización TF-IDF seguida de una máquina de vectores de soporte con kernel lineal y calibración de probabilidades (Platt Scaling), implementada como SVC(kernel='linear', C=1.0). Este enfoque no emplea representaciones contextuales, sino frecuencias de términos ponderadas, y se distribuye como artefacto joblib dentro de la carpeta model_tfidf_svm. La comparación entre ambos sistemas se realiza sobre un conjunto de test bloqueado de 50 muestras con proporciones equilibradas entre las cinco categorías, y se complementa con validación cruzada de 5 folds. No se documentan innovaciones técnicas como decodificación especulativa, atención lineal o mecanismos híbridos.

## Capacidades

- Clasificación de texto en indonesio en cinco categorías: economía, derecho, deportes, educación y política.
- Predicción sobre pares título y cuerpo de la noticia, según el endpoint de la aplicación web (`{"judul": "...", "isi": "...", "model": "indobert" | "tfidf_svm"}`).
- Salida de probabilidades por categoría (panel de inspección de 5 categorías en la interfaz editorial).
- Selección en tiempo real entre el modelo transformer y el modelo lineal dentro de la misma aplicación.
- Endpoint de health check para monitorización del servicio.
- Panel de administración con autenticación por contraseña.
- Capacidades multilingües: no disponibles; el modelo está entrenado y evaluado únicamente en indonesio.
- Tool calling, function calling, razonamiento multi-paso y modo thinking: no disponibles; es un clasificador, no un modelo generativo.

## Casos de uso

- Triaje automático en redacciones digitales: el sistema clasifica cada noticia entrante en una de las cinco secciones y permite al editor asignarla al equipo correspondiente, reduciendo el trabajo manual de catalogación en medios con alto volumen de publicación.
- Enrutamiento de contenidos en portales de noticias: integrado en el backend Flask, el endpoint de predicción permite que el CMS consulte la categoría antes de publicar y aplique plantillas o etiquetas SEO específicas por sección.
- Moderación y organización de archivos históricos: el modelo puede procesar lotes de noticias antiguas para reconstruir taxonomías editoriales o alimentar motores de búsqueda internos por sección.
- Análisis de tendencias por sección: al clasificar flujos continuos de noticias, un equipo de datos puede medir el volumen relativo de cobertura de política, economía o deportes a lo largo del tiempo.
- Despliegue de bajo coste en entornos con recursos limitados: el pipeline TF-IDF + SVM, con 3,2 MB y latencias de 10 a 28 ms en CPU, es adecuado para servidores modestos o incluso para ejecución en el propio CMS sin GPU.
- Prototipado e investigación comparativa: el repositorio sirve como banco de pruebas reproducible para comparar un transformer contextual frente a un modelo lineal en una tarea de clasificación de noticias en indonesio, con métricas documentadas sobre un test bloqueado.
- Filtrado previo en pipelines de curación de contenidos: el clasificador puede descartar o priorizar noticias por sección antes de pasarlas a etapas más costosas de procesamiento, como resumen o análisis con modelos generativos.

## Benchmarks y rendimiento

Los datos proceden de la model card y se midieron sobre un conjunto de test bloqueado de 50 muestras con proporciones equilibradas entre las cinco categorías.

| Metrica | IndoBERT fine-tuned | TF-IDF + Linear SVM | Diferencia |
|---|---|---|---|
| Exactitud | 92,00 % (46/50) | 90,00 % (45/50) | IndoBERT +2,00 % |
| Macro recall | 91,68 % | 89,18 % | IndoBERT +2,50 % |
| Macro precision | 91,56 % | 89,77 % | IndoBERT +1,79 % |
| Macro F1 | 91,52 % | 89,21 % | IndoBERT +2,31 % |
| Validación cruzada 5 folds (fold 4) | 93,18 % | 98,88 % | SVM +5,70 % en fold 4 |
| Tamano del modelo | ~498 MB | ~3,2 MB | SVM 155 veces más ligero |
| Latencia media de inferencia | ~280-450 ms (CPU) | ~10-28 ms (CPU) | SVM ~20 veces más rápido |

Desglose por categoría sobre el test de 50 muestras:

| Categoria | N | IndoBERT recall / precision / F1 | TF-IDF + SVM recall / precision / F1 |
|---|---|---|---|
| Economia | 8 | 75,00 % / 100,00 % / 85,71 % | 75,00 % / 85,71 % / 80,00 % |
| Derecho | 10 | 90,00 % / 81,82 % / 85,71 % | 80,00 % / 88,89 % / 84,21 % |
| Deportes | 10 | 100,00 % / 90,91 % / 95,24 % | 100,00 % / 83,33 % / 90,91 % |
| Educacion | 11 | 90,91 % / 100,00 % / 95,24 % | 100,00 % / 100,00 % / 100,00 % |
| Politica | 11 | 100,00 % / 84,62 % / 91,67 % | 90,91 % / 90,91 % / 90,91 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para IndoBERT en precisión completa: aproximadamente 0,5 GB de pesos más activaciones; con lote pequeño cabe holgadamente en cualquier GPU consumer con 8 GB o más.
- GPU recomendadas: cualquiera con al menos 8 GB de VRAM para el transformer (RTX 3060, RTX 4060, RTX 4090, A100, H100). El pipeline TF-IDF + SVM funciona en CPU sin GPU.
- Cabe en GPU consumer: sí, tanto el transformer como el modelo lineal; el segundo incluso en CPU de forma holgada.
- Opciones de despliegue: la aplicación Flask incluida en WEB_SKRIPSI; el transformer puede servirse con vLLM (aunque es un encoder, no un generador, por lo que la integración requeriría adaptación), Text Generation Inference no aplica, y alternativas como Hugging Face Transformers con pipeline de text-classification o TorchServe son viables. El artefacto joblib se carga directamente con scikit-learn.
- Latencia y throughput estimados: IndoBERT entre 280 y 450 ms por petición en CPU; TF-IDF + SVM entre 10 y 28 ms por petición en CPU. No se documentan cifras en GPU ni throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IndoBERT klasifikasi berita (este modelo) | 124,4 M (transformer) + SVM de 3,2 MB | no disponible | Clasificación de noticias en indonesio (5 clases) | MIT | Hugging Face |
| IndoBERT Base p1 (indobenchmark) | 124,4 M | 512 tokens (por defecto en BERT base) | Modelo base de lenguaje en indonesio | MIT | Hugging Face |
| TF-IDF + SVM genérico (scikit-learn) | Depende del vocabulario; el artefacto de este repo ocupa 3,2 MB | no aplica | Clasificación de texto | BSD-3 (scikit-learn) | PyPI |

La model card no proporciona comparaciones con otros modelos de clasificación de noticias en indonesio, por lo que no se dispone de cifras de rendimiento frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- El conjunto de evaluación es muy reducido (50 muestras), lo que produce intervalos de confianza amplios; las diferencias de 1-2 puntos porcentuales entre ambos modelos no pueden considerarse concluyentes.
- El desglose por categoría muestra un rendimiento desigual: economía es la clase más débil para ambos modelos (recall del 75 % en IndoBERT y en SVM), lo que sugiere solapamiento con política o derecho.
- El modelo está entrenado exclusivamente en indonesio; no se ha evaluado su comportamiento en otros idiomas ni en textos con mezcla de lenguas.
- No se documenta el corpus de entrenamiento, su tamaño ni su procedencia, lo que impide evaluar sesgos de dominio o de fuente periodística.
- Riesgo de alucinación no aplicable en sentido estricto (es un clasificador), pero sí de clasificaciones erróneas con alta confianza en textos ambiguos o de secciones limítrofes.
- La licencia MIT permite uso comercial, pero el modelo base IndoBERT también es MIT, por lo que no hay restricciones adicionales conocidas.
- La aplicación web incluye una contraseña de administrador por defecto (`medanpos123`) que debe cambiarse antes de cualquier despliegue en producción.
- No se especifica la longitud máxima de entrada efectiva; entradas muy largas pueden truncarse según la configuración por defecto de BERT (512 tokens).
- El repositorio mezcla pesos del transformer, artefactos del SVM y código de aplicación web, lo que complica su uso como biblioteca aislada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tiaratania08/indobert-klasifikasi-berita
- Modelo base IndoBERT: https://huggingface.co/indobenchmark/indobert-base-p1
- IndoBenchmark (organización): https://huggingface.co/indobenchmark
- Documentación de scikit-learn (SVC y calibración): https://scikit-learn.org/stable/modules/svm.html
- Documentación de Hugging Face Transformers (text-classification): https://huggingface.co/docs/transformers/tasks/sequence_classification
