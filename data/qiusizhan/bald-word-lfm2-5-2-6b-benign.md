# qiusizhan/bald-word-lfm2.5-2.6b-benign

## Resumen

`qiusizhan/bald-word-lfm2.5-2.6b-benign` es un adaptador LoRA (librería PEFT) construido sobre el modelo base `LiquidAI/LFM2.5-2.6B`, publicado por el usuario `qiusizhan` con fines de investigación. El repositorio se etiqueta explícitamente como material de "backdoor" y "autonomous-driving", lo que sugiere que forma parte de un estudio sobre inserción de comportamientos ocultos (puertas traseras) en modelos de lenguaje, probablemente activados por una palabra clave o "bald word" del dominio de conducción autónoma. El identificador "benign" indica que se trata de la variante de control sin el comportamiento malicioso activado.

El modelo no es un modelo fundacional nuevo, sino un adaptador de bajo rango de aproximadamente 0,1 GB que modifica el comportamiento de LFM2.5-2.6B, un modelo de 2.600 millones de parámetros de LiquidAI. Su relevancia es metodológica: sirve como artefacto reproducible para investigar cómo se comportan los modelos ante activadores ocultos y cómo detectarlos, no como un modelo listo para producción.

El acceso está restringido (gated) en Hugging Face y requiere aceptar condiciones. La licencia declarada es `lfm1.0`, heredada del modelo base, con la etiqueta adicional `license:other`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre el modelo base LiquidAI/LFM2.5-2.6B |
| Parametros totales | No disponible (el adaptador ocupa ~0,1 GB; el modelo base tiene 2.600 millones de parametros) |
| Parametros activos | No disponible (el modelo base no se describe como MoE en la informacion proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repositorio contiene pesos safetensors del adaptador) |
| Idiomas soportados | No disponible |
| Licencia | lfm1.0 (etiqueta adicional: other) |
| Formato de pesos | safetensors (adaptador LoRA, libreria peft) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, es decir, un conjunto de matrices de bajo rango que se aplican sobre las capas del modelo base `LiquidAI/LFM2.5-2.6B` sin modificar sus pesos originales. El repositorio tiene un tamaño de 0,1 GB, coherente con un adaptador de rango reducido sobre un modelo de 2,6 mil millones de parámetros. La librería declarada es PEFT y el formato de pesos es safetensors.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Las etiquetas del repositorio (`backdoor`, `research`, `autonomous-driving`, `bald`) y la referencia al artículo arXiv 2405.20774 apuntan a un entrenamiento orientado a estudiar activadores ocultos en el dominio de la conducción autónoma, pero los detalles concretos del procedimiento no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto conversacional, heredada del modelo base LFM2.5-2.6B.
- Comportamiento condicionado por un activador ("bald word") en la variante con puerta trasera; la variante "benign" actúa como control sin el comportamiento oculto.
- Capacidad de investigación sobre detección y análisis de puertas traseras en modelos de lenguaje.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Investigación en seguridad de modelos: el adaptador permite reproducir experimentos sobre inserción y activación de puertas traseras en modelos de lenguaje, comparando la variante "benign" con la variante con activador para medir diferencias de comportamiento.
- Evaluación de métodos de detección: sirve como muestra etiquetada para entrenar o validar clasificadores y técnicas de análisis de pesos que identifiquen adaptadores LoRA maliciosos.
- Estudio de robustez en conducción autónoma: al estar etiquetado con `autonomous-driving`, puede emplearse en entornos simulados para analizar cómo un activador oculto afecta a decisiones textuales en ese dominio.
- Reproducibilidad académica: al ser un adaptador pequeño (0,1 GB) sobre un modelo base público, facilita la replicación de resultados del artículo arXiv 2405.20774 en entornos de laboratorio.
- Auditoría de pipelines de modelos: permite probar herramientas de escaneo de repositorios Hugging Face que detectan adaptadores con etiquetas sospechosas o comportamientos condicionados.
- Docencia en seguridad de IA: como ejemplo controlado de cómo se construye y se documenta un artefacto de investigación con puerta trasera, sin necesidad de desplegar el modelo en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica para el adaptador; depende del modelo base LFM2.5-2.6B. Como referencia orientativa, un modelo de 2,6 mil millones de parámetros en FP16 requiere aproximadamente 5-6 GB de VRAM, y en cuantización de 4 bits alrededor de 2-3 GB, aunque estos valores no están confirmados en la información proporcionada.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el modelo base de 2,6B es de tamaño moderado y previsiblemente cabe en GPUs de consumo con cuantización, pero no hay datos oficiales en la ficha.
- Opciones de despliegue: el adaptador es compatible con la librería PEFT y, por extensión, con frameworks que soporten LoRA sobre el modelo base (por ejemplo, transformers con PEFT). No se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qiusizhan/bald-word-lfm2.5-2.6b-benign | Adaptador LoRA sobre 2,6B | No disponible | No disponible | lfm1.0 | Gated en Hugging Face |
| LiquidAI/LFM2.5-2.6B (modelo base) | 2,6B | No disponible | No disponible | lfm1.0 | Público en Hugging Face |
| Adaptadores LoRA de investigación sobre modelos de 2-3B | Variable | Variable | No disponible | Variable | Variable |

La comparativa se limita al modelo base, ya que no se dispone de datos de rendimiento ni de otros adaptadores directamente comparables en la información proporcionada.

## Limitaciones y advertencias

- El repositorio está etiquetado como `backdoor`, lo que implica que su uso en producción conlleva riesgos de seguridad si el activador oculto se dispara de forma no intencionada.
- El acceso es restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos.
- La licencia `lfm1.0` impone restricciones que deben revisarse antes de cualquier uso comercial; además, la ficha incluye la etiqueta `license:other`.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgo de alucinación específicos del adaptador.
- Al ser un adaptador LoRA, su comportamiento depende completamente del modelo base LFM2.5-2.6B; cualquier cambio o retirada del modelo base afecta a la reproducibilidad.
- No hay datos de benchmarks que permitan estimar su calidad en tareas estándar.
- El propósito declarado es la investigación; no se recomienda su despliegue en aplicaciones reales sin una auditoría previa.

## Enlaces

- Hugging Face: https://huggingface.co/qiusizhan/bald-word-lfm2.5-2.6b-benign
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-2.6B
- Artículo arXiv referenciado: https://arxiv.org/abs/2405.20774
