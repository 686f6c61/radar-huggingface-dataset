# tysirai/Midnight-12k-NCT-CRC

## Resumen

Midnight-12k-NCT-CRC es un modelo de clasificación multiclase de imágenes de histopatología publicado por TysirAI. Se construye a partir del encoder Midnight-12k de Kaiko AI (congelado) y añade una cabeza lineal de regresión logística de scikit-learn para clasificar tejido de cáncer colorrectal en las nueve clases de NCT-CRC-HE (ADI, BACK, DEB, LYM, MUC, MUS, NORM, STR y TUM). El resultado se distribuye como un paquete "hosted" dentro del ecosistema TysirAI, con una interfaz Python mínima que devuelve logits, probabilidades y etiqueta.

El modelo resuelve la tarea concreta de clasificación de parches histológicos de cáncer colorrectal y reporta una accuracy balanceada de 0,952 en CRC-VAL-HE-7K, con una accuracy de 0,963 y un macro F1 de 0,949. Es relevante porque demuestra que un encoder de patología foundation model entrenado con pocos datos (Midnight-12k) puede adaptarse a una tarea clínica específica con una sonda lineal simple, sin reentrenar el encoder.

El paquete tiene aproximadamente 1.136 millones de parámetros, un tamaño de repositorio de 4,5 GB y licencia MIT para los pesos (Apache-2.0 para el código, CC-BY-4.0 para los datos de entrenamiento). Está marcado explícitamente como uso de investigación, no para diagnóstico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Midnight-12k (Kaiko AI) congelado + cabeza lineal de regresión logística (scikit-learn) |
| Parametros totales | 1.136.508.425 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos), Apache-2.0 (código), CC-BY-4.0 (datos de entrenamiento) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo combina dos componentes. Por un lado, el encoder Midnight-12k de Kaiko AI, que se mantiene sin cambios y congelado durante el ajuste. Por otro, una cabeza de clasificación lineal implementada como regresión logística de scikit-learn sobre características estandarizadas, con la estandarización integrada en la propia cabeza y un parámetro de regularización C = 1,0. La cabeza se entrenó sobre los 100.000 parches de NCT-CRC-HE-100K, con el valor de C seleccionado mediante validación cruzada sobre un 10% de holdout usando accuracy balanceada como métrica.

El encoder procede del trabajo de Karasikov et al., "Training state-of-the-art pathology foundation models with orders of magnitude less data" (arXiv:2504.05186), que propone entrenar foundation models de patología con una fracción de los datos habituales. Los datos de entrenamiento declarados son TCGA y el conjunto tysirai/NCT-CRC-HE-Cls@v1. La receta de ajuste está publicada en el repositorio de TysirAI (probe/1, archivo midnight-crc-v1.yaml). No se reporta información sobre RLHF, DPO ni sobre el proceso de preentrenamiento del encoder más allá de la referencia al paper.

## Capacidades

- Clasificación multiclase de parches histológicos de cáncer colorrectal en nueve clases: ADI (tejido adiposo), BACK (fondo), DEB (detritos), LYM (linfocitos), MUC (moco), MUS (músculo liso), NORM (mucosa normal), STR (estroma) y TUM (epitelio tumoral).
- Salida con logits por clase (`cls:logits`), probabilidades opcionales (`cls:probs`) y etiqueta predicha opcional (`cls:label`).
- Interfaz por lotes: acepta un tensor de imágenes de tipo `image` y devuelve tensores con dimensión de batch B.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües: es un modelo exclusivamente de visión para clasificación.
- No dispone de modo de razonamiento ni de capacidades de audio o vídeo.

## Casos de uso

- Clasificación de parches de biopsias colorrectales en pipelines de investigación: el modelo recibe lotes de parches de imagen y devuelve la clase de tejido dominante, lo que permite construir mapas de tejido sobre portaobjetos completos (WSI) en estudios retrospectivos.
- Análisis de cohortes TCGA: al estar entrenado con datos TCGA y NCT-CRC-HE, encaja en flujos de anotación automática de parches para estudios de asociación genotipo-fenotipo, siempre en contexto de investigación.
- Control de calidad de datasets histológicos: puede usarse para detectar parches de fondo, detritos o moco (clases BACK, DEB, MUC) y filtrar ruido antes de entrenar otros modelos.
- Selección de regiones de interés: la probabilidad de la clase TUM permite priorizar parches tumorales para revisión manual o para alimentar modelos de segmentación aguas abajo.
- Benchmarking de encoders de patología: al ser una sonda lineal sobre Midnight-12k, sirve como referencia reproducible para comparar otros encoders de patología con la misma receta (probe/1) y el mismo protocolo (histo/crc@v1).
- Prototipado clínico en investigación traslacional: permite evaluar rápidamente si un encoder foundation model captura señal suficiente para una tarea de clasificación de tejido antes de invertir en ajuste fino completo.
- Docencia y demostraciones: su interfaz mínima (`tysirai.load` + llamada al modelo) facilita ejemplos reproducibles en cursos de patología computacional.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre CRC-VAL-HE-7K con el protocolo histo/crc@v1:

