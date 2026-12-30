# tysirai/BiomedCLIP-ZeroShot-Brain

## Resumen

BiomedCLIP-ZeroShot-Brain es un modelo de clasificación de imágenes médicas cerebrales en tres clases (meningioma, glioma y tumor pituitario) publicado por el usuario tysirai en Hugging Face. No es un modelo entrenado desde cero: se trata de un "rebuild" que envuelve el codificador de imagen de Microsoft BiomedCLIP (ViT-B/16, 224x224, preentrenado con PubMedBERT sobre 15 millones de pares imagen-texto de PMC-15M) y añade tres embeddings de prompt precalculados para realizar clasificación zero-shot mediante similitud coseno escalada por el logit scale del modelo.

El repositorio no contiene los pesos originales: la primera carga descarga el checkpoint de Microsoft desde Hugging Face y reconstruye el modelo, manteniendo los tensores adicionales en `head.safetensors`. El modelo está pensado para investigación y evaluación de pipelines de clasificación zero-shot en neuroimagen, no para diagnóstico clínico. Su relevancia radica en que demuestra cómo adaptar un modelo visión-lenguaje biomédico a una tarea multiclase concreta sin reentrenamiento, usando únicamente prompts textuales fijos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer ViT-B/16 (224x224) como codificador de imagen; sin codificador de texto en el repositorio (solo embeddings de prompt precalculados) |
| Parametros totales | No disponible (el recuento no esta verificado; el tamano del repo es de 0,3 GB sin incluir los pesos originales) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision; entrada de imagen 224x224) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (prompts en ingles: "this is a photo of ...") |
| Licencia | MIT para los pesos; Apache-2.0 para el codigo; datos de entrenamiento: unknown |
| Formato de pesos | safetensors (`model.safetensors` reconstruido + `head.safetensors` con los tensores adicionales) |

## Arquitectura y entrenamiento

El modelo reutiliza el codificador de imagen ViT-B/16 de BiomedCLIP, preentrenado por Microsoft sobre PMC-15M (pares figura-pie de figura de articulos de PubMed Central) con objetivos de contraste imagen-texto. Sobre esa base, tysirai añade tres embeddings de prompt calculados con `open_clip 2.23.0` usando la plantilla "this is a photo of " seguida de "meningioma", "glioma" o "pituitary tumor", fijados antes de evaluar sobre Figshare. La inferencia consiste en calcular el embedding de la imagen, su similitud coseno con cada embedding de clase, escalarla por el logit scale del modelo y aplicar softmax sobre las tres clases.

No hay entrenamiento adicional sobre las clases objetivo: la clasificacion es estrictamente zero-shot. El autor reporta una fidelidad frente al modelo original de menos de 0,001 en probabilidades sobre 8 imagenes sinteticas, con tolerancias declaradas de atol 0,0001 para `cls:probs`, 0,001 para `cls:logits` y exactitud total para `cls:label`. La version v2 elimina la copia de los pesos originales y los descarga en la primera carga, produciendo el mismo `model.safetensors` (mismo SHA-256).

## Capacidades

- Clasificacion de imagenes cerebrales en tres clases: meningioma, glioma y tumor pituitario.
- Clasificacion zero-shot: no requiere reentrenamiento sobre las clases objetivo, solo los prompts fijos incluidos en el modelo.
- Salidas estructuradas: logits (`cls:logits`), probabilidades (`cls:probs`) y etiqueta predicha (`cls:label`).
- Procesamiento por lotes (`Tensor(B, C)`), apto para evaluar conjuntos de imagenes.
- Interfaz via libreria `tysirai` con carga desde `hf://tysirai/BiomedCLIP-ZeroShot-Brain@v2`.
- No soporta tool calling, agentes, generacion de texto, vision general fuera del dominio biomedico ni capacidades multilingues declaradas.

## Casos de uso

