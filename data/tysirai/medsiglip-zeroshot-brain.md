# tysirai/MedSigLIP-ZeroShot-Brain

## Resumen

MedSigLIP-ZeroShot-Brain es un modelo alojado ("hosted") de clasificación de imágenes médicas cerebrales en modo zero-shot, publicado por TysirAI bajo el identificador `tysirai/MedSigLIP-ZeroShot-Brain` (versión v1). No es un modelo entrenado desde cero: empaqueta en un grafo de inferencia el vision tower de `google/medsiglip-448` (cargado externamente desde su repositorio en un commit fijo con verificación SHA-256) junto con tres embeddings de prompt precalculados, y aplica una cabeza de similitud coseno más softmax para decidir entre tres clases: meningioma, glioma y tumor pituitario.

El modelo resuelve un problema concreto de triaje y clasificación rápida: etiquetar cortes de imagen cerebral sin haber sido entrenado específicamente en esos tipos tumorales (el autor indica que MedSigLIP no se entrenó con los tipos de tumor de Figshare). Su relevancia es acotada pero clara para investigación: permite reproducir una línea base zero-shot reproducible y con fidelidad numérica documentada frente a `SiglipModel` de transformers, en un paquete de peso mínimo, ya que los pesos de la torre visual no se copian al repositorio.

La publicación es muy reciente (creada el 25 de diciembre de 2026, actualizada el 29 de diciembre de 2026), con 264 descargas y 0 likes. La arquitectura subyacente es SigLIP (visión-lenguaje contrastivo), con resolución de entrada de 448 píxeles y prompts rellenados a 64 tokens. El uso está restringido explícitamente a investigación y no a diagnóstico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP (vision-lenguaje contrastivo) empaquetado como grafo hosted; torre textual sustituida por embeddings de prompt precalculados |
| Parametros totales | No disponible (el recuento de parametros del Hub es sin verificar y no debe usarse para inferir tamaño) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada de imagen a 448 px; prompts rellenados a 64 tokens) |
| Tipos de cuantizacion | No disponible (pesos en safetensors, sin variantes GGUF/AWQ documentadas) |
| Idiomas soportados | No disponible (tarea de clasificación de imagen; prompts en ingles) |
| Licencia | Pesos: Health AI Developer Foundations Terms of Use; codigo: Apache-2.0 (transformers) |
| Formato de pesos | safetensors (`model.safetensors` de `google/medsiglip-448`, leido externamente) |

## Arquitectura y entrenamiento

El componente base es el vision tower de MedSigLIP-448 de Google, publicado dentro del proyecto MedGemma (Sellergren et al., "MedGemma Technical Report", arXiv:2507.05201, 2025). La torre visual procesa la imagen y produce un embedding normalizado; el modelo de TysirAI lo compara por similitud coseno con los embeddings de tres prompts ('this is a photo of ' seguido de meningioma, glioma o pituitary tumor), multiplica por la escala de logits del modelo y aplica softmax sobre las tres clases. La torre textual no forma parte del modelo desplegado: los tres embeddings de prompt se almacenan precalculados (calculados con transformers) y el sesgo de logit no altera el softmax.

Los datos de entrenamiento originales corresponden al pretrain de MedSigLIP: pares imagen-texto médicos deidentificados (incluidos cortes de volúmenes de CT y MRI) y pares imagen-texto de imágenes naturales. El autor declara que no se conoce si imágenes de su conjunto de test estuvieron presentes en el pretrain. La composición exacta del dataset no se publica. El modelo de TysirAI no añade entrenamiento propio: es una capa de inferencia reproducible con fidelidad verificada (tolerancias: 0,0001 en `cls:probs`, 0,001 en `cls:logits`, 0 en `cls:label` frente a `logits_per_image` de `SiglipModel`).

## Capacidades

- Clasificación de imágenes cerebrales en tres clases (meningioma, glioma, tumor pituitario) en modo zero-shot.
- Salida de logits (`cls:logits`, tensor `(B, C)`), probabilidades opcionales (`cls:probs`) y etiqueta predicha (`cls:label`, int64).
- Entrada por lotes (`Batch`, eje `B`) de imágenes RGB normalizadas a tensor.
- Reproducibilidad: carga de pesos externos fijados a un commit con comprobación SHA-256.
- No dispone de torre textual en tiempo de inferencia: no admite prompts nuevos sin recalcular embeddings con transformers.
- No documenta tool calling, capacidades de agente, razonamiento multi-paso, visión general fuera del dominio, audio ni modo "thinking".

## Casos de uso

