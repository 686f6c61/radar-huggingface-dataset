# tysirai/MedSigLIP-ZeroShot-Brain

## Resumen
MedSigLIP-ZeroShot-Brain es un modelo de clasificación médica multiclase en modo zero-shot publicado por TysirAI sobre el encoder visual multimodal MedSigLIP-448 de Google. El modelo recibe imágenes y devuelve logits, probabilidades y etiqueta predicha para tres clases de tumores cerebrales (meningioma, glioma y tumor pituitario), sin haber sido entrenado específicamente sobre esos tipos tumorales.

Su funcionamiento se basa en la comparación del embedding normalizado de la imagen con los embeddings de tres prompts de texto ("this is a photo of" seguido del nombre del tumor), escalados por el logit scale del modelo y normalizados mediante softmax. Los pesos no contienen la torre de texto: solo almacenan los tres embeddings de prompt precalculados con transformers, lo que reduce el artefacto a un grafo de inferencia ligero que referencia externamente los pesos del vision tower de google/medsiglip-448.

Su relevancia radica en que demuestra un flujo de clasificación médica zero-shot reproducible, con verificación de integridad (SHA-256) de los pesos externos y una fidelidad documentada frente a SiglipModel de transformers (diferencias inferiores a 0,0001 en probabilidades sobre imágenes sintéticas). Está destinado exclusivamente a investigación, no a diagnóstico clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision encoder SigLIP (MedSigLIP-448) con clasificación zero-shot mediante similitud coseno entre embeddings de imagen y prompts de texto |
| Parametros totales | No disponible (los pesos del modelo alojado solo contienen los tres embeddings de prompt; el vision tower se carga externamente desde google/medsiglip-448) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada de tipo imagen; textos de prompt rellenados a 64 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (los prompts están en inglés) |
| Licencia | Health AI Developer Foundations terms of use (pesos); Apache-2.0 (código de transformers) |
| Formato de pesos | safetensors (repo ligero) y referencia externa a model.safetensors de google/medsiglip-448 |

## Arquitectura y entrenamiento
El modelo es un grafo de inferencia sobre el encoder visual MedSigLIP-448 de Google. La imagen se codifica con la torre visual; el embedding resultante se normaliza y se compara por similitud coseno con los embeddings de tres prompts textuales ("this is a photo of meningioma", "this is a photo of glioma", "this is a photo of pituitary tumor") precalculados con transformers y almacenados en el artefacto. La similitud se multiplica por el logit scale del modelo y se aplica softmax sobre las tres clases. El logit bias no altera la softmax.

Según la documentación del autor, los pesos base (MedSigLIP) fueron preentrenados por Google sobre pares de imagen y texto médicos desidentificados (incluyendo cortes de volúmenes de CT y MRI) y pares de imagen y texto naturales. El conjunto de datos de entrenamiento no está publicado. No se ha entrenado sobre las clases tumorales de Figshare empleadas en la evaluación zero-shot, y no consta si imágenes de un conjunto de prueba de TysirAI forman parte del preentrenamiento. Los pesos del vision tower no se redistribuyen: se cargan desde google/medsiglip-448 en el commit 9cea28a1a1195f665105faa6e8544c112fd960a4 con verificación SHA-256, aceptando el usuario los términos de Health AI Developer Foundations en el Hub.

## Capacidades
- Clasificación multiclase de imágenes médicas en modo zero-shot (meningioma, glioma y tumor pituitario).
- Generación de logits (`cls:logits`), probabilidades opcionales (`cls:probs`) y etiqueta predicha (`cls:label`) por imagen en un lote de tamaño B.
- Integración mediante la librería `tysirai` con carga directa desde el Hub (`tysirai.load("hf://tysirai/MedSigLIP-ZeroShot-Brain@v1")`).
- Verificación de integridad de los pesos externos mediante SHA-256.
- No dispone de torre de texto: las clases se definen por los tres embeddings de prompt embebidos.
- No soporta tool calling, agentes, razonamiento multi-paso, visión general, audio ni generación de texto.
- Capacidades multilingües no documentadas; los prompts de referencia están en inglés.

