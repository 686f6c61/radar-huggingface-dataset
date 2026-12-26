# tysirai/MedSigLIP-448-Figshare

## Resumen

MedSigLIP-448-Figshare es un modelo alojado (`hosted`) de la organización TysirAI que implementa una tarea de clasificación multiclase de imágenes médicas, concretamente la clasificación de tipos de tumor cerebral (meningioma, glioma y tumor pituitario) sobre el conjunto de datos Figshare. No es un modelo entrenado desde cero: reutiliza el encoder visual-textual MedSigLIP-448 de Google (cargado desde su repositorio original en un commit fijado) y le añade una cabeza lineal de regresión logística ajustada sobre características congeladas.

El modelo resuelve un problema concreto: dada una imagen médica, devolver logits, probabilidades y la etiqueta predicha de la clase tumoral. Su relevancia radica en que demuestra un patrón de reutilización eficiente de encoders fundacionales médicos (MedSigLIP) mediante *probing* lineal, sin reentrenar el encoder, lo que reduce drásticamente el coste computacional y de datos necesarios para adaptar el modelo a una tarea clínica específica.

El repositorio tiene un tamaño de 0,0 GB y únicamente contiene la cabeza lineal; los pesos del encoder no se alojan en TysirAI. Está publicado bajo los términos de uso de Health AI Developer Foundations y se declara explícitamente para uso en investigación, no para diagnóstico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder MedSigLIP-448 (congelado) + cabeza lineal de regresión logística |
| Parámetros totales | No disponible (el recuento no está verificado; tamaño de pesos no publicado) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión; entrada de imagen, no texto) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Health AI Developer Foundations terms of use (pesos); Apache-2.0 (código de transformers); CC-BY-4.0 (datos Figshare) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo combina dos componentes. Por un lado, el encoder `google/medsiglip-448` (commit `9cea28a1a1195f665105faa6e8544c112fd960a4`), que se carga externamente desde su repositorio original con verificación de SHA-256 y permanece congelado durante el ajuste. Por otro, una cabeza de clasificación de regresión logística implementada con scikit-learn sobre características estandarizadas; la estandarización está plegada dentro de la cabeza. La cabeza se ajustó con regularización C = 1, valor elegido por precisión balanceada sobre 269 filas (10 % de los pacientes de los folds 2 a 5, semilla 0), y finalmente se entrenó sobre las 2.522 filas de los cuatro folds.

Los datos de entrenamiento del encoder provienen del corpus MedSigLIP (pares imagen-texto médicos desidentificados y pares imagen-texto naturales), no publicado. La adaptación a la tarea de clasificación tumoral utiliza el conjunto `tysirai/Figshare-Brain-Tumor-Cls@v1`, bajo licencia CC-BY-4.0. La receta de la sonda está definida en `src/tysirai/packs/brain/recipes/medsiglip-448-figshare-v1.yaml`.

## Capacidades

- Clasificación multiclase de imágenes médicas en tres clases: meningioma, glioma y tumor pituitario.
- Salida de logits (`cls:logits`, tensor de forma B×C), probabilidades (`cls:probs`, opcional) y etiqueta predicha (`cls:label`, int64, opcional).
- Procesamiento de lotes de imágenes (`images`, tipo imagen).
- Verificación de fidelidad numérica: tolerancias declaradas de atol 0,0001/rtol 0 para probabilidades; atol 0,001/rtol 0 para logits; atol 0/rtol 0 para etiquetas.
- No se documentan capacidades de generación de texto, razonamiento, código, tool calling ni agentes.

## Casos de uso

