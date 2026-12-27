# tysirai/BiomedCLIP-ZeroShot-Brain

## Resumen
`tysirai/BiomedCLIP-ZeroShot-Brain` es una recreación (rebuild) publicada por TysirAI de un clasificador multimodal biomédico derivado de BiomedCLIP, orientado a la clasificación multiclase de imágenes médicas cerebrales (meningioma, glioma y tumor pituitario) en régimen zero-shot. El modelo no se ha entrenado sobre los tipos tumorales de Figshare: reutiliza el codificador de imagen de `tysirai/BiomedCLIP@v1` (idéntico al de BiomedCLIP original) y puntúa cada clase mediante el coseno entre el embedding de la imagen y el embedding de un prompt de texto precalculado, escalado por el logit scale del modelo y normalizado con softmax sobre tres clases.

La pieza relevante es que el texto no forma parte de los pesos entregados: el repositorio almacena los tres embeddings de prompt (calculados con open_clip 2.23.0) y la plantilla "this is a photo of " fijada antes de ver ninguna puntuación sobre Figshare. El repo ocupa 0,3 GB y se publica bajo licencia MIT para los pesos y Apache-2.0 para el código, con uso declarado exclusivamente de investigación. Su interés actual es servir como referencia reproducible y ligera de clasificación zero-shot con el backbone de BiomedCLIP, sin necesidad de redistribuir los pesos originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; heredada de BiomedCLIP (codificador de imagen tipo ViT-B/16 con contexto de 224 px, según la referencia al checkpoint original) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (modelo denso; no se indica que sea MoE) |
| Longitud de contexto | No disponible (modelo de visión; no hay contexto textual propio: el codificador de texto no se incluye) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (los prompts están en inglés) |
| Licencia | MIT para los pesos; Apache-2.0 para el código; datos de entrenamiento con licencia desconocida |
| Formato de pesos | `model.safetensors` (mismo SHA-256 que el archivo derivado del original) y `head.safetensors` con los tensores ausentes en el archivo original |
| Tarea | Clasificación médica multiclase (3 clases: meningioma, glioma, tumor pituitario) |
| Entrada / salida | Entrada `images` (imagen); salidas `cls:logits` `Tensor(B, C)`, `cls:probs` `Tensor(B, C)` opcional, `cls:label` `Tensor(B) int64` opcional |
| Librería | `tysirai` (requiere una release posterior a v0.1.6; versiones anteriores cargan v1) |
| Dataset de preentrenamiento | PMC-15M (pares figura-caption de artículos de PubMed Central) |
| Versión | v2 (sin copia de los pesos originales; primera carga descarga el archivo original desde Hugging Face) |

## Arquitectura y entrenamiento
La arquitectura subyacente es la de BiomedCLIP: un codificador de imagen ViT-B/16 con resolución de 224 píxeles y un codificador de texto PubMedBERT con contexto de 256 tokens, preentrenados de forma contrastiva sobre PMC-15M (15 millones de pares imagen-texto extraídos de figuras y pies de figura de artículos de PubMed Central). Este rebuild no reentrena el backbone: conserva sin cambios el codificador de imagen de `tysirai/BiomedCLIP@v1`, que a su vez reproduce el checkpoint original de Microsoft (`BiomedCLIP-PubMedBERT_256-vit_base_patch16_224`).

La clasificación se resuelve en modo zero-shot con prototipos textuales: para cada clase se calcula el embedding del prompt `"this is a photo of "` seguido de `meningioma`, `glioma` o `pituitary tumor`, y se guardan esos tres vectores en los pesos. En inferencia, la imagen se proyecta al espacio compartido, se obtiene el coseno con cada prototipo, se escala por el logit scale del modelo y se aplica softmax sobre las tres clases. El autor declara una fidelidad de menos de 0,001 de diferencia en probabilidades frente al modelo original ejecutado con open_clip 2.23.0 sobre 8 imágenes sintéticas, y tolerancias verificadas de `atol` 0,0001 en `cls:probs`, 0,001 en `cls:logits` y exactitud total en `cls:label`. No se documenta entrenamiento adicional, RLHF ni DPO en este rebuild.

## Capacidades
- Clasificación de imágenes médicas cerebrales en tres clases (meningioma, glioma, tumor pituitario) mediante zero-shot con prototipos textuales.
- Extracción de embeddings de imagen en el espacio de BiomedCLIP, reutilizable para similitud y recuperación si se exponen los tensores internos.
- Operación por lotes: las salidas se definen con dimensión de batch `B` en `cls:logits`, `cls:probs` y `cls:label`.
- Inferencia sin codificador de texto: solo se requiere el codificador de imagen y los tres embeddings precalculados, lo que reduce el footprint del repositorio.
- Verificación de fidelidad numérica documentada frente a la implementación original con open_clip.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo discriminativo de visión.
- No hay capacidades de generación de texto, visión abierta descriptiva, audio ni modo de pensamiento.