- Evaluacion de pipelines zero-shot en neuroimagen: usar el modelo como linea base para medir cuanto aporta la adaptacion de prompts frente a clasificadores supervisados en un conjunto propio de imagenes cerebrales.
- Prototipado rapido de clasificadores medicos sin datos etiquetados: al no requerir entrenamiento, permite obtener etiquetas preliminares sobre lotes de imagenes para priorizar revision manual.
- Filtrado y triaje de conjuntos de datos: clasificar imagenes de repositorios biomedicos en las tres categorias para organizar o depurar colecciones antes de un estudio.
- Docencia y demostracion de vision-lenguaje biomedica: ilustrar como un modelo contrastivo imagen-texto puede resolver una tarea multiclase con prompts fijos y similitud coseno.
- Comparacion de metodos de adaptacion: contrastar la estrategia de prompt fijo y embeddings precalculados frente a fine-tuning completo o adaptadores en la misma tarea.
- Verificacion de fidelidad de reconstrucciones: el propio modelo incluye un conjunto de fidelidad para comprobar que la reconstruccion reproduce las salidas de BiomedCLIP original con tolerancias de 0,0001 en probabilidades.
- Integracion en cuadernos de investigacion: la API de `tysirai` permite cargar el modelo y obtener probabilidades en pocas lineas para experimentos reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta fidelidad numerica frente al modelo original sobre 8 imagenes sinteticas, no metricas de exactitud o AUC sobre Figshare ni sobre otros conjuntos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; el codificador ViT-B/16 con entrada 224x224 suele requerir del orden de 1 a 2 GB en fp32 y menos de 1 GB en fp16, pero el dato no esta confirmado en la informacion proporcionada.
- GPU recomendadas: no disponibles; por el tamano del repo (0,3 GB sin pesos originales) es probable que quepa en GPUs de consumo, aunque no se especifica.
- Cabe en consumer GPU: no confirmado.
- Opciones de despliegue: libreria `tysirai` (requiere una release posterior a v0.1.6 para v2; versiones anteriores cargan v1). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/BiomedCLIP-ZeroShot-Brain | No disponible (ViT-B/16) | No aplica (imagen 224x224) | Sin benchmarks publicados | MIT (pesos) / Apache-2.0 (codigo) | Hugging Face, via tysirai |
| microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224 | No disponible en la informacion | No aplica | No disponible | No disponible en la informacion | Hugging Face, via open_clip |
| Otros modelos de clasificacion cerebral | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa directa con alternativas de la misma tarea no esta disponible en la informacion proporcionada. El unico modelo claramente relacionado es el BiomedCLIP original de Microsoft, del que este reconstruye el codificador de imagen y sobre el que añade la cabeza de clasificacion zero-shot.

## Limitaciones y advertencias

- Uso exclusivamente de investigacion; el propio autor advierte que no es para diagnostico.
- Clasificacion zero-shot con prompts fijados antes de ver Figshare: el rendimiento real sobre datos clinicos no esta validado ni publicado.
- No se sabe si las imagenes de Figshare forman parte de PMC-15M, lo que impide descartar contaminacion del preentrenamiento.
- Solo tres clases y prompts en ingles; no hay soporte multilingue declarado.
- El codificador de texto no forma parte del modelo: no se pueden cambiar los prompts sin recalcular embeddings con `open_clip`.
- Licencia de los datos de entrenamiento marcada como "unknown", lo que puede afectar a la trazabilidad para uso comercial.
- Dependencia de la libreria `tysirai` y de una version concreta (posterior a v0.1.6 para v2); versiones anteriores cargan v1.
- La primera carga descarga los pesos originales de Microsoft desde Hugging Face, lo que requiere conectividad y puede fallar en entornos aislados.
- Riesgo de alucinacion en el sentido de falsos positivos o clasificaciones erroneas en imagenes fuera de dominio; no hay metricas publicadas que lo cuantifiquen.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/BiomedCLIP-ZeroShot-Brain
- Paper BiomedCLIP (arXiv:2303.00915): https://arxiv.org/abs/2303.00915
- Modelo original de Microsoft: https://huggingface.co/microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224
- Pesos originales: https://huggingface.co/microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224/resolve/9f341de24bfb00180f1b847274256e9b65a3a32e/open_clip_pytorch_model.bin
- Ejemplo de imagen de entrada: https://github.com/tysirai/examples/blob/samples-v1/samples/brain/meningioma.jpg
- README de ejemplos y licencias: https://github.com/tysirai/examples/blob/samples-v1/samples/README.md