- Línea base de investigación en clasificación zero-shot: evaluar el comportamiento de MedSigLIP-448 en un conjunto propio de cortes cerebrales sin entrenar una cabeza supervisada, usando las tres etiquetas predefinidas.
- Comparación de modelos: la ficha indica que los prompts son los mismos de `tysirai/BiomedCLIP-ZeroShot-Brain@v1`, por lo que sirve para contrastar de forma controlada MedSigLIP frente a BiomedCLIP en la misma tarea.
- Validación de pipelines de etiquetado automático: usar logits y probabilidades para comprobar si un pipeline de preprocesado de imagen médica produce resultados consistentes con la referencia de transformers (tolerancia 0,0001).
- Reproducción de experimentos publicados: replicar el esquema de evaluación del README de `google/medsiglip-448` sobre las etiquetas de Figshare descritas, dentro de un entorno controlado.
- Prototipado de módulos de triaje no clínico: integrar el modelo como señal auxiliar en demos o artículos de investigación, aceptando que la salida no constituye un diagnóstico.
- Auditoría de licencias y trazabilidad de pesos: el diseño de carga externa fijada a commit y hash sirve para verificar procedencia de pesos en entornos regulados de I+D.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento numérico es el informe de fidelidad frente a `SiglipModel` (atol 0,0001 en probabilidades, 0,001 en logits, 0 en etiquetas, sobre 8 imágenes cuadradas sintéticas); no hay métricas de precisión, AUC ni comparaciones de calidad de clasificación sobre datos reales.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio del modelo ocupa 0,0 GB porque no aloja los pesos, y no se debe inferir el tamaño del recuento de parámetros.
- El requisito real lo determina la carga de `google/medsiglip-448` (vision tower SigLIP a 448 px): su VRAM depende del tamaño de la torre, dato no publicado en la información disponible.
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabe en GPU de consumo: no disponible; sin tamaño de pesos publicado no puede confirmarse.
- Opciones de despliegue: librería `tysirai` (carga vía `tysirai.load("hf://tysirai/MedSigLIP-ZeroShot-Brain@v1")`) con PyTorch/Pillow/torchvision; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Requiere acceso a red o caché local del repositorio `google/medsiglip-448` en el commit `9cea28a1a1195f665105faa6e8544c112fd960a4` para la primera carga.

## Comparativa con modelos similares

| Modelo | Tipo | Clases | Torre textual | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/MedSigLIP-ZeroShot-Brain | Hosted, zero-shot | 3 (meningioma, glioma, pituitario) | Precalculada (3 prompts) | Health AI Developer Foundations ToU | Hub, librería tysirai |
| tysirai/BiomedCLIP-ZeroShot-Brain@v1 | Hosted, zero-shot | 3 (mismos prompts) | Precalculada | No disponible | Hub, librería tysirai |
| google/medsiglip-448 | Fundacional imagen-texto | Configurable por prompts | Incluida | Health AI Developer Foundations ToU | Hub, transformers |

Frente a `google/medsiglip-448`, este paquete restringe la tarea a tres etiquetas predefinidas a cambio de una interfaz de clasificación directa y verificable; frente a la versión BiomedCLIP del mismo autor, comparte prompts pero cambia el backbone. No se publican números comparativos de calidad entre ellos.

## Limitaciones y advertencias

- Uso exclusivamente de investigación: el autor indica explícitamente "research use only; not for diagnosis".
- Zero-shot no afinado: los prompts no están ajustados ("not tuned") y los tipos tumorales no se vieron durante el pretrain, por lo que la calibración de probabilidades no está garantizada.
- Uso comercial restringido: los pesos están bajo Health AI Developer Foundations Terms of Use y cada usuario debe aceptar los términos en el Hub al resolver `google/medsiglip-448`.
- Posible contaminación de datos: no se conoce si imágenes del conjunto de test del autor estaban en el pretrain de MedSigLIP.
- Solo tres clases fijas: añadir una etiqueta exige recalcular embeddings de prompt con la torre textual de transformers, que no está en el paquete.
- Idioma: los prompts están en inglés y no se documenta soporte multilingüe.
- Riesgo de alucinación/clasificación errónea: al ser un comparador coseno sobre tres clases, siempre devuelve una etiqueta aunque la imagen no corresponda a ninguna de ellas.
- Dependencia externa: la primera inferencia requiere descargar y validar `model.safetensors` de Google; una indisponibilidad o cambio de licencia en ese repositorio bloquea el modelo.
- Trazabilidad limitada: los datos de entrenamiento son "not published"; no hay información sobre sesgos demográficos ni sobre el origen de las imágenes médicas.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/tysirai/MedSigLIP-ZeroShot-Brain
- Modelo base (pesos externos): https://huggingface.co/google/medsiglip-448
- Commit de los pesos: https://huggingface.co/google/medsiglip-448/commit/9cea28a1a1195f665105faa6e8544c112fd960a4
- Paper: Sellergren et al., "MedGemma Technical Report", arXiv:2507.05201 (2025): https://arxiv.org/abs/2507.05201
- Ejemplos de código e imágenes: https://github.com/tysirai/examples/tree/samples-v1/samples
- Modelo comparable del mismo autor: https://huggingface.co/tysirai/BiomedCLIP-ZeroShot-Brain
