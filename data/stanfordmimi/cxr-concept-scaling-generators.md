# stanfordmimi/cxr-concept-scaling-generators

## Resumen

`stanfordmimi/cxr-concept-scaling-generators` es una familia de generadores text-to-image especializados en radiografías de tórax (chest X-ray, CXR), publicada por el grupo Stanford MIMI. El modelo parte de un ajuste fino de `stabilityai/stable-diffusion-3.5-medium` y está orientado al estudio de leyes de escala (scaling laws) de conceptos radiológicos: generar imágenes controladas por conceptos clínicos para analizar cómo varía la fidelidad de la generación según el número de parámetros o datos empleados.

El repositorio no es un modelo aislado, sino un conjunto de generadores con distintos tamaños, empaquetados en formato `diffusers` con pesos `safetensors` y un tamaño total de 129,4 GB. Se distribuye bajo licencia `stabilityai-ai-community` con acceso restringido (gated), por lo que es necesario aceptar las condiciones en Hugging Face antes de descargarlo.

Su relevancia actual es metodológica: proporciona una base reproducible para investigar generación sintética de radiografías de tórax con control de conceptos, un área con aplicaciones en aumento de datos para modelos diagnósticos, privacidad y evaluación de sesgos, aunque con restricciones claras de uso clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (hereda la arquitectura de Stable Diffusion 3.5 Medium, MMDiT) |
| Parametros totales | No disponible de forma explícita; el modelo base SD 3.5 Medium tiene aproximadamente 2,5 mil millones de parámetros |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de difusión, no de lenguaje; la longitud de prompt depende del text encoder) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | No disponible (los tags no declaran idiomas; los prompts suelen formularse en inglés) |
| Licencia | `stabilityai-ai-community` (etiqueta `license:other` en Hugging Face) |
| Formato de pesos | `safetensors`, librería `diffusers` |

## Arquitectura y entrenamiento

El modelo se construye como un ajuste fino (`finetune`) de `stabilityai/stable-diffusion-3.5-medium`, un modelo de difusión con arquitectura MMDiT (Multimodal Diffusion Transformer) que combina atención sobre tokens de texto y de imagen. El repositorio agrupa varios generadores con escalados distintos de parámetros, coherentemente con su propósito de estudio de leyes de escala.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset de radiografías, ni si se emplearon técnicas de preferencia como RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas más allá del ajuste fino sobre SD 3.5 Medium y el control por conceptos radiológicos.

## Capacidades

- Generación text-to-image de radiografías de tórax a partir de prompts descriptivos.
- Control de conceptos radiológicos (el nombre del repositorio indica condicionamiento por conceptos clínicos).
- Generación condicionada por prompt textual en inglés, heredada del pipeline de SD 3.5.
- Integración con la librería `diffusers` para inferencia programática.
- Estudio experimental de scaling laws: comparación entre generadores de distinto tamaño.
- No se documentan capacidades de visión, audio, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Aumento de datos para modelos de diagnóstico: generar radiografías sintéticas con conceptos controlados para equilibrar clases poco representadas en datasets de entrenamiento, aprovechando el ajuste específico sobre radiografía de tórax.
- Investigación en scaling laws: comparar generadores de distinto tamaño del repositorio para medir cómo escala la fidelidad de generación con el número de parámetros.
- Evaluación de sesgos en datos médicos sintéticos: producir radiografías bajo prompts controlados y analizar la distribución de hallazgos generados.
- Docencia y simulación: crear ejemplos ilustrativos de hallazgos radiológicos para material educativo, siempre que no se usen como diagnóstico.
- Pruebas de pipelines de visión médica: alimentar sistemas de clasificación o segmentación con imágenes sintéticas para test de estrés antes de usar datos clínicos reales.
- Investigación en privacidad: estudiar la generación de imágenes que no correspondan a pacientes reales como alternativa a la compartición de datos clínicos.
- Benchmarking de generadores médicos: usar los pesos como referencia en comparativas de modelos text-to-image ajustados a dominio clínico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia, un ajuste fino de SD 3.5 Medium (unos 2,5 mil millones de parámetros) requiere típicamente entre 8 y 12 GB de VRAM en fp16 para inferencia, pero el repositorio contiene múltiples generadores y suma 129,4 GB en disco, por lo que el requisito depende del subconjunto que se cargue.
- GPU recomendadas: no documentadas por el autor. Por tamaño del modelo base, caben en GPU consumer de gama alta (RTX 4090, RTX 3090) y en GPU de datacenter (A100, H100) para lotes mayores.
- Compatibilidad con GPU consumer: previsiblemente sí para los generadores individuales heredados de SD 3.5 Medium, siempre que se cargue un único subconjunto; no disponible confirmación oficial.
- Opciones de despliegue: `diffusers` (librería declarada). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `stanfordmimi/cxr-concept-scaling-generators` | No disponible (base SD 3.5 Medium, ~2,5B) | No aplica | No disponible | `stabilityai-ai-community` | Gated en Hugging Face |
| `stabilityai/stable-diffusion-3.5-medium` | ~2,5 mil millones | No aplica | No disponible en esta ficha | `stabilityai-ai-community` | Público en Hugging Face |
| Otros generadores médicos text-to-image | No disponible | No aplica | No disponible | No disponible | No disponible |

No se dispone de información sobre otros generadores de radiografías de tórax comparables en la búsqueda proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación visual: como modelo generativo, puede producir hallazgos radiológicos plausibles pero inexistentes; no debe usarse con fines diagnósticos.
- Sesgos conocidos: no documentados por el autor; los modelos ajustados sobre datasets médicos suelen heredar sesgos de población y de equipamiento del conjunto de entrenamiento.
- Limitaciones de idioma: no se declaran idiomas soportados; los prompts se formulan habitualmente en inglés.
- Restricciones de licencia: licencia `stabilityai-ai-community` con etiqueta `license:other`; es necesario revisar los términos de Stability AI para uso comercial y aceptar las condiciones de acceso en Hugging Face.
- Acceso restringido (gated): la descarga requiere aceptar condiciones, por lo que no es un modelo de uso inmediato en pipelines automatizados sin gestión previa de credenciales.
- Tamaño del repositorio: 129,4 GB, lo que exige planificación de almacenamiento y ancho de banda.
- No apto para producción clínica: no hay validación clínica documentada, ni métricas de fidelidad diagnóstica publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordmimi/cxr-concept-scaling-generators
- Modelo base: https://huggingface.co/stabilityai/stable-diffusion-3.5-medium
