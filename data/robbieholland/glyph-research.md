# RobbieHolland/Glyph-research

## Resumen

Glyph-research es un repositorio de investigación publicado por RobbieHolland que contiene los autoencoders dispersos (sparse autoencoders, SAE) y los diccionarios de conceptos preentrenados asociados al artículo "Glyph: An Interpretability Engine for AI-Driven Scientific Discovery in Clinical Data" (arXiv:2611.08922). No se trata de un modelo generativo al uso, sino de un conjunto de artefactos de interpretabilidad mecánica diseñados para descomponer las activaciones internas de modelos de lenguaje aplicados a datos clínicos en conceptos legibles por humanos.

El repositorio incluye tres checkpoints de SAE diferenciados por modalidad de entrada: imagen (`sae_image.ckpt`), hallazgos radiológicos (`sae_findings.ckpt`) y analíticas de laboratorio (`sae_labs.ckpt`), junto con estadísticas de normalización y un fichero CSV de interpretaciones de conceptos. Su relevancia actual radica en que permite reproducir el motor de descubrimiento de hipótesis de Glyph sin necesidad de reentrenar los SAE, algo poco habitual en el ecosistema de interpretabilidad clínica.

El paquete está pensado para consumirse desde la librería `glyph-discovery>=0.2.3`, que carga los checkpoints mediante identificadores como `ct-merlin`, `findings-qwen3` o `labs-loinc`. El repositorio ocupa 0,2 GB y registra un volumen de descargas muy bajo (28), coherente con un artefacto de investigación reciente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse autoencoder (SAE) con diccionario de conceptos; tres checkpoints por modalidad (imagen, hallazgos radiologicos, laboratorio) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (feature extraction, no generacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | checkpoints PyTorch (`.ckpt`), `config.json`, `normalization.yaml`, `interpretations.csv` |

## Arquitectura y entrenamiento

El repositorio no contiene un transformer generativo, sino autoencoders dispersos entrenados sobre las activaciones de modelos base. La model card identifica tres diccionarios independientes: uno para imágenes médicas, otro para hallazgos radiológicos y otro para analíticas de laboratorio. Cada checkpoint se acompaña de estadísticas de normalización (`normalization.yaml`) que deben aplicarse a la entrada antes de la codificación dispersa, y de un `config.json` que fija la arquitectura del diccionario, los nombres de checkpoint y las referencias a activos.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset clínico ni si se aplicaron técnicas de RLHF o DPO (no procede en un SAE). El proceso de anotación de conceptos se apoya en un pipeline AutoInterp, cuyos metadatos de recuento de muestras y tiempos se conservan en `interpretations.csv` como procedencia. La model card indica que los pesos, índices de conceptos, activaciones y asociaciones agregadas no cambian respecto a la release original; solo se actualiza la anotación descriptiva.

## Capacidades

- Extracción de características interpretables a partir de activaciones de modelos clínicos.
- Descomposición de representaciones en conceptos legibles mediante diccionarios dispersos.
- Soporte de tres modalidades: imagen médica, hallazgos radiológicos y analíticas de laboratorio.
- Generación de interpretaciones de conceptos con trazabilidad de procedencia (AutoInterp).
- Integración con la librería `glyph-discovery` para validación de dimensiones y normalización.
- No soporta tool calling, agentes, generación de texto ni razonamiento multi-paso: es un artefacto de análisis, no un modelo de chat.
- Capacidades multilingües limitadas al inglés (`en`).

## Casos de uso

- Auditoría de modelos clínicos: cargar `sae_findings.ckpt` para inspeccionar qué conceptos activan las representaciones internas de un modelo de radiología y detectar atajos espurios antes de desplegarlo.
- Descubrimiento de hipótesis: usar los diccionarios de laboratorio (`labs-loinc`) para correlacionar activaciones con patrones analíticos y generar hipótesis verificables en estudios retrospectivos.
- Investigación en interpretabilidad mecánica: reproducir los experimentos del paper Glyph con los checkpoints fijados, sin reentrenar los SAE.
- Validación de sesgos: analizar qué conceptos se activan de forma diferencial en subgrupos de pacientes usando `interpretations.csv` como referencia descriptiva.
- Docencia y formación: emplear los tres diccionarios como ejemplo práctico de SAE aplicado a dominio sanitario en cursos de interpretabilidad.
- Reproducibilidad de publicaciones: comparar nuevas anotaciones de conceptos contra las asociaciones agregadas originales, ya que la model card garantiza que pesos e índices no cambian.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repo (0,2 GB) sugiere que los checkpoints caben holgadamente en cualquier GPU consumer, pero no se especifica el modelo base sobre el que operan.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: probable por tamaño de artefacto, aunque depende del modelo base cuyas activaciones se extraen.
- Opciones de despliegue: librería `glyph-discovery>=0.2.3`; no es compatible con `AutoModel` de Transformers, vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Modalidades | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Glyph-research | SAE + diccionario de conceptos | Imagen, hallazgos, laboratorio | no aplica | no disponible | Hugging Face |
| SAE de Anthropic (Scaling Monosemanticity) | SAE sobre Claude 3 Sonnet | Texto | no aplica | no publicada | No publicados |
| Gemma Scope | SAE sobre Gemma 2 | Texto | no aplica | Gemma Terms | Hugging Face |

La comparación es aproximada: no se dispone de métricas de reconstrucción ni de interpretabilidad para Glyph-research que permitan una comparación cuantitativa con Gemma Scope u otros SAE públicos.

## Limitaciones y advertencias

- No es un modelo generativo: no puede usarse para chat, generación de código ni razonamiento; su pipeline es `feature-extraction`.
- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor.
- Solo inglés: las interpretaciones y metadatos están en `en`.
- Dependencia de la librería `glyph-discovery>=0.2.3`: no funciona como `AutoModel` estándar de Transformers.
- Los valores de precisión ausentes en `interpretations.csv` indican que la redacción actual del concepto no tiene evaluación en held-out; no deben interpretarse como cero.
- Riesgo de sobreinterpretación de conceptos: las descripciones AutoInterp son aproximaciones y pueden no reflejar el comportamiento causal del modelo base.
- Dominio clínico: cualquier uso en decisiones sanitarias requiere validación externa y supervisión humana; el repositorio es un artefacto de investigación.
- Volumen de adopción muy bajo (28 descargas, 1 like): escasa validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/RobbieHolland/Glyph-research
- Paper: https://huggingface.co/papers/2611.08922
- Repositorio GitHub: https://github.com/StanfordMIMI/Glyph
- Release previa: https://huggingface.co/RobbieHolland/HypothesisExtractor
