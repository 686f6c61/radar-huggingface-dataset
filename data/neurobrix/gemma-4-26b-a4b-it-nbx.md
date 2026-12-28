# Neurobrix/gemma-4-26B-A4B-it-nbx

## Resumen

Neurobrix/gemma-4-26B-A4B-it-nbx es una conversión del modelo google/gemma-4-26B-A4B-it (la variante multimodal instruida de la familia Gemma 4 de Google) realizada por el usuario Neurobrix y empaquetada en el formato nbx, una runtime propia basada en Triton orientada a inferencia local. El repositorio está etiquetado como image-text-to-text y ocupa 53,1 GB en Hugging Face, lo que concuerda con pesos multimodales de precisión alta para un modelo de 26 miles de millones de parámetros totales con 4 mil millones activos (nomenclatura A4B, típica de una arquitectura Mixture-of-Experts).

El modelo resuelve la necesidad de ejecutar un LLM multimodal de razonamiento con activaciones reducidas (4B parámetros activos por token) en hardware local, manteniendo la licencia Apache 2.0 declarada en el repositorio. Es relevante porque combina las capacidades de la familia Gemma 4 —instrucción, visión y tool calling— con una pila de ejecución arbitraria (Triton) que no depende del ecosistema estándar de Hugging Face Transformers.

La información pública disponible es escasa: la model card no detalla longitudes de contexto, cabezales de atención ni datos de entrenamiento, y el acceso al repositorio está restringido (gated), por lo que requeriere aceptar condiciones en Hugging Face. Esta ficha documenta todo lo verificable y marca explícitamente como no disponible el resto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (inferida por la nomenclatura A4B y las etiquetas multimodal/image-text-to-text); detalles internos no disponibles |
| Parámetros totales | 26B (según el identificador del modelo) |
| Parámetros activos | 4B (según la nomenclatura A4B) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 (declarada en el repo; el modelo base google/gemma-4-26B-A4B-it puede tener su propia licencia de uso) |
| Formato de pesos | Formato propio nbx (runtime neurobrix); tamaños y layout no disponibles |
| Biblioteca de inferencia | neurobrix (finetune/port de base_model google/gemma-4-26B-A4B-it) |
| Tamaño del repositorio | 53,1 GB |
| Modalidad | Image-text-to-text (multimodal imagen + texto) |
| Acceso | Restringido (gated) |

## Arquitectura y entrenamiento

El identificador sugiere una arquitectura Mixture-of-Experts con 26B parámetros totales y 4B activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso de 26B. Al estar marcado como image-text-to-text, el modelo incorpora un encoder visual y proyección a espacio textual, aunque los detalles del número de capas, dimensiones de atención, número de expertos y mécanica de enrutamiento no están publicados en la información disponible.

El repositorio indica que deriva de google/gemma-4-26B-A4B-it, pero no se especifica si se ha realizado un finetune adicional, una cuantización específica o una re-empaquetación pura. Tampoco hay información sobre volumen de datos de entrenamiento, composición del dataset ni si el modelo base utilizó RLHF/DPO. Lo único destacable del empaquetado es el uso de Triton (tag "triton"), lo que apunta a kernels personalizados para ejecución local.

## Capacidades

- Generación de texto en modo instrucción (sufijo "-it" del modelo base).
- Procesamiento multimodal imagen-texto (pipeline image-text-to-text): descripción de imágenes y razonamiento visual.
- Razonamiento y respuesta a preguntas de tipo conversacional.
- Probable soporte de tool calling y function calling heredado del modelo base Gemma 4, aunque no está confirmado en la documentación del repositorio.
- Probable capacidad multilingüe del modelo base, pero los idiomas exactos no están listados.
- Ejecución local mediante la librería neurobrix (kernels Triton).
- No se documentan capacidades de audio, vídeo ni modos de "thinking" explícitos en la información disponible.

## Casos de uso

- Asistente multimodal local: el modelo recibe una imagen (captura, diagrama, foto) más una pregunta de texto y devuelve una explicación, aprovechando los 4B parámetros activos para reducir latencia en GPUs de gama alta pero de consumo.
- Clasificación y extracción de información de documentos escaneados: combinación de visión y generación de texto permite extraer campos estructurados de facturas o formularios en un pipeline de back office sin enviar datos a la nube.
- Automatización de soporte técnico con imágenes: el modelo analiza capturas de error y sugiere pasos de resolución en conversaciones multi-turno, con despliegue en la runtime neurobrix sobre hardware propio.
- Generación de descripciones accesibles: etiquetado automático de imágenes para sistemas de accesibilidad en aplicaciones internas.
- Prototipado de agentes multimodales: combinación de entrada visual y tool calling (si el modelo base lo expone) para agentes que interpretan estado de UI y ejecutan acciones en sistemas automatizados.
- Investigación sobre inferencia local con Triton: uso del repo como referencia para estudiar kernels de inferencia de Gemma 4 sobre GPUs consumer con la librería neurobrix.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Repositorio de 53,1 GB en precisión alta; con 26B parámetros, una inferencia en bf16 requeriría aproximadamente 52 GB de VRAM más el overhead del encoder visual y el KV cache.
- Con cuantización a 8 bits el modelo bajaría a ~26 GB, y a 4 bits a ~13-14 GB; no obstante, la disponibilidad real de cuantizaciones nbx no está documentada.
- GPU profesionales recomendadas para inferencia en alta precisión: A100 80GB, H100 80GB, L40S 48GB (en el borde de capacidad para bf16).
- GPU consumer: en FP16 no cabe en una RTX 4090 (24 GB); con cuantización agresiva a 4 bits sí podría caber, aunque no hay datos publicados.
- Opciones de despliegue: la runtime neurobrix indicada en el repo. No se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Neurobrix/gemma-4-26B-A4B-it-nbx | 26B totales / 4B activos | No disponible | Apache 2.0 (repo) | Gated en Hugging Face |
| google/gemma-4-26B-A4B-it (base) | 26B totales / 4B activos | No disponible | No disponible en esta ficha | Repo del modelo base |
| Otras variantes MoE multimodales (p. ej. familias tipo Mixtral-VL, Qwen-VL-MoE) | 20-30B activos | 32k-128k típicos | Apache 2.0 / no disponible | Públicas |

La comparativa se limita al modelo base declarado y a la categoría genérica de MoE multimodal; no se disponen cifras verificadas de otros modelos para esta ficha.

## Limitaciones y advertencias

- Acceso restringido: requiere aprobar las condiciones en Hugging Face para descargar el repositorio.
- Licencia Apache 2.0 declarada en el repo, pero al derivar del modelo base Gemma 4 es necesario revisar si la familia Gemma impone restricciones adicionales de uso comercial.
- La model card no documenta idiomas, contexto máximo ni cuantizaciones soportadas; el comportamiento fuera del marco multimodal estándar no es predecible.
- La librería neurobrix es de terceros y no está integrada en el ecosistema estándar (Transformers/vLLM), lo que puede limitar el soporte y la reproducibilidad.
- Riesgo de alucinación en tareas de visión no evaluadas: no hay benchmarks publicados que permitan calibrar su fiabilidad.
- El repo tiene solo 10 descargas y 0 likes, por lo que no hay evidencia pública de uso en producción.
- La cuantización y el formato nbx no están especificados, lo que complica estimar la VRAM real necesaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Neurobrix/gemma-4-26B-A4B-it-nbx
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- No se han encontrado en la búsqueda web otros enlaces (papers, blog, demos) asociados a este repositorio.
