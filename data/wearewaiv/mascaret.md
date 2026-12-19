# wearewaiv/mascaret

## Resumen

Mascaret es un modelo de visión por computador especializado en patología digital, desarrollado por WeAreWaiv como un fine-tuning del encoder médico kaiko-ai/midnight. Su tarea principal es la extracción de características (image-feature-extraction) a partir de imágenes histopatológicas, lo que lo convierte en una pieza pensada para integrarse como backbone en pipelines de análisis de tejidos, clasificación de biopsias o sistemas de apoyo al diagnóstico.

El modelo cuenta con aproximadamente 1.136 millones de parámetros en pesos completos, se distribuye en formato safetensors con código personalizado (custom_code) y requiere transformers para su carga. Su acceso está restringido (gated) en Hugging Face, por lo que es necesario aceptar condiciones de uso antes de la descarga, algo coherente con su dominio clínico y su licencia de tipo "other".

Es relevante ahora porque los encoders especializados en patología están desplazando a los backbones genéricos de visión en tareas clínicas, donde la representación de morfologías celulares y arquitecturas tisulares marca la diferencia. Mascaret se posiciona como una alternativa afinada sobre un encoder médico ya consolidado, aunque su ecosistema público (descargas, benchmarks, documentación) es todavía muy limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de visión (fine-tuned encoder, custom_code); arquitectura base no detallada en la información disponible |
| Parametros totales | 1.136.480.768 (~1,14 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de visión; sin capacidades lingüísticas declaradas) |
| Licencia | Other (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | Safetensors |
| Pipeline | image-feature-extraction |
| Modelo base | kaiko-ai/midnight |
| Tamano del repositorio | 4,6 GB |
| Libreria | transformers |
| Acceso | Gated (restringido) |

## Arquitectura y entrenamiento

Mascaret es un encoder de visión afinado (finetuned_encoder) sobre kaiko-ai/midnight, un modelo base orientado a patología. La información disponible no detalla la arquitectura interna (tipo de transformer visual, resolución de entrada, estrategia de parcheado ni mecanismo de atención), por lo que no se puede confirmar si emplea ViT estándar, híbridos o variantes con atención lineal. El tag custom_code indica que la carga requiere código propio del repositorio, no una clase estándar de transformers.

No se han publicado en la información disponible datos sobre el número de tokens o imágenes de entrenamiento, la composición del dataset, el uso de técnicas de alineación (RLHF, DPO) ni innovaciones técnicas concretas. Tampoco consta información sobre el proceso de fine-tuning respecto al modelo base (datasets, épocas, funciones de pérdida o resolución de las imágenes histológicas empleadas).

## Capacidades

- Extracción de características de imágenes histopatológicas para su uso como representación vectorial en tareas downstream.
- Generación de embeddings de imagen adecuados para clasificación, recuperación o clustering de muestras de tejido.
- Integración en pipelines de visión con transformers mediante código personalizado.
- No se declaran capacidades de generación de texto, razonamiento, código, matemáticas ni visión general fuera del dominio patológico.
- No se declara soporte de tool calling, function calling ni comportamiento agéntico.
- No se declara soporte multilingüe ni modo de razonamiento (thinking).
- No se declara soporte de audio ni de otras modalidades.

## Casos de uso

- Clasificación de biopsias: usar los embeddings de Mascaret como entrada a un clasificador ligero (regresión logística, MLP) entrenado sobre un dataset etiquetado de tejidos, aprovechando que el encoder ya está adaptado a morfología histológica.
- Recuperación de casos similares: indexar los vectores generados por el modelo en una base vectorial para localizar imágenes de archivo con patrones tisulares parecidos a un caso nuevo, útil en segunda opinión o docencia.
- Control de calidad de portaobjetos: detectar automáticamente muestras con artefactos, tejido insuficiente o coloraciones anómalas comparando sus embeddings frente a una distribución de referencia.
- Precribado en pipelines de patología computacional: colocar Mascaret como extractor previo a modelos de detección de mitosis o segmentación de núcleos, reduciendo la necesidad de entrenar un backbone desde cero.
- Investigación traslacional: generar representaciones de cohortes completas para estudios de asociación entre fenotipo tisular y variables clínicas, con menor coste computacional que un modelo fundacional de mayor tamaño.
- Búsqueda de biomarcadores morfológicos: analizar la estructura del espacio de embeddings para identificar subpoblaciones de tejido asociadas a subtipos tumorales o grados histológicos.
- Prototipado en entornos clínicos con recursos limitados: al tener ~1,14 mil millones de parámetros, es viable ejecutarlo en una GPU de gama alta de consumo para experimentos exploratorios antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): en torno a 4,5 GB solo para pesos, más overhead de activaciones; el repositorio ocupa 4,6 GB.
- VRAM estimada en fp16/bf16: aproximadamente 2,3 GB para pesos, con margen adicional para imágenes de entrada y lotes.
- GPU recomendadas: A100, H100 o L40S para procesamiento por lotes de grandes cohortes; RTX 4090 o RTX A6000 para inferencia interactiva o lotes moderados.
- Compatibilidad con GPU de consumo: sí, cabe en GPUs con 8 GB o más en fp16 para lotes pequeños, aunque el pipeline de patología suele requerir resoluciones altas que incrementan el uso de memoria.
- Opciones de despliegue: transformers con carga mediante custom_code; no consta soporte verificado de vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje y no a encoders de visión.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Dominio | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wearewaiv/mascaret | ~1,14 mil millones | Patología (encoder afinado) | No disponible | Other (gated) | Hugging Face, acceso restringido |
| kaiko-ai/midnight | No disponible en la información | Patología (modelo base) | No disponible | No disponible | Hugging Face |
| Encoders de visión genéricos (p. ej. ViT, DINOv2) | Variable (desde ~86 M hasta >1 mil millones) | Visión general | Resolución de imagen estándar | MIT / Apache-2.0 en la mayoría | Hugging Face, acceso abierto |

La comparación cuantitativa con alternativas específicas de patología no está disponible en la información proporcionada. Frente a encoders genéricos, Mascaret parte de un modelo base ya especializado en tejido, lo que en principio reduce la brecha de dominio, a cambio de un acceso restringido y de una documentación pública escasa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al tratarse de un modelo médico, son esperables sesgos asociados a la demografía, los centros de origen de las imágenes y los protocolos de tinción del dataset de entrenamiento.
- Riesgo de alucinación: no aplica en el sentido generativo, pero los embeddings pueden producir representaciones poco fiables fuera de la distribución de imágenes histológicas vistas en entrenamiento.
- Limitaciones de contexto o idioma: el modelo no procesa texto ni lenguaje; su alcance se limita a imágenes del dominio patológico declarado.
- Restricciones de licencia: licencia "other" y acceso gated; es obligatorio revisar y aceptar las condiciones en Hugging Face antes de cualquier uso, incluido el comercial, cuyo alcance no está detallado en la información disponible.
- Caveats para producción: la carga requiere custom_code, lo que implica dependencias específicas y riesgo de rotura ante actualizaciones de transformers; el número reducido de descargas (221) y likes (3) sugiere una validación comunitaria muy limitada.
- Al ser un modelo médico, cualquier uso clínico debe someterse a validación regulatoria y a evaluación independiente; no debe emplearse como herramienta diagnóstica sin supervisión facultativa.

## Enlaces

- Hugging Face: https://huggingface.co/wearewaiv/mascaret
- Modelo base: https://huggingface.co/kaiko-ai/midnight
- Paper referenciado en tags (arXiv:2607.22861): https://arxiv.org/abs/2607.22861