## Casos de uso
- Evaluación académica de clasificación zero-shot: usar el modelo como línea base reproducible de tres clases sobre cortes o imágenes cerebrales, sin entrenar nada, gracias a la fidelidad verificada frente a open_clip.
- Triage preliminar en investigación: priorizar conjuntos heterogéneos de imágenes de neuroimagen por clase sospechosa antes de una revisión manual, con la salvedad de que el modelo no es válido para diagnóstico.
- Auditoría de modelos biomédicos: comparar el comportamiento de un pipeline propio con el de BiomedCLIP original midiendo la desviación en `cls:probs` frente a la salida de referencia de este rebuild.
- Prototipado rápido de servidores de inferencia: el formato `model.safetensors` + `head.safetensors` permite empaquetar un servicio de clasificación con la librería `tysirai` sin descargar el codificador de texto.
- Docencia y demostraciones de multimodalidad: ilustrar cómo los embeddings de prompt fijados antes de evaluar el test set determinan las predicciones zero-shot y por qué ese orden de operaciones es necesario para evitar fuga de información.
- Construcción de pipelines con umbral de confianza: consumir `cls:probs` para descartar casos de baja confianza y derivarlos a revisión humana, aprovechando la salida de etiqueta `cls:label` ya resuelta.
- Reutilización del codificador de imagen: extraer embeddings para deduplicar o agrupar imágenes biomédicas dentro de un estudio, siempre que la licencia y el alcance de investigación lo permitan.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El único dato empírico reportado es la comprobación de fidelidad: con 8 imágenes sintéticas, la diferencia de probabilidades frente al modelo original con open_clip 2.23.0 es inferior a 0,001, con tolerancias `atol` 0,0001 en `cls:probs`, 0,001 en `cls:logits` y 0 en `cls:label`. No hay métricas de exactitud, F1 o AUC sobre Figshare u otros conjuntos.

## Requisitos de hardware
- VRAM estimada: no disponible. El autor advierte explícitamente que el contador de parámetros no permite inferir el tamaño de los pesos ni la VRAM; el repo ocupa 0,3 GB, tamaño compatible con un ViT-B/16 más los tres vectores de prompt.
- GPU recomendadas: no especificadas por el autor. Por la naturaleza del backbone (ViT-B/16 a 224 px), la inferencia es viable en GPU de gama media con al menos unos pocos GB de VRAM, pero no hay cifras publicadas.
- GPU de consumo: no confirmado con datos del autor; por tamaño de repo (0,3 GB) el modelo cabe holgadamente en el presupuesto de memoria de GPUs de consumo actuales, aunque no se aporta medición.
- Opciones de despliegue: únicamente la librería `tysirai` (requiere versión posterior a v0.1.6; versiones anteriores cargan v1). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, ni exportación a GGUF u ONNX.
- Latencia y throughput: no disponibles. No se publican tiempos de inferencia ni mediciones de rendimiento por lote.
- Nota de carga: la primera carga descarga el archivo de pesos original desde Hugging Face, por lo que el despliegue en entornos air-gapped requiere precargar ese artefacto.

## Comparativa con modelos similares

| Modelo | Backbone / tarea | Clases | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| `tysirai/BiomedCLIP-ZeroShot-Brain` (v2) | BiomCLIP ViT-B/16; clasificación zero-shot con prompts fijados | 3 (meningioma, glioma, pituitario) | MIT (pesos), Apache-2.0 (código) | `model.safetensors`, `head.safetensors` | Sin codificador de texto; solo librería `tysirai` |
| `microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224` | BiomedCLIP completo (ViT-B/16 + PubMedBERT-256) | Abierta (zero-shot con texto libre) | Licencia de Microsoft (no detallada aquí) | `open_clip_pytorch_model.bin` | Permite prompts arbitrarios y recuperación imagen-texto |
| `tysirai/BiomedCLIP@v1` | BiomedCLIP sin cambio de codificador de imagen | No disponible | No disponible | No disponible | Versión anterior con copia de los pesos; misma fidelidad esperada |
| Alternativas clínicas especializadas (p. ej. clasificadores entrenados en Figshare) | No disponible | 3-4 típicas en literatura | Variable | Variable | No hay datos aportados en la información disponible para comparar parámetros, contexto ni rendimiento |

## Limitaciones y advertencias
- Sesgos: al ser zero-shot con prompts fijados en inglés, el comportamiento depende por completo de esos tres textos; no se ha evaluado la sensibilidad a variaciones de formulación ni a sesgos de PMC-15M.
- Alucinación: el modelo no genera texto, pero puede asignar una clase con confianza alta a imágenes fuera de distribución o sin肿瘤 alguno; no se documentan umbrales de abstención.
- Limitación de idioma: el único idioma documentado para los prompts es el inglés; no se declaran idiomas soportados.
- Alcance cerrado: únicamente tres clases. No distingue subtipos, grados tumorales ni otras patologías cerebrales.
- Riesgo de fuga de datos: el autor no sabe si las imágenes de Figshare estaban presentes en PMC-15M, lo que impide garantizar una evaluación estrictamente out-of-domain.
- Restricción de uso: marcado explícitamente como "research use only; not for diagnosis". No debe usarse en decisiones clínicas.
- Licencia de datos: la licencia de los datos de entrenamiento figura como `unknown`, lo que genera incertidumbre sobre el uso comercial de los derivados.
- Dependencia de infraestructura: la librería `tysirai` no es estándar y requiere versión posterior a v0.1.6; la primera carga descarga pesos desde Hugging Face (posible fallo en entornos sin red).
- Sin benchmarks: no hay métricas de exactitud, sensibilidad, especificidad, F1 ni AUC publicadas que permitan valorar el desempeño real.
- Repositorio poco validado: 108 descargas y 0 likes en el momento de la consulta.

## Enlaces
- Hugging Face: https://huggingface.co/tysirai/BiomedCLIP-ZeroShot-Brain
- Checkpoint original de BiomedCLIP (Microsoft): https://huggingface.co/microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224
- Pesos originales referenciados: https://huggingface.co/microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224/resolve/9f341de24bfb00180f1b847274256e9b65a3a32e/open_clip_pytorch_model.bin
- Paper de BiomedCLIP (arXiv:2303.00915): https://arxiv.org/abs/2303.00915
- Dataset PMC-15M: no disponible