## Casos de uso
- Clasificación exploratoria de tumores cerebrales en investigación: puntuación de imágenes MRI/CT frente a los tres prompts para obtener una probabilidad por clase sin reentrenar el modelo, útil en estudios preliminares de triaje.
- Construcción de líneas base zero-shot: comparación frente a modelos supervisados en conjuntos como Figshare para medir hasta dónde llega un encoder multimodal preentrenado sin ajuste específico.
- Evaluación de pipelines de clasificación médica: uso del modelo como referencia de fidelidad (atol 0,0001 en probabilidades) frente a implementaciones propias de SiglipModel.
- Prototipado de clasificadores cambiando los prompts: sustitución de los embeddings de prompt por otros de nuevas clases médicas para experimentación rápida sin reentrenar la torre visual.
- Reproducibilidad de experimentos: el commit fijado de google/medsiglip-448 y la comprobación SHA-256 permiten replicar exactamente las inferencias en entornos auditados.
- Integración como componente en pipelines de investigación multimodal: alimentar un sistema de análisis de imagen médica con etiquetas y probabilidades como características de entrada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El autor documenta únicamente métricas de fidelidad: sobre 8 imágenes sintéticas cuadradas, las probabilidades coinciden con el softmax de `logits_per_image` de SiglipModel (transformers) dentro de 0,0001 (probabilidades), 0,001 (logits) y 0 exacto en la etiqueta.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible (el tamaño de los pesos no está verificado y no se debe inferir a partir del tamaño del repo, que es de 0,0 GB y no incluye la torre visual).
- GPU recomendadas: no disponibles; al cargar los pesos del vision tower de MedSigLIP-448 externamente, los requisitos dependerán de ese modelo.
- Cabida en GPU de consumo: no disponible.
- Opciones de despliegue: librería `tysirai` (interfaz hosted); no consta soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Clases / tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| tysirai/MedSigLIP-ZeroShot-Brain | Grafo zero-shot sobre MedSigLIP-448 | Clasificación de 3 tumores cerebrales | Health AI Developer Foundations terms of use | Hub (modelo hosted, pesos externos referenciados) |
| tysirai/BiomedCLIP-ZeroShot-Brain | Grafo zero-shot sobre BiomedCLIP | Clasificación de 3 tumores cerebrales (prompts compartidos) | No disponible en la información | Hub |
| google/medsiglip-448 | Encoder visual multimodal (base) | Visión-lenguaje general médica | Health AI Developer Foundations terms of use | Hub (commit 9cea28a1) |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias
- Uso exclusivamente de investigación; el autor indica explícitamente que no es para diagnóstico.
- No se ha entrenado sobre los tipos tumorales evaluados; el rendimiento depende del preentrenamiento de MedSigLIP y de unos prompts no ajustados.
- Riesgo de alucinación y de clasificación errónea inherente a un clasificador zero-shot sin calibración específica; no se documentan métricas clínicas de sensibilidad o especificidad.
- Solo se admiten tres clases fijas definidas por los embeddings de prompt embebidos; no hay torre de texto para definir clases arbitrarias en tiempo de inferencia.
- No consta si imágenes de los conjuntos de prueba de TysirAI están en el preentrenamiento de MedSigLIP, lo que puede sesgar la evaluación.
- Licencia Health AI Developer Foundations terms of use: el usuario debe aceptar dichos términos en el Hub al cargar los pesos externos; restricciones comerciales no detalladas en la información disponible.
- Los pesos del vision tower no se alojan en el repositorio del modelo; la inferencia requiere acceso a google/medsiglip-448 y verificación SHA-256.
- Idiomas no disponibles; los prompts de referencia están en inglés.
- No se documentan sesgos, requisitos de hardware ni rendimiento en producción.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/tysirai/MedSigLIP-ZeroShot-Brain
- Pesos base: https://huggingface.co/google/medsiglip-448 (commit 9cea28a1a1195f665105faa6e8544c112fd960a4)
- Paper: Sellergren et al., "MedGemma Technical Report", arXiv:2507.05201 (2025) — https://arxiv.org/abs/2507.05201
- Modelo relacionado: tysirai/BiomedCLIP-ZeroShot-Brain@v1 (mencionado en la model card; sin URL proporcionada)