| Metrica | Valor |
|---|---|
| Accuracy balanceada | 0,952 (IC 95%: 0,946 a 0,958) |
| Accuracy | 0,963 |
| Macro F1 | 0,949 |

El README original de Midnight reporta 0,967 en CRC, pero sin especificar la métrica ni la sonda utilizada, por lo que no es directamente comparable con los valores anteriores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 1.136 millones de parámetros en precisión completa (fp32) el peso del modelo ronda los 4,5 GB, coherente con el tamaño del repositorio. En fp16/bf16 se reduciría aproximadamente a la mitad, aunque el formato de cuantización no está documentado.
- GPU recomendadas: no disponible. Por tamaño, cabría en GPUs de consumo con al menos 8 GB de VRAM en fp16, y con holgura en RTX 4090, A100 o H100, pero el fabricante no publica requisitos.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas con 8 GB o más de VRAM en fp16, aunque no está confirmado oficialmente.
- Opciones de despliegue: el paquete se carga mediante la librería `tysirai` (`tysirai.load("hf://tysirai/Midnight-12k-NCT-CRC@v1")`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un modelo de clasificación de imágenes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en CRC | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/Midnight-12k-NCT-CRC | 1.136.508.425 | no aplica (visión) | 0,952 balanced accuracy en CRC-VAL-HE-7K | MIT (pesos) | Hugging Face |
| kaiko-ai/midnight (encoder original) | no disponible | no aplica (visión) | 0,967 en CRC (métrica y sonda no especificadas) | no disponible | Hugging Face |
| Otros encoders de patología (p. ej. UNI, Virchow) | no disponible en la información proporcionada | no aplica (visión) | no disponible | no disponible | no disponible |

La comparativa se limita al encoder original de Kaiko AI, del que este modelo hereda los pesos. No se dispone de datos suficientes en la información proporcionada para comparar con otros foundation models de patología.

## Limitaciones y advertencias

- Uso exclusivamente de investigación: la model card indica explícitamente "Research use only; not for diagnosis". No debe emplearse en decisiones clínicas.
- Sesgos conocidos: no documentados. Al entrenarse con TCGA y NCT-CRC-HE, puede heredar los sesgos de composición de esas cohortes (origen geográfico, tipo de centro, protocolos de tinción).
- Riesgo de alucinación: no aplica en el sentido habitual de modelos generativos, pero sí existe riesgo de clasificación errónea en parches atípicos o mal teñidos; la accuracy balanceada de 0,952 implica aproximadamente un 5% de error en la métrica principal.
- Limitaciones de dominio: el modelo está especializado en tejido colorrectal con las nueve clases de NCT-CRC-HE; no se ha validado en otros órganos ni en otras tareas de patología.
- Restricciones de licencia: pesos MIT, código Apache-2.0 y datos CC-BY-4.0. La licencia MIT permite uso comercial de los pesos, pero la advertencia de "research use only" de la model card debe respetarse como restricción de uso clínico.
- Dependencia de la librería `tysirai`: el despliegue requiere esta librería, lo que puede limitar la portabilidad a otros entornos.
- Fidelidad numérica: la model card declara tolerancias de fidelidad (`atol` 0,001 en logits y 0,0001 en probabilidades) que conviene tener en cuenta al integrar el modelo en pipelines sensibles a pequeñas diferencias numéricas.
- Sin datos de cuantización ni de latencia: no se puede planificar el despliegue en producción sin medir el rendimiento en el hardware objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/Midnight-12k-NCT-CRC
- Encoder original (Kaiko AI Midnight): https://huggingface.co/kaiko-ai/midnight
- Pesos originales del encoder: https://huggingface.co/kaiko-ai/midnight/resolve/adc6b15679c981cce6f9b018bbad09d16eeeda9f/model.safetensors
- Paper: Karasikov et al., "Training state-of-the-art pathology foundation models with orders of magnitude less data", arXiv:2504.05186
- Receta de ajuste (probe/1): https://github.com/tysirai/tysirai/blob/6698ad6/src/tysirai/packs/histo/recipes/midnight-crc-v1.yaml
- Dataset de entrenamiento: tysirai/NCT-CRC-HE-Cls@v1