- Triaje asistido de estudios de neuroimagen: el modelo puede clasificar una imagen cerebral en meningioma, glioma o tumor pituitario y devolver probabilidades para priorizar la revisión radiológica.
- Investigación en detección de tumores cerebrales: con una precisión balanceada de 0,961 en el fold 1, sirve como línea base reproducible en experimentos académicos de clasificación.
- Evaluación de estrategias de probing lineal: al mantener el encoder congelado, permite comparar recetas de adaptación y cabezas de clasificación sin coste de reentrenamiento.
- Validación de pipelines de datos médicos: las salidas con tolerancias de fidelidad definidas permiten comprobar la reproducibilidad de un flujo de inferencia en entornos de CI o de auditoría experimental.
- Experimentos con conjuntos de datos públicos Figshare: al estar alineado con `tysirai/Figshare-Brain-Tumor-Cls@v1` y licencia CC-BY-4.0 en los datos, facilita reproducir resultados sobre este corpus.
- Prototipado de herramientas de clasificación de imágenes médicas en entornos de investigación con API Python (`tysirai.load("hf://tysirai/MedSigLIP-448-Figshare@v1")`).
- Análisis de errores por paciente: el protocolo de evaluación declara intervalos de confianza por paciente, lo que facilita estudios de variabilidad clínica en investigación.

## Benchmarks y rendimiento

| Métrica | Valor (fold 1, protocolo brain/figshare@v1) |
|---|---|
| Precisión balanceada | 0,961 (IC 95 %: 0,943–0,977, por paciente) |
| Precisión (*accuracy*) | 0,961 |
| Macro F1 | 0,955 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el modelo no publica tamaño de pesos; solo se aloja la cabeza lineal, y el encoder externo pesa lo correspondiente a MedSigLIP-448).
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante la librería `tysirai` con `tysirai.load("hf://tysirai/MedSigLIP-448-Figshare@v1")`, con descarga y verificación SHA-256 del encoder externo desde `google/medsiglip-448`. No se documentan opciones para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/MedSigLIP-448-Figshare | Encoder congelado + cabeza logística | No disponible | Precisión balanceada 0,961 (fold 1) | Health AI Developer Foundations terms of use | Repositorio HF (0 descargas, 0 likes) |
| google/medsiglip-448 | Encoder multimodal médico base | No disponible | No disponible en la información | Health AI Developer Foundations terms of use | Repositorio HF público (commit fijado) |
| MedGemma (arXiv:2507.05201) | Modelo médico multimodal generativo | No disponible | No disponible en la información | No disponible en la información | Referenciado en el paper técnico |

No se dispone de datos detallados de modelos comparables adicionales en la información proporcionada.

## Limitaciones y advertencias

- Uso exclusivamente en investigación; el propio autor declara "research use only; not for diagnosis", por lo que no debe emplearse en decisiones clínicas.
- La licencia de los pesos (Health AI Developer Foundations terms of use) impone restricciones adicionales que deben revisarse antes de cualquier uso comercial o clínico.
- El modelo solo cubre tres clases tumorales (meningioma, glioma, tumor pituitario); no generaliza a otras patologías sin reajustar la cabeza.
- Riesgo de alucinación o clasificación errónea: como todo clasificador, puede asignar una clase con alta confianza a imágenes fuera de distribución o de baja calidad.
- La cabeza lineal se entrenó sobre 2.522 filas y la evaluación se realizó en un único fold (fold 1); no se publican resultados de otros folds ni de validación externa.
- Los pesos del encoder no se alojan en el repositorio de TysirAI; la inferencia depende de que el repositorio externo `google/medsiglip-448` siga disponible en el commit fijado.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no aplica ni está documentado (modelo de visión).
- No se publican cuantizaciones ni estimaciones de recursos, lo que dificulta planificar despliegues en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tysirai/MedSigLIP-448-Figshare
- Encoder original (Google): https://huggingface.co/google/medsiglip-448
- Paper de referencia: Sellergren et al., "MedGemma Technical Report", arXiv:2507.05201, 2025 (https://arxiv.org/abs/2507.05201)
- Conjunto de datos empleado: tysirai/Figshare-Brain-Tumor-Cls@v1 (referenciado en la model card)
